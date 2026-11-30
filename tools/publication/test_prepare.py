import hashlib
import json
import struct
import tempfile
import unittest
from pathlib import Path
from prepare import manifest

class PrepareTest(unittest.TestCase):
    def test_layout_and_tampering(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "modules").mkdir()
            lesson = {"schema_version": 2, "id": "aula101", "title": "Teste",
                      "subtitle": "", "discipline": "arquitetura"}
            raw = json.dumps(lesson).encode()
            file = root / "modules/aula101.json"
            file.write_bytes(raw)
            item = {k: v for k, v in lesson.items() if k != "schema_version"}
            item.update(bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
            index = json.dumps({"schema_version": 2, "lessons": [item]}).encode()
            (root / "modules/index.json").write_bytes(index)
            result = manifest(root, 1)
            self.assertEqual(len(result), 60)
            self.assertEqual(struct.unpack(">8sqI32sQ", result),
                             (b"PYTHCAT2", 1, len(index), hashlib.sha256(index).digest(), 0))
            with self.assertRaises(ValueError):
                manifest(root, 0)
            file.write_bytes(raw + b" ")
            with self.assertRaises(ValueError):
                manifest(root, 2)

if __name__ == "__main__":
    unittest.main()
