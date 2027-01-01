"""The SPARQL queries of the CQs on the generated graph, with the expected results (D-36, D-37, D-44)."""

import unittest

from rdflib import Graph, URIRef

from src.scripts.common.raw_writer import REPO_ROOT

QUERIES = REPO_ROOT / "Evaluation/queries"
DATA = "https://w3id.org/kg-sardegna-health/data/"


class CompetencyQueryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g = Graph()
        for name in ("territory", "births"):
            cls.g.parse(REPO_ROOT / f"data/rdf/{name}.ttl")

    def run_query(self, name, municipality=None):
        text = (QUERIES / f"{name}.rq").read_text(encoding="utf-8")
        if municipality:
            default = f"<{DATA}municipality/cagliari>"
            self.assertEqual(text.count(default), 1)
            text = text.replace(default, f"<{DATA}municipality/{municipality}>")
        return [{str(k): v.toPython() for k, v in row.asdict().items()} for row in self.g.query(text)]

    def short(self, rows):
        return [str(r["unit"]).rsplit("/", 1)[1].removeprefix("cedap-") for r in rows]

    def test_cq21_same_municipality_first(self):
        rows = self.run_query("cq_2.1")
        self.assertEqual(sorted(self.short(rows)), ["brotzu", "cagliari-ss-trinita"])
        self.assertEqual({r["proximity"] for r in rows}, {"same municipality"})

    def test_cq21_falls_back_to_the_province(self):
        rows = self.run_query("cq_2.1", "quartucciu")
        self.assertEqual(sorted(self.short(rows)), ["brotzu", "cagliari-ss-trinita"])
        self.assertEqual({r["proximity"] for r in rows}, {"same province"})

    def test_cq21_ignores_units_without_2026_deliveries(self):
        # Alghero and Lanusei have a maternity unit without deliveries in 2026
        self.assertEqual(self.short(self.run_query("cq_2.1", "alghero")), ["sassari-cliniche"])
        self.assertEqual(self.run_query("cq_2.1", "lanusei"), [])

    def test_cq22_highest_and_lowest_with_months_covered(self):
        rows = self.run_query("cq_2.2")
        self.assertEqual([(r["rank"], u, r["deliveries"], r["monthsCovered"])
                          for r, u in zip(rows, self.short(rows))],
                         [("highest", "cagliari-ss-trinita", 689, 8), ("lowest", "iglesias-cto", 91, 8)])

    def test_cq24_caesareans_for_each_unit(self):
        rows = self.run_query("cq_2.4")
        self.assertEqual(dict(zip(self.short(rows), (r["caesareans"] for r in rows))),
                         {"cagliari-ss-trinita": 188, "nuoro-san-francesco": 167, "brotzu": 116,
                          "sassari-cliniche": 95, "olbia-giovanni-paolo-ii": 61, "san-gavino": 52,
                          "oristano-san-martino": 47, "iglesias-cto": 29})

    def test_cq25_and_cq26_counts(self):
        self.assertEqual(self.run_query("cq_2.5"), [{"units": 8}])
        self.assertEqual(self.run_query("cq_2.6"), [{"units": 1}])


if __name__ == "__main__":
    unittest.main()
