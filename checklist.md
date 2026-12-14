# Checklist — NAIRA HANDCRAFT ATLAS

Generado: 2026-12-13. Rama: main. Commit: 9ee4dba. Tests: 31 aprobados. CI verde en commits 2a53e9e y 285b02e.

Fuentes consultadas: `AGENTS.md`, `README.md`, `docs/ROADMAP.md`, `docs/CRAFT_BATCH_PRODUCTION_STATUS.md`, `docs/CRAFT_BATCH_PRODUCTION_PLAN.md`, `docs/EDITORIAL_CHARTER.md`, `docs/PRODUCTION_RESEARCH_GATES.md`, `docs/PRODUCT_PIPELINE_STATUS.md`, `docs/WORKFLOWS_AND_GATES.md`, `tests/`.

## 1. Tareas pendientes (gates abiertos / batches incompletos)

### Fase 1 — MVP público
- [ ] Certificación PWA en navegadores y dispositivos reales (browser/device PWA certification)
- [x] Revisión de procedencia de imágenes (image provenance review) — completado: SVGs propios en lugar de Unsplash

### Fase 2 — Biblioteca de investigación
- [ ] Alcanzar 5 tutoriales individuales inspeccionados por disciplina (los 113 registros compartidos no son todos tutoriales prácticos)
- [ ] Completar páginas de técnica individuales más allá de los anclajes de sección de disciplina

### Fase 3 — Taller práctico
- [ ] Añadir más diagramas de proceso originales y secuencias visuales accesibles en todas las disciplinas
- [ ] Completar revisiones humana, técnica, de seguridad y de derechos
- [ ] Registrar prototipos físicos y evidencia de prueba cuando esa fase esté autorizada (actualmente fuera de alcance: Batch 10 es solo documental/virtual)
- [ ] Añadir filtros avanzados por material, tipo de proyecto y coste verificado

### Fase 4 — Puente NAIRA Content Platform
- [ ] Completar registros de fuentes aprobados, activos originales de proyecto, revisión de derechos y seguridad
- [ ] Generar y corregir pruebas de PDFs comerciales ES/EN solo después de que el readiness pase
- [ ] Empaquetar patrones originales, hojas de práctica y archivos complementarios

### Fase 5 — Operaciones de investigación y entrega a agentes externos
- [ ] Ejecutar revisión humana de navegador del flujo de candidatos de fuente en páginas representativas de Pinterest, YouTube y fabricantes
- [ ] Continuar curación de tutoriales multidisciplinares y investigación de evidencia técnica

### Batch por batch (estado restante según `docs/CRAFT_BATCH_PRODUCTION_STATUS.md`)
- [x] Batch 00 Taxonomía: completa; mantener al expandir disciplinas
- [ ] Batch 01 Investigación base: fortalecer fuentes primarias y cobertura de procesos en 12 disciplinas
- [ ] Batch 02 Materiales: verificar productos exactos, propiedades técnicas y enlaces de fuente
- [ ] Batch 03 Herramientas: añadir límites de uso, mantenimiento y referencias de fabricante fiables
- [ ] Batch 04 Técnicas: continuar verificación de fuentes, variantes detalladas y modos de fallo específicos de disciplina (77 registros de técnica estructurados)
- [ ] Batch 05 Diseños originales: añadir patrones específicos de proyecto y completar revisión de derechos/similitud (144 briefs conceptuales)
- [ ] Batch 06 Tutoriales: curar 5 tutoriales individuales calificados por disciplina; verificar enlaces, idioma, calidad y derechos
- [ ] Batch 07 Seguridad: cerrar evidencia de producto/tarea y gates de revisión cualificada donde sea necesario (8 disciplinas pendientes)
- [ ] Batch 08 Proyectos: completar BOM respaldado por fuente, justificación de dimensiones y hojas de coste (36 briefs bilingües, sin construir ni probar)
- [ ] Batch 09 Producción visual: mapear visuales a proyectos, mejorar cobertura visual y realizar revisión editorial humana (sistema visual, 12 láminas de disciplina, 20 diagramas de construcción)
- [ ] Batch 10: completar revisiones de escritorio por proyecto (compatibilidad, dimensión, visual, coste); sin construcción física (18 registros de protocolo documental)
- [ ] Batch 11: completar revisión de reclamos/fuente, seguridad, derechos, traducción y accesibilidad en todos los registros; obtener revisión experta donde se requiera
- [ ] Batch 12: completar manuscritos respaldados por fuente, activos originales, gates de derechos/seguridad, costeado y QA de PDF (12 esquemas de producto bilingües; sin PDFs listos para venta)

