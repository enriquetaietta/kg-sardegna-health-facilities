"""Comportamento dello script Sardegna Salute (senza rete: le risposte sono simulate)."""

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from src.scripts.common import raw_writer
from src.scripts.sardegnasalute import download

CSV = b'"CODICE";"PARTI"\n"1";"10"\n"2";"20"\n'
XLSX = b"PK\x03\x04finto-xlsx"
PDF = b"%PDF-1.4 finto"
HTML = b"<!DOCTYPE html><html><body><div id='app'></div></body></html>"


def fake_get(url, **kwargs):
    body = {"csv": CSV, "xlsx": XLSX, "pdf": PDF}[url.rsplit(".", 1)[1]]
    return mock.Mock(content=body, headers={"Content-Type": "x"}, raise_for_status=mock.Mock())


class DownloadTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.get = mock.Mock(side_effect=fake_get)
        for target, name, value in ((raw_writer, "RAW_ROOT", self.root), (download.requests, "get", self.get)):
            p = mock.patch.object(target, name, value)
            p.start()
            self.addCleanup(p.stop)

    def run_script(self, *args):
        with mock.patch.object(sys, "argv", ["download", *args]), mock.patch("builtins.print"):
            download.main()

    def written(self):
        base = self.root / "sardegnasalute"
        return sorted(
            str(p.relative_to(base)) for p in base.rglob("*")
            if p.is_file() and not p.name.endswith(".provenance.json")
        )

    def sidecar(self, relative):
        return json.loads((self.root / "sardegnasalute" / (relative + ".provenance.json")).read_text())

    def test_without_arguments_downloads_registry_births_and_anagraphic_datasets(self):
        self.run_script()
        parti = "opendata/volume-di-parti-per-punto-nascita/"
        modalita = "opendata/volume-di-parti-per-modalita-e-per-punto-nascita/"
        sts = "opendata/dati-anagrafici-delle-strutture-sanitarie/"
        hsp = "opendata/dati-anagrafici-delle-strutture-di-ricovero/"
        self.assertEqual(self.written(), sorted([
            sts + "STS11_Anagrafica_Strutture_Sanitarie.csv",
            sts + "STS11_Anagrafica_Strutture_Sanitarie_descrizione.csv",
            sts + "01_1_STS11_Anagrafica_Strutture_Sanitarie_nota_metodologica.pdf",
            hsp + "HSP11_Anagrafica_Strutture_Ricovero.csv",
            hsp + "HSP11_Anagrafica_Strutture_Ricovero_descrizione.csv",
            hsp + "01_2_HSP11_Anagrafica_Strutture_Ricovero_nota_metodologica.pdf",
            "strutture/strutture-private-accreditate/9_463_20260923171504.xlsx",
            parti + "CEDAP_Volume_Parti_Per_Punto_Nascita.csv",
            parti + "CEDAP_Volume_Parti_Per_Punto_Nascita_descrizione.csv",
            parti + "34_CEDAP_Volume_Parti_Per_Punto_Nascita_nota_metodologica.pdf",
            modalita + "CEDAP_Volume_Parti_Per_Punto_Nascita_E_Modalita.csv",
            modalita + "CEDAP_Volume_Parti_Per_Punto_Nascita_E_Modalita_descrizione.csv",
            modalita + "35_CEDAP_Volume_Parti_Per_Punto_Nascita_E_Modalita_nota_metodologica.pdf",
        ]))

    def test_provenance_records_source_page_and_declared_licence(self):
        self.run_script()
        births = self.sidecar(
            "opendata/volume-di-parti-per-punto-nascita/CEDAP_Volume_Parti_Per_Punto_Nascita.csv")
        self.assertEqual(births["source_page"],
                         "https://www.sardegnasalute.it/sistema-sanitario-regionale/open-data")
        self.assertIn("Creative commons 4.0", births["license"])
        self.assertEqual(births["n_records"], 2)
        registry = self.sidecar("strutture/strutture-private-accreditate/9_463_20260923171504.xlsx")
        self.assertEqual(registry["license"], "non trovata")

    def test_html_answer_with_status_200_is_rejected_and_not_saved(self):
        self.get.side_effect = None
        self.get.return_value = mock.Mock(content=HTML, headers={}, raise_for_status=mock.Mock())
        with self.assertRaises(ValueError):
            self.run_script()
        self.assertEqual(self.written(), [])

    def test_existing_files_are_not_downloaded_again_without_force(self):
        self.run_script()
        self.get.reset_mock()
        self.run_script()
        self.get.assert_not_called()
        self.run_script("--force")
        self.assertEqual(self.get.call_count, 13)


if __name__ == "__main__":
    unittest.main()
