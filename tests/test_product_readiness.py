import json, tempfile, unittest
from pathlib import Path
from scripts.build_product_pdf import check_readiness, build_product_pdf

class ProductReadinessTests(unittest.TestCase):
    def test_current_wirework_product_is_blocked_until_content_is_approved(self):
        root=Path(__file__).resolve().parents[1]
        manifest=json.loads((root/"products/manifests/wirework-beginner-guide.json").read_text(encoding="utf-8"))
        issues=check_readiness(root,manifest)
        self.assertTrue(any("not approved for publication" in x.lower() or "lacks required tested/expert-reviewed evidence" in x.lower() for x in issues))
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
    def test_pdf_includes_tool_and_material_reference_guidance(self):
        from pypdf import PdfReader
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp); (base/"data").mkdir()
            records=[
                {"id":"tech","record_type":"technique","title":{"es":"Técnica","en":"Technique"},"status":"approved","evidence_level":"tested","risk_level":"low","commercial_eligibility":"eligible","summary":{"es":"Resumen","en":"Summary"},"content":{"steps":[{"es":"Paso","en":"Step"}]},"sources":[]},
                {"id":"tool","record_type":"tool","title":{"es":"Herramienta","en":"Tool"},"status":"approved","evidence_level":"tested","risk_level":"low","commercial_eligibility":"eligible","summary":{"es":"Herramienta útil","en":"Useful tool"},"content":{"selection":{"es":"Elige herramienta según capacidad.","en":"Select a suitable tool by capacity."},"safety":{"es":"Usa protección.","en":"Use protection."}},"sources":[]},
                {"id":"material","record_type":"material","title":{"es":"Material","en":"Material"},"status":"approved","evidence_level":"tested","risk_level":"low","commercial_eligibility":"eligible","summary":{"es":"Material base","en":"Base material"},"content":{"selection":{"es":"Comprueba metal base y acabado.","en":"Check base metal and finish."}},"sources":[]},
                {"id":"project","record_type":"project","title":{"es":"Proyecto","en":"Project"},"status":"approved","evidence_level":"tested","risk_level":"low","commercial_eligibility":"eligible","summary":{"es":"Proyecto","en":"Project"},"content":{"steps":[{"es":"Construye la pieza.","en":"Build the piece."}]},"sources":[]}
            ]
            paths=[]
            for record in records:
                rel=f"data/{record['id']}.json"; paths.append(rel)
                (base/rel).write_text(json.dumps(record),encoding="utf-8")
            (base/"data/manifest.json").write_text(json.dumps({"records":paths}),encoding="utf-8")
            manifest={"product_id":"test-product","title":{"es":"Prueba","en":"Test"},"version":"1","required_record_ids":["tech","tool","material","project"],"product_rights_review":{"status":"approved","reviewer":"Reviewer"},"original_assets":{"cover":"cover.png","diagrams":["diagram.png"],"project_photos":["photo.png"]}}
            out=base/"test.pdf"; build_product_pdf(base,manifest,"en",out)
            extracted=" ".join(page.extract_text() or "" for page in PdfReader(str(out)).pages)
            self.assertIn("Select a suitable tool by capacity",extracted)
            self.assertIn("Check base metal and finish",extracted)
if __name__=="__main__": unittest.main()
