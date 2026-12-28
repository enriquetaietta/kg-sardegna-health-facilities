"""Scarica dataset SITUAS in data/raw/istat/situas/<anno>/.

Senza argomenti scarica la selezione del progetto, solo Sardegna, senza input umano:
    python -m src.scripts.istat.situas.download
        pfun-61 (anagrafica comuni) per gli anni 2010-2026
        pfun-129 (variazioni dei comuni dal 1991) fino alla data di lancio
I file già presenti non vengono riscaricati (--force per farlo).

A richiesta:
    --pfun 73 74            anagrafici (anno di default: 2026)
    --pfun 98 104 105       variazioni
    --alla-data gg/mm/aaaa  limite delle variazioni (default: data di lancio)
    --variazioni            tutti i dataset di variazioni (129, 98, 104, 105, 112-114)
    --anno 2025             altro anno per gli anagrafici
    --nazionale             senza filtro regionale
    --catalogue             catalogo dei dataset SITUAS

L'API non filtra lato server: si scarica l'intero pfun e si tiene la regione (default 20, Sardegna),
salvando in pfun-<id>.reg<codice>.json (versionabile in git).

Output per ogni pfun:
    pfun-<id>[.reg<cod>].json            record
    pfun-<id>.columns.json               metadati di colonna/report
    pfun-<id>[.reg<cod>].json.provenance.json   URL, data scarico, sha256, n. record, conteggio atteso
"""

import argparse
import json
import sys
from datetime import date, datetime

from src.scripts.common.raw_writer import raw_path, save_raw
from src.scripts.istat.situas import client

FONTE, PORTALE = "istat", "situas"

# Selezione del progetto: è ciò che lo script scarica senza argomenti.
ANNO_KG = 2026                          # il KG è una fotografia al 2026 (D-28)
ANNI_ANAGRAFICA = range(2010, ANNO_KG + 1)
PFUN_ANAGRAFICA = [61]                  # pfun-73 e pfun-74 solo a richiesta (D-29)
PFUN_VARIAZIONI = [129]                 # gli altri dataset di variazioni solo a richiesta
REGIONE_KG = 20                         # Sardegna
LICENSE = "non trovata"                 # nessun riferimento diretto a SITUAS o alla sua API (D-31)


def _dump(obj) -> bytes:
    return json.dumps(obj, ensure_ascii=False).encode("utf-8")


# Dataset di variazioni (SITUAS). DATA: lista cumulativa alla data (pdata); PERIODO: pdatada/pdataa.
# 129 = tutte le variazioni dei comuni dal 1991; 98 = comuni soppressi (con codice catastale);
# 104 = cambi di denominazione; 105 = cambi di codice; 112-114 = province costituite/soppresse/denominazione.
VARIAZIONI = [(129, "DATA"), (98, "PERIODO"), (104, "PERIODO"), (105, "PERIODO"),
              (112, "PERIODO"), (113, "PERIODO"), (114, "PERIODO")]
HISTORY_START = "17/03/1861"

# Questi dataset non hanno COD_REG: si filtra per sigla automobilistica delle province sarde
# (storiche e attuali), sul lato dell'evento o sul lato _REL (stessa riga, entità correlata).
SIGLE_PER_REGIONE = {20: {"SS", "NU", "CA", "OR", "OT", "OG", "VS", "CI", "MD", "SU"}}
SIGLA_FIELDS = ("SIGLA_AUTOMOBILISTICA", "SIGLA_AUTOMOBILISTICA_REL", "SIGLA_UTS", "SIGLA_UTS_REL")


def _filter_by_sigla(records: list[dict], regione: int) -> list[dict]:
    sigle = SIGLE_PER_REGIONE[regione]
    return [r for r in records if any(r.get(f) in sigle for f in SIGLA_FIELDS)]


