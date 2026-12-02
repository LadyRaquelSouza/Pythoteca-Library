import tempfile
from pathlib import Path
import unittest

from inventory_editorial import EXPECTED, inspect, inventory, compare, read_regular, MAX_BYTES

SOURCE = EXPECTED[0]
F = chr(96) * 3


class InventoryTests(unittest.TestCase):
    def test_fenced_headings_not_counted(self):
        data = f"## 1. Primeiro\n{F}java\n## 99. exemplo\n### A99. exemplo\n| x\n{F}\n### A1. Questao\n| real\n".encode()
        row = inspect(SOURCE, data)
        self.assertEqual((row["chapters"], row["numbered_activities"],
                          row["fenced_blocks"], row["pipe_prefixed_lines"]), (1, 1, 1, 1))

    def test_long_and_tilde_fences(self):
        data = f"## 1. x\n{F}~\n{F}\n~~~text\n## 88. x\n~~~\n".encode()
        self.assertEqual(inspect(SOURCE, data)["fenced_blocks"], 2)
        data = f"## 1. x\n{F}{chr(96)}text\n{F}\n## 88. x\n{F}{chr(96)}\n".encode()
        self.assertEqual(inspect(SOURCE, data)["chapters"], 1)

    def test_rejections(self):
        for data in (b"\xff", b"\xef\xbb\xbf## 1. x", b"## 1. x\x00",
                     b"## 2. x", b"## 1. x\n## 1. y", b"## 1. x\n### B1. y",
                     b"## 1. x\n### A2. y", f"## 1. x\n{F}java\n".encode(),
                     b"no chapter"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                inspect(SOURCE, data)

    def test_exact_bytes(self):
        a = inspect(SOURCE, b"## 1. x\n")
        b = inspect(SOURCE, b"## 1. x\r\n")
        self.assertNotEqual(a["git_blob"], b["git_blob"])
        self.assertEqual(a["chapters"], b["chapters"])

    def test_corpus_and_baseline(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for source in EXPECTED:
                p = root / source
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(b"## 1. x\n")
            rows = inventory(root)
            self.assertEqual(len(rows), 84)
            self.assertEqual(compare(rows, {"units": rows}), [])
            old = [dict(row) for row in rows]
            old[0]["bytes"] += 1
            self.assertEqual(len(compare(rows, {"units": old})), 1)
            with self.assertRaises(ValueError):
                compare(rows, {"units": rows[::-1]})
            extra = root / "docs/editorial/multidisciplinas-unknown-A.md"
            extra.write_bytes(b"## 1. x\n")
            with self.assertRaises(ValueError):
                inventory(root)
            extra.unlink()
            (root / SOURCE).unlink()
            with self.assertRaises(ValueError):
                inventory(root)

    def test_symlink_and_size(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            p = root / "file"
            p.write_bytes(b"x" * (MAX_BYTES + 1))
            with self.assertRaises(ValueError):
                read_regular(root, "file")
            (root / "link").symlink_to(p)
            with self.assertRaises(ValueError):
                read_regular(root, "link")


if __name__ == "__main__":
    unittest.main()
