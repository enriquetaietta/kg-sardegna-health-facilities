"""Genera profilo e metadati DCAT dei dataset SITUAS usati dal progetto, dagli estratti versionati.

    python -m src.scripts.istat.situas.describe

Output (rigenerabili, senza data di esecuzione):
    data/profile/istat/situas.md          colonne, completezza, esempi, limiti
    Metadata/datasets/istat-situas.ttl    un dcat:Dataset per pfun, una dcat:Distribution per file
"""

import json
from pathlib import Path

from src.scripts.common.raw_writer import REPO_ROOT
from src.scripts.istat.situas.download import LICENSE, PFUN_ANAGRAFICA, PFUN_VARIAZIONI

PFUN_DESCRIBED = PFUN_ANAGRAFICA + [73] + PFUN_VARIAZIONI  # 73 feeds the graph (coastal municipalities)
SOURCE_PAGE = "https://situas.istat.it/"
LICENSE_NOTE = f"Licenza {LICENSE}: nessun riferimento diretto a SITUAS o alla sua API."
TITLES = {61: "Comuni: codici e denominazioni (SITUAS pfun-61)",
          73: "Comuni: caratteristiche del territorio (SITUAS pfun-73)",
          129: "Variazioni amministrative dei comuni dal 1991 (SITUAS pfun-129)"}
NOTES = {
    61: ["Una riga per comune; chiave `PRO_COM_T`, controllo `COD_CATASTO`.",
         "Il KG usa i comuni 2026; le annate precedenti servono alla riconduzione dei codici (D-28).",
         "Nessuna coordinata né confine: non basta per le distanze tra comuni."],
    73: ["Una riga per comune; chiave `PRO_COM_T`.",
         "Il KG usa solo il comune litoraneo (`COM_LIT`)."],
    129: ["Una riga per evento; la riconduzione segue `PRO_COM_T` → `PRO_COM_T_REL` in ordine di data.",
          "Estratto Sardegna filtrato per sigla delle province (il dataset non ha `COD_REG`).",
          "Non entra nel grafo (D-28)."],
}
CONTEXT = ("Fonte: ISTAT, SITUAS, API pubblica. Perimetro: Sardegna. Metodo: download con "
           "`src/scripts/istat/situas/download.py`, filtro lato client.")


def _files(root: Path, pfun: int) -> list[Path]:
    return sorted((root / "data/raw/istat/situas").glob(f"*/pfun-{pfun}.reg20.json"))


def _read(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _cell(value) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def profile(root: Path) -> str:
    out = ["# Profilo SITUAS", "", "<!-- generato da src.scripts.istat.situas.describe: non modificare a mano -->",
           "", CONTEXT, "", f"Licenza: {LICENSE} (nessun riferimento diretto a SITUAS o alla sua API)."]
    for pfun in PFUN_DESCRIBED:
        files = _files(root, pfun)
        if not files:
            continue
        last = files[-1]
        rows = _read(last)
        columns = _read(last.with_name(f"pfun-{pfun}.columns.json"))["COL_DETAILS"]
        labels = {c["COLNAME"]: c.get("LABEL", "") for c in columns}
        anni = [f.parent.name for f in files]
        out += ["", f"## {TITLES[pfun]}", "",
                f"Annate: {anni[0]}-{anni[-1]} ({len(anni)} file). Colonne descritte sul file {anni[-1]}, "
                f"{len(rows)} righe.", ""]
        out += [f"- {n}" for n in NOTES[pfun]]
        out += ["", "| Colonna | Etichetta della fonte | Non vuoti | Distinti | Esempio |", "|---|---|---|---|---|"]
        for key in rows[0] if rows else []:
            values = [str(r[key]) for r in rows if r.get(key) not in (None, "")]
            out.append(f"| `{key}` | {_cell(labels.get(key, ''))} | {len(values)}/{len(rows)} | {len(set(values))} "
                       f"| {_cell(values[0][:40]) if values else ''} |")
    return "\n".join(out) + "\n"


def _lit(text: str) -> str:
    return json.dumps(text, ensure_ascii=False)


def dcat(root: Path) -> str:
    out = ["# generato da src.scripts.istat.situas.describe: non modificare a mano",
           "@prefix dcat: <http://www.w3.org/ns/dcat#> .",
           "@prefix dct: <http://purl.org/dc/terms/> .",
           "@prefix prov: <http://www.w3.org/ns/prov#> .",
           "@prefix spdx: <http://spdx.org/rdf/terms#> .",
           "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> ."]
    for pfun in PFUN_DESCRIBED:
        files = _files(root, pfun)
        if not files:
            continue
        dists = []
        for f in files:
            prov = _read(f.with_name(f.name + ".provenance.json"))
            dists.append("\n".join([
                "    [ a dcat:Distribution ;",
                f"      dct:title {_lit(f'{f.parent.name}/{f.name}')} ;",
                f"      dcat:accessURL <{prov['url'].replace(' ', '%20')}> ;",
                "      dcat:mediaType <https://www.iana.org/assignments/media-types/application/json> ;",
                f"      prov:generatedAtTime {_lit(prov['retrieved_at'])}^^xsd:dateTime ;",
                f"      spdx:checksum [ a spdx:Checksum ; spdx:algorithm spdx:checksumAlgorithm_sha256 ; "
                f"spdx:checksumValue {_lit(prov['sha256'])} ] ]"]))
        out += ["", f"<urn:kg-sardegna:dataset:istat-situas-pfun-{pfun}> a dcat:Dataset ;",
                f"  dct:title {_lit(TITLES[pfun])}@it ;",
                f"  dct:description {_lit(' '.join(NOTES[pfun]).replace('`', ''))}@it ;",
                "  dct:publisher <https://www.istat.it/> ;",
                f"  dcat:landingPage <{SOURCE_PAGE}> ;",
                f"  dct:rights {_lit(LICENSE_NOTE)}@it ;",
                "  dct:spatial \"Sardegna\"@it ;",
                "  dcat:keyword \"comuni\"@it, \"Sardegna\"@it, \"codici ISTAT\"@it ;",
                "  dcat:distribution", ",\n".join(dists) + " ."]
    return "\n".join(out) + "\n"


def run(root: Path = REPO_ROOT) -> None:
    for relative, build in (("data/profile/istat/situas.md", profile), ("Metadata/datasets/istat-situas.ttl", dcat)):
        dest = root / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(build(root), encoding="utf-8")
        print(f"scritto {relative}")


if __name__ == "__main__":
    run()