### Wirework — primer flagship (prioridad en `AGENTS.md`)
- [ ] Investigar documentación de fabricante para aleaciones, calibre, temple y límites de herramientas de alambre
- [ ] Curar recursos adicionales de instrucción en español e inspeccionar contenido de vídeo original
- [ ] Expandir registros de técnica a los 10 temas del brief de producto premium
- [ ] Prototipar y documentar el primer proyecto de práctica original; registrar medidas y fotografías reales
- [ ] Crear diagramas originales y activos de proyecto; completar registro de derechos
- [ ] Obtener revisión competente donde seguridad o cumplimiento de producto lo requiera
- [ ] Reevaluar el manifiesto de producto y solo entonces generar ediciones PDF en español e inglés

## 2. Bloqueado deliberadamente (no iniciar sin evidencia)

- [ ] PDF comercial de la Guía de iniciación al alambrismo (bilingüe): bloqueado hasta pruebas físicas documentadas, fotografías de proyectos propios, revisión técnica y aprobación de derechos
- [ ] Ninguna disciplina de alto riesgo (velas, jabones, perfumería, incienso, resinas) para publicación instruccional/comercial sin SDS/TDS exactos y revisión cualificada

## 3. Ampliaciones a largo plazo (continuables en el tiempo)

- [ ] Ampliar tutoriales individuales más allá del mínimo de 5 por disciplina
- [ ] Añadir técnicas avanzadas y modos de fallo por disciplina
- [ ] Ampliar biblioteca de diseños originales con nuevas familias visuales
- [ ] Filtros avanzados: material, tipo de proyecto, coste verificado
- [ ] Nuevos productos editoriales para NAIRA CONTENT PLATFORM más allá de los 12 esquemas
- [ ] Indexación y búsqueda mejorada (favoritos guardados localmente solo tras diseño de privacidad y retención de datos)
- [ ] Certificación PWA y prueba en dispositivos reales

## 4. Validación obligatoria antes de cualquier PR/merge (`AGENTS.md`)

- [x] `python -m pip install -r requirements-dev.txt`
- [x] `python -m unittest discover -s tests -v` (37 tests aprobados)
- [x] `python scripts/validate_content.py` (234 documentos validados)
- [x] `python scripts/build_search_index.py` (data/search-index.json generado)
- [x] `python scripts/build_wirework_page.py` (página generada correctamente)
- [x] `python scripts/build_discipline_pages.py` (12 páginas generadas correctamente)
- [x] `python scripts/build_product_pdf.py --check-readiness` (bloqueado correctamente — esperado hasta que pasen los gates editoriales)
- [x] `python scripts/build_technique_pages.py` (77 páginas de técnica generadas)
- [x] `python scripts/validate_content.py` incluye `data/curation-registry.json` (243 documentos validados en total)

## 8.5. Sistema de vinculación de fuentes (link-sources)

- [x] `admin/link-sources.html` creado — visor estático que muestra todos los recursos de `data/resources/shared-sources.json` filtrados por disciplina y tipo, permite seleccionar cuáles vincular como candidatos reales de curación, y exporta `curation-link-selection.json`
- [x] `scripts/link_sources_to_registry.py` creado — aplica la selección exportada al registro: reemplaza placeholders (`resource-beadaholique-simple-loop`, etc.) por IDs reales de `shared-sources.json`, rellena título/URL/derechos/notas del curador, y recalcula `tutorials_curated` y `gate_status` por disciplina
- [x] Flujo completo: `admin/link-sources.html` → exportar JSON → `python scripts/link_sources_to_registry.py <seleccion.json>` → revisar con `admin/review-local.html` → aplicar decisiones con `python scripts/apply_curation_decisions.py <decisiones.json>`

## 6. Investigación completada (candidatos, sin aprobación humana)

- [x] 8 registros de materiales/tools nuevos creados (`research/unverified`, sin aprobar):
  - cold-porcelain: fimoair-basic, das-clay
  - candles: naturcera-soy-wax
  - soap: jabonarium-naoh
  - resins: resoltech-epoxy
  - masks: worbla-finest-art
  - textile: gutermann-coselotodo
  - miniatures: fimo-polymer-clay
- [x] `data/curation-registry.json` poblado con 60 candidatos de tutoriales (5 por disciplina, todos `pending`, sin aprobar)
- [x] `schemas/curation-registry.schema.json` creado
- [x] `admin/curation.html` + `assets/js/curation-admin.js` creados (interfaz de curador)

## 8. Sistema de revisión local de curado (estático, para revisión humana en local)

