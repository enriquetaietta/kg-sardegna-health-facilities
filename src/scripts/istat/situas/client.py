"""Client minimale per le API pubbliche SITUAS (ISTAT).

Dati:      GET  https://situas-servizi.istat.it/publish/reportspooljson?pfun=<id>&pdata=<gg/mm/aaaa>
Conteggio: GET  .../reportspooljsoncount
Metadati:  GET  .../anagrafica_report_metadato_web
Catalogo:  POST https://situas.istat.it/ShibO2Module/api/Report/ReportByUrl {"url": "get_elenco_microservizi"}
"""

import json

import requests

DATA_BASE_URL = "https://situas-servizi.istat.it/publish"
CATALOGUE_URL = "https://situas.istat.it/ShibO2Module/api/Report/ReportByUrl"

_HEADERS = {"Content-Type": "application/json", "Accept": "application/json"}
_TIMEOUT = 120


def _loads(text: str):
    # SITUAS inserisce \r\n non escapati nei campi testuali: strict=False li accetta.
    return json.loads(text, strict=False)


def data_url(pfun: int, pdata: str) -> str:
    return f"{DATA_BASE_URL}/reportspooljson?pfun={pfun}&pdata={pdata}"


def get_catalogue() -> list[dict]:
    """Elenco dei dataset SITUAS disponibili."""
    r = requests.post(CATALOGUE_URL, json={"url": "get_elenco_microservizi"}, headers=_HEADERS, timeout=_TIMEOUT)
    r.raise_for_status()
    data = r.json()
    if isinstance(data, str):  # risposta double-encoded
        data = json.loads(data)
    return data["items"]


def get_count(pfun: int, pdata: str) -> int:
    r = requests.get(f"{DATA_BASE_URL}/reportspooljsoncount", params={"pfun": pfun, "pdata": pdata},
                     headers=_HEADERS, timeout=_TIMEOUT)
    r.raise_for_status()
    data = _loads(r.text)
    inner = data.get("resultset") if isinstance(data, dict) else data
    return int(next(iter(inner[0].values())))


def get_records(pfun: int, pdata: str) -> list[dict]:
    """Tutti i record in una sola richiesta (nessuna paginazione: l'offset `pdatada`
    dell'API non è affidabile; la completezza si verifica con get_count)."""
    r = requests.get(f"{DATA_BASE_URL}/reportspooljson", params={"pfun": pfun, "pdata": pdata},
                     headers=_HEADERS, timeout=_TIMEOUT)
    r.raise_for_status()
    data = _loads(r.text)
    if isinstance(data, list):
        return data
    return data.get("resultset") or data.get("items", [])


def get_period_records(pfun: int, data_da: str, data_a: str) -> list[dict]:
    """Record di un dataset di tipo PERIODO (variazioni), con parametri pdatada/pdataa."""
    r = requests.get(f"{DATA_BASE_URL}/reportspooljson", params={"pfun": pfun, "pdatada": data_da, "pdataa": data_a},
                     headers=_HEADERS, timeout=_TIMEOUT)
    r.raise_for_status()
    data = _loads(r.text)
    if isinstance(data, list):
        return data
    return data.get("resultset") or data.get("items", [])


def period_url(pfun: int, data_da: str, data_a: str) -> str:
    return f"{DATA_BASE_URL}/reportspooljson?pfun={pfun}&pdatada={data_da}&pdataa={data_a}"


def get_metadata(pfun: int, pdata: str) -> dict:
    """Metadati del report (nome, descrizione, dettaglio colonne)."""
    r = requests.get(f"{DATA_BASE_URL}/anagrafica_report_metadato_web", params={"pfun": pfun, "pdata": pdata},
                     headers=_HEADERS, timeout=_TIMEOUT)
    r.raise_for_status()
    data = _loads(r.text)
    return {"COL_DETAILS": data} if isinstance(data, list) else data
