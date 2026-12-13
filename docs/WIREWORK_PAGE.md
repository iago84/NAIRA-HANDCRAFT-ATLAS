# Wirework encyclopedia page

The public discipline page is generated at build time by `scripts/build_wirework_page.py` from the canonical JSON paths in `data/manifest.json`.

- Public route after GitHub Pages deployment: `/wirework/`.
- Spanish is the default language; the page includes a client-side ES/EN toggle.
- The generator escapes all record text before inserting it into HTML and only emits HTTPS source links.
- The page distinguishes evidence/status labels and preserves links to the original creators.
- The content-validation workflow runs the generator; the Pages workflow generates the page before uploading the site artifact.

Do not edit the generated page by hand. Change the source JSON or the generator, then rebuild.
