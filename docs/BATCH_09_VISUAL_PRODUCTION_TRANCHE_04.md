# Batch 09 — visual production, Tranche 04

Date: 2026-12-13  
Branch: `docs/editorial-operating-system-v1`

## Objective

Expand construction diagrams to all twelve disciplines with a compact, reusable three-view/exploded-view format, while repairing the aggregate JSON validation contract discovered in Tranche 03.

## Visual deliverables

Added twelve editable SVG project-view plates under `assets/visual-system/construction-diagrams/`, one for each discipline:

- Wirework — framed pendant.
- Cold porcelain — botanical pot miniature.
- Masks — paper-mâché mask, display-only.
- Candles — candle test dossier, documentation-only.
- Soap — soap development dossier, documentation-only.
- Perfumery — cosmetic perfume brief, documentation-only.
- Incense — incense evaluation protocol, documentation-only.
- Recycling — upcycled lamp concept using a complete low-voltage kit.
- Textile — simple reusable tote.
- Resins — display board of fully cured commercial samples only.
- Miniatures — LED miniature scene using a complete low-voltage kit.
- Decor — scrapbook notebook.

The gallery now indexes the eight Tranche 03 diagrams and these twelve new plates. All SVGs use the same editorial frame, bilingual title treatment, vector composition, evidence/scope notice and not-to-scale disclaimer.

## Safety and evidence boundaries

- High-risk disciplines (candles, soap, perfumery, incense and resins) are represented as documentation or finished-component display diagrams only.
- No candle flame, hot-wax workflow, lye handling, cosmetic formulation, perfume dilution, incense combustion, smoke exposure or uncured-resin process is depicted.
- Electrical craft concepts use complete commercial low-voltage kits only; no mains wiring, soldering or battery modification.
- Masks are display/costume concepts, not PPE or protective equipment.
- No dimensions, structural capacities, electrical performance, durability or process outcomes are claimed.
- No prototype was built or physically tested; no expert/safety/commercial clearance is claimed.

## CI Integration Fix

The prior CI failure came from three aggregate documents being sent to the single-record content schema. The fix preserves strict validation and gives each aggregate its own dedicated JSON Schema:

- `schemas/design-library.schema.json`
- `schemas/visual-system.schema.json`
- `schemas/evidence-manifest.schema.json`

Updated `scripts/validate_content.py` to:
1. Keep validating individual content records against `content-record.schema.json`.
2. Validate each aggregate document against its dedicated schema.
3. Fail if a required aggregate or its schema is missing, malformed or invalid.
4. Preserve duplicate-ID checks for individual records.

Updated `tests/test_content_validator.py` with:
- A test that all real aggregate documents satisfy their dedicated schemas.
- A negative test proving malformed visual-system aggregates are rejected.

The workflow itself continues to call the same validator command. No aggregate was simply excluded from validation, and no existing content-record safety/commercial rules were weakened.

## Validation status

The changes have been committed to the working branch. GitHub Actions must complete after the latest commit before this tranche can be called CI-green. Browser rendering and human visual review of the SVGs remain outstanding. The new schema checks do not replace physical testing, technical review, safety review, rights review or commercial release gates.

## Release status

PR #1 remains open and unmerged. `main` was not modified.


## CI result after integration fix

GitHub Actions run #83 on commit `2a53e9e14db12e46d1f783504d682b5f43da765c` completed with **success**. All workflow steps passed: dependency installation, validator unit tests, wirework page build, Atlas record validation (including the three aggregate schemas) and commercial product readiness check. This confirms the aggregate-schema integration fix on that commit. Any later commit requires its own CI result before release claims are updated.
