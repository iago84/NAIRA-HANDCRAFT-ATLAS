# Implementation plan — Atlas encyclopedia and external-agent handoff
Date: 2026-12-13

1. **Baseline and guardrails**
   - Preserve PR #5 homepage tutorial library.
   - Add this design and implementation plan.
   - Keep all canonical data and generated artifacts clearly separated.

2. **Wirework deep dive**
   - Document material families, gauge terminology, temper, tool selection, surface finishing, quality inspection and staged learning path.
   - Map existing technique/tool/material/project records; add original explanatory SVG plates.
   - Prepare a bilingual manuscript with drills and worksheets; do not generate or release a PDF while blocked.

3. **Navigation and performance**
   - Generate a compact search index from canonical JSON records.
   - Add global search across disciplines, techniques, tools, materials, projects, designs and sources.
   - Add related-record links and source routes where identifiers are resolvable.
   - Improve metadata, keyboard accessibility, responsive layout and PWA offline cache.

4. **Research/extraction toolkit**
   - Add search strategy templates for Pinterest, YouTube, manufacturers, standards and educational sites.
   - Add a safe metadata extractor: YouTube oEmbed, public HTML metadata, robots.txt check, timeouts, size caps and candidate-only output.
   - Add schema and tests; never bypass access controls or auto-publish extracted records.

5. **TRAE/KILO handoff**
   - Add shared agent operating guide and separate TRAE/KILO prompts.
   - Add task queue, commands, architecture map, validation and merge discipline.

6. **Documentation and CI**
   - Update README, roadmap, status, editorial and PWA docs.
   - Run existing tests, new tests, content validation, search-index build, Wirework build, 12-page build and PDF readiness check.
   - Ensure GitHub Pages builds the index before upload.

7. **Integration**
   - Review exact PR diff and current head.
   - Merge PR #5 to main only after CI passes; verify main head and Pages deployment state.
