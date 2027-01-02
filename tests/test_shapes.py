"""The SHACL shapes accept the generated graph and report every fault introduced on purpose."""

import tempfile
import unittest
from pathlib import Path

from rdflib import Graph, Literal, Namespace
from rdflib.namespace import DCTERMS, RDF, XSD

from src.scripts.validation import validate

KG = Namespace("https://w3id.org/kg-sardegna-health/ontology#")
CLV = Namespace("https://w3id.org/italia/onto/CLV/")
D = Namespace("https://w3id.org/kg-sardegna-health/data/")
UNIT = D["maternity-unit/cedap-brotzu"]
TOTAL = D["delivery-observation/cedap-brotzu-2026"]
CAESAREAN = D["delivery-observation/cedap-brotzu-2026-caesareandelivery"]


class ShapesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graph = validate.data_graph()

    def broken(self, change):
        graph = Graph()
        graph += self.graph
        change(graph)
        return validate.violations(graph)

    def assert_reported(self, change, node, message):
        found = self.broken(change)
        self.assertTrue(any(n == node and message in m for n, m in found), found)

    def test_every_turtle_file_in_the_folder_is_validated(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("one", "two"):
                Path(tmp, f"{name}.ttl").write_text(f"<urn:{name}> <urn:p> 1 .", encoding="utf-8")
            self.assertEqual([p.name for p in validate.data_files(Path(tmp))], ["one.ttl", "two.ttl"])
            self.assertEqual(len(validate.data_graph(Path(tmp))), 2)

    def test_an_empty_folder_is_an_error_not_a_success(self):
        with tempfile.TemporaryDirectory() as tmp, self.assertRaisesRegex(SystemExit, "build_rdf"):
            validate.data_graph(Path(tmp))

    def test_every_shapes_file_in_the_folder_is_used(self):
        self.assertEqual([p.name for p in validate.shape_files()], ["births.ttl", "facilities.ttl", "territory.ttl"])

    def test_a_folder_without_shapes_is_an_error_not_a_success(self):
        with tempfile.TemporaryDirectory() as tmp, self.assertRaisesRegex(SystemExit, "no shapes"):
            validate.shape_files(Path(tmp))

    def test_generated_graph_conforms(self):
        self.assertEqual(validate.violations(self.graph), [])

    def test_unit_without_municipality(self):
        self.assert_reported(lambda g: g.remove((UNIT, KG.locatedIn, None)), UNIT, "exactly one municipality")

    def test_link_in_the_wrong_direction(self):
        self.assert_reported(lambda g: g.set((UNIT, KG.locatedIn, D["province/cagliari"])), UNIT, "exactly one municipality")

    def test_months_out_of_range(self):
        self.assert_reported(lambda g: g.set((TOTAL, KG.monthsCovered, Literal(14))), TOTAL, "between 1 and 12")

    def test_parts_not_adding_up_to_the_total(self):
        self.assert_reported(lambda g: g.set((CAESAREAN, KG.deliveryCount, Literal(1))), TOTAL, "sum by method")

    def test_method_counts_without_a_total(self):
        self.assert_reported(lambda g: g.remove((TOTAL, None, None)), CAESAREAN, "without the total")

    def test_two_totals_for_the_same_unit_and_year(self):
        def duplicate(g):
            for p, o in list(g.predicate_objects(TOTAL)):
                g.add((D["delivery-observation/duplicate"], p, o))
        self.assert_reported(duplicate, TOTAL, "More than one observation")

    def test_metropolitan_city_must_be_typed_as_such(self):
        node = D["province/cagliari"]
        self.assert_reported(lambda g: g.set((node, RDF.type, CLV.Province)), node, "metropolitan city")

    def test_municipality_code_and_name(self):
        node = D["municipality/cagliari"]
        self.assert_reported(lambda g: g.set((node, KG.municipalityCode, Literal("118"))), node, "six digits")
        self.assert_reported(lambda g: g.set((node, KG.municipalityName, Literal("Cagliari"))), node, "language tag")

    def test_year_datatype(self):
        self.assert_reported(lambda g: g.set((TOTAL, KG.referenceYear, Literal("2026", datatype=XSD.string))),
                             TOTAL, "Reference year")

    def test_hospital_needs_its_code(self):
        node = D["hospital/brotzu"]
        self.assert_reported(lambda g: g.remove((node, DCTERMS.identifier, None)), node, "HSP11")


if __name__ == "__main__":
    unittest.main()
