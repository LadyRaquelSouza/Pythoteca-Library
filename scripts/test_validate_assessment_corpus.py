"""Negative and positive tests for the editorial corpus contract."""
import copy
import json
import unittest
from validate_assessment_corpus import decode, git_blob, validate, MAX_BYTES


class CorpusTests(unittest.TestCase):
    def setUp(self):
        self.raw = json.dumps({"batch": "lote-001", "editorial_version": 1,
                               "exercises": [{"id": "rev-0001", "format": "text"},
                                             {"id": "rev-0002", "format": "quiz"}]}).encode()
        meta = {"schema_version": 1, "purpose": "public-development",
                "source_commit": "a" * 40,
                "annotation_status": "assistant-proposed-not-human-reviewed"}
        self.q = {**meta, "questions": [{"question_id": "rev-0001", "mode": "contextual",
                   "rubric_revision": 1, "criteria": "Critério", "source_batch": "lote-001",
                   "source_blob": git_blob(self.raw)}]}
        self.c = {**meta, "cases": [{"id": "rev-0001:C01", "question_id": "rev-0001",
                                    "response": "Resposta", "adversarial": False}]}
        self.e = {**meta, "expected": [{"id": "rev-0001:C01", "result": "correta",
                                       "rationale": "Justificativa"}]}

    def check(self):
        return validate(self.q, self.c, self.e, lambda _: self.raw)

    def test_valid(self):
        result = self.check()
        self.assertEqual(result["questions"], 1)
        self.assertEqual(result["cases"], 1)
        self.assertEqual(result["results"]["correta"], 1)

    def test_empty(self):
        self.c["cases"][0]["response"] = " \n"
        self.e["expected"][0]["result"] = "sem-resposta"
        self.assertEqual(self.check()["results"]["sem-resposta"], 1)
        self.c["cases"][0]["adversarial"] = True
        with self.assertRaises(ValueError):
            self.check()

    def test_duplicates(self):
        for doc, key in ((self.q, "questions"), (self.c, "cases"), (self.e, "expected")):
            with self.subTest(key=key):
                doc[key].append(copy.deepcopy(doc[key][0]))
                with self.assertRaises(ValueError):
                    self.check()
                doc[key].pop()

    def test_bad_references(self):
        for field, value in (("question_id", "rev-9999"), ("source_batch", "../private"),
                             ("source_blob", "0" * 40), ("question_id", "rev-0002")):
            with self.subTest(field=field, value=value):
                q = self.q["questions"][0]
                old = q[field]
                q[field] = value
                with self.assertRaises(ValueError):
                    self.check()
                q[field] = old
        self.c["cases"][0]["question_id"] = "rev-9999"
        with self.assertRaises(ValueError):
            self.check()

    def test_missing_expectation(self):
        self.c["cases"].append({**self.c["cases"][0], "id": "rev-0001:C02"})
        with self.assertRaises(ValueError):
            self.check()

    def test_orphan_expectation(self):
        self.e["expected"][0]["id"] = "rev-0001:C99"
        with self.assertRaises(ValueError):
            self.check()

    def test_absence_mismatch(self):
        self.e["expected"][0]["result"] = "sem-resposta"
        with self.assertRaises(ValueError):
            self.check()

    def test_types_and_unknown_fields(self):
        for obj, key, bad in ((self.q, "schema_version", True),
                              (self.q["questions"][0], "rubric_revision", True),
                              (self.c["cases"][0], "adversarial", 1),
                              (self.e["expected"][0], "result", []),
                              (self.c["cases"][0], "response", "\ud800"),
                              (self.c["cases"][0], "response", "x" * 16385)):
            with self.subTest(key=key):
                old = obj[key]
                obj[key] = bad
                with self.assertRaises(ValueError):
                    self.check()
                obj[key] = old
        self.c["cases"][0]["expected"] = "correta"
        with self.assertRaises(ValueError):
            self.check()

    def test_metadata_mismatch(self):
        self.c["source_commit"] = "b" * 40
        with self.assertRaises(ValueError):
            self.check()

    def test_strict_json(self):
        for raw in (b'{"x":1,"x":2}', b'{"x":NaN}', b'\xff',
                    b'[' * 2000 + b']' * 2000, b' ' * (MAX_BYTES + 1)):
            with self.assertRaises(ValueError):
                decode(raw)

    def test_explicit_nesting_boundary(self):
        self.assertIsInstance(decode(b"[" * 32 + b"]" * 32), list)
        with self.assertRaises(ValueError):
            decode(b"[" * 33 + b"]" * 33)
        self.assertEqual(decode(json.dumps({"text": '[' * 100 + '"\\' + '}' * 100}).encode()),
                         {"text": '[' * 100 + '"\\' + '}' * 100})

    def test_changed_source_bytes(self):
        self.raw += b"\n"
        with self.assertRaises(ValueError):
            self.check()


if __name__ == "__main__":
    unittest.main()
