"""Generate one bilingual static knowledge page per Atlas discipline."""
from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any

def esc(value: Any) -> str:
    return html.escape(str(value if value is not None else ""), quote=True)

def pair(value: Any) -> tuple[str, str]:
    if isinstance(value, dict):
        es = value.get("es", "")
        en = value.get("en", es)
        return str(es or ""), str(en or "")
    text = str(value or "")
    return text, text

def dual(value: Any, tag: str = "span", css: str = "") -> str:
    es, en = pair(value)
    return (
        f'<{tag} class="{esc(css)}" data-es="{esc(es)}" data-en="{esc(en)}">'
        f'{esc(es)}</{tag}>'
    )

def safe_sources(sources: Any) -> str:
    links = []
    for source in sources if isinstance(sources, list) else []:
        if not isinstance(source, dict):
            continue
        url = source.get("url", "")
        if not isinstance(url, str) or not url.startswith("https://"):
            continue
        links.append(
            f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer">'
            f'{esc(source.get("title", "Source"))} ↗</a>'
        )
    if not links:
        return ""
    return '<div class="sources"><strong>Fuentes / Sources:</strong> ' + " · ".join(links) + "</div>"

def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))

def load_records(root: Path, kind: str, discipline_id: str) -> list[dict]:
    directory = root / "data" / kind / discipline_id
    if not directory.exists():
        return []
    records = []
    for path in sorted(directory.glob("*.json")):
        try:
            item = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        if isinstance(item, dict) and item.get("record_type") == (
            "technique" if kind == "techniques" else
            "material" if kind == "materials" else
            "tool"
        ):
            records.append(item)
    return records

def record_card(record: dict, fallback_kind: str) -> str:
    title = dual(record.get("title", {}), "h3")
    summary = dual(record.get("summary", {}), "p", "summary")
    content = record.get("content", {}) if isinstance(record.get("content"), dict) else {}
    details = []
    for key, label in (
        ("scope", "Alcance / Scope"),
        ("selection", "Selección / Selection"),
        ("application", "Aplicación / Application"),
        ("maintenance", "Mantenimiento / Maintenance"),
        ("storage", "Almacenamiento / Storage"),
        ("safety", "Seguridad / Safety"),
    ):
        if content.get(key):
            details.append(f'<div class="detail"><b>{label}</b>{dual(content[key], "p")}</div>')
    steps = content.get("steps", [])
    if isinstance(steps, list) and steps:
        lis = []
        for step in steps:
            if isinstance(step, dict):
                lis.append(f"<li>{dual(step)}</li>")
        if lis:
            details.append('<div class="detail"><b>Pasos / Steps</b><ol>' + "".join(lis) + "</ol></div>")
    if not summary and not details:
        summary = '<p class="summary">Ficha en investigación / Research record.</p>'
    meta = (
        '<div class="meta">'
        f'<span>Tipo / Type: {esc(record.get("record_type", fallback_kind))}</span>'
        f'<span>Estado / Status: {esc(record.get("status", "idea"))}</span>'
        f'<span>Evidencia / Evidence: {esc(record.get("evidence_level", "unverified"))}</span>'
        f'<span>Riesgo / Risk: {esc(record.get("risk_level", "unknown"))}</span>'
        '</div>'
    )
    return (
        f'<article class="card" id="{esc(record.get("id", ""))}">'
        f'{title}{summary}{meta}{"".join(details)}'
        f'{safe_sources(record.get("sources", []))}'
        '</article>'
    )