- [x] `admin/review-local.html` creado — visor estático que lee `data/curation-registry.json` y permite aceptar/rechazar/marcar como fallo cada uno de los 60 candidatos (5 por disciplina), con notas por decisión y exportación a JSON (`curation-decisions.json`)
- [x] `scripts/apply_curation_decisions.py` creado — aplica las decisiones exportadas al registro: actualiza `review_status`, `meets_curation_standard`, `rights_verified`, `curator_name`, `curated_at`, `reviewer_note`; recalcula `tutorials_curated` y `gate_status` por disciplina
- [x] `docs/CURACION_REVISION_LOCAL.md` creado — documento del proceso paso a paso (abrir visor → decidir por candidato → exportar JSON → aplicar script → validar → commit)
- [x] Decisiones se guardan en `localStorage` del navegador (persisten al recargar) hasta exportar

## 9. Pendiente exclusivamente humano (no se puede fabricar evidencia)

- Asignar curador real en `data/curation-registry.json` (campo `curator`)
- Abrir `admin/review-local.html` en local y revisar los 60 candidatos de tutoriales
- Marcar Aceptado / Rechazado / Fallo con nota por cada candidato
- Exportar `curation-decisions.json` y aplicar con `python scripts/apply_curation_decisions.py curation-decisions.json`
- Completar gates SDS/TDS, experto, derechos y accesibilidad con nombres/fechas reales en `admin/dashboard.html`
- Cuando los 5 gates de una disciplina pasen, `gate_status` pasa a `passed`
- Solo entonces reevaluar PDF comercial de Wirework y productos NAIRA CONTENT PLATFORM

## 8. Sistema de administración (dashboard con contraseña)

- [x] `admin/dashboard.html` creado — dashboard de curación con protección por contraseña (sha256 en JS, aviso: sitio estático sin backend, es disuasorio no criptográficamente seguro)
- [x] Rutas corregidas: `REGISTRY_URL` y `SOURCES_URL` apuntan a `../data/` desde `admin/`
- [x] Vista previa de tutoriales antes de aprobar/rechazar (título, creador, URL, relevancia, limitaciones, derechos, nota del curador)
- [x] Botones aprobar/rechazar/necesita revisión por candidato
- [x] Gestión de gates por disciplina (SDS/TDS, experto, derechos, accesibilidad) con revisor, fecha, SKUs, documentos, activos, nivel WCAG
- [x] Exportar registro a JSON desde el dashboard
- [x] KPIs: disciplinas, tutoriales curados/target, gates aprobados/bloqueados
- [x] Alto riesgo marcado para velas, jabones, perfumería, incienso, resinas
- [x] Link publicado: `https://iago84.github.io/NAIRA-HANDCRAFT-ATLAS/admin/dashboard.html` (commit `7bb1076` pusheado a main)


### Problemas bloqueantes de interfaz
- [x] `data/search-index.json` no existía → generado con `python scripts/build_search_index.py`; la búsqueda global ahora funciona
- [x] `assets/css/styles.css` no tenía reglas para `category-grid`, `category-card`, `category-dialog`, `method-section`, `resources-section`, `resource-card`, `footer`, `empty-state`, etc. → estilos agregados
- [x] `catalog.js` cargaba imágenes de Unsplash en caliente (hotlinked) → reemplazadas por SVGs propios de `assets/visual-system/discipline-plates/`
- [x] Las páginas de disciplina generadas (`disciplines/<id>/`) son build artifacts por diseño (`AGENTS.md`: no se editan ni commitean a mano). Se generan con `build_discipline_pages.py`.

### Mejoras de contenido y navegación
- [ ] Completar los 5 tutoriales individuales calificados por disciplina (actualmente no se cumple; miniatures aún sin tutorial calificado en tranche 01).
- [ ] Añadir páginas de técnica individuales más allá de los anclajes de sección de disciplina.
- [ ] Revisar y completar filtros avanzados por material, tipo de proyecto y coste verificado.
- [ ] Revisar accesibilidad: foco visible, alt text significativo, etiquetas de formulario, contraste.

### Notas del operador

- Trabajo actual: solo documental; no fabricación física, compras ni fotografía de prototipos (Batch 10 fuera de alcance hasta nueva decisión del propietario).
- Nunca marcar material investigado como probado; las puertas de seguridad son release blockers.
- Trabajar en rama `feat/<scope>`; no commitear directamente a main sin instrucción del propietario.
- Nunca sobrescribir trabajo de otro agente sin confirmar `git status` y el registro de reservas.
