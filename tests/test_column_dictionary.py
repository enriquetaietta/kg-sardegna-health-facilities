"""Il dizionario colonne copre tutte le colonne dei dataset versionati ed è coerente con le CQ."""

import csv
import json
import unittest

from src.scripts.common.raw_writer import REPO_ROOT
from src.scripts.sardegnasalute.describe import _read_csv
from src.scripts.sardegnasalute.download import DATASETS


def dictionary():
    with open(REPO_ROOT / "mapping/column_dictionary.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def source_columns():
    found = set()
    for path in (REPO_ROOT / "data/raw/istat/situas").glob("*/pfun-*.reg20.json"):
        for row in json.loads(path.read_text(encoding="utf-8")):
            found |= {(f"situas/{path.name.split('.')[0]}", c) for c in row}
    for name, spec in DATASETS.items():
        folder = REPO_ROOT / "data/raw/sardegnasalute" / spec["sezione"] / name
        for side in folder.glob("*.provenance.json"):
            if json.loads(side.read_text(encoding="utf-8"))["ruolo"] != "dataset":
                continue
            path = side.with_name(side.name.removesuffix(".provenance.json"))
            header = _read_csv(path)[1][0]
            found |= {(f"sardegnasalute/{name}", c) for c in header}
    return found


def cq_columns():
    with open(REPO_ROOT / "Documentation/traceability.csv", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            for part in filter(None, row["source_columns"].split("; ")):
                dataset, columns = part.split(": ")
                yield from ((dataset, c) for c in columns.split(", "))


class ColumnDictionaryTest(unittest.TestCase):
    def test_exactly_one_row_per_source_column(self):
        keys = [(r["dataset"], r["source_column"]) for r in dictionary() if r["status"] != "derived"]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual(set(keys), source_columns())

    def test_columns_traced_to_a_cq_are_not_excluded(self):
        status = {(r["dataset"], r["source_column"]): r["status"] for r in dictionary()}
        self.assertEqual([k for k in cq_columns() if status.get(k) not in ("used", "processing")], [])

    def test_each_status_has_the_fields_it_needs(self):
        required = {"used": ("term", "datatype", "label_en", "label_it"),
                    "derived": ("term", "datatype", "label_en", "label_it", "note"),
                    "processing": ("datatype", "note"),
                    "excluded": ("reason",)}
        for r in dictionary():
            self.assertIn(r["status"], required, r)
            self.assertTrue(all(r[k] for k in required[r["status"]]), r)
            if r["status"] in ("processing", "excluded"):
                self.assertEqual(r["term"], "", r)

    def test_month_is_only_processed_and_coverage_is_computed(self):
        birth = [r for r in dictionary() if "volume-di-parti" in r["dataset"]]
        # months covered are counted on the volume file only
        self.assertEqual({r["dataset"].split("/")[1]: r["status"] for r in birth if r["source_column"] == "MESE"},
                         {"volume-di-parti-per-punto-nascita": "processing",
                          "volume-di-parti-per-modalita-e-per-punto-nascita": "excluded"})
        self.assertEqual(sum(r["term"] == "monthsCovered" for r in birth), 2)

    def test_a_term_has_one_datatype_and_one_label(self):
        seen = {}
        for r in dictionary():
            if r["term"]:
                value = (r["datatype"], r["label_en"], r["label_it"])
                self.assertEqual(seen.setdefault(r["term"], value), value, r["term"])

    def test_terms_in_the_graph_have_a_concept_from_a_declared_source(self):
        anchors = {}
        for r in dictionary():
            if r["term"]:
                self.assertRegex(r["concept_ref"], r"^(ontopia:\w+|oewn:\d{8}-[nasvr]|nhs:\w+|gap)$", r["term"])
                self.assertEqual(anchors.setdefault(r["term"], r["concept_ref"]), r["concept_ref"], r["term"])
            else:
                self.assertEqual(r["concept_ref"], "", r)

    def test_source_counts_deliveries_not_newborns(self):
        terms = {r["term"] for r in dictionary() if r["source_column"] in ("VOLUME DEI PARTI", "NUMERO PARTI")}
        self.assertEqual(terms, {"deliveryCount"})

    def test_personal_columns_are_excluded(self):
        status = {r["source_column"]: r["status"] for r in dictionary()}
        for column in ("DENOMINAZIONE STRUTTURA",):
            self.assertEqual(status[column], "excluded")


if __name__ == "__main__":
    unittest.main()
