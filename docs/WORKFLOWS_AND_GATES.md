# Editorial Pipelines and Release Gates
Version 1.0

## Pipeline A — Research to Atlas
Intake → Scope → Research → Source log → Draft → Technical review → Safety review (conditional) → Rights review → Copy edit → Approval → Publish → Scheduled review.

### Gate A1: Intake
Define reader, learning outcome, discipline and intended use. Check for duplicate records. Set risk level and decide whether expert review is mandatory.

### Gate A2: Research
Search primary sources first and record sources as they are read. Capture supported claims and limitations, not just URLs. Compare conflicting instructions. Flag unresolved differences. Generative AI must not invent facts, sources, tests or citations.

### Gate A3: Draft
Use the content model. Separate original instruction from external references. Use metric units and explicit conditions. Mark unverified steps.

### Gate A4: Technical and safety review
Check terminology, units, sequence, feasibility and completeness. High-risk topics require competent human review and current SDS/manufacturer guidance. If risk cannot be adequately controlled, stop at an educational overview.

### Gate A5: Rights review
Check text, diagrams, photos, patterns, fonts and embedded media. Verify permission/licence covers the actual use, including commercial distribution. Record evidence or remove/replace the asset.

### Gate A6: Publish
Publish only approved records. Expose status and review date where useful. Preserve changelog and sources.

## Pipeline B — Tutorial and video curation
1. Discover candidate resources.
2. Inspect the actual resource; do not select by title/thumbnail alone.
3. Assess creator credibility using relevant evidence, not popularity.
4. Check clarity, completeness, language, level, date and safety.
5. Treat comments and descriptions as supplementary evidence.
6. Verify original URL, attribution and embedding permissions.
7. Record strengths, gaps and learning outcome supported.
8. Re-check links and safety before recommendation.

Never download or rehost third-party video. If embedding is unavailable, link to the original.

## Pipeline C — Practical project validation
Project brief → Prototype → Record materials/conditions → Execute steps → Capture evidence → Troubleshoot → Repeatability check → Reviewer sign-off → Publish.
Record actual quantities, tools, conditions, elapsed times, failures and deviations. One successful attempt is not proof of universal repeatability.

## Pipeline D — Atlas to Content Platform
Approved Atlas records → Product brief → Rights audit → Learning design → Original premium additions → Manuscript → Technical/safety review → Copy edit → Layout/accessibility → Proof QA → Release approval → PDF/course package → Platform listing → Version maintenance.

### Commercial release checklist
- Source records approved and version-pinned.
- No third-party asset reused outside its licence.
- Original value is clear and substantial.
- Technical and safety claims reviewed.
- Language, links, page references, diagrams and print quality checked.
- Product description accurately states scope and level.
- Credits, safety notes, version and support route included.
- Final PDF and source package archived with checksums.

## CI and automation policy
Automate mechanical checks, not judgement:
- Markdown/front-matter schema validation.
- Unique IDs and required fields.
- Broken internal links and malformed external URLs.
- Missing source metadata, review dates and rights fields.
- ES/EN parity checks for bilingual records.
- Reproducible PDF build and output checks.
- Accessibility checks for headings, alt text and link labels.

Green CI does not prove technical accuracy, safety, rights clearance or practical validation. Those remain human gates.
