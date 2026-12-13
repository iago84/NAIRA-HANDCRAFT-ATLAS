# Tutorial, video and Pinterest curation policy (Batch 05)

Public accessibility is not permission. Pinterest is a discovery index, not a canonical technical source: trace each pin to the original creator. Unknown origin means inspiration-only, not evidence.

For each candidate record creator/channel, canonical URL, language, date checked, exact topic, resource type, materials/tools and unknown specifications, visible safety controls and omissions, prerequisites, reviewer quality rating and reason, rights status, evidence label, reviewer and review date.

Link-only is the default. Embedding requires checking current platform terms, creator context and permission. Never download or rehost by default.

Reject unclear authorship, copied tutorials, unsafe demonstrations omitting essential controls, AI tutorials presented as real hands-on demonstrations, and untraceable recipes.


## External discovery and metadata extraction

Use `research/README.md` and `research/SEARCH_STRATEGIES.md` for platform-specific discovery. The optional helper `scripts/research/extract_source_metadata.py` extracts metadata only from public pages and YouTube oEmbed, respects robots.txt, rejects non-public URLs and emits candidate-only JSON. It never imports records automatically. Human inspection of the original tutorial, creator attribution, language, steps, safety omissions, link status and rights is mandatory before curation. Pinterest search pages and boards are discovery paths, not qualifying tutorials. See `schemas/source-candidate.schema.json`.
