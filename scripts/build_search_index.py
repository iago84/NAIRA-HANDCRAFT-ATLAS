"""Build the static cross-discipline search index from canonical Atlas JSON."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

RECORD_TYPES = {"discipline", "technique", "tool", "material", "project", "resource", "design"}
DISCIPLINES = {
    "wirework", "cold-porcelain", "masks", "candles", "soap", "perfumery",
    "incense", "recycling", "textile", "resins", "miniatures", "decor",
}

def text_value(value: Any) -> str:
    if isinstance(value, dict):
        return " ".join(text_value(v) for v in value.values())
    if isinstance(value, list):
        return " ".join(text_value(item) for item in value)
    if isinstance(value, (str, int, float)):
        return str(value)
    return ""

def infer_discipline(path: Path, record: dict) -> str:
    for part in path.parts:
        if part in DISCIPLINES:
            return part
    for key in ("discipline", "discipline_id"):
        if record.get(key) in DISCIPLINES:
            return record[key]
    return ""

def record_summary(record: dict) -> str:
    summary = record.get("summary")
    if summary:
        return text_value(summary)
    content = record.get("content", {})
    if isinstance(content, dict):
        for key in ("description", "relevance", "design_brief", "validation_note"):
            if content.get(key):
                return text_value(content[key])
    return text_value(record.get("relevance", ""))

def make_entry(record: dict, path: Path, root: Path) -> dict | None:
    record_type = record.get("record_type")
    record_id = record.get("id")
    if record_type not in RECORD_TYPES or not isinstance(record_id, str):
        return None
    discipline = infer_discipline(path, record)
    if record_type == "discipline":
        discipline = record_id.removeprefix("discipline-")
        route = f"#{'explore'}"
    elif record_type == "resource":
        route = "wirework/#resource" if discipline == "wirework" else (f"disciplines/{discipline}/#resources" if discipline else "#tutorials")
    else:
        route = f"disciplines/{discipline}/#{record_id}" if discipline else "#explore"
    title = record.get("title", {})
    if isinstance(title, list):
        title = {"es": title[0] if title else record_id, "en": title[1] if len(title) > 1 else (title[0] if title else record_id)}
    if not isinstance(title, dict):
        title = {"es": str(title or record_id), "en": str(title or record_id)}
    source_urls = []
    for source in record.get("sources", []):
        if isinstance(source, dict) and isinstance(source.get("url"), str) and source["url"].startswith("https://"):
            source_urls.append(source["url"])
    searchable = " ".join([
        record_id, record_type, discipline, text_value(title),
        record_summary(record), text_value(record.get("content", {})),
        text_value(record.get("learning_outcomes", [])),
        text_value(record.get("skill_level", "")),
    ])
    return {
        "id": record_id,
        "type": record_type,
        "discipline": discipline,
        "title": {"es": str(title.get("es", record_id)), "en": str(title.get("en", title.get("es", record_id)))},
        "summary": record_summary(record),
        "status": record.get("status", "research"),
        "evidence_level": record.get("evidence_level", "unverified"),
        "risk_level": record.get("risk_level", "unknown"),
        "skill_level": record.get("skill_level", ""),
        "languages": record.get("languages", ["es", "en"]),
        "url": route,
        "source_urls": source_urls,
        "search_text": searchable,
    }

def build_index(root: Path) -> dict:
    root = Path(root)
    entries: dict[str, dict] = {}
    for path in sorted((root / "data").rglob("*.json")):
        if path.name in {"manifest.json", "shared-sources.json", "safety-matrix.json", "cross-discipline-proposals.json", "evidence-manifest.json"}:
            continue
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        if isinstance(record, dict):
            entry = make_entry(record, path.relative_to(root), root)
            if entry:
                entries[entry["id"]] = entry
    design_path = root / "data/designs/design-library-v1.json"
    if design_path.exists():
        design_library = json.loads(design_path.read_text(encoding="utf-8"))
        for record in design_library.get("records", []):
            if not isinstance(record, dict):
                continue
            discipline = record.get("discipline", "")
            title = record.get("title", {})
            entry = {"id": record.get("id", ""), "type": "design", "discipline": discipline,
                "title": title if isinstance(title, dict) else {"es": str(title), "en": str(title)},
                "summary": text_value(record.get("design_brief", {})), "status": record.get("status", "concept"),
                "evidence_level": record.get("evidence_level", "unverified"), "risk_level": "unknown",
                "skill_level": record.get("skill_level", ""), "languages": ["es", "en"],
                "url": "disciplines/{}/#{}".format(discipline, record.get("id", "")) if discipline else "#explore",
                "source_urls": [], "search_text": " ".join([str(record.get("id", "")), discipline, text_value(title), text_value(record.get("design_brief", {})), str(record.get("family", ""))])}
            if entry["id"]:
                entries[entry["id"]] = entry
    projects_path = root / "data/projects/cross-discipline-proposals.json"
    if projects_path.exists():
        project_data = json.loads(projects_path.read_text(encoding="utf-8"))
        for discipline, group in project_data.get("disciplines", {}).items():
            for record in group.get("projects", []):
                if not isinstance(record, dict):
                    continue
                title = record.get("title", {})
                entry = {"id": record.get("id", ""), "type": "project", "discipline": discipline,
                    "title": title if isinstance(title, dict) else {"es": str(title), "en": str(title)},
                    "summary": text_value(record.get("deliverable", "")) or text_value(record.get("bill_of_materials_candidates", "")),
                    "status": record.get("status", "idea"), "evidence_level": record.get("evidence_level", "unverified"),
                    "risk_level": record.get("risk_level", "unknown"), "skill_level": record.get("skill_level", ""),
                    "languages": ["es", "en"], "url": "disciplines/{}/#{}".format(discipline, record.get("id", "")),
                    "source_urls": [], "search_text": " ".join([str(record.get("id", "")), discipline, text_value(title), text_value(record.get("steps", {})), text_value(record.get("tools", "")), text_value(record.get("bill_of_materials_candidates", ""))])}
                if entry["id"]:
                    entries[entry["id"]] = entry
    shared_path = root / "data/resources/shared-sources.json"
    if shared_path.exists():
        shared = json.loads(shared_path.read_text(encoding="utf-8"))
        for record in shared.get("records", []):
            if not isinstance(record, dict):
                continue
            scopes = record.get("discipline_scope", [])
            discipline = scopes[0] if scopes else ""
            entry = {
                "id": record.get("id", ""),
                "type": "resource",
                "discipline": discipline,
                "discipline_scope": scopes,
                "title": {"es": record.get("title", ""), "en": record.get("title", "")},
                "summary": record.get("relevance", ""),
                "status": "curated_candidate",
                "evidence_level": "researched",
                "risk_level": "unknown",
                "skill_level": "",
                "languages": [record.get("language", "unknown")],
                "url": f"disciplines/{discipline}/#resources" if discipline else "#tutorials",
                "source_urls": [record["url"]] if str(record.get("url", "")).startswith("https://") else [],
                "search_text": " ".join(str(record.get(k, "")) for k in ("id", "title", "creator", "relevance", "limitations", "resource_type", "language", "discipline_scope")),
            }
            if entry["id"]:
                entries[entry["id"]] = entry
    return {
        "schema_version": "1.0.0",
        "generated_from": "data/**/*.json",
        "record_count": len(entries),
        "records": sorted(entries.values(), key=lambda item: (item["discipline"], item["type"], item["title"]["es"].casefold())),
    }

def main() -> None:
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    root = args.root.resolve()
    output = args.output or root / "data/search-index.json"
    index = build_index(root)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Built {index['record_count']} search records -> {output}")

if __name__ == "__main__":
    main()
