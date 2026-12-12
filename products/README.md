# NAIRA CONTENT PLATFORM — product source packages

Product manifests define the Atlas records required for each digital product, language editions, original assets and release gates.

The wirework beginner guide is a product concept. Its manifest deliberately contains future record IDs and pending rights/assets approvals. The PDF builder must refuse commercial generation until every required record is present, approved, evidence-qualified and commercially eligible.

Run a readiness check with:

```bash
python scripts/build_product_pdf.py --check-readiness
```

Generate an edition only after all gates pass:

```bash
python scripts/build_product_pdf.py --language es
python scripts/build_product_pdf.py --language en
```

Generated files go to `products/build/` and are not committed by default.
