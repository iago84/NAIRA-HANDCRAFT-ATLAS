"""Vincula recursos reales de shared-sources.json a placeholders del registro de curación.

Lee un archivo de selección exportado desde admin/link-sources.html y
actualiza data/curation-registry.json reemplazando placeholders pendientes
con información real de los recursos seleccionados.

El archivo de selección tiene esta estructura:
{
  "generated_at": "2026-12-13",
  "selection": {
    "beadaholique-simple-loop-tutorial": {"discipline": "wirework", "added_at": "2026-12-13"},
    "staedtler-fimoair": {"discipline": "cold-porcelain", "added_at": "2026-12-13"}
  }
}

Uso:
    python scripts/link_sources_to_registry.py curation-link-selection.json
"""
from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = ROOT / "data" / "curation-registry.json"
SOURCES_PATH = ROOT / "data" / "resources" / "shared-sources.json"


def load_json(path: Path) -> Any:
    if not path.exists():
        raise SystemExit(f"No se encuentra {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def link_sources(
    selection_path: Path,
    registry_path: Path = REGISTRY_PATH,
    sources_path: Path = SOURCES_PATH,
) -> dict[str, int]:
    selection_doc = load_json(selection_path)
    selection: dict[str, dict] = selection_doc.get("selection", selection_doc)

    sources_list = load_json(sources_path).get("records", [])
    sources_by_id: dict[str, dict] = {s["id"]: s for s in sources_list}

    registry = load_json(registry_path)

    counts = {"linked": 0, "skipped": 0, "no_placeholder": 0, "total": len(selection)}
    today = date.today().isoformat()

    # Construir índice de placeholders pendientes por disciplina
    pending_by_discipline: dict[str, list[tuple[int, int]]] = {}
    for d_idx, discipline in enumerate(registry.get("disciplines", [])):
        pending_by_discipline[discipline["discipline"]] = []
        for t_idx, tutorial in enumerate(discipline.get("tutorials", [])):
            if tutorial.get("review_status") == "pending":
                pending_by_discipline[discipline["discipline"]].append((d_idx, t_idx))

    print(f"Placeholders pendientes por disciplina: { {k: len(v) for k, v in pending_by_discipline.items()} }")

    for source_id, sel_info in selection.items():
        source = sources_by_id.get(source_id)
        if not source:
            print(f"  SKIP: {source_id} no encontrado en shared-sources.json")
            counts["skipped"] += 1
            continue

        discipline = sel_info.get("discipline")
        if not discipline or discipline not in pending_by_discipline:
            print(f"  SKIP: {source_id} disciplina '{discipline}' no válida o no existe")
            counts["skipped"] += 1
            continue

        placeholders = pending_by_discipline[discipline]
        if not placeholders:
            print(f"  SKIP: {source_id} no hay placeholders pendientes en {discipline}")
            counts["no_placeholder"] += 1
            continue

        d_idx, t_idx = placeholders.pop(0)
        tutorial = registry["disciplines"][d_idx]["tutorials"][t_idx]

        old_id = tutorial.get("resource_id", "?")
        rights = source.get("rights", {})
        tutorial.update({
            "resource_id": source_id,
            "curated_at": today,
            "review_status": "pending",
            "meets_curation_standard": False,
            "rights_verified": False,
            "embedding_permission": rights.get("embedding", "not_checked"),
            "reviewer_note": (
                f"Vinculado desde shared-sources: {source.get('title', '')} "
                f"({source.get('creator', '')}). {source.get('relevance', '')[:120]}. "
                f"Limitaciones: {source.get('limitations', '')[:120]}."
            ),
        })

        counts["linked"] += 1
        print(f"  LINKED: {old_id} -> {source_id} (disciplina: {discipline})")

        # Recalcular tutorials_curated
        registry["disciplines"][d_idx]["tutorials_curated"] = sum(
            1 for t in registry["disciplines"][d_idx]["tutorials"]
            if t.get("meets_curation_standard")
        )

    registry_path.write_text(
        json.dumps(registry, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return counts


def main(argv: list[str]) -> int:
    if len(argv) < 1:
        print("Uso: python scripts/link_sources_to_registry.py <curation-link-selection.json>")
        print("  (el registro se lee siempre de data/curation-registry.json)")
        return 1
    selection_path = Path(argv[0])
    print(f"Selección: {selection_path}")
    print(f"Registro: {REGISTRY_PATH}")
    counts = link_sources(selection_path, REGISTRY_PATH)
    print(f"\nResultado: Vinculados: {counts['linked']} | Omitidos: {counts['skipped']} | Sin placeholder: {counts['no_placeholder']} | Total: {counts['total']}")
    print(f"Registro actualizado: {REGISTRY_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
