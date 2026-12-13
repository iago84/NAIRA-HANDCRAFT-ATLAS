# Cross-discipline Atlas pages Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Publish twelve generated discipline pages from the Atlas's canonical bilingual JSON data.

**Architecture:** A deterministic Python generator reads the design library, project proposals and per-discipline material/tool/technique records, then writes static HTML under `disciplines/<id>/`. The homepage dialog links to each page; CI and Pages both run the generator.

**Tech Stack:** Python 3.12, standard library, JSON Schema, unittest, static HTML/CSS/JavaScript.

**Spec:** `docs/superpowers/specs/2026-12-13-cross-discipline-atlas-pages-design.md`

## Global Constraints

- Do not edit `main`; work on `feat/cross-discipline-content-expansion-v1`.
- No new runtime dependencies.
- All public content is ES/EN.
- Preserve evidence/status/risk labels; never upgrade evidence automatically.
- Escape untrusted HTML and allow only HTTPS source links.
- No physical fabrication or tests are required.

## Review Focus

- Missing records or empty categories must not break generation; test with an empty discipline section.
- Untrusted text containing HTML must render escaped; test with script-like strings.
- Non-HTTPS source links must not become clickable; test javascript/data URLs.
- Design concepts and unbuilt projects must display concept/unbuilt labels; test rendered output.
- All twelve disciplines must receive one output page; test count and paths.

---

### Task 1: Generator tests

**Files:**
- Create: `tests/test_discipline_pages.py`
- Create later: `scripts/build_discipline_pages.py`

- [ ] Write tests for 12 generated pages, bilingual title and sections, escaped text, HTTPS-only sources, concept/unbuilt evidence labels and missing categories.
- [ ] Run tests before implementation and verify the expected import/behaviour failure.

### Task 2: Static page generator

**Files:**
- Create: `scripts/build_discipline_pages.py`

- [ ] Implement `build_pages(root: Path) -> list[Path]`.
- [ ] Generate one page per discipline from JSON data.
- [ ] Keep source links HTTPS-only and escape every data-derived value.
- [ ] Display research/unverified and concept-only labels clearly.

### Task 3: Homepage navigation

**Files:**
- Modify: `assets/js/app.js`

- [ ] Add an ES/EN link to `disciplines/<id>/` inside each discipline dialog.
- [ ] Preserve existing search, filters, language toggle and Pinterest/YouTube links.

### Task 4: CI and Pages integration

**Files:**
- Modify: `.github/workflows/content-validation.yml`
- Modify: `.github/workflows/pages.yml`
- Modify: `tests/test_discipline_pages.py`

- [ ] Run the generator in both workflows.
- [ ] Verify the generator creates all twelve pages and the full test suite remains green.

### Task 5: Documentation and review

**Files:**
- Modify: `README.md`
- Modify: `docs/CRAFT_BATCH_PRODUCTION_STATUS.md`

- [ ] Document the twelve public routes and mark this as a first publication tranche, not full batch completion.
- [ ] Review generated output and CI logs before opening the next merge request.
