"""Generate one bilingual static page per Atlas technique record.
Output: disciplines/<discipline>/techniques/<technique-id>/index.html
"""
from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any

DISCIPLINES = {
    "wirework", "cold-porcelain", "masks", "candles", "soap", "perfumery",
    "incense", "recycling", "textile", "resins", "miniatures", "decor",
}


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


def load_techniques(root: Path) -> dict[str, list[dict]]:
    """Return {discipline_id: [technique_records]}."""
    out: dict[str, list[dict]] = {d: [] for d in DISCIPLINES}
    for discipline in DISCIPLINES:
        directory = root / "data" / "techniques" / discipline
        if not directory.exists():
            continue
        for path in sorted(directory.glob("*.json")):
            try:
                item = json.loads(path.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, UnicodeDecodeError):
                continue
            if isinstance(item, dict) and item.get("record_type") == "technique":
                out[discipline].append(item)
    return out


def infer_discipline_id(root: Path, record: dict) -> str | None:
    for discipline in DISCIPLINES:
        if (root / "data" / "techniques" / discipline).exists():
            for path in (root / "data" / "techniques" / discipline).glob("*.json"):
                try:
                    item = json.loads(path.read_text(encoding="utf-8"))
                except (json.JSONDecodeError, UnicodeDecodeError):
                    continue
                if item is record:
                    return discipline
    return None


def render_page(discipline_id: str, technique: dict) -> str:
    title_es, title_en = pair(technique.get("title", {}))
    if not title_es:
        title_es = discipline_id
    if not title_en:
        title_en = title_es

    content = technique.get("content", {}) if isinstance(technique.get("content"), dict) else {}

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

    # procedure_framework as ordered list (dict {es: [...], en: [...]} or list of str/dict)
    framework = content.get("procedure_framework", [])
    if isinstance(framework, dict):
        # Bilingual dict of lists: render both languages per step
        es_steps = framework.get("es", [])
        en_steps = framework.get("en", [])
        if isinstance(es_steps, list) and es_steps:
            lis = []
            for i, step in enumerate(es_steps):
                if not isinstance(step, str) or not step.strip():
                    continue
                en_step = en_steps[i] if i < len(en_steps) and isinstance(en_steps[i], str) else step
                lis.append(f"<li><span data-es=\"{esc(step)}\" data-en=\"{esc(en_step)}\">{esc(step)}</span></li>")
            if lis:
                details.append('<div class="detail"><b>Marco de procedimiento / Procedure framework</b><ol>' + "".join(lis) + "</ol></div>")
    elif isinstance(framework, list) and framework:
        lis = []
        for step in framework:
            if isinstance(step, str) and step.strip():
                lis.append(f"<li>{esc(step)}</li>")
            elif isinstance(step, dict):
                es_step = step.get("es", "") if isinstance(step.get("es"), str) else ""
                if es_step.strip():
                    lis.append(f"<li>{esc(es_step)}</li>")
        if lis:
            details.append('<div class="detail"><b>Marco de procedimiento / Procedure framework</b><ol>' + "".join(lis) + "</ol></div>")

    steps = content.get("steps", [])
    if isinstance(steps, list) and steps:
        lis = []
        for step in steps:
            if isinstance(step, dict):
                lis.append(f"<li>{dual(step)}</li>")
        if lis:
            details.append('<div class="detail"><b>Pasos / Steps</b><ol>' + "".join(lis) + "</ol></div>")

    if not details:
        details.append('<p class="summary">Ficha en investigación / Research record.</p>')

    meta = (
        '<div class="meta">'
        f'<span>Tipo / Type: technique</span>'
        f'<span>Estado / Status: {esc(technique.get("status", "idea"))}</span>'
        f'<span>Evidencia / Evidence: {esc(technique.get("evidence_level", "unverified"))}</span>'
        f'<span>Riesgo / Risk: {esc(technique.get("risk_level", "unknown"))}</span>'
        '</div>'
    )

    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{esc(title_es)} — técnica · NAIRA HANDCRAFT ATLAS">
