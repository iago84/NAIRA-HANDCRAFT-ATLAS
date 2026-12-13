# Plan maestro de producción por batches — 12 disciplinas

Fecha: 2026-12-12

Desarrollar las doce disciplinas en paralelo mediante lotes transversales. Cada lote cubre las doce disciplinas con el mismo estándar.

| Batch | Entregable común | Alcance |
|---|---|---|
| 00 | Taxonomía | 12 fichas maestras y subtemas |
| 01 | Investigación base | Materiales, procesos, herramientas, glosario y fuentes primarias |
| 02 | Materiales | Composición, formatos, compatibilidad, almacenamiento y proveedores |
| 03 | Herramientas | Selección, mantenimiento, límites y EPI |
| 04 | Técnicas | 5–10 técnicas prioritarias por disciplina, bilingües |
| 05 | Tutoriales | Recursos ES/EN, Pinterest y vídeo; calidad, autoría y permisos de embedding |
| 06 | Seguridad | Peligros, SDS, ventilación, EPI, residuos y normativa UE/España |
| 07 | Proyectos | 3 proyectos por disciplina con BOM, coste, dimensiones y plan de validación |
| 08 | Visuales | Diagramas originales; conceptos generados separados de fotos reales |
| 09 | Pruebas | Prototipos, repetibilidad, incidencias, mediciones y fotos originales |
| 10 | Revisión | Exactitud, seguridad, derechos, traducción y accesibilidad |
| 11 | Productos | Manuales, patrones, cursos y packs PDF ES/EN con readiness gate |

## Cobertura mínima objetivo por disciplina
1 ficha maestra, 10 subtemas, 5 materiales, 5 herramientas, 5 técnicas, 5 recursos, 3 proyectos propuestos, 1 matriz de seguridad y 1 mapa de producto. Son objetivos de planificación, no contenido ya investigado.

## Gates específicos
- Velas: combustión, recipiente, mecha, fragancias, emisiones, ensayos y CLP/REACH.
- Jabones y perfumes cutáneos: Reglamento cosmético UE, evaluación de seguridad, persona responsable, expediente y CPNP cuando corresponda.
- Resinas: exposición cutánea, sensibilización, ventilación, SDS, EPI compatible y residuos.
- Inciensos: humo, ventilación, exposición respiratoria y claims terapéuticos no demostrados.
- Máscaras: visión, respiración, ajuste, bordes y materiales de contacto.
- Reciclaje/modelismo/decoración: contaminación, polvo, cortes, adhesivos, pinturas y herramientas.

Los PDFs comerciales requieren contenido original, derechos claros, revisión técnica y de seguridad cuando aplique, imágenes propias/licenciadas y control final.


## Operational simplification — 2026-12-13

Keep the existing editorial gates, but scale the depth of evidence to the activity. The first 36 project ideas already exist in `data/projects/cross-discipline-proposals.json`; do not recreate them. Develop them in three practical tranches: first project per discipline, second project per discipline, third project per discipline. Each brief should be concise and bilingual, with outcome, materials/tools, five steps, a proportionate safety note, completion check and measured cost/dimensions only after prototyping.

Use three evidence depths:
- **Basic:** reliable tutorial/manufacturer guidance, clear steps, materials/tools and proportionate common-sense safety for low-risk craft.
- **Intermediate:** compare materials, compatibility, cost and variations; add task-specific safety where needed.
- **Specialist:** exact product documents, relevant regulation and competent review where chemical, combustion, cosmetic, electrical or other elevated-risk activity requires it.

Do not require PDF archiving or SHA-256 for ordinary external tutorial links. Preserve original supplier documents and traceability where they materially affect safety, regulatory compliance or product claims. Never claim a project is tested, safe for all uses or commercially approved unless the relevant checks have actually been completed. Keep high-risk projects bounded to non-skin-contact, non-combustion or display-only learning activities until specialist review is complete.


## Batch 09 — visual production clarification — 2026-12-13

Batch 09 establishes the visual system and reusable assets described in docs/VISUAL_PRODUCTION_SYSTEM.md. The plan's older batch numbering is retained for historical continuity; the current execution log uses Batch 09 for visual production following the 36 project briefs. The first tranche covers all 12 discipline visual directions and one editable template plus one wirework schematic. Remaining discipline-specific plates and reviewed diagrams continue in later tranches.


## Batch 09 — Tranche 03

The construction-diagram tranche adds eight editable SVG assets and a gallery, covering anatomy, project breakdowns, low-risk step sequences and a reusable manual/PDF plate. Keep future diagram work aligned with the evidence label, scale disclaimer, bilingual equivalence and accessibility conventions. The existing CI schema integration failure is recorded separately; do not weaken validation to make the pipeline appear green.


## Batch 09 — Tranche 04 completion note

The visual library now includes a first project-view plate for each of the 12 disciplines, alongside the initial anatomy and low-risk sequence diagrams. Treat these as conceptual, not-to-scale design plates; do not imply physical validation. High-risk disciplines remain documentary-only. The aggregate JSON validation contract has been repaired with dedicated schemas and tests; verify GitHub Actions before claiming CI-green. See `docs/BATCH_09_VISUAL_PRODUCTION_TRANCHE_04.md`.


## Batch 10 — prototype validation, Tranche 01

The first practical tranche covers 18 protocols across six lower-risk disciplines: wirework, cold porcelain, masks, recycling, textile and miniatures. Use `data/prototype-validation/batch-10-tranche-01.json` as the operational register and `docs/BATCH_10_PROTOTYPE_VALIDATION_TRANCHE_01.md` as the field guide. Select exact products and record their references before building. Proposed dimensions are starting targets only; measure the real object. Capture original process/result photos, deviations, incidents and acceptance checks. Repeat a representative operation or second sample where the protocol calls for it. Never upgrade evidence to tested without a real build and documented observations. Electrical concepts in this tranche remain unpowered mock-ups; high-risk disciplines remain outside physical prototyping until their product-specific safety gates are met.


## Batch 10 — documentary and virtual mode

Batch 10 does not require the user to manufacture objects, purchase materials, run workshop tests or provide prototype photos. For the current phase, review project briefs for bilingual structure, material and tool coherence, dimension rationale, conceptual visual accuracy, dated supplier cost evidence, safety boundaries and rights. Distinguish checked document structure from technical verification. Unknown prices remain blank; conceptual illustrations are not proof of a built object; physical validation and repeatability remain optional future activities and must never be claimed without evidence.
