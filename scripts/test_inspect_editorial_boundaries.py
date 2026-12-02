import unittest

from inspect_editorial_boundaries import spans
from inventory_editorial import EXPECTED

SOURCE = EXPECTED[0]
F = chr(96) * 3


class BoundaryTests(unittest.TestCase):
    def test_exact_utf8_inline_and_multiline(self):
        data = ("## 1. Atividades\r\n### A1. Questão\r\n"
                "Calcule 2×3. Pista: multiplicação\r\n"
                "Solução de referência: seis\r\nmais detalhes\r\n"
                "## 2. Síntese\r\n").encode("utf-8")
        a = spans(SOURCE, data)["activities"][0]
        self.assertTrue(a["hint_inline"])
        self.assertEqual(a["solution_label"], "Solução de referência:")
        self.assertEqual(data[slice(*a["prompt_span"])].decode(), "Calcule 2×3. ")
        self.assertEqual(data[slice(*a["hint_span"])].decode(), " multiplicação\r\n")
        self.assertEqual(data[slice(*a["solution_span"])].decode(), " seis\r\nmais detalhes\r\n")
        self.assertEqual(data[slice(*a["source_span"])].decode(),
                         "### A1. Questão\r\nCalcule 2×3. Pista: multiplicação\r\n"
                         "Solução de referência: seis\r\nmais detalhes\r\n")

    def test_fence_markers_are_content(self):
        data = (f"## 1. Atividades\n### A1. x\nquestão\n{F}text\n"
                f"Pista: falsa\nSolução: falsa\n## 2. falso\n{F}\n"
                "Pista: real\nSolução possível: resposta\n").encode()
        a = spans(SOURCE, data)["activities"][0]
        self.assertFalse(a["hint_inline"])
        self.assertIn(b"Pista: falsa", data[slice(*a["prompt_span"])])
        self.assertEqual(a["solution_label"], "Solução possível:")

    def test_reject_missing_duplicate_empty_reversed(self):
        for body in ("q\nSolução: s", "q\nPista: h\nPista: h2\nSolução: s",
                     "q\nPista:\nSolução: s", "q\nSolução: s\nPista: h",
                     "Pista: h\nSolução: s", "q\nPista: h\nSolução:",
                     "q\nPista: h\nSolução: s\nSolução: s2"):
            with self.subTest(body=body), self.assertRaises(ValueError):
                spans(SOURCE, ("## 1. x\n### A1. x\n" + body).encode())

    def test_delivery_sections_not_duplicate_deliveries(self):
        data = ("## 1. Introdução\n## 2. Entrega 1: x\nconteúdo\n"
                "## 3. Entrega 2: x\n## 4. Entrega 3: modelo\n"
                "## 5. Entrega 3: adaptador\n## 6. Entrega 4: testes\n"
                "## 7. Síntese\n").encode()
        d = spans(EXPECTED[5], data)["delivery_sections"]
        self.assertEqual([x["delivery"] for x in d], [1, 2, 3, 3, 4])
        self.assertEqual([x["chapter"] for x in d], [2, 3, 4, 5, 6])
        self.assertNotIn("Síntese".encode(), data[slice(*d[-1]["source_span"])])

    def test_reject_missing_delivery(self):
        with self.assertRaises(ValueError):
            spans(EXPECTED[5], b"## 1. Entrega 1: x\n")


if __name__ == "__main__":
    unittest.main()
