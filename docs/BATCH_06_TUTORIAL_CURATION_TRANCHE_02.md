# Batch 06 — tutorial curation tranche 02

**Review date:** 2026-12-13  
**Scope:** source discovery and curation across the 12-discipline Atlas; priority gaps from tranche 01.  
**Repository change:** 14 new records added to `data/resources/shared-sources.json` (shared register: 62 → 76 records).  
**Commit:** `d32859937f374c935f14e44bd68411ab4e5e27b3`

## Curated additions

| Discipline | New record | Classification | Curation note |
|---|---|---|---|
| Miniatures | Squidmar — Ultimate Guide to Painting Your First Miniature | Individual video tutorial | Beginner walkthrough: assembly, gap filling, priming, acrylics, washes and basing. |
| Miniatures | Woodland Scenics — Scene-A-Rama | Tutorial collection | Useful start-to-finish diorama and scenery index; not counted as multiple individual lessons. |
| Textile | Practical Embroidery — 18 basic stitches | Individual Spanish tutorial | 18 hand-embroidery stitches, sampler and video support. |
| Textile | Practical Embroidery — video lessons | Tutorial collection | Index of individual embroidery and hand-sewing lessons; individual pages still need review. |
| Textile | Domestika — Introduction to Raised Embroidery | Course | Beginner course, Spanish/English audio; paid-course access and rights remain external. |
| Textile | iFixit — Learn to Hand Sew | Guided tutorial path | Ordered learning path for hand stitches and practical repairs; individual lessons should be curated separately. |
| Perfumery | Scent Institute — Make Your Own Perfume | Course | Covers weighed formula trials, accords, dilution, maturation, stability, IFRA and allergen labelling. |
| Perfumery | Laboratoires Lelégard — Fragrance Development | Professional training | Training outline includes raw materials, formulation, IFRA and EU cosmetics context. |
| Soap | HSCG — Hot Process for Beginners | Individual tutorial | Hot-process workflow and equipment; caustic alkali and heat make safety review mandatory. |
| Soap | SARE — Soap-making Manual, cold process | Manual | Cold-process sequence with PPE, lye dilution, weighing and temperature stages; US educational source. |
| Incense | ICEA — Natural Incense and Home Fragrances Standard | Standard | Describes production families such as masala, rolling and extrusion; not a validated recipe. |
| Incense | NAHA — Aromatherapy Incense | Educational article | Describes vertical/horizontal dipping and drying methods; not an emissions assessment. |
| Incense | Occupational study of small incense factories | Research article | Documents dust, chemical and equipment hazards in the studied workplaces. |
| Incense | Mingei — How to Make Incense | Individual educational tutorial | Cone-making sequence with grinding, makko, liquid addition, shaping and drying; not a commercial formula. |

## Discipline-level assessment

- **Miniatures:** tranche adds one qualifying individual beginner video and one discovery collection. This is a useful first anchor, not a complete tutorial library.
- **Textile:** materially improved. The Spanish 18-stitch tutorial and Domestika course are individual learning resources; video libraries and guided paths remain collections until their component lessons are opened and assessed.
- **Perfumery:** added two structured training sources. They are education/training, not a validated home recipe. IFRA conformity does not replace cosmetic safety assessment or EU legal compliance.
- **Soap:** now has introductory cold-process and hot-process educational references, alongside the previously curated Poison Control safety guide. These are not approved production recipes. Cold/hot process handling of sodium hydroxide requires a separate high-risk safety dossier and exact supplier SDS.
- **Incense:** coverage now distinguishes craft-process education, a production standard and occupational-health evidence. This distinction matters: a process description does not prove that the resulting smoke is safe for indoor use.
- **Other disciplines:** no additional source is counted in this tranche for wirework, cold porcelain, masks, candles, recycling, resins or mixed decoration. Existing tranche 01 candidates remain in the register; gaps persist.

## Evidence and safety boundaries

1. **No resource was copied or rehosted.** Default rights remain `link_only`; embedding permissions have not been checked.
2. **No tutorial was physically validated by NAIRA.** A curated link is not a tested method, expert approval or commercial clearance.
3. **Perfumery:** IFRA standards are voluntary industry standards and do not replace applicable law or a safety assessment. Confirm intended-use category, current standard amendment, exact fragrance mixture documentation and EU cosmetic obligations before any skin-use product is proposed.
4. **Soap:** do not publish a lye recipe or step-by-step home production guide from these sources alone. Require a competent reviewer, exact chemical SDS, validated formulation calculations, exposure controls and EU cosmetics assessment where applicable.
5. **Incense:** grinding and powder handling can create inhalable dust; burning creates a separate inhalation exposure. Do not frame natural ingredients or traditional methods as proof of safety.
6. **Miniatures and textile:** knife, adhesive, coating, needle and machine hazards require task-specific notes and exact product/machine instructions.

## Remaining Batch 06 work

- Curate at least five individually opened and reviewed tutorials per discipline; do not inflate counts with indexes, playlists or safety articles.
- Prioritise Spanish-language individual tutorials for miniatures, perfumery, incense, masks and recycling.
- Open the Woodland Scenics and Practical Embroidery collection entries and select individual lessons with stable URLs.
- Continue individual tutorial discovery for candles and resins, distinguishing decorative craft use from industrial or marine applications.
- Attach source-level language, creator, format, intended learner, method coverage, rights status and limitations to each record.
- Keep the 60-tutorial minimum target marked open until the individual records actually meet it.

## Verification

- JSON source register parsed before write and IDs checked for uniqueness against the existing register.
- 14 records appended; register total is 76.
- GitHub write completed on `docs/editorial-operating-system-v1`; `main` was not modified.
- This commit confirms the file write only. CI and full repository tests have not yet been verified for this commit.
