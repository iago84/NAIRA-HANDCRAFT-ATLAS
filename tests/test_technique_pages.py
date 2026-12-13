import json
import tempfile
import unittest
from pathlib import Path

from scripts.build_technique_pages import build_pages

DISCIPLINES = [
    "wirework", "cold-porcelain", "masks", "candles", "soap", "perfumery",
    "incense", "recycling", "textile", "resins", "miniatures", "decor",
]


class TechniquePageTests(unittest.TestCase):
    def make_fixture(self, root: Path):
        for d in DISCIPLINES:
            (root / "data" / "techniques" / d).mkdir(parents=True)
        records = []
        for i, d in enumerate(DISCIPLINES):
            records.append({
                "id": f"{d}-technique-test",
                "record_type": "technique",
                "title": {"es": f"Técnica prueba {d}", "en": f"Test technique {d}"},
                "status": "research",
                "evidence_level": "unverified",
                "risk_level": "low",
                "languages": ["es", "en"],
                "author": "NAIRA Studio",
                "created_at": "2026-12-13",
                "updated_at": "2026-12-13",
                "sources": [
                    {"title": "Safe source", "url": "https://example.org/guide",
                     "resource_type": "article", "language": "en",
                     "reviewed_at": "2026-12-13",
                     "rights": {"reuse": "link_only", "embedding": "not_checked"}},
                    {"title": "Unsafe source", "url": "javascript:alert(1)",
                     "resource_type": "article", "language": "en",
                     "reviewed_at": "2026-12-13",
                     "rights": {"reuse": "link_only", "embedding": "not_checked"}},
                ],
                "related_records": [],
                "commercial_eligibility": "pending",
                "summary": {"es": "Resumen de prueba.", "en": "Test summary."},
                "content": {
                    "scope": {"es": "Alcance <b>sin HTML</b>.", "en": "Scope <b>not HTML</b>."},
                    "selection": {"es": "Selección.", "en": "Selection."},
                    "safety": {"es": "Precaución.", "en": "Caution."},
                    "procedure_framework": {
                        "es": ["Paso uno.", "Paso dos."],
                        "en": ["Step one.", "Step two."],
                    },
                },
            })
        for d, rec in zip(DISCIPLINES, records):
            (root / "data" / "techniques" / d / f"{d}-technique-test.json").write_text(
                json.dumps(rec), encoding="utf-8"
            )

    def test_builds_one_page_per_technique(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_fixture(root)
            outputs = build_pages(root)
            self.assertEqual(len(outputs), len(DISCIPLINES))
            for d in DISCIPLINES:
                page = root / "disciplines" / d / "techniques" / f"{d}-technique-test" / "index.html"
                self.assertTrue(page.exists(), d)

    def test_escapes_untrusted_text_and_only_links_https_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_fixture(root)
            build_pages(root)
            html = (root / "disciplines/wirework/techniques/wirework-technique-test/index.html").read_text(encoding="utf-8")
            self.assertNotIn("<script>alert(1)</script>", html)
            self.assertNotIn("javascript:alert(1)", html)
            self.assertIn("https://example.org/guide", html)
            self.assertIn("&lt;b&gt;sin HTML&lt;/b&gt;", html)

    def test_labels_status_evidence_risk(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_fixture(root)
            build_pages(root)
            html = (root / "disciplines/wirework/techniques/wirework-technique-test/index.html").read_text(encoding="utf-8")
            self.assertIn("research", html)
            self.assertIn("unverified", html)
            self.assertIn("low", html)

    def test_real_atlas_generates_all_technique_pages(self):
        root = Path(__file__).resolve().parents[1]
        outputs = build_pages(root)
        self.assertGreaterEqual(len(outputs), 77)
        for discipline in DISCIPLINES:
            tech_dir = root / "disciplines" / discipline / "techniques"
            if tech_dir.exists():
                pages = list(tech_dir.glob("*/index.html"))
                self.assertGreaterEqual(len(pages), 1, discipline)

    def test_includes_procedure_framework_steps(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_fixture(root)
            build_pages(root)
            html = (root / "disciplines/wirework/techniques/wirework-technique-test/index.html").read_text(encoding="utf-8")
            self.assertIn("Marco de procedimiento", html)
            self.assertIn("Procedure framework", html)
            self.assertIn("Paso uno", html)
            self.assertIn("Step one", html)

    def test_empty_technique_discipline_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            # No techniques at all
            outputs = build_pages(root)
            self.assertEqual(len(outputs), 0)


if __name__ == "__main__":
    unittest.main()
