"""SITUAS transformation (municipalities, provinces, region), checked on the versioned raw files."""

import csv
import tempfile
import unittest
from pathlib import Path

from src.scripts.common import tables
from src.scripts.istat.situas import transform


class TerritoriesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.out = Path(tmp.name)
        transform.run(cls.out)

    def table(self, name):
        with open(self.out / f"{name}.csv", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))

    def test_it_writes_only_territory_outputs(self):
        self.assertEqual(sorted(p.name for p in self.out.iterdir()),
                         ["municipalities.csv", "provinces.csv", "regions.csv", "sources.json",
                          "territories_log.md"])

    def test_territories(self):
        municipalities = self.table("municipalities")
        self.assertEqual(len(municipalities), 377)
        self.assertEqual(len({r["id"] for r in municipalities}), 377)
        self.assertEqual(sum(r["isCoastal"] == "true" for r in municipalities), 71)
        self.assertEqual(sorted(r["provinceType"] for r in self.table("provinces")), ["1"] * 6 + ["3"] * 2)
        self.assertEqual(len(self.table("regions")), 1)

    def test_each_table_records_the_raw_files_it_was_read_from(self):
        expected = ["istat/situas/2026/pfun-61.reg20.json", "istat/situas/2026/pfun-73.reg20.json"]
        for name in ("municipalities", "provinces", "regions"):
            self.assertEqual(tables.sources_of(self.out, name), expected, name)

    def test_column_missing_from_the_dictionary_stops_the_step(self):
        with self.assertRaises(ValueError):
            tables.check_columns("situas/pfun-61", ["PRO_COM_T", "NEW_COLUMN"])

    def test_output_is_reproducible(self):
        before = {p.name: p.read_text(encoding="utf-8") for p in self.out.iterdir()}
        transform.run(self.out)
        self.assertEqual(before, {p.name: p.read_text(encoding="utf-8") for p in self.out.iterdir()})


if __name__ == "__main__":
    unittest.main()
