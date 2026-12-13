import unittest
from jsonschema import Draft202012Validator
from scripts.research.extract_source_metadata import parse_html_metadata, validate_public_url
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class SourceExtractorTests(unittest.TestCase):
    def test_parses_open_graph_and_canonical_metadata(self):
        html = """
        <html><head>
        <title>Fallback title</title>
        <meta property="og:title" content="Wire loop tutorial">
        <meta property="og:site_name" content="Maker Studio">
        <meta property="og:description" content="A public tutorial">
        <link rel="canonical" href="/guides/wire-loop">
        </head></html>
        """
        result = parse_html_metadata(html, "https://example.org/article")
        self.assertEqual(result["title"], "Wire loop tutorial")
        self.assertEqual(result["creator"], "Maker Studio")
        self.assertEqual(result["canonical_url"], "https://example.org/guides/wire-loop")

    def test_rejects_non_https_and_embedded_credentials(self):
        for url in ("http://example.org", "https://user:pass@example.org/page", "file:///etc/passwd"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                validate_public_url(url)

    def test_rejects_private_ip_literal(self):
        with self.assertRaises(ValueError):
            validate_public_url("https://127.0.0.1/private")

    def test_candidate_schema_requires_manual_review_and_link_only_rights(self):
        schema = json.loads((ROOT / "schemas/source-candidate.schema.json").read_text(encoding="utf-8"))
        candidate = {
            "candidate_schema_version": "1.0.0", "candidate_only": True,
            "review_status": "needs_human_review", "platform": "pinterest",
            "discipline_scope": ["wirework"], "title": "Wire tutorial", "creator": "Maker",
            "canonical_url": "https://www.pinterest.com/pin/123", "description": "",
            "language": "unknown", "resource_type": "article",
            "rights": {"reuse": "link_only", "embedding": "not_checked"},
            "limitations": "Metadata only; manual inspection required before curation."
        }
        self.assertEqual(list(Draft202012Validator(schema).iter_errors(candidate)), [])
        candidate["candidate_only"] = False
        self.assertTrue(list(Draft202012Validator(schema).iter_errors(candidate)))

if __name__ == "__main__":
    unittest.main()
