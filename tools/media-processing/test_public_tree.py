import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"scripts"))
from validate_public_tree import allowed

class PublicTreeTests(unittest.TestCase):
    def test_allowed(self):
        for path in ["modules/aula109.json", "catalog/index.json", "docs/editorial/intercambio.md", "tools/media-processing/transcribe.py", "docs/editorial/revisao/lote-001.json", "docs/editorial/avaliacao/rubricas.json", "docs/editorial/avaliacao/casos.json", "docs/editorial/avaliacao/esperados.json", "scripts/validate_review_bank.py", "scripts/assessment_harness.py", "scripts/test_assessment_harness.py", "scripts/validate_assessment_corpus.py", "scripts/test_validate_assessment_corpus.py", "scripts/review_generators.py", "scripts/test_review_generators.py", "scripts/domain_coverage.py", "scripts/test_domain_coverage.py", "docs/editorial/integracao/README.md", "docs/editorial/integracao/inventario-unidades.json", "scripts/inventory_editorial.py", "scripts/test_inventory_editorial.py", "scripts/inspect_editorial_boundaries.py", "scripts/test_inspect_editorial_boundaries.py", "scripts/inspect_editorial_sections.py", "scripts/test_inspect_editorial_sections.py", "scripts/validate_editorial_java.py", ".github/workflows/editorial-java.yml"]:
            self.assertTrue(allowed(path))

    def test_rejected(self):
        for path in ["source.pdf", "docs/editorial/avaliacao/private.json", "docs/editorial/avaliacao/casos.json.bak", "docs/editorial/avaliacao/source.pdf", "private/audio.mp4", "modules/transcript.json", ".env", "credentials.json", "tools/media-processing/transcript.json", "docs/editorial/aula.wav", "modules/aula109.json.bak", "docs/editorial/revisao/source.pdf", "docs/editorial/revisao/private.json", "docs/editorial/revisao/lote-001.json.bak", "scripts/validate_editorial_java.py.bak", ".github/workflows/unreviewed.yml", "scripts/unreviewed.py", "docs/editorial/integracao/private.json", "docs/editorial/integracao/source.pdf", "docs/editorial/integracao/other.md", "docs/editorial/integracao/inventario-unidades.json.bak", "scripts/inventory_editorial.py.bak", "scripts/inspect_editorial_boundaries.py.bak", "scripts/test_inspect_editorial_boundaries.py.bak", "scripts/inspect_editorial_sections.py.bak", "scripts/test_inspect_editorial_sections.py.bak", "scripts/review_generators.py.bak", "scripts/assessment_harness.py.bak", "scripts/test_assessment_harness.py.bak", "scripts/validate_assessment_corpus.py.bak", "scripts/test_validate_assessment_corpus.py.bak", "scripts/test_review_generators.py.bak", "scripts/domain_coverage.py.bak", "scripts/test_domain_coverage.py.bak", "scripts/domain_coverage/private.json"]:
            self.assertFalse(allowed(path))

if __name__ == "__main__":
    unittest.main()
