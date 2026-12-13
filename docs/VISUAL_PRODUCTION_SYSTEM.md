# NAIRA HANDCRAFT ATLAS — Visual Production System v1

Date: 2026-12-13  
Scope: Batch 09, visual production foundation for all 12 craft disciplines.

## Purpose
Create a consistent visual language for the public Atlas and future NAIRA CONTENT PLATFORM manuals. The system prioritises reusable layouts, original assets, legibility, bilingual delivery and honest evidence labels.

## Three visual classes

| Class | Meaning | Permitted label | Release condition |
|---|---|---|---|
| Concept illustration | Original visual that communicates an idea, form or mood | Concept / Concepto | Originality and rights check |
| Technical diagram | A schematic explaining geometry, sequence, components or relationships | Schematic / Esquema | Technical review; mark not-to-scale where applicable |
| Prototype photograph | A photograph of an object physically built by the team | Prototype photo / Foto de prototipo | Original capture, date and prototype record |

Never present generated concept art as a photograph, a tested procedure or proof of a material's performance. A technical diagram is not automatically a validated instruction.

## Design principles
- Editorial style: contemporary craft field guide; precise, warm, uncluttered.
- Backgrounds: paper-white or warm neutral; high contrast for labels.
- Accent colours: one discipline accent plus neutral ink; do not rely on colour alone to encode meaning.
- Typography: sans-serif for interface labels, restrained serif may be used for editorial titles. Use system fonts in web assets.
- Composition: one primary subject, clear negative space, short captions and consistent margins.
- Language: Spanish and English labels must be equivalent in meaning and fit the same layout.
- Accessibility: meaningful text alternatives, readable contrast, no information conveyed by colour alone, keyboard-accessible web controls.
- Rights: original NAIRA artwork or explicitly licensed assets only. External tutorials remain link-only unless permission is documented.

## Discipline visual direction

| Discipline | Accent | Visual motif | Avoid |
|---|---|---|---|
| Wirework | Copper #B87333 | Continuous line, loops, joins | Showing a joint as secure without inspection |
| Cold porcelain | Soft rose #C98591 | Petals, sculpted silhouettes | Implying food-safe or skin-safe use |
| Masks | Deep plum #65445F | Symmetry, cut-out planes | Depicting a decorative mask as protective equipment |
| Candles | Amber #D99A36 | Wax layers, flame silhouette | Suggesting a burn-tested candle |
| Soap | Sea teal #4F9B91 | Blocks, swirls, clean geometry | Showing a cosmetic formula as approved |
| Perfumery | Violet #8872A8 | Notes, blotters, scent trails | Skin application or safety claims without assessment |
| Incense | Terracotta #B86D50 | Botanical forms, rising line | Depicting smoke as harmless or therapeutic |
| Recycling | Leaf green #668B63 | Reused shapes, modular assembly | Hiding contamination or sharp-edge risks |
| Textile | Indigo #536D9A | Stitch paths, weave grids | Implying load-bearing strength without testing |
| Resins | Mineral blue #4E8FA3 | Transparent layers, cast forms | Depicting uncured resin as safe to handle |
| Miniatures | Slate #777C8A | Scale cues, layered scenery | Inventing scale or dimensions |
| Decor | Ochre #B28A4D | Surface, pattern, composition | Presenting decorative finishes as durable without testing |

## Reusable assets
- assets/visual-system/atlas-plate-template.svg: editable SVG plate template with title, category, image field, evidence label and bilingual caption slots.
- assets/visual-system/wirework-simple-loop-sequence.svg: first schematic sample, showing a simple-loop concept in four stages. It is explicitly not-to-scale and not a substitute for reviewed instructions.
- data/designs/visual-system-v1.json: machine-readable palette and motif direction for all 12 disciplines.

## Diagram conventions
- Use numbered stages in reading order.
- Use arrows only for direction or sequence; label ambiguous relationships.
- Keep labels outside the object geometry where possible.
- Add a scale disclaimer when geometry is illustrative.
- Add units to every measurement and identify the measurement reference.
- Mark unverified geometry as conceptual.
- For high-risk disciplines, diagrams must not imply a complete recipe, exposure control or compliance assessment.

## Manual/PDF plate layout
1. Discipline eyebrow and bilingual title.
2. One main visual or diagram.
3. Short bilingual caption.
4. Evidence badge: Concept, Researched, Reviewed, Tested or Prototype photo.
5. Source/credit line where an external source informed the work.
6. Version and review date in document metadata.

Evidence labels are states, not decorative ratings. Only use a state supported by the underlying record.

## Production workflow
1. Select the content record and confirm its current status.
2. Choose concept illustration, technical diagram or prototype photograph.
3. Create original artwork or a source-attributed schematic.
4. Add bilingual labels and accessible text alternative.
5. Check rights, factual accuracy, safety implications and visual clarity.
6. Link the asset to the source record and content record.
7. Record reviewer, date, revision and any limitations.
8. Export SVG/PNG for web and PDF while preserving the editable source.

## Current limitations
This tranche establishes the system and first examples only. It does not complete the visual library for all 36 projects, does not include physical prototype photographs, and does not close technical, safety, rights or commercial release gates.


## Tranche 02 discipline plates

The first project of each discipline now has an editable SVG concept plate under assets/visual-system/discipline-plates/. A static gallery is available at assets/visual-system/discipline-plates/index.html. These plates are concept/documentary visuals, not prototype photography, tested procedures or commercial approvals. See docs/BATCH_09_VISUAL_PRODUCTION_TRANCHE_02.md for the discipline-by-discipline limitations.


## Tranche 03 — construction diagrams

The initial editable construction library is under `assets/visual-system/construction-diagrams/`, with its gallery at `assets/visual-system/construction-diagrams/index.html`. It includes tool anatomy, project breakdowns, low-risk process sequences and a reusable PDF plate template. Diagrams use original vector pictograms, bilingual labels and accessible SVG metadata. They are draft schematics, not-to-scale and not physically validated. High-risk processes remain documentary-only. See `docs/BATCH_09_VISUAL_PRODUCTION_TRANCHE_03.md`.


## Tranche 04 — cross-discipline project views

Use the common construction-diagram frame for a compact project breakdown and perspective view in every discipline. Each plate must state the component map and scope limits. High-risk disciplines are documentation-only or finished-component display; do not turn these plates into recipes or process instructions. The gallery at `assets/visual-system/construction-diagrams/index.html` now indexes 20 editable SVG diagrams. See `docs/BATCH_09_VISUAL_PRODUCTION_TRANCHE_04.md`.
