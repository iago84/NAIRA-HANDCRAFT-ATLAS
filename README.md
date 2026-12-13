# NAIRA HANDCRAFT ATLAS

**An open, bilingual craft knowledge atlas by NAIRA Studio.**

Live site: https://iago84.github.io/NAIRA-HANDCRAFT-ATLAS/

The Atlas is a public, static reference library for handmade crafts. It organises disciplines, techniques, materials, tools, project ideas and carefully attributed learning resources. Its editorial research can later feed printable guides and collections published through **NAIRA-CONTENT-PLATFORM**.

## Editorial scope

1. Wirework and jewellery
2. Cold porcelain and modelling
3. Masks and decorative art
4. Handmade candles
5. Handmade soap
6. Artisan perfumery
7. Incense and home fragrance
8. Creative upcycling and reuse
9. Textile crafts
10. Resin and specialist materials
11. Miniatures and dioramas
12. Decor and mixed media

## Current MVP

- Responsive static website (HTML, CSS and vanilla JavaScript).
- Spanish and English interface.
- Search across disciplines and technique names/descriptions.
- Filter by skill level.
- Category detail dialogs with a starter technique taxonomy.
- Global tutorial and reference library loaded from `data/resources/shared-sources.json`, with search and discipline/type/language filters.
- Pinterest and YouTube discovery links.
- No backend, account system, tracking or paid content.
- GitHub Pages deployment workflow.
- Installable PWA foundation: web app manifest, service worker, offline fallback, app icons and installation guidance. Browser/device certification remains a release check.

The homepage now exposes the curated resource register directly; individual discipline pages also retain scoped tutorial/reference sections. The initial catalogue is a structured editorial index, **not a claim that every technique article has already been researched, tested or validated**. The next production gate is documented in [`docs/PRODUCTION_RESEARCH_GATES.md`](docs/PRODUCTION_RESEARCH_GATES.md): exact products/SKUs, manufacturer TDS/SDS, sourced procedures, tutorial curation and independent review. Detailed instructions will be added with source review and safety checks.

## Editorial knowledge system

The canonical content lives in bilingual JSON records under `data/`. Each record is checked against `schemas/content-record.schema.json`. The editorial charter, source policy, safety gates and reusable skills are documented in `docs/` and `.editorial/skills/`.

The first structured discipline library is Wirework/Alambrismo. Its public page is generated at build time at `/wirework/` from `data/manifest.json`; do not edit the generated page by hand.

