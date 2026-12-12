"""Gate and build commercial NAIRA product PDFs from approved Atlas records."""
from pathlib import Path
import argparse
import html
import json

def load_records(root):
    manifest = json.loads((root / "data/manifest.json").read_text(encoding="utf-8"))
    records = {}
    for relative in manifest.get("records", []):
        path = (root / relative).resolve()
        path.relative_to(root.resolve())
        record = json.loads(path.read_text(encoding="utf-8"))
        records[record["id"]] = record
    return records

def check_readiness(root, product_manifest):
    root = Path(root).resolve()
    records = load_records(root)
    issues = []
    policy = product_manifest.get("release_policy", {})
    allowed_status = set(policy.get("required_status", ["approved", "published"]))
    allowed_evidence = set(policy.get("required_evidence_level", ["tested", "expert-reviewed"]))
    required_eligibility = policy.get("required_commercial_eligibility", "eligible")
    for record_id in product_manifest.get("required_record_ids", []):
        record = records.get(record_id)
        if record is None:
            issues.append(f"Missing required record: {record_id}")
            continue
        if record.get("status") not in allowed_status:
            issues.append(f"Record {record_id} is not approved for publication")
        if record.get("evidence_level") not in allowed_evidence:
            issues.append(f"Record {record_id} lacks required tested/expert-reviewed evidence")
        if record.get("commercial_eligibility") != required_eligibility:
            issues.append(f"Record {record_id} is not commercially approved")
        if record.get("risk_level") == "high":
            review = record.get("safety_review", {})
            if review.get("status") != "approved" or not review.get("reviewer"):
                issues.append(f"Record {record_id} lacks approved safety review")
        for source in record.get("sources", []):
            if source.get("rights", {}).get("reuse") == "unknown":
                issues.append(f"Record {record_id} has unknown third-party asset rights")
    rights = product_manifest.get("product_rights_review", {})
    if rights.get("status") != "approved" or not rights.get("reviewer"):
        issues.append("Product rights review is not approved")
    assets = product_manifest.get("original_assets", {})
    if not assets.get("cover") or not assets.get("diagrams") or not assets.get("project_photos"):
        issues.append("Required original cover, diagrams and project photos are incomplete")
    return sorted(set(issues))

def build_product_pdf(root, product_manifest, language="es", output=None):
    root = Path(root).resolve()
    issues = check_readiness(root, product_manifest)
    if issues:
        raise RuntimeError("Commercial release blocked:\n- " + "\n- ".join(issues))
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
    records = load_records(root)
    lang = language if language in ("es", "en") else "es"
    title = product_manifest["title"][lang]
    output = Path(output) if output else root / "products/build" / f'{product_manifest["product_id"]}-{lang}.pdf'
    output.parent.mkdir(parents=True, exist_ok=True)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], fontSize=26, leading=32, spaceAfter=12))
    styles.add(ParagraphStyle(name="RecordTitle", parent=styles["Heading2"], textColor=colors.HexColor("#244237"), spaceBefore=12))
    story = [Spacer(1, 45*mm), Paragraph(html.escape(title), styles["CoverTitle"]),
             Paragraph("NAIRA HANDCRAFT ATLAS · NAIRA STUDIO", styles["Heading2"]),
             Paragraph(f'Version {html.escape(product_manifest.get("version","0.1.0"))}', styles["Normal"]), PageBreak()]
    story.append(Paragraph("Contenido / Contents", styles["Heading1"]))
    for record_id in product_manifest["required_record_ids"]:
        story.append(Paragraph(html.escape(records[record_id]["title"][lang]), styles["Normal"]))
    story.append(PageBreak())
    for record_id in product_manifest["required_record_ids"]:
        record = records[record_id]
        story.append(Paragraph(html.escape(record["title"][lang]), styles["RecordTitle"]))
        summary = record.get("summary", {}).get(lang, "")
        if summary: story.append(Paragraph(html.escape(summary), styles["BodyText"]))
        content = record.get("content", {})
        for step in content.get("steps", []):
            text = step.get(lang, "")
            if text: story.append(Paragraph("• " + html.escape(text), styles["BodyText"]))
        for key, label in (("selection", "Selección / Selection"), ("maintenance", "Mantenimiento / Maintenance"),
                           ("storage", "Almacenamiento / Storage"), ("safety", "Seguridad / Safety")):
            value = content.get(key, {})
            if isinstance(value, dict) and value.get(lang):
                story.append(Paragraph(html.escape(label), styles["Heading4"]))
                story.append(Paragraph(html.escape(value[lang]), styles["BodyText"]))
        for item in content.get("bill_of_materials", []):
            if isinstance(item, dict):
                story.append(Paragraph("• " + html.escape(str(item.get("item", ""))) + ": " +
                                       html.escape(str(item.get("quantity", ""))), styles["BodyText"]))
        for source in record.get("sources", []):
            url = source.get("url", "")
            if isinstance(url, str) and url.startswith("https://"):
                link = f'<link href="{html.escape(url, quote=True)}">{html.escape(source.get("title", url))}</link>'
                story.append(Paragraph(link, styles["BodyText"]))
        story.append(Spacer(1, 4*mm))
    def footer(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 8)
        canvas.drawString(18*mm, 12*mm, "NAIRA STUDIO · " + html.escape(product_manifest["product_id"]))
        canvas.drawRightString(A4[0]-18*mm, 12*mm, str(doc.page))
        canvas.restoreState()
    SimpleDocTemplate(str(output), pagesize=A4, rightMargin=18*mm, leftMargin=18*mm, topMargin=18*mm, bottomMargin=20*mm).build(story, onFirstPage=footer, onLaterPages=footer)
    return output

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default="products/manifests/wirework-beginner-guide.json")
    parser.add_argument("--check-readiness", action="store_true")
    parser.add_argument("--language", choices=["es","en"], default="es")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / args.manifest).read_text(encoding="utf-8"))
    issues = check_readiness(root, manifest)
    if args.check_readiness:
        if issues:
            print("Commercial release blocked (expected until editorial gates pass):")
            print("\n".join(f"- {issue}" for issue in issues))
        else:
            print("Product is ready for PDF generation.")
        return
    if issues:
        raise SystemExit("Commercial release blocked:\n" + "\n".join(f"- {issue}" for issue in issues))
    print(build_product_pdf(root, manifest, args.language))

if __name__ == "__main__":
    main()
