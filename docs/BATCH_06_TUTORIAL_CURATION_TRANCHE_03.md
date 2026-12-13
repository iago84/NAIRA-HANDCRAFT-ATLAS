# Batch 06 — tutorial curation tranche 03

**Review date:** 2026-12-13  
**Scope:** strengthen Spanish/English tutorial coverage in miniatures, candles, masks and resins; add one Spanish candle safety/testing reference.  
**Repository change:** 12 new records added to `data/resources/shared-sources.json` (shared register: 76 → 88 records).  
**Commit:** `defb7a1e68a88b2159e80f7576a8f80705769438`

## Curated additions

| Discipline | Resource | Type / language | Editorial value |
|---|---|---|---|
| Miniatures | imago — Pintura de miniaturas para principiantes | Tutorial / ES | Ordered workflow: preparation, primer, base colours, wash, drybrush, details, base and varnish. |
| Miniatures | Los Juegos de Ávatar — beginner video | Video tutorial / ES | Video with chapters on materials, primer, painting stages and basing. |
| Miniatures | Wargamer — complete beginner guide | Tutorial / EN | Illustrated assembly-to-finishing guide with technique and tool overview. |
| Candles | CandleScience — How to Properly Wick Container Candles | Technical tutorial / EN | Wick selection as a hypothesis followed by labelled sample tests. |
| Candles | CandleScience — Basic Burn Test | Testing protocol / EN | Whole-life burn evaluation and record keeping. |
| Candles | AROMA + WAX — beginner candle guide | Tutorial / ES | Formula logging, preparation, curing and controlled burn testing. |
| Candles | Intertek España — candle safety testing | Testing/standards reference / ES | Overview of EN 15493, EN 15494 and EN 15426 testing topics. |
| Masks | Worbla — Masks | Manufacturer tutorial / EN | Moulding, seam smoothing, trimming, details, fit and finishing. |
| Masks | Worbla — Octopus Mask project | Project tutorial / EN | Pattern, EVA foam core, thermoplastic sandwiching and shaping. |
| Resins | espazoABALAR — Artesanía con resina epoxi | Educational tutorial / ES | Public educational walkthrough for measuring, mixing and casting. |
| Resins | Químicas Novelda — Epoxy craft instructions | Product instructions / ES | SKU/product-specific A:B ratio and process conditions; document dated 2020. |
| Resins | ResinPro — epoxy additives guide | Tutorial / ES | Mixing and incorporating pigments, mica and inclusions. |

## Important editorial findings

### Candles
CandleScience explicitly treats wick charts as a starting point, not a guarantee. A finished candle must be evaluated as a complete system: wax, fragrance, dye, wick, container and geometry. Its burn-test guidance calls for observing performance over the candle's life, not only the first burn. Intertek España identifies three European standards relevant to fire safety, product safety and soot behaviour: EN 15493, EN 15494 and EN 15426. These sources justify a dedicated test record and a formal safety gate; they do not prove any NAIRA candle formula safe.

### Resins
The Xunta de Galicia educational resource is a useful Spanish-language teaching anchor, but its process notes are not a substitute for the exact resin manufacturer's technical and safety documentation. Químicas Novelda's PDF gives a 2:1-by-weight ratio for the named product only. That ratio must never be copied into a generic epoxy guide. The document is from 2020, so its current revision and SDS/TDS must be reconfirmed. ResinPro's additive advice also remains supplier guidance; dust, skin sensitisation and exotherm controls need separate review.

### Miniatures and masks
The Spanish miniature resources improve accessibility. Spray primers, varnishes, glues, knives and hot-air tools require specific instructions and controls. Worbla's mask tutorials are useful project references but cannot serve as complete heat, blade, ventilation or chemical-safety assessments.

## Coverage and limitations

- **Miniatures:** now has multiple individual ES/EN beginner resources; still needs specialist tutorials for sculpting, mould-making, terrain, weathering and airbrush.
- **Candles:** now has a stronger tutorial plus test-protocol cluster. No formula has been validated; no burn test has been conducted by NAIRA.
- **Masks:** now has two individual manufacturer project tutorials, both English. Spanish-language and alternative-material coverage remains open.
- **Resins:** now has two Spanish educational/supplier tutorials and one SKU-specific instruction sheet. No general mixing ratio is authorised.
- **Rights:** all resources remain link-only; embedding and reuse permissions are unverified.
- **Evidence:** none of these records upgrades any material, technique or project to physically tested or expert-approved.

## Next actions

1. Open and review individual video lessons from the previously registered collections rather than counting the collections themselves.
2. Seek more Spanish-language resources for masks, perfumery and incense.
3. Build Batch 07 hazard dossiers from primary sources: exact SDS/TDS, EU rules, relevant standards, exposure routes, controls, PPE, fire, waste and reviewer requirements.
4. Keep high-risk publication gates closed until a qualified reviewer signs off.

## Verification

- Source JSON parsed before write.
- All 12 IDs were checked against the existing register before append.
- Shared source register now contains 88 unique IDs.
- The tranche 01 report from the new main-branch commit was copied into the working branch so the branch contains the same report content.
- `main` was not modified. No merge or rebase was performed.
- CI for the new head remains to be checked; this report does not claim that tests passed.
