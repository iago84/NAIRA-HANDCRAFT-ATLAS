# Revisión local de curado — NAIRA HANDCRAFT ATLAS

Proceso para revisar, aceptar o rechazar los 60 candidatos de tutoriales (5 por disciplina) antes de aplicar decisiones al registro de curación.

## Flujo (paso a paso)

### 1. Abrir el visor local

Abrir en el navegador:

```
admin/review-local.html
```

Este lee `data/curation-registry.json` (ruta relativa `../data/`) y muestra las 12 disciplinas con sus 5 candidatos cada una (60 en total).

No requiere servidor: se abre directo como archivo estático `file://`.

### 2. Revisar cada candidato

Para cada tutorial se muestra:
- **ID del recurso** (ej. `resource-beadaholique-simple-loop`)
- **Fecha de curación** y estado de revisión original
- **Nota del curador** (primeros 60 caracteres)
- Decisión actual (Pendiente / Aceptado / Rechazado / Fallo)

### 3. Decidir por candidato

Hacer clic en uno de los tres botones:

| Botón | Significado | Efecto en el registro |
|-------|-------------|----------------------|
| **Aceptar** | El tutorial cumple el estándar de curación | `review_status=approved`, `meets_curation_standard=true`, `rights_verified=true` |
| **Rechazar** | No cumple ni se puede usar | `review_status=rejected`, `meets_curation_standard=false`, `rights_verified=false` |
| **Fallo** | Necesita revisión / evidencia incompleta | `review_status=needs_revision`, `meets_curation_standard=false`, `rights_verified=false` |

Opcional: hacer clic en **Notas** para escribir el motivo de la decisión (mínimo recomendado: justificación breve). La nota se guarda con la decisión.

### 4. Guardar y exportar

Las decisiones se guardan automáticamente en `localStorage` del navegador (persisten al recargar).

Cuando hayas revisado todos los candidatos que quieras, hacer clic en **Exportar decisiones (JSON)**. Se descarga `curation-decisions.json` con el formato:

```json
{
  "generated_at": "2026-12-13",
  "decisions": {
    "resource-beadaholique-simple-loop": "ok",
    "resource-beadaholique-wrapped-loop": "bad",
    "resource-rio-wire-guide": "warn",
    "resource-beadaholique-simple-loop_note": "Cumple los 5 criterios de production research gates."
  }
}
```

### 5. Aplicar decisiones al registro

Desde la raíz del proyecto:

```powershell
python scripts/apply_curation_decisions.py curation-decisions.json
```

O indicando una ruta distinta del registro:

```powershell
python scripts/apply_curation_decisions.py curation-decisions.json data/curation-registry.json
```

El script:
1. Lee `curation-decisions.json`
2. Actualiza cada tutorial en `data/curation-registry.json` (estado, curador, fecha, nota)
3. Recalcula `tutorials_curated` por disciplina
4. Recalcula `gate_status` (solo pasa a `passed` si hay 5/tutoriales_curated y los 4 gates — SDS/TDS, experto, derechos, accesibilidad — están aprobados)
5. Escribe el registro actualizado

### 6. Validar

Después de aplicar:

```powershell
python scripts/validate_content.py
python -m unittest discover -s tests -v
```

### 7. Commit (solo si el propietario lo instruye)

```powershell
git add data/curation-registry.json
git commit -m "feat(curacion): aplicar decisiones de revisión local"
git push origin main
```

## Reglas importantes (AGENTS.md)

- **Nunca aprobar sin evidencia real:** solo marcar "Aceptado" si has inspeccionado la página/vídeo real y confirmado calidad, idioma y derechos.
- **Derechos:** por defecto `link_only` (no re-hostear sin permiso). No marcar `rights_verified=true` sin verificar.
- **Disciplinas de alto riesgo** (velas, jabones, perfumería, incienso, resinas): requieren SDS/TDS exactos y revisión cualificada antes de aprobar cualquier tutorial.
- **Batch 10 es documental/virtual:** no marcar como probado físicamente sin prototipo documentado.

## Archivos implicados

| Archivo | Propósito |
|---------|-----------|
| `admin/review-local.html` | Visor estático de revisión local |
| `data/curation-registry.json` | Registro de curación (leído y modificado) |
| `scripts/apply_curation_decisions.py` | Aplica decisiones exportadas al registro |
| `curation-decisions.json` | Exportación de decisiones (generada por el visor) |
