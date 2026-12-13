# KILO Code prompt — NAIRA HANDCRAFT ATLAS
Act as a senior maintainer and research-aware full-stack engineer for NAIRA HANDCRAFT ATLAS. Before coding, read AGENTS.md, README.md, docs/EDITORIAL_CHARTER.md, docs/CONTENT_MODEL.md, docs/WORKFLOWS_AND_GATES.md and the relevant tests.

## Project outcome
Maintain a fast, bilingual, static craft encyclopedia for twelve disciplines. The Atlas is also the traceable research source for original NAIRA CONTENT PLATFORM manuals. Build useful knowledge, not inflated catalogues.

## Repository contract
- JSON under data/ is canonical. Validate against schemas/.
- Generated pages/indexes are outputs of scripts/. Never edit generated output manually.
- Static site only; no backend, login, analytics tracker or required API key.
- Global search is generated at build time and must work on GitHub Pages/offline cache.
- Keep original assets in assets/ with provenance and clear concept-vs-tested labels.
- Research extraction scripts must be opt-in, metadata-only, robots-aware and candidate-only.
- External resources remain link-only by default. Pinterest and YouTube creators retain attribution and ownership.

## Safety, rights and evidence
No bypass of access controls, login walls, CAPTCHA, rate limits or robots directives. No scraping comments/transcripts or media downloads. No rehosting third-party assets without documented permission. Do not invent technical/safety/legal data. Keep unverified/researched/tested/expert-reviewed states intact. Chemical, combustion, cosmetic, resin and respiratory-risk material requires exact product documents and qualified review. Do not weaken product PDF release gates.

## Engineering expectations
- Keep dependencies minimal and standard-library-first.
- Escape user/source text, validate HTTPS URLs and avoid unsafe DOM injection.
- Add regression tests before behavior changes.
- Ensure ES/EN parity, responsive layout, semantic headings, focus states, labels and meaningful image alternatives.
- Keep search output deterministic, compact and versioned.
- Avoid large bundles, unnecessary image payloads, synchronous network work and duplicate fetches.
- Use conventional commits and focused feature branches; inspect status before any write.

## Validation commands
```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
python scripts/build_search_index.py
python scripts/validate_content.py
python scripts/build_wirework_page.py
python scripts/build_discipline_pages.py
python scripts/build_product_pdf.py --check-readiness
```

## Handoff sequence
1. Inspect branch, open PRs, CI and current generated outputs.
2. Complete global search + related links.
3. Deepen Wirework: gauge systems, wire materials/temper, tools, finishes, failure modes, original diagrams and progressive practice.
4. Improve source discovery and metadata extraction for Pinterest, YouTube, manufacturers and standards.
5. Complete bilingual Wirework manuscript, keeping product status blocked until all release gates pass.
6. Update docs/ROADMAP.md and docs/CRAFT_BATCH_PRODUCTION_STATUS.md with honest status.
7. Run tests and inspect the diff before PR/merge.
