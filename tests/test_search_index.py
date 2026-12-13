import json
import tempfile
import unittest
from pathlib import Path

from scripts.build_search_index import build_index
ROOT = Path(__file__).resolve().parents[1]

class SearchIndexTests(unittest.TestCase):
    def fixture(self, root: Path):
        (root / "data/techniques/wirework").mkdir(parents=True)
        (root / "data/designs").mkdir(parents=True)
        (root / "data/projects").mkdir(parents=True)
        (root / "data/resources").mkdir(parents=True)
        technique = {
            "id": "wirework-simple-loop", "record_type": "technique",
            "title": {"es": "Lazo simple", "en": "Simple loop"},
            "summary": {"es": "Un lazo básico", "en": "A basic loop"},
            "status": "draft", "evidence_level": "researched", "risk_level": "low",
            "skill_level": "beginner", "languages": ["es", "en"], "sources": []
        }
        (root / "data/techniques/wirework/simple-wire-loop.json").write_text(json.dumps(technique), encoding="utf-8")
        design = {"records": [{"id": "wirework-design-test", "discipline": "wirework",
            "title": {"es": "Diseño de prueba", "en": "Test design"},
            "design_brief": {"es": "Una forma", "en": "A form"}, "family": "geometric"}]}
        (root / "data/designs/design-library-v1.json").write_text(json.dumps(design), encoding="utf-8")
        projects = {"disciplines": {"wirework": {"projects": [{"id": "wirework-project-test",
            "title": {"es": "Proyecto de prueba", "en": "Test project"},
            "steps": {"es": ["Paso"], "en": ["Step"]}}]}}}
        (root / "data/projects/cross-discipline-proposals.json").write_text(json.dumps(projects), encoding="utf-8")
        sources = {"records": [{"id": "wirework-video-test", "discipline_scope": ["wirework"],
            "title": "Video de prueba", "creator": "Maker", "url": "https://example.org/video",
            "resource_type": "video", "language": "es", "relevance": "Tutorial de lazo",
            "limitations": "No se ha revisado el vídeo."}]}
        (root / "data/resources/shared-sources.json").write_text(json.dumps(sources), encoding="utf-8")

    def test_indexes_canonical_records_and_aggregate_designs_projects_and_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            result = build_index(root)
            self.assertEqual(result["record_count"], 4)
            self.assertEqual({r["type"] for r in result["records"]}, {"technique", "design", "project", "resource"})
            technique = next(r for r in result["records"] if r["id"] == "wirework-simple-loop")
            self.assertEqual(technique["url"], "disciplines/wirework/#wirework-simple-loop")
            self.assertEqual(technique["title"]["es"], "Lazo simple")

    def test_real_atlas_index_covers_designs_projects_and_shared_resources(self):
        result = build_index(ROOT)
        self.assertGreater(result["record_count"], 100)
        self.assertTrue({"technique", "tool", "material", "project", "design", "resource"}.issubset({r["type"] for r in result["records"]}))
        self.assertTrue(all(r["url"] for r in result["records"]))

    def test_index_order_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            self.assertEqual(build_index(root), build_index(root))

if __name__ == "__main__":
    unittest.main()
