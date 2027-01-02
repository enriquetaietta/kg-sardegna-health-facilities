"""Profilo e metadati DCAT di SITUAS, generati dagli estratti versionati."""

import json
import tempfile
import unittest
from pathlib import Path

from src.scripts.istat.situas import describe


class DescribeTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.write("2025", "pfun-61", [{"PRO_COM_T": "090001", "COMUNE": "Uno"}])
        self.write("2026", "pfun-61", [{"PRO_COM_T": "112001", "COMUNE": "Uno"}])
        self.write("2026", "pfun-129", [{"PRO_COM_T": "090001", "PRO_COM_T_REL": "112001"}])
        self.write("2026", "pfun-73", [{"PRO_COM_T": "112001"}])
        self.write("2026", "pfun-74", [{"PRO_COM_T": "112001"}])
        describe.run(self.root)

    def write(self, anno, pfun, rows):
        d = self.root / "data/raw/istat/situas" / anno
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{pfun}.reg20.json").write_text(json.dumps(rows))
        (d / f"{pfun}.columns.json").write_text(json.dumps(
            {"REPORT NAME": "x", "COL_DETAILS": [{"COLNAME": k, "LABEL": f"Etichetta {k}"} for k in rows[0]]}))
        (d / f"{pfun}.reg20.json.provenance.json").write_text(json.dumps(
            {"url": f"https://example.org/{pfun}/{anno}", "sha256": "abc" + anno,
             "retrieved_at": "2026-11-29T10:00:00+00:00", "n_records": len(rows)}))

    def profile(self):
        return (self.root / "data/profile/istat/situas.md").read_text()

    def dcat(self):
        return (self.root / "Metadata/datasets/istat-situas.ttl").read_text()

    def test_profile_lists_columns_with_source_labels_and_counts(self):
        self.assertIn("| `COMUNE` | Etichetta COMUNE | 1/1 | 1 |", self.profile())

    def test_only_project_selection_is_described(self):
        self.assertIn("pfun-73", self.profile())
        self.assertIn("pfun-73", self.dcat())
        self.assertNotIn("pfun-74", self.profile() + self.dcat())

    def test_dcat_declares_licence_not_found_and_one_distribution_per_file(self):
        self.assertNotIn("dct:license", self.dcat())
        self.assertNotIn("CC BY", self.dcat() + self.profile())
        self.assertIn('dct:rights "Licenza non trovata', self.dcat())
        self.assertIn("Licenza: non trovata", self.profile())
        self.assertEqual(self.dcat().count("a dcat:Distribution"), 4)
        self.assertIn('"abc2025"', self.dcat())

    def test_output_is_reproducible(self):
        before = self.profile() + self.dcat()
        describe.run(self.root)
        self.assertEqual(before, self.profile() + self.dcat())


if __name__ == "__main__":
    unittest.main()
