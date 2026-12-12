import json, tempfile, unittest
from pathlib import Path
from scripts.build_product_pdf import check_readiness, build_product_pdf

class ProductReadinessTests(unittest.TestCase):
    def test_current_wirework_product_is_blocked_until_content_is_approved(self):
        root=Path(__file__).resolve().parents[1]
        manifest=json.loads((root/"products/manifests/wirework-beginner-guide.json").read_text(encoding="utf-8"))
        issues=check_readiness(root,manifest)
        self.assertTrue(any("missing required record" in x.lower() for x in issues))
        self.assertTrue(any("not commercially approved" in x.lower() for x in issues))
        self.assertTrue(any("rights review" in x.lower() for x in issues))
    def test_pdf_generation_refuses_to_write_before_release_gates_pass(self):
        root=Path(__file__).resolve().parents[1]
        manifest=json.loads((root/"products/manifests/wirework-beginner-guide.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            output=Path(tmp)/"blocked.pdf"
            with self.assertRaisesRegex(RuntimeError,"Commercial release blocked"):
                build_product_pdf(root,manifest,"es",output)
            self.assertFalse(output.exists())
if __name__=="__main__": unittest.main()
