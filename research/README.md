# External source research toolkit

This folder defines the source-discovery workflow for public craft tutorials and technical references. It is intentionally a **research assistant**, not a crawler or content mirror.

## Supported workflow
1. Search manually or through the platform's public search UI using the query templates in [search strategies](SEARCH_STRATEGIES.md).
2. Open the source itself; do not treat a Pinterest search page, board, YouTube channel or search snippet as a qualifying tutorial.
3. Copy the public canonical URL and run the metadata extractor:
   ```bash
   python scripts/research/extract_source_metadata.py "https://www.youtube.com/watch?v=VIDEO_ID" --discipline wirework --output research/candidates/wirework-video.json
   ```
4. Review the original page/video manually. Confirm creator, direct technique match, steps, materials/tools, language, date, quality, safety coverage, accessibility and current availability.
5. Verify the canonical URL, inspect platform embedding rules and record rights as link-only unless explicit permission/licence is documented.
6. Validate candidate JSON against schemas/source-candidate.schema.json.
7. Only after human review, manually create/update a canonical record in data/resources/shared-sources.json and relevant technique records. Never auto-import candidates.

## Platform behaviour
- **YouTube:** the extractor uses the public oEmbed metadata endpoint. It does not retrieve transcripts, comments, video streams or thumbnails as local files. If oEmbed fails, inspect the source manually; do not work around restrictions.
- **Pinterest:** public pin pages may expose Open Graph metadata. Boards and search pages are discovery routes, not evidence. If robots.txt disallows access or the page requires login, stop and review manually.
- **Other websites:** public HTML metadata only. Robots directives, access restrictions and timeouts are respected. Binary downloads, PDFs and media are intentionally unsupported by this tool.

## Limits
Metadata extraction does not establish accuracy, safety, rights, quality or permission to reproduce. No automated scraping of protected content, login sessions, CAPTCHA, private endpoints or platform feeds. Use reasonable request frequency and stop if a platform blocks access. Store only metadata and the canonical URL.

See also docs/TUTORIAL_CURATION_POLICY.md, docs/SOURCES_AND_LICENSING.md and AGENTS.md.