def resource_card(resource: dict) -> str:
    url = resource.get("url", "")
    link = (
        f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer">{esc(resource.get("title", "Open resource"))} ↗</a>'
        if isinstance(url, str) and url.startswith("https://")
        else esc(resource.get("title", "Untitled resource"))
    )
    return (
        f'<article class="card resource" id="{esc(resource.get("id", ""))}">'
        f'<h3>{link}</h3>'
        f'<div class="meta"><span>{esc(resource.get("resource_type", "reference"))}</span>'
        f'<span>{esc(resource.get("language", "unknown"))}</span>'
        f'<span>{esc(resource.get("creator", "Unknown creator"))}</span></div>'
        f'{dual(resource.get("relevance", ""), "p", "summary")}'
        f'<div class="detail"><b>Limitaciones / Limitations</b>{dual(resource.get("limitations", "Not assessed / Sin evaluar"), "p")}</div>'
        '</article>'
    )

def design_card(record: dict) -> str:
    return (
        f'<article class="card concept" id="{esc(record.get("id", ""))}">'
        f'{dual(record.get("title", {}), "h3")}'
        f'<div class="meta"><span>Familia / Family: {esc(record.get("family", ""))}</span>'
        f'<span>Estado / Status: concept</span><span>Evidencia / Evidence: concept_only</span></div>'
        f'{dual(record.get("design_brief", {}), "p", "summary")}'
        f'<p class="notice">Concepto original en desarrollo. No es un patrón terminado ni un diseño aprobado para venta. / '
        'Original concept in development. Not a finished pattern or sale-approved design.</p>'
        '</article>'
    )

def project_card(project: dict) -> str:
    steps = project.get("steps", {}) if isinstance(project.get("steps"), dict) else {}
    step_es = steps.get("es", []) if isinstance(steps.get("es"), list) else []
    step_en = steps.get("en", []) if isinstance(steps.get("en"), list) else []
    step_items = []
    for index in range(max(len(step_es), len(step_en))):
        es = step_es[index] if index < len(step_es) else ""
        en = step_en[index] if index < len(step_en) else es
        step_items.append(
            f'<li><span data-es="{esc(es)}" data-en="{esc(en)}">{esc(es)}</span></li>'
        )
    return (
        f'<article class="card project" id="{esc(project.get("id", ""))}">'
        f'{dual(project.get("title", {}), "h3")}'
        f'<div class="meta"><span>Estado / Status: {esc(project.get("status", "idea"))}</span>'
        f'<span>Evidencia / Evidence: {esc(project.get("evidence_level", "unverified"))}</span>'
        f'<span>Nivel / Level: {esc(project.get("skill_level", "unspecified"))}</span>'
        f'<span>Comercial / Commercial: {esc(project.get("commercial_use", "not_cleared"))}</span></div>'
        f'<div class="detail"><b>Materiales / Materials</b>{dual(project.get("bill_of_materials_candidates", "Pending"), "p")}</div>'
        f'<div class="detail"><b>Herramientas / Tools</b>{dual(project.get("tools", "Pending"), "p")}</div>'
        f'<div class="detail"><b>Coste / Cost</b>{dual(project.get("estimated_cost", "Not priced / Sin precio verificado"), "p")}</div>'
        f'<div class="detail"><b>Dimensiones / Dimensions</b>{dual(project.get("dimensions", "Proposal only / Solo propuesta"), "p")}</div>'
        f'<div class="detail"><b>Seguridad / Safety</b>{dual(project.get("safety_notes", "Review required / Revisión pendiente"), "p")}</div>'
        f'<div class="detail"><b>Finalización / Completion</b>{dual(project.get("completion_check", "Pending"), "p")}</div>'
        + ('<div class="detail"><b>Pasos propuestos / Proposed steps</b><ol>' + "".join(step_items) + '</ol></div>' if step_items else "")
        + '<p class="notice">Proyecto propuesto, no construido ni probado. Los costes y dimensiones son orientativos o pendientes hasta documentar fuentes exactas. / '
        'Proposed project, not built or tested. Costs and dimensions remain indicative or pending exact source evidence.</p>'
        + '</article>'
    )

def section(title: str, cards: list[str], section_id: str = "") -> str:
    body = "".join(cards) if cards else (
        '<p class="empty">Todavía no hay registros en esta sección. / No records in this section yet.</p>'
    )
    return f'<section class="section" id="{esc(section_id)}"><h2>{title}</h2><div class="grid">{body}</div></section>'

