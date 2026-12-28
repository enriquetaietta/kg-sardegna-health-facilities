"""Scarica dal portale Sardegna Salute (https://www.sardegnasalute.it/sistema-sanitario-regionale):

    strutture-private-accreditate                    anagrafica (XLSX)
    dati-anagrafici-delle-strutture-sanitarie        STS11: dataset, descrizione, nota metodologica
    dati-anagrafici-delle-strutture-di-ricovero      HSP11: dataset, descrizione, nota metodologica
    volume-di-parti-per-punto-nascita                dataset, descrizione, nota metodologica
    volume-di-parti-per-modalita-e-per-punto-nascita dataset, descrizione, nota metodologica

Output: data/raw/sardegnasalute/<sezione>/<dataset>/<file>  (+ <file>.provenance.json)

L'XLSX (titolari e codici fiscali) e il CSV di STS11 (nomi nelle denominazioni) contengono
dati personali: sono versionati per deroga a D-06 (diario, D-33).

Gli URL sono scritti qui: il portale compone le pagine in JavaScript e i link non si leggono
dall'HTML. L'XLSX ha la data nel nome: a ogni nuova determinazione l'URL cambia e va aggiornato.

Uso (dalla root del repo):
    python -m src.scripts.sardegnasalute.download
    python -m src.scripts.sardegnasalute.download --dataset volume-di-parti-per-punto-nascita --force
"""

import argparse
import csv
import io

import requests

from src.scripts.common.raw_writer import raw_path_atemporal, save_raw

FONTE = "sardegnasalute"
_PAGES = "https://www.sardegnasalute.it/sistema-sanitario-regionale"
_BUCKET = "https://fru1qizenvga.compat.objectstorage.eu-milan-1.oraclecloud.com"
_TIMEOUT = 120
# inizio del file atteso per estensione: il portale risponde 200 con HTML anche se la risorsa non c'è
_MAGIC = {"xlsx": b"PK\x03\x04", "pdf": b"%PDF"}


def _opendata_files(folder: str, stem: str, number: str) -> list[tuple[str, str]]:
    base = f"{_BUCKET}/{folder}"
    return [
        ("dataset", f"{base}/{stem}.csv"),
        ("descrizione", f"{base}/{stem}_descrizione.csv"),
        ("nota_metodologica", f"{base}/{number}_{stem}_nota_metodologica.pdf"),
    ]


_OPENDATA = {
    "sezione": "opendata",
    "source_page": f"{_PAGES}/open-data",
    "license": "Creative commons 4.0 (come dichiarato sulla pagina; variante non specificata)",
}

DATASETS: dict[str, dict] = {
    "strutture-private-accreditate": {
        "sezione": "strutture",
        "source_page": f"{_PAGES}/le-strutture-sanitarie-e-socio-sanitarie",
        "license": "non trovata",
        "files": [("dataset", "https://www.regione.sardegna.it/documenti/9_463_20260923171504.xlsx")],
    },
    "dati-anagrafici-delle-strutture-sanitarie": {
        **_OPENDATA,
        "files": _opendata_files("SISAR-opendata-1", "STS11_Anagrafica_Strutture_Sanitarie", "01_1"),
    },
    "dati-anagrafici-delle-strutture-di-ricovero": {
        **_OPENDATA,
        "files": _opendata_files("SISAR-opendata-1.2", "HSP11_Anagrafica_Strutture_Ricovero", "01_2"),
    },
    "volume-di-parti-per-punto-nascita": {
        **_OPENDATA,
        "files": _opendata_files("SISAR-opendata-17", "CEDAP_Volume_Parti_Per_Punto_Nascita", "34"),
    },
    "volume-di-parti-per-modalita-e-per-punto-nascita": {
        **_OPENDATA,
        "files": _opendata_files("SISAR-opendata-18", "CEDAP_Volume_Parti_Per_Punto_Nascita_E_Modalita", "35"),
    },
}


def _check_content(url: str, content: bytes) -> None:
    magic = _MAGIC.get(url.rsplit(".", 1)[1])
    looks_html = content.lstrip()[:15].lower().startswith((b"<!doctype", b"<html"))
    if looks_html or (magic and not content.startswith(magic)):
        raise ValueError(f"contenuto inatteso (non è il file richiesto): {url}")


def _count_rows(content: bytes) -> int:
    """Righe di dati di un CSV con separatore ';' (intestazione esclusa)."""
    text = content.decode("utf-8-sig", errors="replace")
    return max(sum(1 for _ in csv.reader(io.StringIO(text), delimiter=";")) - 1, 0)


def download_dataset(name: str, force: bool = False) -> None:
    spec = DATASETS[name]
    for ruolo, url in spec["files"]:
        dest = raw_path_atemporal(FONTE, spec["sezione"], name, url.rsplit("/", 1)[1])
        if dest.exists() and not force:
            print(f"{name}/{dest.name}: già presente, salto (--force per riscaricare)")
            continue
        r = requests.get(url, timeout=_TIMEOUT)
        r.raise_for_status()
        _check_content(url, r.content)
        n = _count_rows(r.content) if ruolo == "dataset" and url.endswith(".csv") else None
        prov = save_raw(
            dest, r.content, url, n_records=n,
            extra={"dataset": name, "ruolo": ruolo, "source_page": spec["source_page"],
                   "license": spec["license"], "content_type": r.headers.get("Content-Type")},
        )
        print(f"{name}/{dest.name}: {prov['size_bytes']} byte" + (f", {n} record" if n is not None else ""))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dataset", choices=sorted(DATASETS), nargs="*", help="default: tutti")
    p.add_argument("--force", action="store_true", help="riscarica anche se il file esiste")
    a = p.parse_args()
    for name in a.dataset or list(DATASETS):
        download_dataset(name, a.force)


if __name__ == "__main__":
    main()
