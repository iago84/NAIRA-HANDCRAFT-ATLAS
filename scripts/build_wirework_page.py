"""Generate the public wirework discipline page from canonical JSON records."""
from pathlib import Path
import html
import json

def esc(value):
    return html.escape(str(value or ""), quote=True)

def dual(tag, pair, css=""):
    pair = pair if isinstance(pair, dict) else {}
    es, en = pair.get("es", ""), pair.get("en", "")
    return f'<{tag} class="{esc(css)}" data-es="{esc(es)}" data-en="{esc(en)}">{esc(es)}</{tag}>'

def safe_url(url):
    return url if isinstance(url, str) and url.startswith("https://") else ""

def render_record(record):
    typ = record.get("record_type", "")
    title = dual("h3", record.get("title", {}))
    summary = dual("p", record.get("summary", {}), "summary")
    evidence, status = esc(record.get("evidence_level", "unverified")), esc(record.get("status", "idea"))
    body, content = [], record.get("content", {})
    if typ == "technique":
        steps = content.get("steps", [])
        if steps:
            body.append("<h4>Proceso / Method</h4><ol>")
            for step in steps: body.append(f"<li>{dual('span', step)}</li>")
            body.append("</ol>")
        if content.get("safety"): body.append(dual("p", content["safety"], "safety"))
    elif typ in ("tool", "material"):
        for key, label in (("selection","Selección / Selection"),("maintenance","Mantenimiento / Maintenance"),("storage","Almacenamiento / Storage"),("safety","Seguridad / Safety")):
            if content.get(key): body.append(f"<h4>{label}</h4>{dual('p',content[key])}")
    elif typ == "project":
        if content.get("steps"):
            body.append("<h4>Pasos propuestos / Proposed steps</h4><ol>")
            for step in content["steps"]: body.append(f"<li>{dual('span',step)}</li>")
            body.append("</ol>")
        if content.get("validation_plan"): body.append(dual("p",content["validation_plan"],"notice"))
    elif typ == "resource":
        meta=record.get("resource_metadata",{})
        body.append(f'<p class="meta">{esc(meta.get("creator",""))} · {esc(meta.get("format",""))} · {esc(meta.get("skill_level",""))}</p>')
    links=[]
    for source in record.get("sources",[]):
        url=safe_url(source.get("url"))
        if url: links.append(f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer">{esc(source.get("title","Fuente"))} ↗</a>')
    if links: body.append('<div class="sources"><strong>Fuentes / Sources</strong>'+" · ".join(links)+"</div>")
    return f'<article class="record" id="{esc(record.get("id", ""))}" data-type="{esc(typ)}"><div class="record-meta"><span>{esc(typ)}</span><span>{status} · {evidence}</span></div>{title}{summary}{"".join(body)}</article>'

def build_page(root, output=None):
    root=Path(root).resolve()
    manifest=json.loads((root/"data/manifest.json").read_text(encoding="utf-8"))
    records=[]
    for relative in manifest.get("records",[]):
        path=(root/relative).resolve()
        path.relative_to(root)
        records.append(json.loads(path.read_text(encoding="utf-8")))
    sections=[]
    for typ,es,en in [("technique","Técnicas","Techniques"),("tool","Herramientas","Tools"),("material","Materiales","Materials"),("resource","Tutoriales y recursos","Tutorials and resources"),("project","Proyectos","Projects")]:
        selected=[r for r in records if r.get("record_type")==typ]
        if selected: sections.append(f'<section id="{typ}"><h2 data-es="{esc(es)}" data-en="{esc(en)}">{esc(es)}</h2><div class="grid">{"".join(render_record(r) for r in selected)}</div></section>')
    page="""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="Biblioteca editorial de alambrismo: técnicas, herramientas, materiales y proyectos.">
<title>Alambrismo | NAIRA HANDCRAFT ATLAS</title>
<style>
:root{color-scheme:light;--ink:#17251f;--muted:#66736b;--paper:#f7f6f1;--line:#dfe3dc;--accent:#b17b4b}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.65 system-ui,sans-serif}
header{background:#17251f;color:white;padding:2rem max(5vw,1.25rem)}header a{color:white}main{max-width:1100px;margin:auto;padding:2rem 1.25rem}
.top{display:flex;justify-content:space-between;align-items:center;gap:1rem}.eyebrow,.record-meta,.meta{color:var(--muted);font-size:.82rem;text-transform:uppercase;letter-spacing:.08em}
header .eyebrow{color:#d8c6b0}h1{font:600 clamp(2.2rem,6vw,4.2rem)/1.1 Georgia,serif;margin:.3rem 0 1rem}
h2{font:600 2rem Georgia,serif;margin:2.5rem 0 1rem}h3{font:600 1.35rem Georgia,serif;margin:.5rem 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:1rem}
.record{background:white;border:1px solid var(--line);border-radius:14px;padding:1.2rem;min-width:0}
.record-meta{display:flex;justify-content:space-between;gap:.5rem;font-size:.7rem;overflow-wrap:anywhere}
.summary{color:#445149}.safety{border-left:3px solid var(--accent);padding-left:.8rem}
.notice{background:#f5eee4;padding:.8rem;border-radius:8px}.sources{border-top:1px solid var(--line);padding-top:.7rem;margin-top:1rem;font-size:.88rem}
a{color:#78512f}button{border:1px solid #d5ded5;background:white;color:var(--ink);border-radius:999px;padding:.55rem .9rem;cursor:pointer}
footer{padding:2rem 1.25rem;text-align:center;color:var(--muted);font-size:.85rem}
@media(max-width:600px){.top{align-items:flex-start;flex-direction:column}}
</style></head><body>
<header><div class="top"><div><p class="eyebrow">NAIRA HANDCRAFT ATLAS · DISCIPLINA 01</p>
<h1 data-es="Alambrismo y bisutería" data-en="Wirework & jewellery">Alambrismo y bisutería</h1>
<p data-es="Una biblioteca en construcción: técnicas, herramientas, materiales, tutoriales y proyectos." data-en="A growing library: techniques, tools, materials, tutorials and projects.">Una biblioteca en construcción: técnicas, herramientas, materiales, tutoriales y proyectos.</p></div>
<button id="langToggle" type="button" aria-label="Change language">EN</button></div></header>
<main><p data-es="Estado editorial: los contenidos marcados como investigados no han sido probados físicamente por NAIRA. Consulta siempre las fuentes originales y las instrucciones del fabricante." data-en="Editorial status: researched content has not been physically tested by NAIRA. Always consult original sources and manufacturer instructions.">Estado editorial: los contenidos marcados como investigados no han sido probados físicamente por NAIRA. Consulta siempre las fuentes originales y las instrucciones del fabricante.</p>
<nav><a href="#technique">Técnicas</a> · <a href="#tool">Herramientas</a> · <a href="#material">Materiales</a> · <a href="#resource">Recursos</a> · <a href="#project">Proyectos</a> · <a href="../assets/diagrams/wirework/">Diagramas originales / Original diagrams ↗</a> · <a href="../docs/WIREWORK_DEEP_DIVE.md">Dossier técnico / Technical dossier ↗</a></nav>
"""+"".join(sections)+"""
</main><footer>NAIRA STUDIO · Knowledge first, craft with care.</footer>
<script>
let lang="es";document.getElementById("langToggle").addEventListener("click",()=>{lang=lang==="es"?"en":"es";document.documentElement.lang=lang;document.querySelectorAll("[data-es][data-en]").forEach(node=>{node.textContent=node.dataset[lang]});document.getElementById("langToggle").textContent=lang==="es"?"EN":"ES";});
</script></body></html>"""
    output=Path(output) if output else root/"wirework/index.html"
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(page,encoding="utf-8")
    return output

if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    result=build_page(root)
    print(f"Generated {result.relative_to(root)}")
