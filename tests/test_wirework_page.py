import json, tempfile, unittest
from pathlib import Path
from scripts.build_wirework_page import build_page

class WireworkPageTests(unittest.TestCase):
    def test_builds_bilingual_page_from_manifest_records(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/"data").mkdir(); (root/"wirework").mkdir()
            record={"id":"wirework-simple-loop","record_type":"technique","title":{"es":"Lazo simple","en":"Simple loop"},"summary":{"es":"Resumen español","en":"English summary"},"content":{"steps":[{"es":"Paso uno","en":"Step one"}]},"sources":[{"title":"Source","url":"https://example.org/source","creator":"Maker"}]}
            (root/"data/record.json").write_text(json.dumps(record),encoding="utf-8")
            (root/"data/manifest.json").write_text(json.dumps({"records":["data/record.json"]}),encoding="utf-8")
            output=root/"wirework/index.html"; build_page(root,output); page=output.read_text(encoding="utf-8")
            for value in ("Lazo simple","Simple loop","https://example.org/source","Paso uno","Step one"):
                self.assertIn(value,page)
    def test_escapes_untrusted_text_in_record_fields(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/"data").mkdir(); (root/"wirework").mkdir()
            record={"id":"wirework-safe","record_type":"technique","title":{"es":"<script>alert(1)</script>","en":"Safe"},"summary":{"es":"Texto","en":"Text"},"content":{"steps":[]},"sources":[]}
            (root/"data/record.json").write_text(json.dumps(record),encoding="utf-8")
            (root/"data/manifest.json").write_text(json.dumps({"records":["data/record.json"]}),encoding="utf-8")
            out=root/"wirework/index.html"; build_page(root,out); page=out.read_text(encoding="utf-8")
            self.assertNotIn("<script>alert(1)</script>",page)
            self.assertIn("&lt;script&gt;",page)
if __name__=="__main__": unittest.main()
