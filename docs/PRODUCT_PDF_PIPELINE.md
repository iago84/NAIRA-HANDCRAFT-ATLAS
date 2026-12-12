# Commercial PDF pipeline

The first product candidate is defined in `products/manifests/wirework-beginner-guide.json`. Its source brief is `products/briefs/wirework-beginner-guide.md`.

The build script uses ReportLab Platypus and refuses to generate a PDF unless:
- every required source record exists;
- each record is approved/published and has tested or expert-reviewed evidence;
- each record is marked commercially eligible;
- high-risk records have an approved safety review;
- no referenced third-party asset has unknown reuse rights;
- product-level rights review is approved;
- original cover art, diagrams and project photographs are supplied.

Run `python scripts/build_product_pdf.py --check-readiness` to see current blockers. This check is expected to report that the first product is not ready yet. A PDF must not be generated or sold by bypassing these gates.
