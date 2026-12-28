"""Chiavi di collegamento tra i dataset (D-38), verificate sui grezzi versionati."""

import csv
import io
import unittest

from src.scripts.common.raw_writer import REPO_ROOT
from src.scripts.keys import resolve
from src.scripts.sardegnasalute.describe import _read_xlsx

RAW = REPO_ROOT / "data/raw/sardegnasalute"


def private_rows():
    rows = _read_xlsx(next(RAW.glob("strutture/*/*.xlsx")))
    return [dict(zip(rows[0], r)) for r in rows[1:]]


def cedap_names():
    path = RAW / "opendata/volume-di-parti-per-punto-nascita/CEDAP_Volume_Parti_Per_Punto_Nascita.csv"
    reader = csv.DictReader(io.StringIO(path.read_text(encoding="utf-8-sig")), delimiter=";")
    return {r["PUNTO DI NASCITA"] for r in reader}


class ComuneTest(unittest.TestCase):
    def test_name_matches_regardless_of_case_spaces_and_apostrophes(self):
        self.assertEqual(resolve.comune_code("  alghero "), "112001")
        self.assertEqual(resolve.comune_code("Quartu Sant\u2019Elena"), resolve.comune_code("Quartu Sant'Elena"))

    def test_aliases(self):
        self.assertEqual(resolve.comune_code("Cortoghiana"), resolve.comune_code("Carbonia"))
        self.assertEqual(resolve.comune_code("Quatucciu"), resolve.comune_code("Quartucciu"))

    def test_unknown_name_is_reported_not_dropped(self):
        with self.assertRaises(resolve.UnknownKey):
            resolve.comune_code("Atlantide")


class AslTest(unittest.TestCase):
    def test_source_values_map_to_current_code(self):
        self.assertEqual(resolve.asl_code("private", 1), "301")
        self.assertEqual(resolve.asl_code("opendata", "108"), "308")
        self.assertEqual(resolve.asl_code("opendata", "302"), "302")
        self.assertEqual(resolve.asl_code("opendata", "904"), "904")

    def test_unknown_code_is_reported(self):
        with self.assertRaises(resolve.UnknownKey):
            resolve.asl_code("private", 9)


class BirthPointTest(unittest.TestCase):
    def test_every_cedap_name_has_a_distinct_id_and_a_comune(self):
        points = [resolve.birth_point(n) for n in cedap_names()]
        self.assertEqual(len({p["birth_point_id"] for p in points}), 11)
        codes = set(resolve.comuni().values())
        self.assertTrue(all(p["comune_pro_com_t"] in codes for p in points))

    def test_unknown_name_is_reported(self):
        with self.assertRaises(resolve.UnknownKey):
            resolve.birth_point("P.O. INESISTENTE")


class PrivateSiteTest(unittest.TestCase):
    def test_every_row_resolves_and_sites_match_d38(self):
        sites = {resolve.site_key(r["NR. REGISTRO REGIONALE"], r["COMUNE"], r["INDIRIZZO"])
                 for r in private_rows()}
        self.assertEqual(len(sites), 414)

    def test_punctuation_and_case_in_address_do_not_split_a_site(self):
        self.assertEqual(resolve.site_key("1-001", "Sassari", "VIALE ITALIA, 11 "),
                         resolve.site_key("1-001", "Sassari", "Viale Italia 11"))


if __name__ == "__main__":
    unittest.main()
