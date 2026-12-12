# Product specification research — Batch 01

Date: 2026-12-13  
Scope: cross-discipline primary-source enrichment, with deliberately explicit evidence limits.

## What changed in this batch

Six new entries were added to `data/resources/shared-sources.json` (source register now contains 32 entries). Five existing records were enriched with product-level references and revised technical scope/safety notes:

- `data/materials/cold-porcelain/cold-porcelain-material-01.json`
- `data/materials/candles/candles-material-01.json`
- `data/materials/resins/resins-material-01.json`
- `data/materials/soap/soap-material-01.json`
- `data/techniques/soap/soap-technique-01.json`

All remain `status: research`, `evidence_level: unverified`, and `commercial_eligibility: pending`.

## Findings by discipline

### 1. Cold porcelain / air-dry modelling — STAEDTLER FIMOair 8101

- Exact product: STAEDTLER FIMOair 8101, article number 8101.
- Manufacturer's Spanish product page describes it as ready-to-use, air-drying modelling clay; hardened models may be filed, sanded, drilled, painted and varnished.
- A located 2026 SDS identifies FIMOair 8100, 8101 and 8103, identifies modelling clay as the use, and advises against food contact.
- Important taxonomy correction: FIMOair is **not cold porcelain** (a separate formulation/process). It is now explicitly treated as a commercial air-dry clay comparator inside the wider modelling discipline, not as evidence for a cold-porcelain recipe.
- Current regional SDS and exact packaging still need checking before product-specific advice.

Sources:
- https://www.staedtler.com/es/es/productos/pasta-para-modelar-y-accesorios-fimo/fimoair/fimoair-8101-arcilla-para-modelar-que-se-seca-al-aire-m8101/
- https://d29jgius0lkvy0.cloudfront.net/sds/14168/14168-SDS.pdf

### 2. Candles — KeraSoy 4130 and Naturcera wax range

- Exact supplier-listed reference: KeraSoy 4130 Soy Container Wax.
- Supplier product code: `TCDL-CWAX-BKER-N4130-CSCP`.
- Cosy Owl lists a technical data sheet and traceability declarations for this wax; the page does not list an SDS for this exact entry. The Atlas does not claim that the page supplies one.
- Naturcera's technical-documentation index provides TDS/SDS downloads across named wax families and variants. Each exact wax and revision must be attached individually.
- No wick, fragrance load, pouring temperature, vessel compatibility or finished-candle safety claim is approved from a catalogue index. Finished combinations need documented burn testing and CLP assessment.

Sources:
- https://cosyowl.com/data-sheets
- https://naturcera.com/en-eu/pages/technical-documentation
- https://op.europa.eu/en/publication-detail/-/publication/e3e46b67-2bc3-11f0-8a44-01aa75ed71a1

### 3. Resins — ResinPro ART PRO DELUXE and Craft Resin EU

- ResinPro's document index lists ART PRO DELUXE Part A SDS, Part B SDS and product TDS.
- Craft Resin EU distinguishes Arts & Crafts, Deep Pour, Table Top, UV and Silicone systems. It states that current SDS are supplied on request with the product name and country.
- Uncured epoxy can cause skin irritation and sensitisation; low odour is not evidence of no hazard.
- Exact component A/B documents and market-specific SDS must be obtained before recording ratios, pot life, cure time, layer thickness, PPE or compatibility. No parameters are extrapolated between brands.

Sources:
- https://resinpro.es/documentiacion-sds-tds/
- https://www.craft-resin.eu/pages/safety-data-sheet
- https://oshwiki.osha.europa.eu/en/themes/occupational-exposure-epoxy-resins

### 4. Soap — ResinPro EasySoap pre-made base

- Exact named product family: EasySoap, white and transparent pre-made bases.
- Supplier index lists separate SDS for white and transparent bases and a shared TDS.
- This is a melt-and-pour/pre-made-base pathway; it is not cold-process saponification with sodium hydroxide. The Atlas now makes this distinction explicit.
- Download and review the exact current SDS/TDS before advising on heating, additives, fragrance or colourant compatibility. EU cosmetic obligations remain a separate legal/safety gate.

Sources:
- https://resinpro.es/documentiacion-sds-tds/
- https://eur-lex.europa.eu/eli/reg/2009/1223/2024-04-04/eng
- https://single-market-economy.ec.europa.eu/sectors/cosmetics/cosmetic-product-notification-portal_en

## Source-register additions

1. `staedtler-fimoair-sds-2026`
2. `resinpro-art-pro-deluxe-documents`
3. `resinpro-easysoap-documents`
4. `cosyowl-kerasoy-4130-docs`
5. `naturcera-wax-documentation`
6. `craft-resin-eu-documents`

## Still open in this batch

- The linked PDF documents have not yet been downloaded, revision-checked page by page and converted into claim-level extracted specifications in the affected records.
- KeraSoy 4130's linked TDS still needs extraction; its supplier index does not list an SDS beside that wax.
- ResinPro ART PRO DELUXE Part A/B SDS and TDS must be downloaded and associated with the exact product record.
- EasySoap white/transparent SDS and shared TDS must be downloaded and associated separately with the matching variant.
- The FIMOair SDS must be checked against the current Spain/EU regional product documents and exact packaging.
- The remaining eight disciplines continue in the same cross-discipline programme; this batch does not represent completion of twelve technical libraries.

## Release status

No evidence level has been upgraded. No technique is claimed physically tested. No independent expert review, safety approval, commercial eligibility or third-party rights clearance is claimed. This is a traceable source-enrichment tranche, not a finished product release.
