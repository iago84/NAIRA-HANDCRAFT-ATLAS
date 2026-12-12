# Product specification research — Batch 03

Date: 2026-12-13  
Scope: product/manufacturer source coverage for masks, incense, textile, recycling and mixed decoration, with exact limitations preserved.

## Batch outcome

Seven source records were added to `data/resources/shared-sources.json`. The register now contains 43 records.

New source IDs:
- `worbla-finest-art-official-spec`
- `nippon-kodo-incense-raw-materials`
- `baieido-makko-powder-822`
- `guetermann-mara-tex30-article-707694`
- `guetermann-mara-rpet`
- `sinox-hdpe-pcr-080204`
- `plaid-mod-podge-matte-sds-2022`

These entries remain source leads. No technical record was promoted to physically tested, expert-reviewed, safety-approved or commercially eligible.

## Findings by discipline

### 1. Masks and costume fabrication — Worbla Finest Art

Worbla's manufacturer page identifies Finest Art as a sheet thermoplastic that becomes adhesive and formable when activated, with a stated activation temperature of 90 °C. The manufacturer says it can be reheated and reshaped.

This is useful for mask and costume process planning, but heat-forming requires burn and fire controls. The manufacturer's "non-toxic" marketing statement is not treated as an independent toxicological assessment or a substitute for an EU-market SDS.

Sources:
- https://www.worbla.com/?page_id=6543
- https://www.worbla.com/?page_id=12447

Open checks: obtain current EU supplier SDS/technical sheet if available; verify product variant and thickness; validate heat-tool distance, temperature measurement, surface protection and safe handling in a controlled workshop.

### 2. Incense — Nippon Kodo and Baieido

Nippon Kodo identifies the bark of `Machilus thunbergii` (tabu-no-ki) as a ground-powder base ingredient for incense. Baieido USA lists Makko Powder as item #822.

These are useful material-identity leads, not formulation specifications. The Baieido listing does not establish botanical purity, particle size, SDS, origin or emissions. Incense is a combustion product; no indoor-air safety claim is made.

Sources:
- https://www.nipponkodo.com/global/culture/materials.html
- https://www.baieido-usa.com/ceremonial-equipment
- https://pubmed.ncbi.nlm.nih.gov/35509323/

Open checks: request product-specific SDS and botanical/origin statement; identify exact binder grade and batch; source combustion/emissions evidence before writing recipes, dosage guidance or indoor-use recommendations.

### 3. Textile and fibres — Gütermann Mara and Mara rPET

Gütermann describes Mara as 100% polyester using Micro Core Technology. Its product table lists article 707694 as No. 100 / Tex 30 / 1,000 m; 707708 is the 5,000 m presentation.

The manufacturer describes Mara rPET as 100% recycled polyester sewing thread. No specific article number or recycled feedstock chain was independently extracted for Mara rPET.

Sources:
- https://industry.guetermann.com/en/products/mara/
- https://industry.guetermann.com/en/products/mara-rpet/

Open checks: retrieve current thread guide and exact product certificate scope; verify machine/needle/fabric compatibility by test seam. Do not generalise the material properties to all polyester or recycled thread.

### 4. Recycling and reuse — Sinox HDPE PCR

Sinox identifies product code 080204 as black HDPE regranulate made from European post-consumer recycled material, 100% PCR, intended for extrusion. The supplier lists RecyClass (EN 15343) certification and downloadable TDS/SDS.

This is an industrial recycled feedstock, not a craft-ready sheet. Reprocessing unknown recycled plastics can involve contamination, fumes, and process hazards. No suitability for food contact, skin contact, toys or indoor consumer products is inferred.

Sources:
- https://www.sinox-polymers.com/en/products/hdpe-regranulate-black-product-code-080204/
- https://www.govaplast.com/govaplast/sheets/sheet/

Open checks: download the exact TDS/SDS, check certificate scope and batch traceability, and establish processing equipment/temperature/exposure controls before any craft application.

### 5. Decoration and mixed crafts — Mod Podge Matte

Plaid's manufacturer page describes Mod Podge Matte as a water-based glue, sealer and finish. The page states that original Matte is not waterproof and that full cure takes approximately 28 days, with actual drying/cure influenced by humidity and layer thickness.

A manufacturer-hosted SDS was located with revision date 2022-06-02. It lists a family of SKUs; do not assume that a US SDS automatically satisfies EU/Spanish CLP documentation requirements or applies to every regional formulation.

Sources:
- https://plaidonline.com/mod-podge-matte
- https://plaidonline.com/media/safety-data-sheets/ModPodge/MP_MATTE/MP-MATTE_DUKE-SDS_MPMATTEKID_6-2-22.pdf

Open checks: identify exact SKU and regional formulation; request current EU SDS where applicable; perform substrate-specific adhesion, drying, water-resistance and ageing tests before recommending for saleable products.

## Discipline coverage and remaining gaps

| Discipline | New source lead | Evidence gap |
|---|---|---|
| Masks | Worbla Finest Art manufacturer instructions | Current EU SDS, variant-specific validation and safe heat-work protocol |
| Incense | Nippon Kodo raw-material overview; Baieido item #822 | Exact product SDS, composition, grade and emissions evidence |
| Textile | Gütermann Mara article 707694; Mara rPET | Certificate scope, exact rPET article and application testing |
| Recycling | Sinox HDPE PCR #080204 | Download/review exact TDS/SDS and define safe processing/use cases |
| Decoration | Mod Podge Matte product page and 2022 SDS | EU SDS, exact SKU/formula and substrate testing |

## Evidence and release status

- Added source records: 7.
- Shared source register: 43 entries.
- No new physical tests performed.
- No new expert reviews or safety approvals.
- No claims upgraded to `tested`.
- No product declared commercially eligible.
- All external assets remain link-only by default.

## Next tranche

1. Download and inspect Sinox TDS/SDS and the current Worbla technical/safety documentation.
2. Request exact Makko powder composition and SDS from the named supplier; do not create incense formulation instructions without verified inputs and combustion controls.
3. Retrieve current Gütermann thread guide and certificate scope for Mara and Mara rPET.
4. Obtain current EU SDS for the exact Mod Podge Matte SKU intended for the Spanish market.
5. Start the dedicated design-and-technique batch across all 12 disciplines: original motif families, construction variants, complexity tiers, material BOMs, and prototype-validation plans. Keep designs distinct from tested projects.
