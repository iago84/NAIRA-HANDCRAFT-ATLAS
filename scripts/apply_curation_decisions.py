"""Aplica decisiones de revisión de curación a data/curation-registry.json.

Lee un fichero curation-decisions.json (exportado desde admin/review-local.html)
y actualiza los campos de revisión de cada tutorial candidato:
  - review_status: approved / rejected / needs_revision
  - meets_curation_standard: true solo si decisión "ok"
  - rights_verified: true solo si decisión "ok"
  - curator_name, curated_at, reviewer_note (motivo/decisión)

Después recalcula tutorials_curated y gate_status por disciplina.
"""
from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = ROOT / "data" / "curation-registry.json"

DECISION_MAP = {
    "ok": ("approved", True, True),
    "bad": ("rejected", False, False),
    "warn": ("needs_revision", False, False),
}


def load_json(path: Path) -> Any:
    if not path.exists():
        raise SystemExit(f"No se encuentra {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def apply_decisions(decisions_path: Path, registry_path: Path = REGISTRY_PATH) -> dict[str, int]:
    decisions = load_json(decisions_path)
    dec_map: dict[str, dict] = decisions.get("decisions", decisions)
    registry = load_json(registry_path)

    counts = {"applied": 0, "skipped": 0, "total": len(dec_map)}

    today = date.today().isoformat()
    curator = registry.get("curator", "revisor_local")

    for discipline in registry.get("disciplines", []):
        for tutorial in discipline.get("tutorials", []):
            rid = tutorial.get("resource_id")
            if rid not in dec_map:
                counts["skipped"] += 1
                continue
            dec = dec_map[rid]
            status = dec if isinstance(dec, str) else dec.get("decision", "pend")
            note = ""
            if isinstance(dec, dict):
                note = dec.get("note", "")
            elif isinstance(dec, str):
                note = ""
            # Las decisiones tipo "pend" no cambian nada
            if status not in DECISION_MAP:
                counts["skipped"] += 1
                continue
            review_status, meets_standard, rights_verified = DECISION_MAP[status]
            tutorial["review_status"] = review_status
            tutorial["meets_curation_standard"] = meets_standard
            tutorial["rights_verified"] = rights_verified
            tutorial["curator_name"] = curator
            tutorial["curated_at"] = today
            tutorial["reviewer_note"] = note or tutorial.get("reviewer_note", "")
            counts["applied"] += 1

        # Recalcular tutoriales curados (meets_curation_standard true)
        curated = sum(1 for t in discipline["tutorials"] if t.get("meets_curation_standard"))
        discipline["tutorials_curated"] = curated

        # Recalcular gate_status: aprobado si tiene 5/tutorials_target y los 4 gates pasan
        target = discipline.get("tutorial_target", 5)
        gates_ok = all(
            discipline.get(g, {}).get("gate_passed", False)
            for g in ("sds_tds_review", "expert_review", "rights_review", "accessibility_review")
        )
        discipline["gate_status"] = (
            "passed" if (curated >= target and gates_ok) else "blocked"
        )

    registry_path.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return counts


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Uso: python scripts/apply_curation_decisions.py <curation-decisions.json> [curation-registry.json]")
        return 1
    decisions_path = Path(argv[1])
    registry_path = Path(argv[2]) if len(argv) > 2 else REGISTRY_PATH
    counts = apply_decisions(decisions_path, registry_path)
    print(f"Aplicadas: {counts['applied']} | Omitidas: {counts['skipped']} | Total decisiones: {counts['total']}")
    print(f"Registro actualizado: {registry_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
