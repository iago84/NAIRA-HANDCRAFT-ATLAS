# Content validation pipeline

The GitHub Actions workflow `.github/workflows/content-validation.yml` runs on pull requests targeting `main`, pushes to `main` and manual dispatch.

It installs the development dependency from `requirements-dev.txt`, runs the unittest suite and validates every structured JSON content record against `schemas/content-record.schema.json`.

The validator checks required fields, bilingual titles, identifiers, dates, source metadata, rights state, high-risk publication approval and duplicate IDs. It skips `data/manifest.json`, which is an index rather than a content record.

CI is a mechanical quality gate. It cannot certify factual accuracy, practical repeatability, safety compliance or copyright permission. Those remain editorial review responsibilities.
