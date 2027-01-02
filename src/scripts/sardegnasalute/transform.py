"""CEDAP raw files → hospitals, maternity units and delivery observations tables.

    python -m src.scripts.sardegnasalute.transform

Needs data/derived/municipalities.csv (src.scripts.istat.situas.transform). Output in data/derived/:
hospitals.csv, maternity_units.csv, delivery_observations.csv and births_log.md.

The step stops if a source has a column that is not in the dictionary, if a value cannot be matched, or if
the counts by method do not add up to the total.
"""

from collections import defaultdict
from pathlib import Path

from rdflib import Graph
from rdflib.namespace import SKOS

from src.scripts.common import tables
from src.scripts.common.raw_writer import REPO_ROOT
from src.scripts.keys import resolve
from src.scripts.sardegnasalute.describe import _read_csv

YEAR = "2026"
OPENDATA = REPO_ROOT / "data/raw/sardegnasalute/opendata"
VOLUME = "volume-di-parti-per-punto-nascita"
METHOD = "volume-di-parti-per-modalita-e-per-punto-nascita"
FILES = {VOLUME: "CEDAP_Volume_Parti_Per_Punto_Nascita.csv",
         METHOD: "CEDAP_Volume_Parti_Per_Punto_Nascita_E_Modalita.csv"}
ONTOLOGY = REPO_ROOT / "Phase 3 - Knowledge Definition/kg-sardegna-health.ttl"
NOT_SPECIFIED = "deliveryMethodNotSpecified"


def _read(dataset: str, read_files: set[str]) -> list[dict]:
    path = OPENDATA / dataset / FILES[dataset]
    read_files.add(path.relative_to(tables.RAW).as_posix())
    _, rows = _read_csv(path)
    tables.check_columns(f"sardegnasalute/{dataset}", rows[0])
    return [dict(zip(rows[0], (v.strip() for v in r))) for r in rows[1:]]


def facilities(names: set[str], municipalities: list[dict]) -> dict[str, list[dict]]:
    """TEMPORARY WORKAROUND (D-56): hospitals derived from the birth dataset.

    Hospitals must come from the Ministry of Health registry. Deriving them from CEDAP point names must be
    removed when that registry is integrated: births will only link to registry hospitals by HSP11 code.
    """
    by_code = {m["municipalityCode"]: m["id"] for m in municipalities}
    hospitals, units = [], []
    for name in sorted(names):
        point = resolve.birth_point(name)
        hospital, place = point["birth_point_id"], by_code[point["comune_pro_com_t"]]
        hospitals.append({"id": hospital, "facilityName": name,
                          "hsp11": f"{point['hsp11_code']}-{point['hsp11_subcode']}", "municipality": place})
        units.append({"id": f"cedap-{hospital}", "label": f"Punto nascita, {name}", "hospital": hospital,
                      "municipality": place})
    return {"hospitals": hospitals, "maternity_units": units}


def _methods() -> dict[str, str]:
    """Source value → concept name, from the skos:notation values of the ontology."""
    graph = Graph().parse(ONTOLOGY)
    return {str(value): str(concept).split("#")[1] for concept, value in graph.subject_objects(SKOS.notation)}


def observations(volume: list[dict], by_method: list[dict], rules: list[tuple]) -> list[dict]:
    concepts = _methods()
    totals, months, counts = defaultdict(int), defaultdict(set), defaultdict(int)
    for dataset, rows in ((VOLUME, volume), (METHOD, by_method)):
        current = [r for r in rows if r["ANNO"] == YEAR]
        rules.append((dataset, f"year other than {YEAR}: discarded (D-28)", len(rows), len(current)))
    for r in volume:
        if r["ANNO"] == YEAR:
            unit = "cedap-" + resolve.birth_point(r["PUNTO DI NASCITA"])["birth_point_id"]
            totals[unit] += int(r["VOLUME DEI PARTI"])
            months[unit].add(r["MESE"])
    empty = 0
    for r in by_method:
        if r["ANNO"] != YEAR:
            continue
        unit = "cedap-" + resolve.birth_point(r["PUNTO DI NASCITA"])["birth_point_id"]
        value = r["TIPOLOGIA PARTO"]
        empty += not value
        if value and value not in concepts:
            raise ValueError(f"delivery method without a concept: {value!r}")
        counts[unit, concepts[value] if value else NOT_SPECIFIED] += int(r["NUMERO PARTI"])
    rules.append((METHOD, f"empty method → {NOT_SPECIFIED} ({YEAR} rows)", empty, empty))
    for unit, total in totals.items():
        parts = sum(n for (u, _), n in counts.items() if u == unit)
        if parts != total:
            raise ValueError(f"{unit}: sum by method {parts} differs from total {total}")

    def row(unit, method, count):
        suffix = f"-{tables.slug(method)}" if method else ""
        return {"id": f"{unit}-{YEAR}{suffix}", "unit": unit, "referenceYear": YEAR, "deliveryMethod": method,
                "deliveryCount": count, "monthsCovered": len(months[unit])}

    out = [row(u, "", n) for u, n in totals.items()] + [row(u, m, n) for (u, m), n in counts.items()]
    rules.append((f"deliveries {YEAR}", "months summed into yearly observations",
                  f"{sum(map(len, months.values()))} monthly rows",
                  f"{len(totals)} totals, {len(counts)} by method"))
    return sorted(out, key=lambda r: r["id"])


def run(out: Path = tables.DERIVED) -> None:
    municipalities = out / "municipalities.csv"
    if not municipalities.exists():
        raise SystemExit(f"{municipalities} missing: run python -m src.scripts.istat.situas.transform first")
    # this step also reads a derived table, so it inherits the sources of that table
    read_files = set(tables.sources_of(out, "municipalities"))
    volume, by_method = _read(VOLUME, read_files), _read(METHOD, read_files)
    rules: list[tuple] = []
    result = facilities({r["PUNTO DI NASCITA"] for r in volume}, tables.read(municipalities))
    result["delivery_observations"] = observations(volume, by_method, rules)
    tables.write(out, result, read_files)
    rules.append(("birth_points.csv", "TEMPORARY: hospitals derived from birth point names, to be replaced by the "
                  "Ministry of Health registry (D-56)", len(result["hospitals"]), len(result["hospitals"])))
    tables.write_log(out / "births_log.md", "Births log", "src.scripts.sardegnasalute.transform", result, rules)


if __name__ == "__main__":
    run()
