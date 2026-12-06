import unittest
from dataclasses import replace
from domain_coverage import (SLOTS, Verdict, Observation, compare, instance,
                             select, summarize)


def evidence(plan, changes=None, assisted=()):
    changes = changes or {}
    return tuple(Observation(c.identity, changes.get(c.slot.key, Verdict.CORRECT),
                             c.slot.key in assisted)
                 for c in plan.choices if c.blocked is None)


class DomainCoverageTests(unittest.TestCase):
    def test_all_correct_is_only_fixture_coverage(self):
        plan = select("A")
        report = summarize(plan, evidence(plan))
        self.assertEqual(len(report.core), 8)
        self.assertEqual(len({f.choice.slot.focus for f in report.core}), 6)
        self.assertTrue(report.core_covered)
        self.assertTrue(report.core_all_correct)
        self.assertEqual(len(report.findings), 9)
        self.assertFalse(hasattr(report, "mastery"))
        self.assertFalse(hasattr(report, "score"))
        self.assertFalse(hasattr(report, "answer_key"))

    def test_missing_method_not_substituted(self):
        plan = select("A", unavailable=("N04",))
        report = summarize(plan, evidence(plan))
        self.assertFalse(report.core_covered)
        self.assertEqual(report.findings[3].state, "evaluator-unavailable")
        self.assertIsNone(report.findings[3].verdict)
        self.assertEqual(report.findings[4].choice.slot.method, "fixed-width")

    def test_partial_is_not_correct(self):
        plan = select("A")
        report = summarize(plan, evidence(plan, {"N03": Verdict.PARTIAL}))
        self.assertTrue(report.core_covered)
        self.assertFalse(report.core_all_correct)
        self.assertEqual(report.findings[2].verdict, Verdict.PARTIAL)

    def test_width_observations_separate(self):
        plan = select("A")
        report = summarize(plan, evidence(plan, {"N06": Verdict.INCORRECT}))
        self.assertEqual(report.findings[4].verdict, Verdict.CORRECT)
        self.assertEqual(report.findings[5].verdict, Verdict.INCORRECT)
        self.assertEqual(report.findings[7].verdict, Verdict.CORRECT)

    def test_transfer_does_not_compensate(self):
        plan = select("A")
        report = summarize(plan, evidence(plan, {"N08": Verdict.PENDING}))
        self.assertFalse(report.core_covered)
        self.assertEqual(report.findings[8].verdict, Verdict.CORRECT)
        plan = select("A", unavailable=("N09",))
        self.assertTrue(summarize(plan, evidence(plan)).core_all_correct)

    def test_comparison_retains_original(self):
        a, b = select("A"), select("B")
        old = summarize(a, evidence(a))
        new = summarize(b, evidence(b, {"N07": Verdict.INCORRECT}))
        result = compare(old, new)
        self.assertEqual(result.changed, ("N07",))
        self.assertEqual(result.review_suggested, ("N07",))
        self.assertTrue(old.core_all_correct)
        self.assertFalse(new.core_all_correct)
        self.assertEqual(len(result.comparable), 9)

    def test_exposure_and_exhaustion(self):
        a = select("A")
        exposed = (instance("B", SLOTS[3]),)
        b = select("B", exposed=exposed)
        old, new = summarize(a, evidence(a)), summarize(b, evidence(b))
        self.assertEqual(new.findings[3].state, "exposed")
        self.assertFalse(new.core_covered)
        self.assertEqual(compare(old, new).unavailable, ("N04",))
        self.assertNotIn("N04", compare(old, new).changed)
        all_exposed = tuple(instance("B", s) for s in SLOTS)
        empty = select("B", exposed=all_exposed)
        self.assertTrue(all(c.blocked == "exposed" for c in empty.choices))

    def test_assistance_formative_not_autonomous(self):
        plan = select("A")
        report = summarize(plan, evidence(plan, assisted=("N04",)))
        self.assertEqual(report.findings[3].state, "formative")
        self.assertFalse(report.core_covered)
        self.assertEqual(report.findings[3].verdict, Verdict.CORRECT)

    def test_experimental_and_other_nonfinal_are_not_errors(self):
        plan = select("A")
        for verdict in (Verdict.EXPERIMENTAL, Verdict.TECHNICAL,
                        Verdict.INCONCLUSIVE, Verdict.PENDING):
            with self.subTest(verdict=verdict):
                report = summarize(plan, evidence(plan, {"N07": verdict}))
                self.assertFalse(report.core_covered)
                self.assertEqual(report.findings[6].state, verdict.value)
                self.assertFalse(report.findings[6].autonomous)
        self.assertTrue(all(f.state == "pending" for f in summarize(plan).findings))

    def test_reject_bad_identity_duplicate_blocked_and_policy(self):
        a, b = select("A"), select("B")
        obs = evidence(a)[0]
        with self.assertRaises(ValueError):
            summarize(a, (obs, obs))
        with self.assertRaises(ValueError):
            summarize(b, (obs,))
        with self.assertRaises(ValueError):
            summarize(select("A", unavailable=("N01",)), (obs,))
        with self.assertRaises(ValueError):
            select("B", exposed=("unknown",))
        with self.assertRaises(ValueError):
            select("B", unavailable=("unknown",))
        with self.assertRaises(ValueError):
            Observation(obs.identity, "correct")
        old, new = summarize(a, evidence(a)), summarize(b, evidence(b))
        with self.assertRaises(ValueError):
            compare(old, old)
        with self.assertRaises(ValueError):
            compare(old, replace(new, policy="different"))
        with self.assertRaises(ValueError):
            compare(old, replace(new, findings=new.findings[:-1]))

    def test_documented_slots_match_fixture(self):
        from pathlib import Path
        path = Path(__file__).resolve().parents[1] / "docs/editorial/revisao-dominio-instrumentos-numericos.md"
        rows = path.read_text(encoding="utf-8").split("## 2.")[1].split("### Referência")[0]
        pairs = [(parts[1].strip(), parts[2].strip())
                 for line in rows.splitlines() if line.startswith("| N")
                 for parts in (line.split("|"),)]
        self.assertEqual(pairs, [(slot.key, slot.focus) for slot in SLOTS])


if __name__ == "__main__":
    unittest.main()
