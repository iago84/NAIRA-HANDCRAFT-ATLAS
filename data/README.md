# Structured Atlas data

JSON records under this directory are the canonical editorial source for the Atlas and future NAIRA CONTENT PLATFORM products.

- `techniques/`: technique articles.
- `tools/`: tool references.
- `materials/`: material references.
- `projects/`: project briefs and tested builds.
- `resources/`: curated external tutorials and references.
- `manifest.json`: initial wirework record inventory.

Each record has a stable ID and bilingual metadata. Validate with `python scripts/validate_content.py`. The normative schema is `schemas/content-record.schema.json`.

A researched record is not physically tested. Never upgrade evidence without a documented real-world test. Public availability and attribution do not grant redistribution rights.