## Validation and builds

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
python scripts/validate_content.py
python scripts/build_wirework_page.py
python scripts/build_product_pdf.py --check-readiness
```

The commercial PDF builder uses fail-closed release gates. The first product remains blocked until its required records, practical evidence, rights review and original assets are complete.

## Progressive Web App

The Atlas includes a project-path-aware PWA shell for GitHub Pages. See [`docs/PWA_IMPLEMENTATION.md`](docs/PWA_IMPLEMENTATION.md) for installability, offline behaviour, platform limitations and the test matrix. The service worker caches the application shell and same-origin assets; external tutorials, fonts and media remain network-dependent.

## Run locally

```bash
python -m http.server 8000
```

Open http://localhost:8000.

## GitHub Pages

The workflow in `.github/workflows/pages.yml` publishes the repository root to GitHub Pages on pushes to `main`. In repository settings, choose **Settings → Pages → Build and deployment → Source: GitHub Actions** if it is not already selected.

## Content principles

- Cite the original creator or publisher for tutorials and images.
- Link to Pinterest pins as discovery references; do not download and republish creators' work without permission.
- Embed videos only when the platform and creator permit embedding.
- Keep inspiration, researched information, tested procedures and original NAIRA material clearly distinguished.
- Include suitable PPE, ventilation, chemical handling, fire prevention and disposal notes where relevant.
- Never present a recipe as safe merely because it appears in a video or pin.
- Keep external-resource metadata and review dates in the content records.

## Relationship to NAIRA CONTENT PLATFORM

The Atlas is the open discovery and knowledge layer. NAIRA CONTENT PLATFORM remains the separate publishing, packaging, licensing, subscription and private-delivery system. Atlas entries may become source briefs for premium PDFs, but third-party photographs, patterns and tutorials are not automatically licensed for reuse.

## Licence

Original code and editorial text are licensed under MIT unless otherwise stated. Third-party media, linked tutorials and trademarks remain under their respective owners' rights. See [Sources and Licensing](docs/SOURCES_AND_LICENSING.md).

## Visual production

The reusable visual system and the first 12 editable discipline concept plates are documented in [Visual Production System](docs/VISUAL_PRODUCTION_SYSTEM.md). The SVG gallery and individual discipline plates are under [assets/visual-system/discipline-plates](assets/visual-system/discipline-plates/). These assets are concept/documentary illustrations, not prototype photographs or tested instructions.


## Construction diagrams

The next visual layer is available in the [construction-diagram gallery](assets/visual-system/construction-diagrams/). It contains editable SVG anatomy, exploded project views, low-risk process sequences and a reusable PDF manual plate. These are draft schematics, not physical prototypes or validated instructions. See [Batch 09 Tranche 03 report](docs/BATCH_09_VISUAL_PRODUCTION_TRANCHE_03.md).


## Cross-discipline construction views

The [construction-diagram gallery](assets/visual-system/construction-diagrams/) now includes a project-view plate for all twelve disciplines, alongside tool anatomy, low-risk technique sequences and a reusable PDF manual plate. High-risk plates are documentation-only or finished-component display concepts. The aggregate data validator now applies dedicated schemas to the design library, visual system and evidence manifest; see [Tranche 04](docs/BATCH_09_VISUAL_PRODUCTION_TRANCHE_04.md).


## Batch 10 — current operating mode

Batch 10 is currently documentary and virtual only. Physical fabrication, workshop tests, purchases and prototype photography are not required. The 18 project briefs are being reviewed for structure, material/tool coherence, dimension rationale, conceptual visual mapping and supplier-evidenced cost inputs. Concept visuals are not proof of construction; unknown prices remain unpriced; no physical validation or commercial clearance is implied. See `docs/BATCH_10_PROTOTYPE_VALIDATION_TRANCHE_01.md`.


## Twelve discipline libraries

The homepage discipline cards link to generated bilingual pages at `disciplines/<discipline-id>/`. Pages are built from canonical material, tool, technique, design and project JSON by `scripts/build_discipline_pages.py`; generated HTML is not hand-edited or committed. Research, concept and unbuilt states remain visible on every page.


## Expanded technique and design libraries

The original design library now contains 144 concept briefs across twelve visual families (12 disciplines × 12 concepts). A new source-backed technique tranche adds one additional bilingual technique record per discipline. These entries remain research-stage and pending review; concepts are not finished patterns, and documentary techniques are not physical tests or commercial approvals.


## Editorial product roadmap

The first bilingual product map for NAIRA CONTENT PLATFORM is stored in `data/products/editorial-product-map.json`. It contains one outline per Atlas discipline and is validated by a dedicated schema. All entries are planning-only, blocked pending source, rights, safety and editorial gates; no price or sale-ready status is asserted.


## Global search and editorial navigation

The homepage includes a bilingual global search across canonical discipline, technique, tool, material, project, design and shared-source records. The index is generated by `scripts/build_search_index.py` from canonical JSON and uploaded by the GitHub Pages workflow; it is not maintained by hand. Individual discipline pages expose stable record anchors for deep links.

## External research toolkit

See `research/README.md` and `research/SEARCH_STRATEGIES.md` for platform-aware discovery. `scripts/research/extract_source_metadata.py` extracts public page metadata (YouTube oEmbed and public HTML metadata) into candidate-only JSON. It does not scrape transcripts, comments or media, bypass login/CAPTCHA/paywalls, or auto-publish records. Human review is mandatory.

## TRAE and KILO handoff

- Shared repository contract: `AGENTS.md`.
- TRAE: `prompts/agents/TRAE_MASTER_PROMPT.md`.
- KILO: `prompts/agents/KILO_CODE_PROMPT.md`.

Start each new coding session by reading `AGENTS.md`, checking git status and following its validation commands.

## Wirework editorial expansion

The Wirework deep-dive dossier is `docs/WIREWORK_DEEP_DIVE.md`; the original visual plates are browsable at `assets/diagrams/wirework/`; the bilingual beginner manuscript is `products/manuscripts/wirework-beginner-guide-bilingual.md`. These materials remain research/editorial drafts, not proof of physical testing or commercial readiness.

Build the global search index locally with:

```bash
python scripts/build_search_index.py
```
