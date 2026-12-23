"""Scrittura dei file in data/raw con convenzione data/raw/<fonte>/<portale>/<anno>/<file>
e sidecar di provenienza (<file>.provenance.json)."""

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
RAW_ROOT = REPO_ROOT / "data" / "raw"


def raw_path(fonte: str, portale: str, anno: int, filename: str) -> Path:
    return RAW_ROOT / fonte / portale / str(anno) / filename


def raw_path_atemporal(fonte: str, portale: str, dataset: str, filename: str) -> Path:
    """data/raw/<fonte>/<portale>/<dataset>/<file>, senza cartella dell'anno: per file che
    contengono già la dimensione temporale (es. DATA INIZIO/FINE VALIDITA' per record)."""
    return RAW_ROOT / fonte / portale / dataset / filename


def save_raw(path: Path, content: bytes, url: str, n_records: int | None = None, extra: dict | None = None) -> dict:
    """Scrive `content` in `path` e il sidecar di provenienza. Restituisce il sidecar."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)
    prov = {
        "file": path.name,
        "url": url,
        "retrieved_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "sha256": hashlib.sha256(content).hexdigest(),
        "size_bytes": len(content),
        "n_records": n_records,
        **(extra or {}),
    }
    sidecar = path.with_name(path.name + ".provenance.json")
    sidecar.write_text(json.dumps(prov, ensure_ascii=False, indent=2), encoding="utf-8")
    return prov


def register_manual(path: Path, url: str, n_records: int | None = None, extra: dict | None = None) -> dict:
    """Sidecar di provenienza per un file scaricato a mano (portali che bloccano gli accessi automatici).
    Non riscrive il file: calcola sha256 e dimensione e usa la data di modifica come data di scarico."""
    content = path.read_bytes()
    prov = {
        "file": path.name,
        "url": url,
        "retrieved_at": datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).isoformat(timespec="seconds"),
        "sha256": hashlib.sha256(content).hexdigest(),
        "size_bytes": len(content),
        "n_records": n_records,
        "download": "manuale (dal browser)",
        **(extra or {}),
    }
    sidecar = path.with_name(path.name + ".provenance.json")
    sidecar.write_text(json.dumps(prov, ensure_ascii=False, indent=2), encoding="utf-8")
    return prov
