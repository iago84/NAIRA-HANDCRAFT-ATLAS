# NAIRA HANDCRAFT ATLAS — Editorial encyclopedia and TRAE/KILO handoff
Date: 2026-12-13
Status: implementation baseline for the next production phase

## Intent
Turn the existing twelve-discipline static Atlas into a navigable, source-traceable craft encyclopedia, deepen Wirework as the first flagship discipline, prepare a genuinely original bilingual beginner guide for NAIRA CONTENT PLATFORM, and provide TRAE and KILO with an unambiguous repository handoff.

## Goals
- Expand Wirework knowledge without inventing gauge conversions, alloy properties, safety claims, product specifications or physical-test results.
- Add a global search index across canonical discipline, technique, tool, material, project, design and shared-source records.
- Improve discovery between related records and provide useful source navigation.
- Establish original SVG diagrams and an asset provenance convention.
- Provide safe source discovery and metadata extraction tools for public Pinterest, YouTube and ordinary web URLs.
- Make the repository easy to continue in TRAE or KILO with prompts, operating rules, tests and a clear next-task queue.
- Improve static-site performance, accessibility, offline caching and deployment checks.
- Merge the completed, verified work to main; preserve the existing fail-closed commercial PDF gate.

## Non-goals
- No scraping behind login, paywalls, CAPTCHA, bot protection or access controls.
- No downloading/rehosting third-party images, videos, patterns, transcripts or creator work by default.
- No automated ingestion of extracted candidates into canonical content.
- No claim that research drafts are physically tested, expert-approved or commercially cleared.
- No commercial PDF release while existing evidence, rights, safety and original-asset gates remain blocked.
- No backend, account system or paid content added to the static Atlas.

## Approaches considered
1. Keep all search in the browser over the current homepage catalogue: simplest, but misses canonical records and scales poorly.
2. Generate a compact static search index from canonical JSON at build time: fast, offline-cacheable, no backend, traceable to source records. **Selected.**
3. Add a hosted search service: more capability but adds cost, credentials, infrastructure and a runtime dependency; unnecessary for this static project.

For source research:
1. Browser-only manual collection: low risk but inconsistent metadata.
2. A small opt-in URL extractor using official YouTube oEmbed and public-page metadata, robots checks, strict timeouts and candidate-only JSON: **selected.**
3. Broad crawler/search scraper: rejected due to platform terms, access controls, fragility and copyright risk.

## Architecture
- Canonical records remain under data/ and are validated by existing schemas.
- scripts/build_search_index.py creates data/search-index.json as a generated build artifact from canonical records.
- The homepage consumes the generated index for cross-record search and retains its curated tutorial filters.
- scripts/research/extract_source_metadata.py creates review candidates only; human curation is required before adding anything to shared-sources.json.
- Wirework remains generated from source JSON. New original SVGs are labelled as diagrams/concept aids, not proof of a physical prototype.
- The bilingual editorial manuscript remains a source document; PDF generation continues to fail closed until the manifest gates pass.

## Acceptance criteria
- All current content validator tests pass.
- Search-index builder tests prove record coverage, stable routes, HTTPS filtering and output determinism.
- Extractor tests prove URL validation, metadata parsing, YouTube handling and candidate-only status.
- CI builds the search index and generated discipline pages.
- Pages deployment uploads the generated index and includes it in the PWA cache.
- TRAE/KILO prompts explain setup, architecture, safety, rights, validation, Git workflow and immediate next tasks.
- Wirework guide manuscript and diagrams are original and bilingual, with unverified claims clearly qualified.
- The product PDF remains blocked unless all existing release gates are satisfied.
- The final PR is merged to main only after a green validation workflow.
