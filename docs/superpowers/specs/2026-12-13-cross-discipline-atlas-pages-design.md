# Cross-discipline Atlas pages — design

Date: 2026-12-13

## Intent

Turn the existing twelve-discipline catalogue and structured JSON research into browsable public discipline pages, so the Atlas is more than a landing page plus a single Wirework library. This is the first visible content expansion after PR #1.

## Goals

- Generate one static page for each of the twelve disciplines from canonical repository data.
- Show existing material, tool, technique, design and project records with bilingual labels and explicit evidence/status metadata.
- Preserve the existing homepage visual language and add a direct route from each discipline dialog to its full page.
- Keep pages readable when some content is only a research candidate or concept.
- Generate pages during both validation and GitHub Pages deployment.

## Non-goals

- Do not claim that candidate records are verified, tested, expert-approved or commercially cleared.
- Do not require physical fabrication, prototype photography or purchases.
- Do not copy or rehost third-party tutorials, images or patterns.
- Do not replace the current Wirework page; retain it as the first detailed specialist page.

## Approaches considered

1. **Expand the homepage modal only.** Smallest change, but it does not provide navigable, shareable discipline URLs and quickly becomes unwieldy.
2. **Create twelve hand-maintained HTML pages.** Easy to art-direct initially, but duplicates data and will drift from JSON records.
3. **Generate twelve static pages from canonical JSON.** Chosen: keeps content single-source, supports GitHub Pages, gives every discipline a shareable route and makes status/evidence labels consistent.

## Design

- Add `scripts/build_discipline_pages.py`.
- Read the twelve discipline definitions from `data/designs/design-library-v1.json`; read materials, tools and techniques from `data/{materials,tools,techniques}/<discipline>/*.json`; read projects from `data/projects/cross-discipline-proposals.json`; read designs from the design library.
- Generate `disciplines/<discipline-id>/index.html` with bilingual content, source links, evidence/status/risk labels and explicit concept/unverified disclaimers.
- Add a link from each homepage discipline dialog to its generated page.
- Run the generator in content-validation and Pages build workflows.
- Test all twelve outputs, empty sections, escaping of untrusted content, safe HTTPS links, and correct evidence labels.

## Constraints

- Use Python 3.12 and existing JSON data; no new runtime dependency.
- HTML text and attributes must be escaped.
- Only HTTPS source URLs are clickable.
- The current phase is documentary/virtual only.
