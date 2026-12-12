from pathlib import Path
import json
from jsonschema import Draft202012Validator, FormatChecker

def validate_record(record, schema):
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = []
    for error in validator.iter_errors(record):
        location = ".".join(str(part) for part in error.absolute_path) or "<root>"
        errors.append(f"{location}: {error.message}")
    return sorted(errors)

def validate_directory(directory, schema):
    errors, seen = [], {}
    for path in sorted(Path(directory).rglob("*.json")):
        if path.name in {"manifest.json", "shared-sources.json", "safety-matrix.json", "cross-discipline-proposals.json"}:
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

def main():
    root = Path(__file__).resolve().parents[1]
    schema = json.loads((root / "schemas/content-record.schema.json").read_text(encoding="utf-8"))
    data_dir = root / "data"
    errors = validate_directory(data_dir, schema)
    if errors:
        print("\n".join(errors))
        raise SystemExit(1)
    count = sum(1 for path in data_dir.rglob("*.json") if path.name != "manifest.json")
    print(f"Validated {count} Atlas content records.")

if __name__ == "__main__":
    main()
