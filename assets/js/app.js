(() => {
"use strict";
const dict={
es:{
navExplore:"Explorar",navMethod:"Método",navSearch:"Buscar",navResources:"Tutoriales",navTutorials:"Tutoriales y referencias",
eyebrow:"Una biblioteca viva para creadores",heroTitle:'Aprende el oficio.<br><em>Crea lo extraordinario.</em>',
heroLead:"Un atlas abierto de técnicas artesanales, materiales, herramientas, ideas y conocimiento compartido. De la primera prueba a la pieza terminada.",
exploreButton:"Explorar técnicas ↗",howButton:"Cómo funciona ↓",heroNote:"Conocimiento abierto · Inspiración responsable · Oficio real",
introStrip:"No es solo una colección de ideas. Es una biblioteca práctica para aprender, experimentar y desarrollar proyectos propios.",
exploreEyebrow:"El atlas",exploreTitle:"Explora por disciplinas",
exploreDescription:"Doce universos creativos para consultar técnicas, materiales, herramientas, proyectos y recursos seleccionados.",
searchPlaceholder:"Buscar técnica, material o proyecto…",allLevels:"Todos los niveles",beginner:"Principiante",intermediate:"Intermedio",advanced:"Avanzado",
emptyState:"No encontramos resultados. Prueba con otra búsqueda.",
methodEyebrow:"Del conocimiento a la creación",methodTitle:'Aprender haciendo.<br><em>Documentar para compartir.</em>',
methodText:"Cada ficha está pensada como una pequeña guía de taller: qué necesitas, cómo se hace, qué puede salir mal, cómo mejorar y dónde seguir aprendiendo.",
stepOne:"Comprende la técnica y sus materiales.",stepTwo:"Sigue el proceso y practica con un proyecto.",stepThree:"Consulta fuentes, vídeos y variaciones.",
resourcesEyebrow:"Biblioteca de aprendizaje",resourcesTitle:"Tutoriales, vídeos y referencias",
resourcesDescription:"Recursos seleccionados del registro editorial del Atlas. Filtra por disciplina, idioma y tipo; cada enlace conserva su autoría y sus límites de uso.",
tutorialSearch:"Buscar tutorial, autor o tema…",allDisciplines:"Todas las disciplinas",allTypes:"Todos los tipos",allLanguages:"Todos los idiomas",
tutorialCount:"recursos",openResource:"Abrir fuente original ↗",resourceLimit:"Nota editorial",resourceType:"Tipo",resourceLanguage:"Idioma",resourceCreator:"Autor / entidad",
noTutorials:"No hay recursos que coincidan con estos filtros.",linkOnly:"Enlace externo · uso y reproducción sujetos a derechos",
pinterestText:"Inspiración visual y tableros de referencia",youtubeText:"Buscar vídeos y demostraciones",rightsTitle:"Fuentes y derechos",rightsText:"Cómo seleccionar, citar e incrustar recursos",
quote:"“Las manos descubren lo que la imaginación todavía no sabe nombrar.”",footerText:"Hecho para aprender, crear y compartir con respeto.",
levels:{beginner:"Principiante",intermediate:"Intermedio",advanced:"Avanzado"},
disciplines:{wirework:"Alambrismo", "cold-porcelain":"Porcelana fría",masks:"Máscaras",candles:"Velas",soap:"Jabonería",perfumery:"Perfumería",incense:"Incienso",recycling:"Reciclaje creativo",textile:"Textil",resins:"Resinas",miniatures:"Miniaturas",decor:"Decoración"},
types:{tutorial:"Tutorial",video_tutorial:"Tutorial en vídeo",video:"Vídeo",tutorial_collection:"Colección de tutoriales",tutorial_guide:"Guía práctica",manufacturer_tutorial:"Tutorial del fabricante",manufacturer_tutorial_index:"Índice de tutoriales",course:"Curso",training:"Formación",project_tutorial:"Proyecto paso a paso",community_project_tutorial:"Proyecto comunitario",educational_tutorial:"Recurso didáctico",technical_tutorial:"Tutorial técnico",manufacturer_process_overview:"Proceso del fabricante",product_instructions:"Instrucciones de producto",manual:"Manual",article:"Artículo",educational_article:"Artículo educativo",research_article:"Artículo de investigación",safety_guide:"Guía de seguridad",testing_protocol:"Protocolo de pruebas",testing_and_standards_reference:"Normas y pruebas",standard:"Norma / referencia",sds:"Ficha de seguridad",manufacturer:"Documentación del fabricante",educational_resource:"Recurso educativo",other:"Referencia"}
},
en:{
navExplore:"Explore",navMethod:"Our method",navSearch:"Search",navResources:"Tutorials",navTutorials:"Tutorials & references",
eyebrow:"A living library for makers",heroTitle:'Learn the craft.<br><em>Create the extraordinary.</em>',
heroLead:"An open atlas of craft techniques, materials, tools, ideas and shared knowledge. From the first experiment to the finished piece.",
exploreButton:"Explore techniques ↗",howButton:"How it works ↓",heroNote:"Open knowledge · Responsible inspiration · Real craft",
introStrip:"More than a collection of ideas: a practical library to learn, experiment and develop your own projects.",
exploreEyebrow:"The atlas",exploreTitle:"Explore by discipline",
exploreDescription:"Twelve creative worlds for techniques, materials, tools, projects and carefully selected learning resources.",
searchPlaceholder:"Search a technique, material or project…",allLevels:"All levels",beginner:"Beginner",intermediate:"Intermediate",advanced:"Advanced",
emptyState:"No results found. Try another search.",
methodEyebrow:"From knowledge to making",methodTitle:'Learn by doing.<br><em>Document to share.</em>',
methodText:"Every entry is designed as a small workshop guide: what you need, how it is done, what can go wrong, how to improve and where to learn more.",
stepOne:"Understand the technique and its materials.",stepTwo:"Follow the process and practise with a project.",stepThree:"Explore sources, videos and variations.",
resourcesEyebrow:"Learning library",resourcesTitle:"Tutorials, videos and references",
resourcesDescription:"Resources curated in the Atlas editorial register. Filter by discipline, language and type; every link retains its attribution and usage limitations.",
tutorialSearch:"Search tutorial, creator or topic…",allDisciplines:"All disciplines",allTypes:"All types",allLanguages:"All languages",
tutorialCount:"resources",openResource:"Open original source ↗",resourceLimit:"Editorial note",resourceType:"Type",resourceLanguage:"Language",resourceCreator:"Creator / publisher",
noTutorials:"No resources match these filters.",linkOnly:"External link · use and reproduction subject to rights",
pinterestText:"Visual inspiration and reference boards",youtubeText:"Find videos and demonstrations",rightsTitle:"Sources & rights",rightsText:"How to select, cite and embed resources",
quote:"“Hands discover what imagination has not yet learned to name.”",footerText:"Made for learning, creating and sharing with respect.",
levels:{beginner:"Beginner",intermediate:"Intermediate",advanced:"Advanced"},
disciplines:{wirework:"Wirework", "cold-porcelain":"Cold porcelain",masks:"Masks",candles:"Candles",soap:"Soap making",perfumery:"Perfumery",incense:"Incense",recycling:"Creative recycling",textile:"Textiles",resins:"Resins",miniatures:"Miniatures",decor:"Decor"},
types:{tutorial:"Tutorial",video_tutorial:"Video tutorial",video:"Video",tutorial_collection:"Tutorial collection",tutorial_guide:"Practical guide",manufacturer_tutorial:"Manufacturer tutorial",manufacturer_tutorial_index:"Tutorial index",course:"Course",training:"Training",project_tutorial:"Step-by-step project",community_project_tutorial:"Community project",educational_tutorial:"Learning resource",technical_tutorial:"Technical tutorial",manufacturer_process_overview:"Manufacturer process overview",product_instructions:"Product instructions",manual:"Manual",article:"Article",educational_article:"Educational article",research_article:"Research article",safety_guide:"Safety guide",testing_protocol:"Testing protocol",testing_and_standards_reference:"Standards & testing",standard:"Standard / reference",sds:"Safety data sheet",manufacturer:"Manufacturer documentation",educational_resource:"Educational resource",other:"Reference"}
}
};

dict.es.globalSearchTitle="Busca en todo el Atlas"; dict.es.discoveryEyebrow="Explora y documenta"; dict.es.discoveryTitle="Descubrir fuentes"; dict.es.discoveryDescription="Encuentra inspiración en plataformas públicas y consulta las reglas de curación, derechos y documentación del Atlas.";
dict.es.globalSearchDescription="Encuentra técnicas, herramientas, materiales, proyectos, diseños y fuentes en las doce disciplinas.";
dict.es.globalSearchPlaceholder="Buscar en todo el Atlas…";
dict.es.allRecordTypes="Todos los contenidos";
dict.es.noGlobalResults="No hay resultados para esta búsqueda.";
dict.es.searchHint="Escribe al menos dos caracteres.";
dict.es.searchResults="resultados";
dict.es.sourceLink="Fuente original ↗";
dict.es.types.design="Diseño";
dict.es.types.discipline="Disciplina";
dict.es.types.technique="Técnica";
dict.es.types.tool="Herramienta";
dict.es.types.material="Material";
dict.es.types.project="Proyecto";
dict.es.types.resource="Recurso";
dict.en.globalSearchTitle="Search the whole Atlas"; dict.en.discoveryEyebrow="Discover and document"; dict.en.discoveryTitle="Discover sources"; dict.en.discoveryDescription="Find inspiration on public platforms and review the Atlas curation, rights and documentation rules.";
dict.en.globalSearchDescription="Find techniques, tools, materials, projects, designs and sources across all twelve disciplines.";
dict.en.globalSearchPlaceholder="Search the whole Atlas…";
dict.en.allRecordTypes="All content types";
dict.en.noGlobalResults="No results for this search.";
dict.en.searchHint="Enter at least two characters.";
dict.en.searchResults="results";
dict.en.sourceLink="Original source ↗";
dict.en.types.design="Design";
dict.en.types.discipline="Discipline";
dict.en.types.technique="Technique";
dict.en.types.tool="Tool";
dict.en.types.material="Material";
dict.en.types.project="Project";
dict.en.types.resource="Resource";

const DISCIPLINES=Object.keys(dict.es.disciplines);
const RESOURCE_DATA_URL="data/resources/shared-sources.json";
const MATERIALS_BASE_URL="data/materials";
const PROJECTS_DATA_URL="data/projects/cross-discipline-proposals.json";
let lang="es", resources=[], searchRecords=[], materialsByCategory={}, disciplinesWithVerifiedCost=new Set();
const el=id=>document.getElementById(id);
const esc=value=>String(value??"").replace(/[&<>"']/g,ch=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[ch]));
const safeUrl=value=>{try{const u=new URL(value);return u.protocol==="https:"?u.href:null;}catch{return null;}};
const text=(key)=>dict[lang][key]||key;
const normalise=value=>String(value||"").toLocaleLowerCase(lang).normalize("NFD").replace(/[\u0300-\u036f]/g,"");
function renderDisciplines(){
  const q=normalise(el("searchInput").value.trim()),level=el("difficultyFilter").value;
  const material=el("materialFilter").value;
  const cost=el("costFilter").value;
  const items=NAIRA_CATALOG.filter(c=>{
    const corpus=normalise([c.title[lang],c.description[lang],...c.techniques.flatMap(t=>[t[lang],t["desc_"+lang]])].join(" "));
    const levelMatch=level==="all"||c.techniques.some(t=>t.level===level);
    if(!corpus.includes(q)||!levelMatch)return false;
    if(material!=="all"){
      const matsForDisc=window._materialsByDisc&&window._materialsByDisc[c.id]||new Set();
      if(!matsForDisc.has(material))return false;
    }
    if(cost!=="all"){
      const hasVerifiedCost=disciplinesWithVerifiedCost.has(c.id);
      if(cost==="verified"&&!hasVerifiedCost)return false;
      if(cost==="pending"&&hasVerifiedCost)return false;
    }
    return true;
  });
  el("categoryGrid").innerHTML=items.map(c=>{
    const count=level==="all"?c.techniques.length:c.techniques.filter(t=>t.level===level).length;
    return '<button class="category-card" type="button" data-id="'+esc(c.id)+'"><div class="category-image" role="img" aria-label="'+esc(c.title[lang])+'" style="background-image:url('+JSON.stringify(c.image)+')"><span class="category-number">'+esc(c.number)+' / 12</span></div><div class="category-info"><h3>'+esc(c.title[lang])+'</h3><p>'+esc(c.description[lang])+'</p><div class="card-meta"><span>'+count+(lang==="es"?" técnicas":" techniques")+'</span><span>↗</span></div></div></button>';
  }).join("");
  el("emptyState").hidden=items.length>0;
  el("categoryGrid").querySelectorAll("[data-id]").forEach(b=>b.addEventListener("click",()=>openCategory(b.dataset.id)));
}
function openCategory(id){
 const c=NAIRA_CATALOG.find(x=>x.id===id);if(!c)return;
 const techniques=c.techniques.map(x=>'<article class="technique"><h3>'+esc(x[lang])+'</h3><p>'+esc(x["desc_"+lang])+'</p><span class="level">'+esc(dict[lang].levels[x.level])+'</span></article>').join("");
 const resourceLink='<a href="disciplines/'+encodeURIComponent(c.id)+'/"> '+(lang==="es"?"Abrir biblioteca completa":"Open full library")+' ↗</a>';
 el("dialogContent").innerHTML='<div class="dialog-body"><span class="dialog-kicker">'+esc(c.number)+' — '+(lang==="es"?"Disciplina artesanal":"Craft discipline")+'</span><h2>'+esc(c.title[lang])+'</h2><p>'+esc(c.description[lang])+'</p><div class="technique-list">'+techniques+'</div><div class="dialog-footer">'+(lang==="es"?"Índice editorial inicial. Consulta los recursos seleccionados en la biblioteca de tutoriales.":"Initial editorial index. Explore curated resources in the tutorial library.")+' '+resourceLink+' · <a href="#tutorials" onclick="document.getElementById(\'categoryDialog\').close()">'+(lang==="es"?"Ver tutoriales":"Browse tutorials")+' ↗</a></div></div>';
 el("categoryDialog").showModal();
}
function renderResources(){
 const q=normalise(el("tutorialSearch").value.trim()),discipline=el("tutorialDiscipline").value,type=el("tutorialType").value,language=el("tutorialLanguage").value;
 const matches=resources.filter(r=>{
  const hay=normalise([r.title,r.creator,r.relevance,r.limitations,r.id].join(" "));
  return (!q||hay.includes(q))&&(discipline==="all"||r.discipline_scope.includes(discipline))&&(type==="all"||r.resource_type===type)&&(language==="all"||r.language===language);
 }).sort((a,b)=>a.title.localeCompare(b.title,lang));
 el("tutorialGrid").innerHTML=matches.map(r=>{
  const url=safeUrl(r.url),scopes=r.discipline_scope.map(id=>dict[lang].disciplines[id]||id).join(" · ");
  const typeName=dict[lang].types[r.resource_type]||r.resource_type.replaceAll("_"," ");
  const languageName=({en:"English",es:"Español","es-en":"ES / EN",unknown:lang==="es"?"No indicado":"Not specified"})[r.language]||r.language;
  return '<article class="tutorial-card"><div class="tutorial-card-top"><span class="tutorial-kind">'+esc(typeName)+'</span><span class="tutorial-language">'+esc(languageName)+'</span></div><h3>'+esc(r.title)+'</h3><p class="tutorial-creator">'+esc(r.creator)+'</p><p class="tutorial-scope">'+esc(scopes)+'</p><p class="tutorial-relevance">'+esc(r.relevance)+'</p><div class="tutorial-limitation"><b>'+esc(text("resourceLimit"))+':</b> '+esc(r.limitations)+'</div><div class="tutorial-card-footer">'+(r.reviewed_at?'<span>'+esc(lang==="es"?"Revisado":"Reviewed")+' · '+esc(r.reviewed_at)+'</span>':'<span>'+esc(text("linkOnly"))+'</span>')+(url?'<a href="'+esc(url)+'" target="_blank" rel="noopener noreferrer">'+esc(text("openResource"))+'</a>':'<span class="unavailable-link">'+esc(lang==="es"?"Enlace no disponible":"Link unavailable")+'</span>')+'</div></article>';
 }).join("");
 el("tutorialEmpty").hidden=matches.length>0;
 el("tutorialCount").textContent=matches.length+" "+text("tutorialCount");
}

function populateSearchTypes(){
 const current=el("globalSearchType").value||"all";
 const types=[...new Set(searchRecords.map(r=>r.type))].sort();
 el("globalSearchType").innerHTML='<option value="all">'+esc(text("allRecordTypes"))+'</option>'+types.map(t=>'<option value="'+esc(t)+'">'+esc(dict[lang].types[t]||t)+'</option>').join("");
 if([...el("globalSearchType").options].some(o=>o.value===current))el("globalSearchType").value=current;
}
function renderGlobalSearch(){
 const q=normalise(el("globalSearchInput").value.trim()),type=el("globalSearchType").value;
 if(q.length<2){el("globalSearchResults").innerHTML="";el("globalSearchEmpty").hidden=true;el("globalSearchStatus").textContent=text("searchHint");return;}
 const matches=searchRecords.filter(r=>(type==="all"||r.type===type)&&normalise([r.search_text,r.title&&r.title[lang],r.summary].join(" ")).includes(q));
 el("globalSearchResults").innerHTML=matches.slice(0,24).map(r=>{
  const title=r.title&&r.title[lang]||r.title&&r.title.es||r.id;
  const source=Array.isArray(r.source_urls)?r.source_urls.find(u=>safeUrl(u)):"";
  const label=dict[lang].types[r.type]||r.type;
  return '<article class="global-result"><div class="global-result-meta"><span>'+esc(dict[lang].disciplines[r.discipline]||r.discipline||"Atlas")+'</span><span>'+esc(label)+'</span><span>'+esc(r.evidence_level||"unverified")+'</span></div><h3><a href="'+esc(r.url||"#explore")+'">'+esc(title)+'</a></h3><p>'+esc(r.summary||"")+'</p>'+(source?'<a class="global-source-link" href="'+esc(source)+'" target="_blank" rel="noopener noreferrer">'+esc(text("sourceLink"))+'</a>':"")+'</article>';
 }).join("");
 el("globalSearchEmpty").hidden=matches.length>0;
 el("globalSearchStatus").textContent=matches.length+" "+text("searchResults")+(matches.length>24?" · "+(lang==="es"?"mostrando 24":"showing 24"):"");
}
async function loadSearchIndex(){
 try{
  const response=await fetch("data/search-index.json",{cache:"force-cache"});
  if(!response.ok)throw new Error("HTTP "+response.status);
  const payload=await response.json();
  if(!payload||!Array.isArray(payload.records))throw new Error("Invalid search index");
  searchRecords=payload.records;
  const types=[...new Set(searchRecords.map(r=>r.type))].sort();
  el("globalSearchType").innerHTML='<option value="all">'+esc(text("allRecordTypes"))+'</option>'+types.map(t=>'<option value="'+esc(t)+'">'+esc(dict[lang].types[t]||t)+'</option>').join("");
  el("globalSearchStatus").textContent=searchRecords.length+" "+(lang==="es"?"registros indexados":"indexed records");
  renderGlobalSearch();
 }catch(error){
  el("globalSearchStatus").textContent=lang==="es"?"Índice no disponible. Ejecuta el generador de búsqueda.":"Search index unavailable. Run the search-index builder.";
 }
}

function populateResourceFilters(){
 const disciplineOptions=Object.entries(dict[lang].disciplines).map(([id,label])=>'<option value="'+esc(id)+'">'+esc(label)+'</option>').join("");
 const types=[...new Set(resources.map(r=>r.resource_type))].sort();
 const languages=[...new Set(resources.map(r=>r.language))].sort();
 el("tutorialDiscipline").innerHTML='<option value="all">'+esc(text("allDisciplines"))+'</option>'+disciplineOptions;
 el("tutorialType").innerHTML='<option value="all">'+esc(text("allTypes"))+'</option>'+types.map(t=>'<option value="'+esc(t)+'">'+esc(dict[lang].types[t]||t.replaceAll("_"," "))+'</option>').join("");
 el("tutorialLanguage").innerHTML='<option value="all">'+esc(text("allLanguages"))+'</option>'+languages.map(l=>'<option value="'+esc(l)+'">'+esc(({en:"English",es:"Español","es-en":"ES / EN",unknown:"Unknown"})[l]||l)+'</option>').join("");
}
async function loadResources(){
 try{
  const response=await fetch(RESOURCE_DATA_URL,{cache:"no-cache"});
  if(!response.ok)throw new Error("HTTP "+response.status);
  const payload=await response.json();
  if(!payload||!Array.isArray(payload.records))throw new Error("Invalid resource register");
  resources=payload.records.filter(r=>r&&typeof r.title==="string"&&Array.isArray(r.discipline_scope));
  populateResourceFilters();renderResources();
  el("tutorialStatus").textContent=lang==="es"?"Registro editorial cargado: "+resources.length+" recursos.":"Editorial register loaded: "+resources.length+" resources.";
 }catch(error){
  el("tutorialStatus").textContent=lang==="es"?"No se pudo cargar el registro de recursos. Puedes consultar las bibliotecas por disciplina.":"Could not load the resource register. You can still browse individual discipline libraries.";
  el("tutorialGrid").innerHTML="";
  el("tutorialEmpty").hidden=false;
 }
}
function loadMaterials(){
  const catsByDisc={};
  searchRecords.forEach(r=>{
    if(r.type==="material"&&r.discipline){
      if(!catsByDisc[r.discipline])catsByDisc[r.discipline]=new Set();
      // Extract category from id (e.g. wirework-copper-wire -> copper-wire) or use title
      const cat=r.id.split("-").slice(1).join("-");
      catsByDisc[r.discipline].add(cat);
    }
  });
  const allCats=new Set();
  Object.values(catsByDisc).forEach(s=>s.forEach(c=>allCats.add(c)));
  const sel=el("materialFilter");
  [...allCats].sort().forEach(m=>{
    sel.innerHTML+='<option value="'+esc(m)+'">'+esc(m.replaceAll("-"," "))+'</option>';
  });
  window._materialsByDisc=catsByDisc;
}
async function loadProjects(){
  try{
    const response=await fetch(PROJECTS_DATA_URL,{cache:"no-cache"});
    if(!response.ok)return;
    const payload=await response.json();
    if(!payload||!payload.disciplines)return;
    Object.entries(payload.disciplines).forEach(([d,group])=>{
      if(!group||!group.projects)return;
      group.projects.forEach(p=>{
        if(p&&p.estimated_cost&&p.estimated_cost.toLowerCase().includes("verificado"))disciplinesWithVerifiedCost.add(d);
      });
    });
  }catch(_){}
}
function setLang(next){
 lang=next;document.documentElement.lang=next;
 document.querySelectorAll("[data-i18n]").forEach(node=>{const value=dict[next][node.dataset.i18n];if(value)node.innerHTML=value;});
 document.querySelectorAll("[data-i18n-placeholder]").forEach(node=>node.placeholder=dict[next][node.dataset.i18nPlaceholder]||node.placeholder);
 el("languageToggle").textContent=next==="es"?"EN":"ES";
 el("difficultyFilter").value="all";renderDisciplines();populateResourceFilters();populateSearchTypes();renderResources();renderGlobalSearch();
}
el("searchInput").addEventListener("input",renderDisciplines);
el("globalSearchInput").addEventListener("input",renderGlobalSearch);
el("globalSearchType").addEventListener("change",renderGlobalSearch);
el("difficultyFilter").addEventListener("change",renderDisciplines);
el("materialFilter").addEventListener("change",renderDisciplines);
el("costFilter").addEventListener("change",renderDisciplines);
["tutorialSearch","tutorialDiscipline","tutorialType","tutorialLanguage"].forEach(id=>el(id).addEventListener(id==="tutorialSearch"?"input":"change",renderResources));
el("languageToggle").addEventListener("click",()=>setLang(lang==="es"?"en":"es"));
el("menuToggle").addEventListener("click",()=>document.querySelector(".desktop-nav").classList.toggle("open"));
el("dialogClose").addEventListener("click",()=>el("categoryDialog").close());
el("categoryDialog").addEventListener("click",event=>{if(event.target===el("categoryDialog"))el("categoryDialog").close();});
document.querySelectorAll(".desktop-nav a").forEach(a=>a.addEventListener("click",()=>document.querySelector(".desktop-nav").classList.remove("open")));
renderDisciplines();loadResources();loadSearchIndex().then(()=>{loadMaterials();loadProjects();renderDisciplines();});
})();