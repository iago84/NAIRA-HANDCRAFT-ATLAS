import json
import unittest
from pathlib import Path

class PwaShellTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(__file__).resolve().parents[1]

    def test_manifest_declares_github_pages_project_scope(self):
        manifest = json.loads((self.root / "manifest.webmanifest").read_text(encoding="utf-8"))
        self.assertEqual(manifest["id"], "/NAIRA-HANDCRAFT-ATLAS/")
        self.assertEqual(manifest["start_url"], "/NAIRA-HANDCRAFT-ATLAS/")
        self.assertEqual(manifest["scope"], "/NAIRA-HANDCRAFT-ATLAS/")
        self.assertEqual(manifest["display"], "standalone")
        self.assertTrue(any(icon["purpose"] == "maskable" for icon in manifest["icons"]))

    def test_pwa_shell_assets_exist(self):
        required = [
            "sw.js", "offline.html", "assets/js/pwa.js",
            "assets/icons/atlas-icon.svg", "assets/icons/atlas-maskable.svg"
        ]
        for relative in required:
            with self.subTest(path=relative):
                self.assertTrue((self.root / relative).is_file())

    def test_index_links_manifest_and_registers_pwa_helper(self):
        html = (self.root / "index.html").read_text(encoding="utf-8")
        self.assertIn('rel="manifest" href="manifest.webmanifest"', html)
        self.assertIn('src="assets/js/pwa.js"', html)

    def test_service_worker_has_offline_navigation_fallback(self):
        worker = (self.root / "sw.js").read_text(encoding="utf-8")
        self.assertIn('BASE + "offline.html"', worker)
        self.assertIn('request.mode === "navigate"', worker)
        self.assertIn('self.clients.claim()', worker)

if __name__ == "__main__":
    unittest.main()
