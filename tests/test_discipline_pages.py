import json
import tempfile
import unittest
from pathlib import Path

from scripts.build_discipline_pages import build_pages

DISCIPLINES = [
    "wirework", "cold-porcelain", "masks", "candles", "soap", "perfumery",
    "incense", "recycling", "textile", "resins", "miniatures", "decor"
]

class DisciplinePageTests(unittest.TestCase):
    def make_fixture(self, root: Path):
        (root / "data/designs").mkdir(parents=True)
        (root / "data/projects").mkdir(parents=True)
        (root / "data/resources").mkdir(parents=True)
        disciplines = [{"id": d, "title": [d.replace("-", " ").title(), d.replace("-", " ").title()]} for d in DISCIPLINES]
        designs = {
            "generated_at": "2026-12-13",
            "version": 1,
            "disclaimer": "Concept-only fixture data for generator tests.",
            "families": ["geometric"],
            "disciplines": disciplines,
            "records": [{
                "id": "wirework-design-test",
                "discipline": "wirework",
                "title": {"es": "Diseño <script>alert(1)</script>", "en": "Design <script>alert(1)</script>"},
                "family": "geometric",
                "status": "concept",
                "evidence_level": "unverified",
                "originality_note": "Original fixture concept.",
                "design_brief": {"es": "Brief de concepto.", "en": "Concept brief."},
                "skill_level": "beginner",
                "validation": "concept_only",
                "commercial_eligibility": "pending",
                "safety_gate": "Review before release."
            }]
        }
        projects = {
            "generated_at": "2026-12-13",
            "version": 1,
            "disclaimer": "Unbuilt fixture projects.",
            "disciplines": {
                "wirework": {
                    "projects": [{
                        "id": "wirework-project-test",
                        "title": {"es": "Proyecto sin fabricar", "en": "Unbuilt project"},
                        "status": "idea",
                        "evidence_level": "unverified",
                        "risk_level": "low",
                        "bill_of_materials_candidates": "Wire and pliers.",
                        "tools": "Pliers.",
                        "steps": {"es": ["Paso uno."], "en": ["Step one."]},
                        "safety_notes": "Eye protection.",
                        "completion_check": "Check the joins.",
                        "commercial_use": "not_cleared",
                        "estimated_cost": "Not priced.",
                        "dimensions": "Proposal only."
                    }]
                }
            }
        }
        (root / "data/designs/design-library-v1.json").write_text(json.dumps(designs), encoding="utf-8")
        (root / "data/projects/cross-discipline-proposals.json").write_text(json.dumps(projects), encoding="utf-8")
        resources = {
            "records": [{
                "id": "wirework-resource-test",
                "discipline_scope": ["wirework"],
                "title": "Wirework reference test",
                "creator": "NAIRA test fixture",
                "url": "https://example.org/resource",
                "resource_type": "tutorial",
                "language": "en",
                "relevance": "Useful tutorial fixture.",
                "limitations": "Not a tested procedure."
            }]
        }
        (root / "data/resources/shared-sources.json").write_text(json.dumps(resources), encoding="utf-8")
        for kind in ("materials", "tools", "techniques"):
            (root / f"data/{kind}/wirework").mkdir(parents=True)
        record = {
            "id": "wirework-technique-test",
            "record_type": "technique",
            "title": {"es": "Lazo de prueba", "en": "Test loop"},
            "status": "research",
            "evidence_level": "unverified",
            "risk_level": "low",
            "commercial_eligibility": "pending",
            "summary": {"es": "Resumen de prueba.", "en": "Test summary."},
            "content": {
                "scope": {"es": "Alcance <b>sin HTML</b>.", "en": "Scope <b>not HTML</b>."},
                "application": {"es": "Aplicación.", "en": "Application."},
                "safety": {"es": "Precaución.", "en": "Caution."}
            },
            "sources": [
                {"title": "Safe source", "url": "https://example.org/guide"},
                {"title": "Unsafe source", "url": "javascript:alert(1)"}
            ]
        }
        (root / "data/techniques/wirework/test.json").write_text(json.dumps(record), encoding="utf-8")

    def test_builds_one_page_for_each_of_twelve_disciplines(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_fixture(root)
            outputs = build_pages(root)
            self.assertEqual(len(outputs), 12)
            self.assertTrue(all((root / "disciplines" / d / "index.html").exists() for d in DISCIPLINES))

    def test_escapes_untrusted_text_and_only_links_https_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_fixture(root)
            build_pages(root)
            html = (root / "disciplines/wirework/index.html").read_text(encoding="utf-8")
            self.assertNotIn("<script>alert(1)</script>", html)
            self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", html)
            self.assertIn("https://example.org/guide", html)
            self.assertIn("Wirework reference test", html)
            self.assertIn("Tutoriales y fuentes", html)
            self.assertNotIn("javascript:alert(1)", html)

    def test_labels_concepts_unbuilt_projects_and_research_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_fixture(root)
            build_pages(root)
            html = (root / "disciplines/wirework/index.html").read_text(encoding="utf-8")
            self.assertIn("concept_only", html)
            self.assertIn("unverified", html)
            self.assertIn("not_cleared", html)
            self.assertIn("not priced", html.lower())

    def test_real_atlas_generates_all_twelve_pages(self):
        root = Path(__file__).resolve().parents[1]
        outputs = build_pages(root)
        self.assertEqual(len(outputs), 12)
        for discipline in DISCIPLINES:
            page = root / "disciplines" / discipline / "index.html"
            self.assertTrue(page.exists(), discipline)
            self.assertIn("NAIRA HANDCRAFT ATLAS", page.read_text(encoding="utf-8"))

    def test_empty_disciplines_still_get_valid_pages(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_fixture(root)
            build_pages(root)
            html = (root / "disciplines/soap/index.html").read_text(encoding="utf-8")
            self.assertIn("No records", html)

if __name__ == "__main__":
    unittest.main()
