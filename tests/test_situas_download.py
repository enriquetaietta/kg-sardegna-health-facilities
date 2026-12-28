"""Comportamento di default dello script SITUAS (senza rete: il client è simulato)."""

import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

from src.scripts.common import raw_writer
from src.scripts.istat.situas import client, download

ANAGRAFICA = [{"COD_REG": "20", "PRO_COM_T": "112001"}, {"COD_REG": "01", "PRO_COM_T": "001001"}]
VARIAZIONE = [{"SIGLA_AUTOMOBILISTICA": "SS", "SIGLA_UTS": "SS"}]


class DownloadTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.records = mock.Mock(return_value=ANAGRAFICA)
        self.period = mock.Mock(return_value=VARIAZIONE)
        for target, name, value in (
            (raw_writer, "RAW_ROOT", self.root),
            (client, "get_records", self.records),
            (client, "get_period_records", self.period),
            (client, "get_count", mock.Mock(return_value=len(ANAGRAFICA))),
            (client, "get_metadata", mock.Mock(return_value={})),
        ):
            p = mock.patch.object(target, name, value)
            p.start()
            self.addCleanup(p.stop)

    def run_script(self, *args):
        with mock.patch.object(sys, "argv", ["download", *args]), mock.patch("builtins.print"):
            download.main()

    def written(self):
        base = self.root / "istat" / "situas"
        return sorted(
            str(p.relative_to(base)) for p in base.rglob("*.json")
            if not p.name.endswith((".provenance.json", ".columns.json"))
        )

    def test_without_arguments_downloads_project_selection_for_sardinia(self):
        self.run_script()
        expected = [f"{y}/pfun-61.reg20.json" for y in range(2010, 2027)] + ["2026/pfun-129.reg20.json"]
        self.assertEqual(self.written(), sorted(expected))
        saved = json.loads((self.root / "istat/situas/2026/pfun-61.reg20.json").read_text())
        self.assertEqual([r["COD_REG"] for r in saved], ["20"])

    def freeze_today(self, value):
        fake = mock.Mock(wraps=date)
        fake.today.return_value = value
        p = mock.patch.object(download, "date", fake, create=True)
        p.start()
        self.addCleanup(p.stop)

    def test_variations_default_to_launch_date(self):
        self.freeze_today(date(2027, 3, 5))
        self.run_script()
        url_args = [c.args for c in self.records.call_args_list if c.args[0] == 129]
        self.assertEqual(url_args, [(129, "05/03/2027")])
        self.assertIn("2027/pfun-129.reg20.json", self.written())

    def test_variations_accept_explicit_date(self):
        self.freeze_today(date(2027, 3, 5))
        self.run_script("--pfun", "98", "--alla-data", "29/11/2026")
        self.assertEqual(self.period.call_args.args, (98, "17/03/1861", "29/11/2026"))
        self.assertEqual(self.written(), ["2026/pfun-98.reg20.json"])

    def test_requested_pfun_replaces_default_selection(self):
        self.run_script("--pfun", "73")
        self.assertEqual(self.written(), ["2026/pfun-73.reg20.json"])

    def test_requested_variation_pfun_uses_period_query(self):
        self.freeze_today(date(2026, 11, 29))
        self.run_script("--pfun", "98")
        self.assertEqual(self.written(), ["2026/pfun-98.reg20.json"])
        self.assertEqual(self.period.call_args.args, (98, "17/03/1861", "29/11/2026"))

    def test_national_download_is_explicit(self):
        self.run_script("--pfun", "61", "--nazionale")
        self.assertEqual(self.written(), ["2026/pfun-61.json"])

    def test_sidecar_records_the_licence(self):
        self.run_script()
        for name in ("2026/pfun-61.reg20.json", "2026/pfun-129.reg20.json"):
            prov = json.loads((self.root / "istat/situas" / (name + ".provenance.json")).read_text())
            self.assertEqual(prov["license"], "non trovata")

    def test_record_count_mismatch_fails_the_run(self):
        client.get_count.return_value = 99
        with self.assertRaises(SystemExit) as ctx:
            self.run_script("--pfun", "61")
        self.assertTrue(ctx.exception.code)
        self.assertEqual(self.written(), [])


if __name__ == "__main__":
    unittest.main()
