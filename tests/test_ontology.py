"""The ontology is consistent with the column dictionary, the class table and the source values."""

import csv
import io
import unittest

from rdflib import Graph, Namespace, URIRef
from rdflib.namespace import OWL, RDF, RDFS, SKOS

from src.scripts.common.raw_writer import REPO_ROOT

ONTOLOGY = REPO_ROOT / "Phase 3 - Knowledge Definition/kg-sardegna-health.ttl"
KG = Namespace("https://w3id.org/kg-sardegna-health/ontology#")
CLV = Namespace("https://w3id.org/italia/onto/CLV/")
SCHEMA = Namespace("https://schema.org/")
# properties without a plausible standard parent: explained in the phase README
NO_PARENT = {"deliveryCount", "monthsCovered", "referenceYear", "deliveryMethod", "isCoastal", "provinceType"}


def table(name):
    with open(REPO_ROOT / "mapping" / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class OntologyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g = Graph().parse(ONTOLOGY)

    def properties(self):
        return set(self.g.subjects(RDF.type, OWL.DatatypeProperty)) | set(
            self.g.subjects(RDF.type, OWL.ObjectProperty))

    def test_every_dictionary_term_is_a_property(self):
        terms = {KG[r["term"]] for r in table("column_dictionary.csv") if r["term"]}
        self.assertEqual(terms - self.properties(), set())

    def test_every_class_of_the_table_is_declared(self):
        for r in table("classes.csv"):
            iri = URIRef(r["reuse_iri"]) if r["reuse_iri"] else KG[r["class"]]
            self.assertIn((iri, RDF.type, OWL.Class), self.g, r["class"])

    def test_own_terms_have_italian_and_english_labels(self):
        own = [s for s in self.g.subjects(RDF.type, None) if str(s).startswith(str(KG))]
        for subject in own:
            labels = [o for p in (RDFS.label, SKOS.prefLabel) for o in self.g.objects(subject, p)]
            self.assertEqual({o.language for o in labels}, {"it", "en"}, subject)

    def test_own_classes_and_properties_are_aligned_to_a_standard(self):
        for cls in self.g.subjects(RDF.type, OWL.Class):
            if str(cls).startswith(str(KG)):
                self.assertTrue(list(self.g.objects(cls, RDFS.subClassOf)), cls)
        for prop in self.properties():
            if str(prop).startswith(str(KG)) and prop.split("#")[1] not in NO_PARENT:
                self.assertTrue(list(self.g.objects(prop, RDFS.subPropertyOf)), prop)

    def test_maternity_unit_is_a_facility_but_not_a_hospital(self):
        supers = set(self.g.transitive_objects(KG.MaternityUnit, RDFS.subClassOf))
        self.assertIn(KG.HealthFacility, supers)
        self.assertNotIn(KG.Hospital, supers)
        self.assertNotIn(SCHEMA.Hospital, supers)
        self.assertIn(SCHEMA.Hospital, set(self.g.transitive_objects(KG.Hospital, RDFS.subClassOf)))

    def test_every_source_delivery_method_has_one_concept_plus_not_specified(self):
        path = REPO_ROOT / ("data/raw/sardegnasalute/opendata/volume-di-parti-per-modalita-e-per-punto-nascita/"
                            "CEDAP_Volume_Parti_Per_Punto_Nascita_E_Modalita.csv")
        rows = csv.DictReader(io.StringIO(path.read_text(encoding="utf-8-sig")), delimiter=";")
        values = {r["TIPOLOGIA PARTO"].strip() for r in rows} - {""}
        notations = [str(o) for s in self.g.subjects(RDF.type, KG.DeliveryMethod)
                     for o in self.g.objects(s, SKOS.notation)]
        self.assertEqual(sorted(notations), sorted(values))
        self.assertIn((KG.deliveryMethodNotSpecified, RDF.type, KG.DeliveryMethod), self.g)


if __name__ == "__main__":
    unittest.main()
