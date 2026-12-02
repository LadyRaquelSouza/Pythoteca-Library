import unittest

from inspect_editorial_sections import sections
from inventory_editorial import EXPECTED

SOURCE = EXPECTED[0]


class SectionTests(unittest.TestCase):
    def test_partition_and_ownership(self):
        data = ("# Título\r\n\r\n**Estado:** editorial\r\n"
                "## Objetivos\r\nAprender\r\n"
                "## 1. Atividades\r\n### A1. Questão\r\n"
                "Enunciado. Pista: ajuda\r\nSolução: resposta\r\n"
                "## Registro editorial\r\n[base](../../modules/aula107.json)\r\n").encode()
        result = sections(SOURCE, data)
        self.assertEqual([s["kind"] for s in result["sections"]],
                         ["front_matter", "objectives", "chapter", "editorial_record"])
        self.assertEqual(b"".join(data[slice(*s["source_span"])]
                                  for s in result["sections"]), data)
        self.assertEqual(result["activities"][0]["chapter"], 1)
        self.assertEqual(result["explicit_record_module_links"], ["107"])

    def test_fences_are_not_sections(self):
        fence = chr(96) * 3
        data = (f"# T\nmetadata\n## 1. x\n{fence}text\n"
                f"# falso\n## Registro editorial\n{fence}\n"
                "## Registro editorial\nregistro\n").encode()
        self.assertEqual(len(sections(SOURCE, data)["sections"]), 3)

    def test_reject_unrecognized_or_missing_structure(self):
        for data in (b"# T\nmetadata\n## 1. x\ntext\n",
                     b"# T\nmetadata\n## Outra\ntext\n## 1. x\ntext\n## Registro editorial\nx\n",
                     b"# T\nmetadata\n## 1. x\n## Registro editorial\nx\n",
                     b"# T\nmetadata\n## Objetivos\nx\n## Objetivos\ny\n## 1. x\nz\n## Registro editorial\nx\n"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                sections(SOURCE, data)

    def test_reject_activity_outside_chapter(self):
        data = ("# T\nmetadata\n## Objetivos\n### A1. x\n"
                "q\nPista: h\nSolução: s\n## 1. x\ntext\n"
                "## Registro editorial\nregistro\n").encode()
        with self.assertRaises(ValueError):
            sections(SOURCE, data)


if __name__ == "__main__":
    unittest.main()