def download_variazione(pfun: int, force: bool = False, regione: int | None = REGIONE_KG,
                        alla_data: str | None = None) -> None:
    """Un dataset di variazioni fino ad alla_data (default: oggi), nella cartella di quell'anno."""
    data_a = alla_data or date.today().strftime("%d/%m/%Y")
    anno = datetime.strptime(data_a, "%d/%m/%Y").year
    suffix = f".reg{regione}" if regione is not None else ""
    dest = raw_path(FONTE, PORTALE, anno, f"pfun-{pfun}{suffix}.json")
    if dest.exists() and not force:
        print(f"variazioni pfun={pfun}: già presente, salto (--force per riscaricare)")
        return
    if dict(VARIAZIONI)[pfun] == "DATA":
        records, url = client.get_records(pfun, data_a), client.data_url(pfun, data_a)
        extra = {"pdata": data_a, "license": LICENSE}
    else:
        records = client.get_period_records(pfun, HISTORY_START, data_a)
        url = client.period_url(pfun, HISTORY_START, data_a)
        extra = {"pdatada": HISTORY_START, "pdataa": data_a, "license": LICENSE}
    if regione is not None:
        extra.update(filter=f"sigla in {sorted(SIGLE_PER_REGIONE[regione])} (lato evento o _REL)",
                     n_records_before_filter=len(records))
        records = _filter_by_sigla(records, regione)
    save_raw(dest, _dump(records), url, len(records), extra)
    save_raw(dest.with_name(f"pfun-{pfun}.columns.json"), _dump(client.get_metadata(pfun, data_a)),
             f"{client.DATA_BASE_URL}/anagrafica_report_metadato_web?pfun={pfun}&pdata={data_a}")
    print(f"variazioni pfun={pfun}: {len(records)} record -> {dest}")


def download_pfun(pfun: int, anno: int, force: bool = False, regione: int | None = None) -> None:
    pdata = f"01/01/{anno}"
    suffix = f".reg{regione}" if regione is not None else ""
    dest = raw_path(FONTE, PORTALE, anno, f"pfun-{pfun}{suffix}.json")
    if dest.exists() and not force:
        print(f"pfun={pfun} anno={anno}: già presente, salto (--force per riscaricare)")
        return
    expected = client.get_count(pfun, pdata)
    records = client.get_records(pfun, pdata)
    if len(records) != expected:
        sys.exit(f"ERRORE pfun={pfun} anno={anno}: scaricati {len(records)} record, attesi {expected}")
    extra = {"pdata": pdata, "expected_count": expected, "license": LICENSE}
    if regione is not None:
        if records and "COD_REG" not in records[0]:
            sys.exit(f"pfun={pfun}: il dataset non ha la colonna COD_REG, filtro non applicabile")
        extra.update(filter=f"COD_REG == {regione}", n_records_before_filter=len(records))
        records = [r for r in records if str(r.get("COD_REG")) == str(regione)]
    save_raw(dest, _dump(records), client.data_url(pfun, pdata), len(records), extra)
    save_raw(dest.with_name(f"pfun-{pfun}.columns.json"), _dump(client.get_metadata(pfun, pdata)),
             f"{client.DATA_BASE_URL}/anagrafica_report_metadato_web?pfun={pfun}&pdata={pdata}")
    print(f"pfun={pfun} anno={anno}: {len(records)} record -> {dest}")


def download_catalogue(anno: int) -> None:
    items = client.get_catalogue()
    dest = raw_path(FONTE, PORTALE, anno, "catalogue.json")
    save_raw(dest, _dump(items), client.CATALOGUE_URL, len(items))
    print(f"catalogo: {len(items)} dataset -> {dest}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--pfun", type=int, nargs="+", help="ID dataset SITUAS al posto della selezione del progetto")
    p.add_argument("--anno", type=int, nargs="+", help="anni degli anagrafici (pdata = 01/01/anno)")
    p.add_argument("--alla-data", help="limite delle variazioni, gg/mm/aaaa (default: data di lancio)")
    p.add_argument("--variazioni", action="store_true", help="scarica tutti i dataset di variazioni (129, 98, 104, 105, 112-114)")
    p.add_argument("--catalogue", action="store_true", help="scarica il catalogo dei dataset")
    territorio = p.add_mutually_exclusive_group()
    territorio.add_argument("--regione", type=int, default=REGIONE_KG, help="codice regione (default: 20, Sardegna)")
    territorio.add_argument("--nazionale", action="store_true", help="senza filtro regionale")
    p.add_argument("--force", action="store_true", help="riscarica anche se il file esiste")
    a = p.parse_args()
    regione = None if a.nazionale else a.regione

    if a.catalogue:
        download_catalogue(ANNO_KG)
    di_default = not (a.pfun or a.variazioni or a.catalogue)
    pfuns = PFUN_ANAGRAFICA + PFUN_VARIAZIONI if di_default else list(a.pfun or [])
    if a.variazioni:
        pfuns += [n for n, _ in VARIAZIONI if n not in pfuns]
    anni = a.anno or (ANNI_ANAGRAFICA if di_default else [ANNO_KG])
    for pfun in pfuns:
        if pfun in dict(VARIAZIONI):
            download_variazione(pfun, a.force, regione, a.alla_data)
        else:
            for anno in anni:
                download_pfun(pfun, anno, a.force, regione)


if __name__ == "__main__":
    main()
