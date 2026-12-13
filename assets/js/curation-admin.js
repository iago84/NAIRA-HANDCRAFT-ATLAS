(() => {
"use strict";
const REGISTRY_URL="data/curation-registry.json";
const SOURCES_URL="data/resources/shared-sources.json";
let registry=null, sourcesByDiscipline={};
const el=id=>document.getElementById(id);
const DISCIPLINES=["wirework","cold-porcelain","masks","candles","soap","perfumery","incense","recycling","textile","resins","miniatures","decor"];
const DISCIPLINE_LABELS={es:{wirework:"Alambrismo", "cold-porcelain":"Porcelana fría",masks:"Máscaras",candles:"Velas",soap:"Jabonería",perfumery:"Perfumería",incense:"Incienso",recycling:"Reciclaje",textile:"Textil",resins:"Resinas",miniatures:"Miniaturas",decor:"Decoración"},en:{wirework:"Wirework", "cold-porcelain":"Cold porcelain",masks:"Masks",candles:"Candles",soap:"Soap",perfumery:"Perfumery",incense:"Incense",recycling:"Recycling",textile:"Textile",resins:"Resins",miniatures:"Miniatures",decor:"Decor"}};
const highRisk=new Set(["candles","soap","perfumery","incense","resins"]);

async function load(){
 try{
  const reg=await fetch(REGISTRY_URL).then(r=>r.json());
  registry=reg;
  const src=await fetch(SOURCES_URL).then(r=>r.json());
  for(const rec of src.records||[]){
   for(const d of rec.discipline_scope||[]){ if(!sourcesByDiscipline[d])sourcesByDiscipline[d]=[]; sourcesByDiscipline[d].push(rec); }
  }
  render();
 }catch(e){ el("disciplinesContainer").innerHTML=`<p style="color:#8a4b4b">No se pudo cargar el registro de curación: ${e.message}</p>`; }
}

function statusPill(status){
 const map={open:{label:"Abierto",cls:"status-open"},blocked:{label:"Bloqueado",cls:"status-blocked"},passed:{label":"Aprobado",cls:"status-passed"}};
 const m=map[status]||map.open;
 return `<span class="status-pill ${m.cls}">${m.label}</span>`;
}

function render(){
 const container=el("disciplinesContainer"); container.innerHTML="";
 for(const d of registry.disciplines){
  const pct=Math.round((d.tutorials_curated/d.tutorial_target)*100);
  const isHighRisk=highRisk.has(d.discipline);
  const label=DISCIPLINE_LABELS.es[d.discipline]||d.discipline;
  const card=document.createElement("article"); card.className="discipline-card";
  card.innerHTML=`
   <div class="discipline-header">
    <div><div class="discipline-title">${label} <span style="font-weight:500;font-size:11px;color:var(--muted);margin-left:8px">${isHighRisk?"(alto riesgo)":""}</span></div><div class="discipline-meta">${statusPill(d.gate_status)} · ${d.tutorials_curated}/${d.tutorial_target} tutoriales</div></div>
    <div class="progress-bar"><div class="progress-fill" style="width:${pct}%"></div></div>
   </div>
   <div class="tutorial-list">
    ${d.tutorials.length? d.tutorials.map(t=>`<div class="tutorial-row"><div><b>${t.resource_id}</b><div style="font-size:10px;color:var(--muted)">${t.curator_name} · ${t.curated_at}</div></div><div style="font-size:11px">${t.reviewer_note}</div><div><span class="status-pill ${t.review_status==="approved"?"status-passed":t.review_status==="rejected"?"status-blocked":"status-open"}">${t.review_status}</span></div><div>${t.meets_curation_standard?"Estándar OK":"Estándar pendiente"}</div><div>${t.rights_verified?"Derechos OK":"Derechos pendiente"}</div></div>`).join(""):`<div class="tutorial-row empty">No hay tutoriales curados aún. Haga clic en "Añadir curación" para comenzar.</div>`}
   </div>
   <div style="padding:12px 20px 16px;display:flex;gap:10px;flex-wrap:wrap">
    <button class="btn btn-primary" onclick="openCurationDialog('${d.discipline}')">Añadir curación</button>
    <button class="btn" onclick="openGateDialog('${d.discipline}')">Gates</button>
    ${isHighRisk?'<span class="note" style="margin-left:auto">Alto riesgo: requiere SDS/TDS y experto antes de aprobar</span>':""}
   </div>
   <div class="gate-section" style="padding:0 20px 16px;font-size:11px">
    <div style="display:flex;gap:16px;color:var(--muted)">
     <div><b>SDS/TDS:</b> ${d.sds_tds_review.status} ${d.sds_tds_review.gate_passed?"✓":""}</div>
     <div><b>Experto:</b> ${d.expert_review.status} ${d.expert_review.gate_passed?"✓":""}</div>
     <div><b>Derechos:</b> ${d.rights_review.status} ${d.rights_review.gate_passed?"✓":""}</div>
     <div><b>Accesibilidad:</b> ${d.accessibility_review.status} ${d.accessibility_review.gate_passed?"✓":""}</div>
    </div>
    <div style="margin-top:6px;font-style:italic;color:var(--muted)">${d.notes||"Sin notas"}</div>
   </div>
  `;
  container.appendChild(card);
 }
}

function openCurationDialog(discipline){
 const d=registry.disciplines.find(x=>x.discipline===discipline);
 el("fieldDiscipline").value=discipline;
 el("dialogTitle").textContent=`Curar tutorial — ${discipline}`;
 el("fieldResourceId").value="";
 el("fieldResourceIdDisplay").value="";
 el("fieldCuratorName").value=registry.curator||"";
 el("fieldCuratedAt").value=new Date().toISOString().slice(0,10);
 el("fieldReviewStatus").value="pending";
 el("fieldMeetsStandard").checked=false;
 el("fieldRightsVerified").checked=false;
 el("fieldEmbedding").value="not_checked";
 el("fieldReviewerNote").value="";
 el("overlay").style.display="flex";
 el("curationDialog").style.display="block";
 const resources=sourcesByDiscipline[discipline]||[];
 const opts=resources.map(r=>`<option value="${r.id}">${r.title} (${r.creator})</option>`).join("");
 const idSelect=`<label>Seleccionar recurso existente</label><select id="fieldExistingResource" style="width:100%;padding:8px 10px;border:1px solid var(--line);background:#fff;border-radius:4px;margin-bottom:10px"><option value="">— crear nuevo —</option>${opts}</select>`;
 const container=el("fieldResourceIdDisplay").parentElement;
 container.innerHTML=idSelect+"<label>O ID de recurso nuevo</label><input type='text' id='fieldNewResourceId' placeholder='ej. resource-beadaholique-simple-loop'>";
 el("fieldExistingResource").onchange=()=>{ const v=el("fieldExistingResource").value; el("fieldNewResourceId").value=v; el("fieldResourceId").value=v; };
 el("fieldNewResourceId").oninput=()=>{ el("fieldResourceId").value=el("fieldNewResourceId").value; };
 el("curationDialog").onsubmit=handleCurationSubmit;
}

function handleCurationSubmit(e){
 e.preventDefault();
 const discipline=el("fieldDiscipline").value;
 const resourceId=el("fieldResourceId").value.trim();
 if(!resourceId){ alert("Especifique un ID de recurso"); return; }
 const note=el("fieldReviewerNote").value.trim(); if(note.length<10){ alert("La nota del revisor debe tener al menos 10 caracteres"); return; }
 const entry={resource_id:resourceId,curator_name:el("fieldCuratorName").value,curated_at:el("fieldCuratedAt").value,review_status:el("fieldReviewStatus").value,meets_curation_standard:el("fieldMeetsStandard").checked,rights_verified:el("fieldRightsVerified").checked,embedding_permission:el("fieldEmbedding").value,reviewer_note:note};
 const d=registry.disciplines.find(x=>x.discipline===discipline);
 const existing=d.tutorials.findIndex(t=>t.resource_id===resourceId);
 if(existing>=0)d.tutorials[existing]=entry; else d.tutorials.push(entry);
 d.tutorials_curated=d.tutorials.filter(t=>t.meets_curation_standard).length;
 if(d.tutorials_curated>=d.tutorial_target && d.sds_tds_review.gate_passed && d.expert_review.gate_passed && d.rights_review.gate_passed && d.accessibility_review.gate_passed)d.gate_status="passed"; else d.gate_status="blocked";
 closeDialog(); render();
}

function openGateDialog(discipline){
 const d=registry.disciplines.find(x=>x.discipline===discipline);
 el("overlay").style.display="flex";
 const content=`
 <div class="dialog-header"><h2 class="dialog-title">Gates — ${discipline}</h2><button class="dialog-close" onclick="closeGateDialog()">×</button></div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">
  <div class="form-field"><label>SDS/TDS — estado</label><select id="gSdsStatus"><option value="not_started">No iniciado</option><option value="in_progress">En progreso</option><option value="passed">Aprobado</option><option value="failed">Rechazado</option><option value="not_applicable">No aplica</option></select></div>
  <div class="form-field"><label>SDS/TDS — revisor</label><input type="text" id="gSdsReviewer"></div>
  <div class="form-field"><label>SDS/TDS — fecha</label><input type="date" id="gSdsDate"></div>
  <div class="form-field"><label>SDS/TDS — SKUs de producto (separados por coma)</label><input type="text" id="gSdsSkus" placeholder="ej. WCR0089, NC-CER-017-001KG"></div>
  <div class="form-field"><label>SDS/TDS — documentos encontrados (separados por coma)</label><input type="text" id="gSdsDocs" placeholder="ej. TDS rev. 04/08/2023"></div>
  <div class="checkbox-row"><input type="checkbox" id="gSdsPassed"><label for="gSdsPassed">Gate SDS/TDS aprobado</label></div>
  <div class="form-field"><label>Experto — estado</label><select id="gExpertStatus"><option value="not_requested">No solicitado</option><option value="pending">Pendiente</option><option value="completed">Completado</option><option value="rejected">Rechazado</option></select></div>
  <div class="form-field"><label>Experto — revisor (nombre)</label><input type="text" id="gExpertReviewer"></div>
  <div class="form-field"><label>Experto — alcance</label><input type="text" id="gExpertScope"></div>
  <div class="form-field"><label>Experto — fecha</label><input type="date" id="gExpertDate"></div>
  <div class="checkbox-row"><input type="checkbox" id="gExpertPassed"><label for="gExpertPassed">Gate de experto aprobado</label></div>
  <div class="form-field"><label>Derechos — estado</label><select id="gRightsStatus"><option value="not_started">No iniciado</option><option value="in_progress">En progreso</option><option value="passed">Aprobado</option><option value="failed">Rechazado</option></select></div>
  <div class="form-field"><label>Derechos — revisor</label><input type="text" id="gRightsReviewer"></div>
  <div class="form-field"><label>Derechos — fecha</label><input type="date" id="gRightsDate"></div>
  <div class="form-field"><label>Derechos — activos liberados (separados por coma)</label><input type="text" id="gRightsAssets" placeholder="ej. wire-plate.svg, finishing.svg"></div>
  <div class="checkbox-row"><input type="checkbox" id="gRightsPassed"><label for="gRightsPassed">Gate de derechos aprobado</label></div>
  <div class="form-field"><label>Accesibilidad — estado</label><select id="gA11yStatus"><option value="not_started">No iniciado</option><option value="in_progress">En progreso</option><option value="passed">Aprobado</option><option value="failed">Rechazado</option></select></div>
  <div class="form-field"><label>Accesibilidad — revisor</label><input type="text" id="gA11yReviewer"></div>
  <div class="form-field"><label>Accesibilidad — fecha</label><input type="date" id="gA11yDate"></div>
  <div class="form-field"><label>Accesibilidad — nivel WCAG</label><select id="gA11yLevel"><option value="not_assessed">No evaluado</option><option value="A">A</option><option value="AA">AA</option><option value="AAA">AAA</option></select></div>
  <div class="checkbox-row"><input type="checkbox" id="gA11yPassed"><label for="gA11yPassed">Gate de accesibilidad aprobado</label></div>
 </div>
 <div style="margin-top:18px"><label style="font:600 10px var(--sans);text-transform:uppercase;letter-spacing:.1em;color:var(--muted);display:block;margin-bottom:6px">Notas</label><textarea id="gNotes" style="width:100%;padding:8px 10px;border:1px solid var(--line);background:#fff;border-radius:4px;font:12px var(--sans)"></textarea></div>
 <div class="form-actions" style="margin-top:16px"><button type="button" class="btn" onclick="closeGateDialog()">Cancelar</button><button type="button" class="btn btn-primary" onclick="saveGates('${discipline}')">Guardar gates</button></div>
 `;
 const dlg=document.createElement("div"); dlg.className="dialog"; dlg.id="gateDialog"; dlg.innerHTML=content; document.body.appendChild(dlg); dlg.style.display="block";
 // populate
 el("gSdsStatus").value=d.sds_tds_review.status; el("gSdsReviewer").value=d.sds_tds_review.reviewer||""; el("gSdsDate").value=d.sds_tds_review.reviewed_at||""; el("gSdsSkus").value=d.sds_tds_review.product_skus.join(", "); el("gSdsDocs").value=d.sds_tds_review.documents_found.join(", "); el("gSdsPassed").checked=d.sds_tds_review.gate_passed;
 el("gExpertStatus").value=d.expert_review.status; el("gExpertReviewer").value=d.expert_review.reviewer||""; el("gExpertScope").value=d.expert_review.review_scope||""; el("gExpertDate").value=d.expert_review.reviewed_at||""; el("gExpertPassed").checked=d.expert_review.gate_passed;
 el("gRightsStatus").value=d.rights_review.status; el("gRightsReviewer").value=d.rights_review.reviewer||""; el("gRightsDate").value=d.rights_review.reviewed_at||""; el("gRightsAssets").value=d.rights_review.assets_cleared.join(", "); el("gRightsPassed").checked=d.rights_review.gate_passed;
 el("gA11yStatus").value=d.accessibility_review.status; el("gA11yReviewer").value=d.accessibility_review.reviewer||""; el("gA11yDate").value=d.accessibility_review.reviewed_at||""; el("gA11yLevel").value=d.accessibility_review.wcag_level; el("gA11yPassed").checked=d.accessibility_review.gate_passed;
 el("gNotes").value=d.notes||"";
}

function closeGateDialog(){ const d=el("gateDialog"); if(d){ d.remove(); } el("overlay").style.display="none"; }

function saveGates(discipline){
 const d=registry.disciplines.find(x=>x.discipline===discipline);
 const skus=el("gSdsSkus").value.split(",").map(s=>s.trim()).filter(Boolean);
 const docs=el("gSdsDocs").value.split(",").map(s=>s.trim()).filter(Boolean);
 const assets=el("gRightsAssets").value.split(",").map(s=>s.trim()).filter(Boolean);
 d.sds_tds_review={status:el("gSdsStatus").value,reviewer:el("gSdsReviewer").value,reviewed_at:el("gSdsDate").value,product_skus:skus,documents_found:docs,gate_passed:el("gSdsPassed").checked};
 d.expert_review={status:el("gExpertStatus").value,reviewer:el("gExpertReviewer").value,review_scope:el("gExpertScope").value,reviewed_at:el("gExpertDate").value,gate_passed:el("gExpertPassed").checked};
 d.rights_review={status:el("gRightsStatus").value,reviewer:el("gRightsReviewer").value,reviewed_at:el("gRightsDate").value,assets_cleared:assets,gate_passed:el("gRightsPassed").checked};
 d.accessibility_review={status:el("gA11yStatus").value,reviewer:el("gA11yReviewer").value,reviewed_at:el("gA11yDate").value,wcag_level:el("gA11yLevel").value,gate_passed:el("gA11yPassed").checked};
 d.notes=el("gNotes").value;
 d.gate_status=(d.tutorials_curated>=d.tutorial_target && d.sds_tds_review.gate_passed && d.expert_review.gate_passed && d.rights_review.gate_passed && d.accessibility_review.gate_passed)?"passed":"blocked";
 closeGateDialog(); render();
}

function closeDialog(){ el("overlay").style.display="none"; el("curationDialog").style.display="none"; }

function exportRegistry(){
 registry.generated_at=new Date().toISOString().slice(0,10);
 const blob=new Blob([JSON.stringify(registry,null,2)],{type:"application/json"});
 const url=URL.createObjectURL(blob); const a=document.createElement("a"); a.href=url; a.download="curation-registry.json"; a.click(); URL.revokeObjectURL(url);
}

el("dialogClose").onclick=closeDialog; el("curationDialog").onclick=e=>{ if(e.target===el("curationDialog"))closeDialog(); };
load();
})();
