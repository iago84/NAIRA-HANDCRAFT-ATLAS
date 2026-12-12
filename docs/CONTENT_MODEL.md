# Content model and schema

Structured Atlas records are UTF-8 JSON under `data/`. The normative contract is `schemas/content-record.schema.json`.

## Record types
`discipline`, `technique`, `tool`, `material`, `project`, `resource`.

## Required metadata
Stable kebab-case ID, bilingual title, type, status, evidence level, risk level, language list, author, created/updated dates, source records, related record IDs and commercial eligibility.

## Editorial states
- `idea`: proposed subject, not researched.
- `research`: evidence collection in progress.
- `draft`: structured content being prepared.
- `review`: awaiting one or more gates.
- `approved`: gates passed for the declared scope.
- `published`: public Atlas record.
- `withdrawn`: no longer recommended or reliable.

## Evidence levels
- `unverified`: insufficient research.
- `researched`: sources reviewed; not physically tested.
- `partially-tested`: some steps/materials tested; limits recorded.
- `tested`: procedure performed under recorded conditions.
- `expert-reviewed`: competent review of a defined scope.

Evidence level and publication status are separate. A record may be published as researched only if its limitations are clear; do not imply practical testing.

## Rights and commercial eligibility
Source rights describe reuse permission for the referenced asset. `link_only` means link to the original and do not republish the asset. A commercial derivative may cite a link-only source as research while independently creating its own text, images and patterns. Unknown reuse rights block a commercial eligibility decision.

## Safety gate
High-risk content cannot be published without a recorded approved safety review. AI safety assessment is preliminary triage only and does not replace competent review.

## Validation
```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
python scripts/validate_content.py
```
