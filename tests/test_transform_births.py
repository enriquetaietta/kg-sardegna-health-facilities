"""CEDAP transformation (hospitals, maternity units, delivery observations), checked on the D-36 figures."""

import csv
import tempfile
import unittest
from collections import defaultdict
from pathlib import Path

from src.scripts.common import tables
from src.scripts.istat.situas import transform as territories
from src.scripts.sardegnasalute import transform


class BirthsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.out = Path(tmp.name)
        territories.run(cls.out)
        transform.run(cls.out)

    def table(self, name):
        with open(self.out / f"{name}.csv", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))

    def totals(self):
        return {r["unit"]: r for r in self.table("delivery_observations") if not r["deliveryMethod"]}

    def test_it_needs_the_municipalities_first(self):
        with tempfile.TemporaryDirectory() as empty, self.assertRaisesRegex(SystemExit, "situas.transform"):
            transform.run(Path(empty))

    def test_sources_include_those_of_the_table_it_reads(self):
        sources = tables.sources_of(self.out, "delivery_observations")
        self.assertEqual([s.split("/")[0] for s in sources], ["istat", "istat", "sardegnasalute", "sardegnasalute"])
        self.assertEqual(tables.sources_of(self.out, "municipalities"), sources[:2])

    def test_eleven_units_each_in_a_hospital_and_a_municipality(self):
        units = self.table("maternity_units")
        hospitals = {r["id"] for r in self.table("hospitals")}
        municipalities = {r["id"] for r in self.table("municipalities")}
        self.assertEqual(len(units), 11)
        self.assertTrue(all(u["hospital"] in hospitals and u["municipality"] in municipalities for u in units))

    def test_figures_expected_from_d36(self):
        totals = self.totals()
        self.assertEqual(len(totals), 8)
        self.assertEqual(sum(int(r["deliveryCount"]) for r in totals.values()), 2327)
        self.assertEqual(sum(int(r["deliveryCount"]) > 500 for r in totals.values()), 1)
        self.assertEqual(totals["cedap-sassari-cliniche"]["monthsCovered"], "2")
        self.assertEqual(totals["cedap-san-gavino"]["monthsCovered"], "7")
        self.assertEqual({r["referenceYear"] for r in totals.values()}, {"2026"})

    def test_counts_by_method_add_up_to_the_total(self):
        by_method = defaultdict(int)
        for r in self.table("delivery_observations"):
            if r["deliveryMethod"]:
                by_method[r["unit"]] += int(r["deliveryCount"])
        self.assertEqual(dict(by_method), {u: int(r["deliveryCount"]) for u, r in self.totals().items()})

    def test_empty_method_is_not_left_empty(self):
        self.assertIn("deliveryMethodNotSpecified",
                      {r["deliveryMethod"] for r in self.table("delivery_observations")})

    def test_log_counts_what_is_left_out(self):
        self.assertIn("year other than 2026", (self.out / "births_log.md").read_text(encoding="utf-8"))

    def test_output_is_reproducible(self):
        before = {p.name: p.read_text(encoding="utf-8") for p in self.out.iterdir()}
        transform.run(self.out)
        self.assertEqual(before, {p.name: p.read_text(encoding="utf-8") for p in self.out.iterdir()})


if __name__ == "__main__":
    unittest.main()
