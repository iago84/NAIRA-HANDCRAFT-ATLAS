# Batch 10 — prototype validation, Tranche 01

Date: 2026-12-13  
Branch: `docs/editorial-operating-system-v1`  
Status: **protocols prepared; no physical builds reported**

## Objective

Turn the 18 existing project proposals in six lower-risk disciplines into practical, evidence-capturing workshop protocols. This tranche prepares the work; it does not claim that the user or NAIRA has built or tested any item.

## Scope

- Wirework — 3 projects.
- Cold porcelain / identified air-dry modelling clay — 3 projects.
- Decorative masks — 3 projects.
- Creative recycling — 3 projects.
- Textile — 3 projects.
- Miniatures — 3 projects.

The 18 project IDs and their bilingual construction steps are preserved from `data/projects/cross-discipline-proposals.json`. The new machine-readable register is `data/prototype-validation/batch-10-tranche-01.json`.

## What each protocol now captures

1. Exact material selection: brand/product, SKU/article, supplier, lot where available, composition/grade, instructions and relevant TDS/SDS. The exact-product list is deliberately empty until a real selection is made.
2. Bill of materials and tools, carried forward from the project brief.
3. Proposed dimensions, clearly marked as planning targets and not measurements.
4. Existing five-step ES/EN construction procedure.
5. A discipline-specific photo checklist.
6. A repeatable observation log: materials, dimensions, process conditions, deviations, defects and acceptance.
7. Project-specific acceptance criteria and repeatability plan.
8. Proportionate safety boundaries and explicit evidence states.

## Initial dimension proposals — not measured results

| Discipline / project | Proposed workshop target |
|---|---|
| Wirework — practice loop chain | 10 links; 120–160 mm overall length |
| Wirework — framed pendant | 45 × 30 mm frame, excluding bail |
| Wirework — symmetrical earrings | 35–50 mm drop per earring; initial pair height difference ≤2 mm |
| Cold porcelain — flower set | Three flower diameters: 20, 30 and 40 mm |
| Cold porcelain — botanical miniature | Pot 60–80 mm high; composition 80–100 mm high |
| Cold porcelain — textured tiles | Three 50 × 50 mm samples; nominal 4 mm wet thickness |
| Masks — cardboard display mask | 200 × 150 mm silhouette |
| Masks — paper-mâché mask | 180 × 140 mm display envelope |
| Masks — EVA cosplay prop | 180 × 140 mm prop envelope; openings unobstructed |
| Recycling — cardboard organiser | 200 × 120 × 100 mm (W × D × H) |
| Recycling — ceramic mosaic sample | 100 × 100 mm board; pre-cut smooth fragments only |
| Recycling — lamp reuse concept | 150 × 150 × 200 mm unpowered housing mock-up only |
| Textile — stitch sampler | 150 × 150 mm; 4 × 4 practice grid |
| Textile — reusable tote | 350 × 400 mm body; 600 × 30 mm handles before attachment |
| Textile — macramé panel | 300 × 450 mm, excluding hanging rod |
| Miniatures — simple diorama | 150 × 100 mm base; scale selected and recorded |
| Miniatures — painted figure | Record actual manufacturer scale/height; no assumed universal size |
| Miniatures — LED scene | 150 × 100 mm unpowered mock-up; reserve kit space only |

These are initial planning envelopes to help start a prototype. They are not validated patterns, tolerances, ergonomics, strength ratings or manufacturing specifications. Actual dimensions must be measured and recorded after construction.

## Mandatory evidence before a project can move forward

- Exact material/product references recorded; no generic substitution without updating the log.
- Original photos of materials, work stages, finished prototype and critical details.
- Actual dimensions with measurement method.
- Defects, deviations and incidents recorded, including a statement if none were observed.
- Acceptance criteria checked against the finished item.
- Repeatability activity completed as defined in the protocol.
- Any relevant safety, rights and technical review still required by the project's intended use.

## Safety limits for this tranche

- **Wirework:** protect eyes during cutting; control sharp offcuts; verify material composition before any skin-contact claims.
- **Cold porcelain:** use non-food tools; follow exact product instructions; no unapproved heating.
- **Masks:** display/costume only, never PPE; no obstruction of vision or breathing; follow adhesive/paint guidance.
- **Recycling:** clean known-origin feedstock only; no home-breaking of ceramics. The lamp concept is an unpowered mock-up only.
- **Textile:** safe needle/scissor handling; machine and iron use only under their manuals.
- **Miniatures:** brush application only; avoid aerosols/dust; follow labels/SDS. LED scene is unpowered in this tranche.

## State and release boundary

All 18 protocols are `planned_not_built`. Exact product selection is pending; actual measurements, photographs and repeatability evidence are absent. Existing project records remain untested and commercially not cleared. No status is upgraded to `tested`, no safety review is approved, and no PDF product is released by this tranche.

## Next practical action

Build only after selecting the exact materials and reviewing their instructions. Start with one low-risk project, capture the evidence in the register, then decide whether a second unit or repeat sample is justified. The first real build report should update the evidence state rather than rewrite the protocol as if the result were known.


## CI verification

GitHub Actions run #84 (run ID `49096667721`) on branch head `285b02e27113eecbb2b51ad8d7deda7de590c7a3` completed successfully. The validator unit tests, wirework page build, Atlas record and aggregate validation (including the new Batch 10 prototype register/schema), and commercial product readiness check all passed. This validates the tested commit; subsequent documentation-only commits still require their own run before their exact head can be called CI-green.
