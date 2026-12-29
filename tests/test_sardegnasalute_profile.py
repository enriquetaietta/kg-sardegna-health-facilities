"""Profilo e metadati DCAT di Sardegna Salute, generati dai grezzi versionati."""

import json
import tempfile
import unittest
from pathlib import Path

from src.scripts.sardegnasalute import describe

LICENSE_OPEN = "Creative commons 4.0 (come dichiarato sulla pagina; variante non specificata)"
STS11 = "opendata/dati-anagrafici-delle-strutture-sanitarie"


class DescribeTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        # CSV in cp1252, come quello di STS11 pubblicato dal portale
        self.write(STS11, "STS11.csv", '"CODICE AZIENDA";"DENOMINAZIONE STRUTTURA"\n'
                   '"201";"STUDIO ROSSI ATTIVITÀ"\n"301";""\n'.encode("cp1252"), "dataset", LICENSE_OPEN)
        self.write(STS11, "STS11_descrizione.csv",
                   '"campo";"descrizione"\n"CODICE AZIENDA";"Codice della ASL"\n'.encode(), "descrizione", LICENSE_OPEN)
        describe.run(self.root)

    def write(self, folder, name, content, ruolo, licence):
        d = self.root / "data/raw/sardegnasalute" / folder
        d.mkdir(parents=True, exist_ok=True)
        (d / name).write_bytes(content)
        (d / f"{name}.provenance.json").write_text(json.dumps(
            {"url": f"https://example.org/{name}", "sha256": "sha-" + name, "ruolo": ruolo, "license": licence,
             "source_page": "https://example.org/pagina", "retrieved_at": "2026-12-28T10:00:00+00:00"}))

    def profile(self):
        return (self.root / "data/profile/sardegnasalute.md").read_text(encoding="utf-8")

    def dcat(self):
        return (self.root / "Metadata/datasets/sardegnasalute.ttl").read_text(encoding="utf-8")

    def test_profile_lists_columns_with_source_description_and_counts(self):
        self.assertIn("| `CODICE AZIENDA` | Codice della ASL | 2/2 | 2 | 201 |", self.profile())
        self.assertIn("Codifica: cp1252", self.profile())

    def test_personal_values_never_reach_the_outputs(self):
        output = self.profile() + self.dcat()
        self.assertNotIn("ROSSI", output)
        self.assertIn("| `DENOMINAZIONE STRUTTURA` |  | 1/2 | 1 |  |", self.profile())

    def test_dcat_reports_declared_licence_without_guessing_a_variant(self):
        self.assertNotIn("dct:license", self.dcat())
        self.assertNotIn("CC BY", self.dcat() + self.profile())
        self.assertIn(f'dct:rights "Licenza: {LICENSE_OPEN}"@it', self.dcat())
        self.assertEqual(self.dcat().count("a dcat:Dataset"), 1)
        self.assertEqual(self.dcat().count("a dcat:Distribution"), 2)

    def test_output_is_reproducible(self):
        before = self.profile() + self.dcat()
        describe.run(self.root)
        self.assertEqual(before, self.profile() + self.dcat())


if __name__ == "__main__":
    unittest.main()
