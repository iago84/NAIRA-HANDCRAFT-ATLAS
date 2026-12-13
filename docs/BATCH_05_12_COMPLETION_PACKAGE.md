# Batch 05–12 — execution package, release gates and handoff

Date: 2026-12-13. Branch: `docs/editorial-operating-system-v1`. All twelve disciplines are handled in parallel.

## Scope and honest completion definition

This package completes the **editorial design and production framework** for the remaining eight batches. It does not fabricate physical prototypes, independent expert signatures, legal opinions, tutorial reviews or commercial rights. A batch can have its documentary deliverables prepared while individual records remain blocked at evidence-dependent gates.

## Batch ledger

| Batch | Deliverable | Documentary output | External evidence still required |
|---|---|---|---|
| 05 | Original design families and techniques | 96 concept briefs (8 families × 12 disciplines), creative brief standard and concept/prototype/test state model | Original sketches/assets, similarity review, material-specific procedures |
| 06 | Tutorial and resource curation | Five-tutorial-per-discipline acceptance checklist, source metadata, link-only rights defaults and review rubric | 60 actual tutorial URLs individually reviewed; ES/EN coverage; creator, date, steps, safety and embedding status |
| 07 | Safety and compliance | Cross-discipline hazard matrix, high-risk gates and jurisdictional checklist | Exact SDS/TDS, task assessments, qualified safety/legal review and local waste/consumer requirements |
| 08 | Original projects | Existing 36 project proposals (3 × 12) retained; new design concepts mapped to project pipeline | Exact BOM/SKU, dimensioned drawings, measured cost, prototype and acceptance criteria |
| 09 | Visual assets | Visual production specification and asset naming/provenance rules | Original diagrams, photos of actual prototypes; generated concepts labelled as concepts |
| 10 | Physical validation | Repeatability protocol, test record template and defect/revision process | Workshop execution, samples, measurements, lot traceability, photos and results |
| 11 | Editorial, technical and rights review | Review checklist, reviewer roles, translation and accessibility gates | Named human reviewers, creator permissions/licences, documented approvals |
| 12 | Commercial products | Product family architecture and fail-closed PDF release checklist | Product-level evidence, legal/safety clearance, original cover/diagrams/photos, price and final proof |

## Per-discipline creative collection architecture

Each discipline should develop three coordinated collections:
1. **Starter / Principiante** — three low-complexity concepts, limited tools, clearly scoped decorative or learning use.
2. **Studio / Intermedio** — three coordinated designs using two or more techniques/materials.
3. **Signature / Avanzado** — three distinctive hero designs with more demanding assembly, finish or process control.

This yields 9 collection candidates per discipline (108 across the Atlas). These are editorial targets, not claims that 108 products have been made. Select one flagship project per discipline for first prototyping; prioritise lower-risk disciplines first. High-risk disciplines (candles, soap, perfumery, incense and resins) remain subject to exact-product and qualified safety/legal gates.

## Batch 06 — tutorial curation record

A search-results page, Pinterest board or generic channel is not a curated tutorial. A qualifying tutorial must have a stable canonical URL, named creator, direct technique match, visible steps, tools/materials, language, date where available, safety coverage or explicit gap, rights/embedding state and a reviewer note. Target: five individually reviewed tutorials per discipline, ideally at least two ES and two EN with one flexible slot. Never copy or rehost third-party media by default.

## Batch 07 — minimum safety gate

- Identify hazards for the exact task, material, tool, environment and intended user.
- Obtain current supplier SDS/TDS and confirm SKU/region/revision.
- Specify engineering/administrative controls and PPE from the product documentation and risk assessment, not generic recipes.
- Record ventilation, fire, electrical, dust, waste and emergency controls where relevant.
- Check EU/Spain rules and intended-use law; obtain qualified review for high-risk processes.
- Do not claim a product is child-safe, skin-safe, food-safe, flame-retardant, load-bearing or protective without applicable evidence/testing.

## Batch 08 — project specification

Every project needs: original design ID; intended use; target difficulty; dimensioned drawing; BOM with exact supplier references; tool list; build sequence sourced or labelled as proposed; critical tolerances; quality checks; failure modes; risk controls; estimated time/cost only after measurement; prototype/test plan; photos; rights review; ES/EN copy.

## Batch 09 — visual asset policy

Asset types: original technical diagram, original project photography, concept illustration, pattern/template, packaging/cover. Store source file, author, date, licence, version and linked record. AI-generated visuals must be labelled “concept illustration / ilustración conceptual” until a real object is photographed. Never present an AI render as a prototype or evidence.

## Batch 10 — validation protocol

For each prototype: assign ID; record maker/date/location; list exact material SKU and batch/lot; record tools/settings; photograph before/during/after; measure dimensions and tolerances; log deviations, failures and rework; define acceptance criteria before testing; repeat critical operations; retain raw observations. For high-risk items, testing is performed only under competent supervision and with suitable controls. A single attractive sample is not repeatability evidence.

## Batch 11 — release review

Required independent checks: technical accuracy; safety; rights/provenance; Spanish localisation; English localisation; accessibility/readability; image alt text; link health; schema/content validation. Reviewer identity, competence, scope, date, findings and resolved issues must be recorded. AI assistance is not an expert signature.

## Batch 12 — product release gate

A product cannot be published merely because a PDF can be generated. Require: approved source records; evidence level tested or expert-reviewed as applicable; commercial eligibility eligible; approved safety review for high risk; rights review complete; original cover, diagrams and actual project photos; bilingual proofread; product metadata, version, changelog, pricing and licence; accessibility and final PDF QA. The existing `build_product_pdf.py` fail-closed gate remains authoritative.

## Priority order

1. Complete Batch 05 concepts and choose one low-risk flagship prototype per discipline.
2. Curate the 60 tutorials and close source gaps (Batch 06).
3. Complete product-specific safety dossiers (Batch 07).
4. Turn 36 existing proposals into dimensioned briefs and add collection groupings (Batch 08).
5. Produce original diagrams and capture actual prototypes (Batch 09).
6. Run physical tests and retain evidence (Batch 10).
7. Obtain independent technical/safety/rights/language review (Batch 11).
8. Release only products that pass all gates (Batch 12).

## Status rule

This dossier marks the eight batches as **frameworked and operationally specified**, not as physically or commercially completed. The per-record states remain authoritative. Do not upgrade evidence, safety, rights or commercial status without the evidence described above.
