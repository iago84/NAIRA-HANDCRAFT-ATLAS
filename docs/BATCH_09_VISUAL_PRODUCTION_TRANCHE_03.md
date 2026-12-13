# Batch 09 — visual production, Tranche 03

Date: 2026-12-13  
Branch: `docs/editorial-operating-system-v1`

## Objective

Move from discipline presentation plates to illustrated construction diagrams that explain component anatomy, project breakdowns and low-risk process sequences. Preserve editable vector sources and a reusable manual/PDF layout.

## Deliverables

Created the initial construction-diagram library under `assets/visual-system/construction-diagrams/`:

1. `wirework-pliers-anatomy.svg` — jaws, pivot, handles, tips and inspection points.
2. `wirework-simple-loop-sequence.svg` — five visual stages for a simple loop.
3. `cold-porcelain-flower-exploded.svg` — centre, petals, base, arrangement and finish.
4. `mask-cardboard-exploded.svg` — paper template, cardboard support, optional layers, joining and wall display.
5. `recycled-cardboard-organizer-exploded.svg` — base, sides, dividers, assembly and light-use review.
6. `textile-running-stitch-sequence.svg` — marking, needle entry, stitch spacing, continuation and finish.
7. `miniature-diorama-layer-exploded.svg` — base, terrain, backdrop, details and composition.
8. `pdf-manual-plate-template.svg` — title, visual, steps, evidence label and sources/version fields.

A static bilingual gallery/index is available at `assets/visual-system/construction-diagrams/index.html`.

## Visual and editorial conventions

- All eight SVGs are editable vector files with accessible `title` and `desc` metadata.
- Each diagram includes bilingual headings/labels and simple original vector pictograms.
- All diagrams are marked as draft schematics and not to scale.
- The process sequences are concise learning aids, not independently validated instructions.
- No exact dimensions, tool force ratings, load capacities, material recipes or performance claims were invented.
- Cold-porcelain, masks, recycling and miniatures diagrams are conceptual project breakdowns.
- Wirework and textile diagrams are low-risk manual-technique learning sequences with proportionate cautions.
- No high-risk activity was promoted to an instructional process: candles, soap, perfumery, incense and uncured resin remain outside this tranche.

## Validation performed

- The SVGs were authored as standalone XML/SVG documents with a fixed viewBox and accessible title/description.
- Each diagram has five numbered cards and original vector pictograms.
- All links are local relative links within the diagram gallery.
- Browser rendering and human visual review have not been performed in this run.
- No physical prototypes were built, photographed or tested.
- No technical expert, safety, rights or commercial review is claimed.

## Existing CI blocker discovered before this tranche

The current branch head before this tranche was `e62020f235bd39cf89b69da3570002bce7a03a8f`. GitHub Actions run #71 (`Validate editorial content`) completed with **failure**.

The workflow steps show:
- Validator unit tests: success.
- Wirework page build: success.
- Atlas record validation: failure.
- Commercial product readiness: skipped.

The log identifies aggregate JSON documents being passed to a validator/schema expecting a single content-record object. Examples include:
- `data/designs/design-library-v1.json`: aggregate wrapper keys (`disciplines`, `families`, `records`, etc.) rejected as additional properties; required record fields missing.
- `data/designs/visual-system-v1.json`: visual-system aggregate shape rejected; its internal `design_direction` / `concept_only` values also do not match the single-record enums.
- `data/evidence-manifest.json`: evidence-manifest aggregate wrapper rejected as a single content record.

This is a pre-existing validation-contract/integration issue, not caused by the new SVG assets. It remains open and must be fixed in a dedicated CI/schema task; this tranche does not silently change the content schema or weaken validation.

## Release status

Tranche 03 assets are committed to the working branch only. PR #1 remains open, draft and unmerged. `main` was not modified. No commercial PDF, tested procedure, expert approval or product clearance is being claimed.


## Post-commit CI result

After this tranche was committed, GitHub Actions run #76 on head `4050080d05fd2311619b7a953037022b26bf137b` also completed with **failure**. Validator unit tests and the wirework page build passed; the Atlas record validation step failed again on the same three aggregate documents (`design-library-v1.json`, `visual-system-v1.json`, `evidence-manifest.json`). The commercial readiness step was skipped. The new SVG files are not the reported failure source. CI is therefore not green, and the PR remains unmerged.
