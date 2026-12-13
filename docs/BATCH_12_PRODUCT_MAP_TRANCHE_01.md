# Batch 12 — editorial product map, Tranche 01

Date: 2026-12-13  
Status: **12 bilingual product outlines prepared; no sale-ready PDFs claimed**

## Objective

Translate the Atlas's twelve discipline libraries into a first product roadmap for NAIRA CONTENT PLATFORM. The product map defines audience, promise, format, chapter outline, visual assets and evidence gates.

## Product concepts

| Discipline | Proposed editorial product | Format | Current release state |
|---|---|---|---|
| Wirework | Guía de iniciación al alambrismo | PDF guide + practice workbook | Outline only |
| Cold porcelain | Flores y relieves botánicos en pasta de secado al aire | Illustrated PDF guide | Outline only |
| Masks | Cuaderno de diseño de máscaras decorativas | Design workbook + pattern sheets | Outline only |
| Candles | Cuaderno técnico de desarrollo de velas | Research workbook + test log templates | Outline only |
| Soap | Diseño visual de jabones melt-and-pour | Illustrated PDF guide + planning sheets | Outline only |
| Perfumery | Diario de evaluación olfativa | Printable journal + reference guide | Outline only |
| Incense | Atlas de materias primas y procesos del incienso | Illustrated research atlas | Outline only |
| Recycling | Manual de construcción modular con cartón recuperado | PDF guide + project sheets | Outline only |
| Textile | Puntadas esenciales y reparación textil | Illustrated PDF guide + stitch sampler sheets | Outline only |
| Resins | Guía documental de selección y seguridad de resinas | Technical research workbook | Outline only |
| Miniatures | Dioramas y pintura de miniaturas para principiantes | Illustrated PDF guide + planning sheets | Outline only |
| Decor | Decoupage y decoración mixta | PDF guide + project workbook | Outline only |

## Machine-readable register

- data/products/editorial-product-map.json contains 12 product outlines, one per discipline.
- schemas/editorial-product-map.schema.json validates the aggregate.
- The content validator now includes the product map in its required aggregate checks.
- Every outline includes at least five sections, an asset plan, evidence gates, safety boundary and rights boundary.
- Price is null; no prices or commercial forecasts are invented.
- Every product is outline_only and blocked_pending_review.

## Release gates

Before a product becomes a sale-ready PDF, it still needs:
1. Complete source-backed content and claim-level citations.
2. Rights clearance for every included asset and third-party resource.
3. Technical and safety review proportionate to discipline risk.
4. Human ES/EN copy-edit and accessibility review.
5. Costing, packaging, versioning, product metadata and final PDF QA.
6. A passing readiness check for that specific product.

## Boundary

The product map is a planning deliverable for NAIRA CONTENT PLATFORM. It does not represent finished PDFs, legal compliance, safety certification, expert review, pricing, market validation or permission to sell.
