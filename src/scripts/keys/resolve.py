"""Chiavi di collegamento tra i dataset (D-38).

Le corrispondenze curate a mano stanno in `mapping/*.csv`. Un valore che non si aggancia
solleva UnknownKey: non si scarta in silenzio.
"""

import csv
import json
import re
from functools import cache

from src.scripts.common.raw_writer import REPO_ROOT

MAPPING = REPO_ROOT / "mapping"
SITUAS_COMUNI = REPO_ROOT / "data/raw/istat/situas/2026/pfun-61.reg20.json"


class UnknownKey(KeyError):
    """Valore di una fonte senza corrispondenza."""


def _norm_name(name: str) -> str:
    return " ".join(str(name).replace("\u2019", "'").split()).casefold()


def _norm_address(address: str) -> str:
    return " ".join(re.sub(r"[^\w]+", " ", str(address).casefold()).split())


def _table(name: str) -> list[dict]:
    with open(MAPPING / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


@cache
def comuni() -> dict[str, str]:
    """Nome normalizzato del comune 2026 → PRO_COM_T."""
    rows = json.loads(SITUAS_COMUNI.read_text(encoding="utf-8"))
    return {_norm_name(r["COMUNE"]): r["PRO_COM_T"] for r in rows}


@cache
def _aliases() -> dict[str, str]:
    return {_norm_name(r["source_value"]): _norm_name(r["comune"]) for r in _table("comune_aliases.csv")}


def comune_code(name: str) -> str:
    key = _norm_name(name)
    try:
        return comuni()[_aliases().get(key, key)]
    except KeyError:
        raise UnknownKey(f"comune non riconosciuto: {name!r}") from None


@cache
def _asl() -> dict[tuple[str, str], str]:
    return {(r["source"], r["source_value"]): r["asl_code"] for r in _table("asl.csv")}


def asl_code(source: str, value) -> str:
    """source: 'private' (colonna ASL dell'XLSX) oppure 'opendata' (codice azienda)."""
    try:
        return _asl()[source, str(value).strip()]
    except KeyError:
        raise UnknownKey(f"ASL non riconosciuta: {source} {value!r}") from None


@cache
def _birth_points() -> dict[str, dict]:
    return {_norm_name(r["cedap_name"]): r for r in _table("birth_points.csv")}


def birth_point(cedap_name: str) -> dict:
    try:
        return _birth_points()[_norm_name(cedap_name)]
    except KeyError:
        raise UnknownKey(f"punto nascita non riconosciuto: {cedap_name!r}") from None


def site_key(registro: str, comune: str, address: str) -> tuple[str, str, str]:
    """Sede privata: numero di registro, codice comune, indirizzo normalizzato."""
    return str(registro).strip(), comune_code(comune), _norm_address(address)
