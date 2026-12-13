from pathlib import Path
import json
from jsonschema import Draft202012Validator, FormatChecker

AGGREGATE_SCHEMAS = {
    "data/designs/design-library-v1.json": "schemas/design-library.schema.json",
    "data/designs/visual-system-v1.json": "schemas/visual-system.schema.json",
    "data/evidence-manifest.json": "schemas/evidence-manifest.schema.json",
    "data/prototype-validation/batch-10-tranche-01.json": "schemas/prototype-validation.schema.json",
    "data/products/editorial-product-map.json": "schemas/editorial-product-map.schema.json",
    "data/curation-registry.json": "schemas/curation-registry.schema.json",
}

def validate_record(record, schema):
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = []
    for error in validator.iter_errors(record):
        location = ".".join(str(part) for part in error.absolute_path) or "<root>"
        errors.append(f"{location}: {error.message}")
    return sorted(errors)

def validate_directory(directory, schema):
    errors, seen = [], {}
    excluded = {"manifest.json", "shared-sources.json", "safety-matrix.json", "cross-discipline-proposals.json", "search-index.json", "curation-registry.json"}
    for path in sorted(Path(directory).rglob("*.json")):
        if path.name in excluded or path.as_posix().endswith(tuple(AGGREGATE_SCHEMAS)):
            continue
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            errors.append(f"{path}: invalid JSON: {exc}")
            continue
        errors.extend(f"{path}: {err}" for err in validate_record(record, schema))
        if isinstance(record, dict) and isinstance(record.get("id"), str):
            rid = record["id"]
            if rid in seen:
                errors.append(f"{path}: duplicate id '{rid}' also used by {seen[rid]}")
            else:
                seen[rid] = path
    return errors

def validate_aggregate_documents(root):
    errors = []
    for data_path, schema_path in AGGREGATE_SCHEMAS.items():
        source = root / data_path
        schema_file = root / schema_path
        if not source.exists():
            errors.append(f"{source}: required aggregate document is missing")
            continue
        if not schema_file.exists():
            errors.append(f"{schema_file}: required aggregate schema is missing")
            continue
        try:
            document = json.loads(source.read_text(encoding="utf-8"))
            schema = json.loads(schema_file.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            errors.append(f"{source}: invalid JSON: {exc}")
            continue
        errors.extend(f"{source}: {err}" for err in validate_record(document, schema))
    return errors

def main():
    root = Path(__file__).resolve().parents[1]
    schema = json.loads((root / "schemas/content-record.schema.json").read_text(encoding="utf-8"))
    data_dir = root / "data"
    errors = validate_directory(data_dir, schema)
    errors.extend(validate_aggregate_documents(root))
    if errors:
        print("\n".join(errors))
        raise SystemExit(1)
    count = sum(1 for path in data_dir.rglob("*.json") if path.name != "manifest.json")
    print(f"Validated {count} Atlas content documents across record and aggregate schemas.")

if __name__ == "__main__":
    main()