def render_page(discipline: dict, materials: list[dict], tools: list[dict],
                techniques: list[dict], designs: list[dict], projects: list[dict],
                resources: list[dict]) -> str:
    discipline_id = str(discipline["id"])
    title = discipline.get("title", [discipline_id, discipline_id])
    title_es = title[0] if isinstance(title, list) and title else discipline_id
    title_en = title[1] if isinstance(title, list) and len(title) > 1 else title_es
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{esc(title_es)} — NAIRA HANDCRAFT ATLAS">
<title>{esc(title_es)} / {esc(title_en)} — NAIRA Atlas</title>
<link rel="stylesheet" href="../../assets/css/styles.css">
<style>
.page-hero{{background:#17251f;color:#f7f3ea;padding:64px max(6%,calc((100% - 1120px)/2));}}
.page-hero h1{{font:500 clamp(36px,5vw,58px)/1.1 'Playfair Display',Georgia,serif;margin:8px 0 16px;}}
.page-hero p{{max-width:780px;color:#d0d7d0;}}
.page-actions{{display:flex;gap:12px;align-items:center;margin-top:24px;flex-wrap:wrap;}}
.page-actions a,.page-actions button{{border:1px solid #718076;padding:10px 14px;color:#fff;background:transparent;cursor:pointer;font:600 11px 'DM Sans',Arial,sans-serif;}}
.page-content{{max-width:1120px;margin:0 auto;padding:32px 24px 80px;}}
.section{{margin:44px 0;}} .section h2{{font:500 30px 'Playfair Display',Georgia,serif;margin:0 0 18px;}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,310px),1fr));gap:16px;}}
.card{{background:#fff;border:1px solid #deded3;padding:22px;border-radius:12px;min-width:0;}}
.card h3{{font:600 20px 'Playfair Display',Georgia,serif;margin:0 0 10px;}}
.summary{{color:#46534a;line-height:1.7;}}
.meta{{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0 16px;}}
.meta span{{background:#f1eee8;color:#48534b;border-radius:99px;padding:4px 8px;font-size:10px;}}
.detail{{border-top:1px solid #eeeae2;padding-top:10px;margin-top:12px;}}
.detail b{{font-size:11px;}} .detail p{{margin:5px 0;color:#46534a;font-size:13px;}}
.detail li{{margin:7px 0;font-size:13px;}}
.sources{{border-top:1px solid #eeeae2;padding-top:12px;margin-top:14px;font-size:11px;}}
.sources a{{text-decoration:underline;margin-right:8px;}}
.notice{{background:#f7f3ea;border-left:3px solid #ca6d43;padding:10px 12px;font-size:11px;color:#5a5a50;}}
.empty{{color:#66736b;font-size:13px;}}
.site-footer{{padding:30px 6%;border-top:1px solid #deded3;}}
@media(max-width:640px){{.page-hero{{padding:44px 22px;}}.page-content{{padding:24px 16px 60px;}}}}
</style>
</head>
<body>
<header class="site-header">
<a class="brand" href="../../"><span class="brand-mark">N</span><span>NAIRA <b>HANDCRAFT ATLAS</b></span></a>
<div class="header-actions"><button id="languageToggle" class="language-toggle">EN</button></div>
</header>
<main>
<section class="page-hero">
<p class="eyebrow">DISCIPLINA / DISCIPLINE · {esc(discipline_id.upper())}</p>
<h1 data-es="{esc(title_es)}" data-en="{esc(title_en)}">{esc(title_es)}</h1>
<p data-es="Biblioteca de materiales, herramientas, técnicas, diseños y proyectos. El estado de cada ficha indica el nivel real de investigación." data-en="A library of materials, tools, techniques, designs and projects. Each record displays its actual research status.">Biblioteca de materiales, herramientas, técnicas, diseños y proyectos. El estado de cada ficha indica el nivel real de investigación.</p>
<div class="page-actions"><a href="../../">← Volver al Atlas / Back to Atlas</a>{'<a href="../../wirework/">Biblioteca de alambrismo / Wirework library ↗</a><a href="../../assets/diagrams/wirework/">Diagramas originales / Original diagrams ↗</a><a href="../../docs/WIREWORK_DEEP_DIVE.md">Dossier técnico / Technical dossier ↗</a>' if discipline_id == "wirework" else ""}</div>
</section>
<div class="page-content">
<p class="notice">Las fichas en estado research/unverified son candidatas de investigación, no instrucciones verificadas. Los diseños son conceptos y los proyectos no están construidos ni probados. / Research/unverified records are research candidates, not verified instructions. Designs are concepts; projects are unbuilt and untested.</p>
{section("Materiales / Materials", [record_card(x, "material") for x in materials], "materials")}
{section("Herramientas / Tools", [record_card(x, "tool") for x in tools], "tools")}
{section("Técnicas / Techniques", [record_card(x, "technique") for x in techniques], "techniques")}
{section("Tutoriales y fuentes / Tutorials and references", [resource_card(x) for x in resources], "resources")}
{section("Diseños originales / Original designs", [design_card(x) for x in designs], "designs")}
{section("Proyectos / Projects", [project_card(x) for x in projects], "projects")}
</div>
</main>
<footer class="site-footer"><p>© 2026 NAIRA STUDIO · OPEN KNOWLEDGE, RESPECTFUL CRAFT</p></footer>
<script>
(()=>{{let lang="es";const btn=document.getElementById("languageToggle");btn.addEventListener("click",()=>{{lang=lang==="es"?"en":"es";document.documentElement.lang=lang;document.querySelectorAll("[data-es][data-en]").forEach(node=>{{node.textContent=node.dataset[lang]||"";}});btn.textContent=lang==="es"?"EN":"ES";}});}})();
</script>
</body></html>"""

def build_pages(root: Path) -> list[Path]:
    root = Path(root)
    library = load_json(root / "data/designs/design-library-v1.json", {})
    project_data = load_json(root / "data/projects/cross-discipline-proposals.json", {})
    resource_data = load_json(root / "data/resources/shared-sources.json", {})
    disciplines = library.get("disciplines", []) if isinstance(library, dict) else []
    design_records = library.get("records", []) if isinstance(library, dict) else []
    project_map = project_data.get("disciplines", {}) if isinstance(project_data, dict) else {}
    resource_records = resource_data.get("records", []) if isinstance(resource_data, dict) else []
    outputs = []
    for discipline in disciplines:
        if not isinstance(discipline, dict) or not discipline.get("id"):
            continue
        discipline_id = str(discipline["id"])
        materials = load_records(root, "materials", discipline_id)
        tools = load_records(root, "tools", discipline_id)
        techniques = load_records(root, "techniques", discipline_id)
        designs = [r for r in design_records if isinstance(r, dict) and r.get("discipline") == discipline_id]
        projects = project_map.get(discipline_id, {}).get("projects", [])
        if not isinstance(projects, list):
            projects = []
        resources = [
            r for r in resource_records
            if isinstance(r, dict) and discipline_id in r.get("discipline_scope", [])
        ]
        html_page = render_page(discipline, materials, tools, techniques, designs, projects, resources)
        destination = root / "disciplines" / discipline_id / "index.html"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(html_page, encoding="utf-8")
        outputs.append(destination)
    return outputs

def main() -> None:
    root = Path(__file__).resolve().parents[1]
    outputs = build_pages(root)
    if len(outputs) != 12:
        raise SystemExit(f"Expected 12 discipline pages; generated {len(outputs)}")
    print(f"Generated {len(outputs)} bilingual discipline pages.")

if __name__ == "__main__":
    main()