<title>{esc(title_es)} / {esc(title_en)} — Técnica · NAIRA Atlas</title>
<link rel="stylesheet" href="../../../assets/css/styles.css">
<style>
.page-hero{{background:#17251f;color:#f7f3ea;padding:48px max(6%,calc((100% - 1120px)/2));}}
.page-hero h1{{font:500 clamp(30px,5vw,48px)/1.1 'Playfair Display',Georgia,serif;margin:8px 0 12px;}}
.page-hero p{{max-width:780px;color:#d0d7d0;}}
.page-actions{{display:flex;gap:12px;align-items:center;margin-top:20px;flex-wrap:wrap;}}
.page-actions a{{border:1px solid #718076;padding:8px 12px;color:#fff;background:transparent;cursor:pointer;font:600 11px 'DM Sans',Arial,sans-serif;text-decoration:none;}}
.page-content{{max-width:1120px;margin:0 auto;padding:32px 24px 80px;}}
.section{{margin:44px 0;}} .section h2{{font:500 26px 'Playfair Display',Georgia,serif;margin:0 0 14px;}}
.grid{{display:grid;gap:16px;}}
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
@media(max-width:640px){{.page-hero{{padding:36px 22px;}}.page-content{{padding:24px 16px 60px;}}}}
</style>
</head>
<body>
<header class="site-header">
<a class="brand" href="../../../"><span class="brand-mark">N</span><span>NAIRA <b>HANDCRAFT ATLAS</b></span></a>
<div class="header-actions"><button id="languageToggle" class="language-toggle">EN</button></div>
</header>
<main>
<section class="page-hero">
<p class="eyebrow">TÉCNICA / TECHNIQUE · {esc(discipline_id.upper())}</p>
<h1 data-es="{esc(title_es)}" data-en="{esc(title_en)}">{esc(title_es)}</h1>
<p data-es="Ficha de técnica del Atlas NAIRA. Cada campo indica el nivel real de investigación y evidencia." data-en="NAIRA Atlas technique record. Every field displays its actual research and evidence level.">{esc(technique.get('summary', {}).get('es', 'Ficha de técnica del Atlas NAIRA.'))}</p>
<div class="page-actions"><a href="../../../">← Volver al Atlas / Back to Atlas</a><a href="../../">Volver a {esc(discipline_id)} / Back to {esc(discipline_id)}</a></div>
</section>
<div class="page-content">
<p class="notice">Las fichas en estado research/unverified son candidatas de investigación, no instrucciones verificadas. Los pasos son un marco de procedimiento, no una instrucción validada. / Research/unverified records are research candidates, not verified instructions. Steps are a procedure framework, not a validated instruction.</p>
<section class="section" id="technique-record">
<h2>Ficha de técnica / Technique record</h2>
<div class="grid">{dual(technique.get('title', {}), 'h3')}{''.join(details)}{meta}{safe_sources(technique.get('sources', []))}</div>
</section>
</div>
<footer class="site-footer"><p>© 2026 NAIRA STUDIO · OPEN KNOWLEDGE, RESPECTFUL CRAFT</p></footer>
<script>
(()=>{{let lang="es";const btn=document.getElementById("languageToggle");btn.addEventListener("click",()=>{{lang=lang==="es"?"en":"es";document.documentElement.lang=lang;document.querySelectorAll("[data-es][data-en]").forEach(node=>{{node.textContent=node.dataset[lang]||"";}});btn.textContent=lang==="es"?"EN":"ES";}});}})();
</script>
</body></html>"""


def build_pages(root: Path) -> list[Path]:
    root = Path(root)
    techniques = load_techniques(root)
    outputs = []
    for discipline_id in sorted(techniques):
        for technique in techniques[discipline_id]:
            technique_id = str(technique.get("id", ""))
            destination = root / "disciplines" / discipline_id / "techniques" / technique_id / "index.html"
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(render_page(discipline_id, technique), encoding="utf-8")
            outputs.append(destination)
    return outputs


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    outputs = build_pages(root)
    print(f"Generated {len(outputs)} bilingual technique pages.")
    if not outputs:
        raise SystemExit("No technique records found to build pages from.")


if __name__ == "__main__":
    main()
