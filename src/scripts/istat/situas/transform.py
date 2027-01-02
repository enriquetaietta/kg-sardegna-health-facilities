"""SITUAS raw files → municipalities, provinces and region tables.

    python -m src.scripts.istat.situas.transform

Output in data/derived/: regions.csv, provinces.csv, municipalities.csv and territories_log.md.
"""

import json
from pathlib import Path

from src.scripts.common import tables
from src.scripts.common.raw_writer import REPO_ROOT

RAW = REPO_ROOT / "data/raw/istat/situas/2026"


def _read(pfun: str, read_files: set[str]) -> list[dict]:
    path = RAW / f"{pfun}.reg20.json"
    read_files.add(path.relative_to(tables.RAW).as_posix())
    rows = json.loads(path.read_text(encoding="utf-8"))
    tables.check_columns(f"situas/{pfun}", rows[0])
    return rows


def territories(read_files: set[str]) -> dict[str, list[dict]]:
    """The three tables; the raw files read are added to `read_files`."""
    base = _read("pfun-61", read_files)
    coastal = {r["PRO_COM_T"]: r["COM_LIT"] for r in _read("pfun-73", read_files)}
    regions, provinces, municipalities = {}, {}, []
    for r in base:
        region, province = tables.slug(r["DEN_REG"]), tables.slug(r["DEN_UTS"])
        province_type = str(r["TIPO_UTS"])
        regions[region] = {"id": region, "regionCode": r["COD_REG"], "regionName": r["DEN_REG"]}
        provinces[province] = {"id": province, "provinceCode": r["COD_UTS"], "provinceName": r["DEN_UTS"],
                               "provinceType": province_type, "region": region,
                               "provinceClass": "MetropolitanCity" if province_type == "3" else "Province"}
        municipalities.append({"id": tables.slug(r["COMUNE"]), "municipalityCode": r["PRO_COM_T"],
                               "municipalityName": r["COMUNE"],
                               "isCoastal": "true" if str(coastal[r["PRO_COM_T"]]) == "1" else "false",
                               "province": province})
    if len({m["id"] for m in municipalities}) != len(municipalities):
        raise ValueError("two municipalities share the same slug")
    return {"regions": sorted(regions.values(), key=lambda r: r["id"]),
            "provinces": sorted(provinces.values(), key=lambda r: r["id"]),
            "municipalities": sorted(municipalities, key=lambda r: r["id"])}


def run(out: Path = tables.DERIVED) -> None:
    read_files: set[str] = set()
    result = territories(read_files)
    tables.write(out, result, read_files)
    tables.write_log(out / "territories_log.md", "Territories log", "src.scripts.istat.situas.transform", result)


if __name__ == "__main__":
    run()
