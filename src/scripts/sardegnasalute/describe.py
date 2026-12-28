"""Genera profilo e metadati DCAT dei dataset Sardegna Salute, dai grezzi versionati.

    python -m src.scripts.sardegnasalute.describe

Output (rigenerabili, senza data di esecuzione):
    data/profile/sardegnasalute.md           colonne, completezza, valori, limiti
    Metadata/datasets/sardegnasalute.ttl     un dcat:Dataset per dataset, una dcat:Distribution per file

Due grezzi contengono dati personali (D-33): negli output i valori compaiono solo per le
colonne elencate in SAFE_COLUMNS.
"""

import csv
import io
import json
from pathlib import Path

import openpyxl

from src.scripts.common.raw_writer import REPO_ROOT
from src.scripts.sardegnasalute.download import DATASETS

SAFE_COLUMNS = {
    "ASL", "COMUNE", "ATTIVITA'", "PARAMETRO PROGRAMMAZIONE",
    "CODICE AZIENDA", "CODICE STS11", "CODICE HSP11", "SUBCODICE HSP11", "TIPO PRESIDIO",
    "PRONTO SOCCORSO", "PUNTO NASCITA", "RAPPORTO CON IL SSN",
    "CODICE AZIENDA SANITARIA", "AZIENDA SANITARIA", "ANNO", "MESE", "PUNTO DI NASCITA",
    "TIPOLOGIA PARTO", "NUMERO PARTI", "VOLUME DEI PARTI",
    "DATA INIZIO VALIDITA'", "DATA FINE VALIDITA'", "DATA AGGIORNAMENTO",
}
MAX_LISTED = 20
MEDIA_TYPES = {".csv": "text/csv", ".pdf": "application/pdf",
               ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"}
TITLES = {
    "strutture-private-accreditate": "Strutture sanitarie e socio-sanitarie private accreditate",
    "dati-anagrafici-delle-strutture-sanitarie": "Anagrafica delle strutture sanitarie (STS11)",
    "dati-anagrafici-delle-strutture-di-ricovero": "Anagrafica delle strutture di ricovero (HSP11)",
    "volume-di-parti-per-punto-nascita": "Volume di parti per punto nascita (CEDAP)",
    "volume-di-parti-per-modalita-e-per-punto-nascita": "Volume di parti per modalità e punto nascita (CEDAP)",
}
NOTES = {
    "strutture-private-accreditate": [
        "Solo strutture private: le pubbliche non ci sono.",
        "Più righe per lo stesso `NR. REGISTRO REGIONALE`: una riga non è una struttura.",
        "`ASL` va da 1 a 8: non sono i codici azienda usati negli open data.",
        "Comune solo per nome: va ricondotto al codice ISTAT.",
    ],
    "dati-anagrafici-delle-strutture-sanitarie": [
        "Senza comune, indirizzo e tipo di struttura.",
        "`CODICE STS11` si ripete tra aziende: la chiave è `CODICE AZIENDA` + `CODICE STS11` (D-35).",
        "In osservazione, non usato come anagrafica (D-35).",
    ],
    "dati-anagrafici-delle-strutture-di-ricovero": [
        "Senza comune e indirizzo.",
        "Il flag `PUNTO NASCITA` non descrive l'attività effettiva (D-37).",
        "In osservazione, non usato come anagrafica (D-35).",
    ],
    "volume-di-parti-per-punto-nascita": [
        "Dati mensili; l'anno in corso è parziale (D-36).",
        "Il punto nascita è identificato solo dal nome, senza codice struttura né comune.",
    ],
    "volume-di-parti-per-modalita-e-per-punto-nascita": [
        "Dati mensili per modalità; i totali coincidono con il volume di parti per punto nascita.",
        "La descrizione della fonte parla di parto spontaneo o indotto; i valori di `TIPOLOGIA PARTO` "
        "sono le modalità in tabella.",
    ],
}
CONTEXT = ("Fonte: Regione Autonoma della Sardegna, portale Sardegna Salute. Perimetro: Sardegna. "
           "Metodo: download con `src/scripts/sardegnasalute/download.py`.")


def _cell(value) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def _files(root: Path, name: str) -> list[tuple[Path, dict]]:
    """File scaricati di un dataset, con il sidecar di provenienza."""
    folder = root / "data/raw/sardegnasalute" / DATASETS[name]["sezione"] / name
    return [(p.with_name(p.name.removesuffix(".provenance.json")), json.loads(p.read_text(encoding="utf-8")))
            for p in sorted(folder.glob("*.provenance.json"))]


def _read_csv(path: Path) -> tuple[str, list[list[str]]]:
    content = path.read_bytes()
    try:
        encoding, text = "utf-8", content.decode("utf-8-sig")
    except UnicodeDecodeError:
        encoding, text = "cp1252", content.decode("cp1252")
    return encoding, list(csv.reader(io.StringIO(text), delimiter=";"))


def _read_xlsx(path: Path) -> list[list]:
    """Intestazione e righe di dati: salta il titolo e la riga 'totale'."""
    sheet = openpyxl.load_workbook(path, read_only=True).active
    rows = [list(r) for r in sheet.iter_rows(values_only=True)]
    start = next(i for i, r in enumerate(rows) if "TITOLARE" in r)
    header = [c for c in rows[start] if c]
    body = [r[: len(header)] for r in rows[start + 1:]
            if any(v not in (None, "") for v in r) and r[0] != "totale"]
    return [header] + body


def _table(rows: list[list], descriptions: dict[str, str]) -> list[str]:
    header, body = rows[0], rows[1:]
    out = ["| Colonna | Descrizione della fonte | Non vuoti | Distinti | Esempio |", "|---|---|---|---|---|"]
    domains = []
    for i, column in enumerate(header):
        values = [str(r[i]).strip() for r in body if r[i] not in (None, "")]
        distinct = sorted(set(values))
        safe = column in SAFE_COLUMNS
        example = _cell(values[0][:40]) if safe and values else ""
        out.append(f"| `{column}` | {_cell(descriptions.get(column, ''))} | {len(values)}/{len(body)} "
                   f"| {len(distinct)} | {example} |")
        if safe and 1 < len(distinct) <= MAX_LISTED:
            domains.append(f"- `{column}`: {', '.join(_cell(v) for v in distinct)}")
    return out + (["", "Valori:", ""] + domains if domains else [])


def profile(root: Path) -> str:
    out = ["# Profilo Sardegna Salute", "",
           "<!-- generato da src.scripts.sardegnasalute.describe: non modificare a mano -->", "", CONTEXT]
    for name in DATASETS:
        files = _files(root, name)
        data = next(((p, prov) for p, prov in files if prov["ruolo"] == "dataset"), None)
        if data is None:
            continue
        path, prov = data
        descriptions = {}
        for p, other in files:
            if other["ruolo"] == "descrizione":
                descriptions = {r[0]: r[1] for r in _read_csv(p)[1][1:]}
        if path.suffix == ".xlsx":
            fmt, rows = "XLSX", _read_xlsx(path)
        else:
            encoding, rows = _read_csv(path)
            fmt = f"CSV, separatore `;`. Codifica: {encoding}"
        out += ["", f"## {TITLES[name]}", "",
                f"`{name}/{path.name}`: {len(rows) - 1} righe. Formato: {fmt}. Licenza: {prov['license']}.", ""]
        out += [f"- {n}" for n in NOTES[name]] + [""]
        out += _table(rows, descriptions)
    return "\n".join(out) + "\n"


def _lit(text: str) -> str:
    return json.dumps(text, ensure_ascii=False)


def _rights(licence: str) -> str:
    if licence == "non trovata":
        return "Licenza non trovata: nessun riferimento diretto al file."
    return f"Licenza: {licence}"


def dcat(root: Path) -> str:
    out = ["# generato da src.scripts.sardegnasalute.describe: non modificare a mano",
           "@prefix dcat: <http://www.w3.org/ns/dcat#> .",
           "@prefix dct: <http://purl.org/dc/terms/> .",
           "@prefix prov: <http://www.w3.org/ns/prov#> .",
           "@prefix spdx: <http://spdx.org/rdf/terms#> .",
           "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> ."]
    for name in DATASETS:
        files = _files(root, name)
        if not files:
            continue
        dists = ["\n".join([
            "    [ a dcat:Distribution ;",
            f"      dct:title {_lit(path.name)} ;",
            f"      dcat:accessURL <{prov['url'].replace(' ', '%20')}> ;",
            f"      dcat:mediaType <https://www.iana.org/assignments/media-types/{MEDIA_TYPES[path.suffix]}> ;",
            f"      prov:generatedAtTime {_lit(prov['retrieved_at'])}^^xsd:dateTime ;",
            "      spdx:checksum [ a spdx:Checksum ; spdx:algorithm spdx:checksumAlgorithm_sha256 ; "
            f"spdx:checksumValue {_lit(prov['sha256'])} ] ]"]) for path, prov in files]
        prov = files[0][1]
        out += ["", f"<urn:kg-sardegna:dataset:sardegnasalute-{name}> a dcat:Dataset ;",
                f"  dct:title {_lit(TITLES[name])}@it ;",
                f"  dct:description {_lit(' '.join(NOTES[name]).replace('`', ''))}@it ;",
                "  dct:publisher <https://www.sardegnasalute.it/> ;",
                f"  dcat:landingPage <{prov['source_page']}> ;",
                f"  dct:rights {_lit(_rights(prov['license']))}@it ;",
                "  dct:spatial \"Sardegna\"@it ;",
                "  dcat:keyword \"sanità\"@it, \"Sardegna\"@it ;",
                "  dcat:distribution", ",\n".join(dists) + " ."]
    return "\n".join(out) + "\n"


def run(root: Path = REPO_ROOT) -> None:
    for relative, build in (("data/profile/sardegnasalute.md", profile),
                            ("Metadata/datasets/sardegnasalute.ttl", dcat)):
        dest = root / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(build(root), encoding="utf-8")
        print(f"scritto {relative}")


if __name__ == "__main__":
    run()
