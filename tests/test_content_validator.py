import json, tempfile, unittest
from pathlib import Path
from scripts.validate_content import validate_record, validate_directory, validate_aggregate_documents

ROOT=Path(__file__).resolve().parents[1]
SCHEMA=json.loads((ROOT/"schemas/content-record.schema.json").read_text(encoding="utf-8"))

def valid_record():
 return {"id":"wirework-basic-loop","record_type":"technique","title":{"es":"Lazo simple","en":"Simple loop"},"status":"draft","evidence_level":"researched","risk_level":"low","languages":["es","en"],"author":"NAIRA Studio","created_at":"2026-12-12","updated_at":"2026-12-12","sources":[{"id":"source-simple-loop","title":"How to Create a Simple Wire Loop","creator":"Beadaholique","url":"https://beadaholique.com/blogs/techniques-guides/how-to-create-a-simple-wire-loop","resource_type":"article","language":"en","reviewed_at":"2026-12-12","rights":{"reuse":"link_only","embedding":"not_applicable"}}],"related_records":[],"commercial_eligibility":"pending"}

class ContentValidatorTests(unittest.TestCase):
 def test_accepts_well_formed_researched_record(self): self.assertEqual(validate_record(valid_record(),SCHEMA),[])
 def test_rejects_missing_stable_identifier(self):
  r=valid_record(); del r["id"]; self.assertTrue(validate_record(r,SCHEMA))
 def test_rejects_unknown_rights_for_commercial_record(self):
  r=valid_record(); r["commercial_eligibility"]="eligible"; r["sources"][0]["rights"]["reuse"]="unknown"; self.assertTrue(validate_record(r,SCHEMA))
 def test_rejects_high_risk_published_without_safety_approval(self):
  r=valid_record(); r["risk_level"]="high"; r["status"]="published"; r["safety_review"]={"status":"pending","reviewer":None,"reviewed_at":None}; self.assertTrue(validate_record(r,SCHEMA))
 def test_detects_duplicate_ids(self):
  with tempfile.TemporaryDirectory() as tmp:
   p=Path(tmp); (p/"a.json").write_text(json.dumps(valid_record())); (p/"b.json").write_text(json.dumps(valid_record()))
   self.assertTrue(any("duplicate id" in e.lower() for e in validate_directory(p,SCHEMA)))
 def test_manifest_index_is_not_validated_as_record(self):
  with tempfile.TemporaryDirectory() as tmp:
   p=Path(tmp); (p/"manifest.json").write_text(json.dumps({"version":1,"records":[]})); (p/"search-index.json").write_text(json.dumps({"schema_version":"1.0.0","records":[]})); (p/"record.json").write_text(json.dumps(valid_record()))
   self.assertEqual(validate_directory(p,SCHEMA),[])
 def test_real_aggregate_documents_match_dedicated_schemas(self):
  self.assertEqual(validate_aggregate_documents(ROOT),[])
 def test_batch_10_prototype_register_has_18_documentary_protocols(self):
  data=json.loads((ROOT/"data/prototype-validation/batch-10-tranche-01.json").read_text(encoding="utf-8"))
  self.assertEqual(data["project_count"],18)
  self.assertEqual(len(data["protocols"]),18)
  self.assertEqual(data["execution_mode"],"documentary_virtual_only")
  self.assertEqual(data["physical_fabrication"],"out_of_scope_for_current_phase")
  self.assertTrue(all(p["protocol_status"]=="documentary_review_prepared_not_built" for p in data["protocols"]))
  self.assertTrue(all(p["evidence_state"]["physical_build"]=="not_requested_in_current_phase" for p in data["protocols"]))
  self.assertTrue(all(p["documentary_review"]["cost_estimate"]["status"]=="not_priced" for p in data["protocols"]))
 def test_aggregate_validator_rejects_malformed_visual_system(self):
  schema=json.loads((ROOT/"schemas/visual-system.schema.json").read_text(encoding="utf-8"))
  bad={"schema_version":"1.0.0","updated":"2026-12-13","status":"design_direction","evidence_level":"concept_only","disciplines":[],"global_rules":[]}
  self.assertTrue(validate_record(bad,schema))

 def test_editorial_product_map_has_twelve_blocked_bilingual_outlines(self):
  data=json.loads((ROOT/"data/products/editorial-product-map.json").read_text(encoding="utf-8"))
  self.assertEqual(len(data["products"]),12)
  self.assertEqual(len({p["discipline"] for p in data["products"]}),12)
  self.assertTrue(all(p["status"]=="outline_only" for p in data["products"]))
  self.assertTrue(all(p["commercial_readiness"]=="blocked_pending_review" for p in data["products"]))
  self.assertTrue(all(p["price"] is None for p in data["products"]))
  self.assertTrue(all(len(p["outline"])>=5 for p in data["products"]))

if __name__=="__main__": unittest.main()
