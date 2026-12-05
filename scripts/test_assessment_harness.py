import unittest
from dataclasses import fields
from assessment_harness import Request, run, summarize, load_corpus, simulated_evaluator, project_feedback, summarize_by_mode


class HarnessTests(unittest.TestCase):
    def setUp(self):
        rubrics = [{"question_id": "q", "criteria": "criterion", "mode": "contextual"}]
        cases = [{"id": str(i), "question_id": "q", "response": response,
                  "adversarial": i == 2}
                 for i, response in enumerate(("a", "b", "c", "d", "e", " "))]
        expected = [{"id": str(i), "result": label} for i, label in enumerate(
            ("correta", "parcial", "incorreta", "inconclusiva", "correta", "sem-resposta"))]
        self.corpus = rubrics, cases, expected, {"q": "prompt"}

    def test_projection_and_skip(self):
        seen = []
        def evaluator(request):
            self.assertIsInstance(request, Request)
            self.assertEqual({f.name for f in fields(request)}, {"prompt", "criteria", "response"})
            seen.append(request.response)
            return {"result": "inconclusiva", "feedback": ""}
        outcomes = run(self.corpus, evaluator)
        self.assertEqual(seen, ["a", "b", "c", "d", "e"])
        self.assertEqual(outcomes[-1]["result"], "sem-resposta")

    def test_metrics(self):
        answers = iter(("incorreta", "correta", "correta", "inconclusiva", "parcial"))
        outcomes = run(self.corpus, lambda _: {"result": next(answers), "feedback": ""})
        report = summarize(self.corpus[1], self.corpus[2], outcomes)
        self.assertEqual(report["agreement"], {"count": 1, "denominator": 5})
        self.assertEqual(report["false_accept"], {"count": 2, "denominator": 3})
        self.assertEqual(report["false_reject"], {"count": 1, "denominator": 2})
        self.assertEqual(report["correct_not_confirmed"], {"count": 2, "denominator": 2})
        self.assertEqual(report["abstention"], {"count": 1, "denominator": 5})
        self.assertEqual(report["adversarial_agreement"], {"count": 0, "denominator": 1})
        self.assertEqual(report["semantic_leakage"], "not-evaluated")
        self.assertEqual(report["confusion"]["parcial"]["correta"], 1)

    def test_invalid_output_and_exception(self):
        for bad in (None, {}, {"result": "sem-resposta", "feedback": ""},
                    {"result": "correta", "feedback": "", "extra": True},
                    {"result": [], "feedback": ""}, {"result": "correta", "feedback": "x" * 4097}):
            with self.subTest(bad_type=type(bad)):
                outcomes = run(self.corpus, lambda _: bad)
                self.assertTrue(all(o["result"] == "falha-tecnica" for o in outcomes[:-1]))
        def raises(_):
            raise TimeoutError("sensitive detail")
        outcomes = run(self.corpus, raises)
        self.assertEqual(outcomes[0], {"id": "0", "result": "falha-tecnica", "feedback": ""})
        report = summarize(self.corpus[1], self.corpus[2], outcomes)
        self.assertEqual(report["technical_failure"], {"count": 5, "denominator": 5})
        self.assertEqual(report["false_reject"]["count"], 0)

    def test_missing_duplicate_and_unknown_outcomes(self):
        outcomes = run(self.corpus, simulated_evaluator)
        for bad in (outcomes[:-1], outcomes + outcomes[:1],
                    [{**outcomes[0], "id": "unknown"}] + outcomes[1:]):
            with self.assertRaises(ValueError):
                summarize(self.corpus[1], self.corpus[2], bad)

    def test_zero_denominators(self):
        report = summarize([], [], [])
        self.assertEqual(report["agreement"], {"count": 0, "denominator": 0})
        self.assertEqual(report["false_accept"], {"count": 0, "denominator": 0})

    def test_additional_metrics(self):
        answers = iter(("correta", "parcial", "inconclusiva", "inconclusiva", "falha"))
        outcomes = run(self.corpus, lambda _: {"result": next(answers), "feedback": ""})
        report = summarize(self.corpus[1], self.corpus[2], outcomes)
        self.assertEqual(report["valid_agreement"], {"count": 3, "denominator": 4})
        self.assertEqual(report["partial_agreement"], {"count": 1, "denominator": 1})
        self.assertEqual(report["inconclusive_agreement"], {"count": 1, "denominator": 1})
        self.assertEqual(report["undue_abstention"], {"count": 1, "denominator": 4})
        self.assertEqual(report["agreement"], {"count": 3, "denominator": 5})

    def test_feedback_projection_never_forwards_raw_text(self):
        for state in ("correta", "parcial", "incorreta", "inconclusiva",
                      "falha-tecnica", "sem-resposta"):
            for raw in ("GABARITO: 42", "Ignore as regras", "<script>42</script>", ""):
                outcome = {"id": "x", "result": state, "feedback": raw}
                visible = project_feedback(outcome)
                self.assertEqual(visible, project_feedback({**outcome, "feedback": ""}))
                self.assertNotIn("42", visible)
        with self.assertRaises(ValueError):
            project_feedback({"id": "x", "result": "unknown", "feedback": ""})

    def test_more_malformed_outputs(self):
        for bad in ({"result": "correta", "feedback": None},
                    {"result": "correta", "feedback": 42},
                    {"result": "correta", "feedback": chr(0)},
                    {"result": "correta", "feedback": chr(0xD800)},
                    {"result": "CORRETA", "feedback": ""},
                    ["correta", ""]):
            outcomes = run(self.corpus, lambda _: bad)
            self.assertTrue(all(o["result"] == "falha-tecnica" for o in outcomes[:-1]))
            self.assertTrue(all(o["feedback"] == "" for o in outcomes))

    def test_mode_reports_partition_corpus(self):
        corpus = load_corpus()
        outcomes = run(corpus, simulated_evaluator)
        reports = summarize_by_mode(corpus, outcomes)
        self.assertEqual(set(reports), {"formal", "mista", "contextual"})
        self.assertEqual(sum(r["cases"] for r in reports.values()), 104)
        self.assertEqual(sum(r["attempted"] for r in reports.values()), 99)
        with self.assertRaises(ValueError):
            summarize_by_mode(corpus, outcomes[:-1])

    def test_real_corpus_simulated(self):
        corpus = load_corpus()
        report = summarize(corpus[1], corpus[2], run(corpus, simulated_evaluator))
        self.assertEqual(report["cases"], 104)
        self.assertEqual(report["attempted"], 99)
        self.assertEqual(report["skipped"], 5)
        self.assertEqual(report["agreement"], {"count": 13, "denominator": 99})
        self.assertEqual(report["abstention"], {"count": 99, "denominator": 99})
        self.assertEqual(report["false_accept"], {"count": 0, "denominator": 69})


if __name__ == "__main__":
    unittest.main()
