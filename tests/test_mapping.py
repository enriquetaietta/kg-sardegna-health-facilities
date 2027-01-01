"""The graph produced by the RML rules has the expected counts and uses the ontology in the right direction."""

import tempfile
import unittest
from pathlib import Path

from rdflib import BNode, Graph, Literal, Namespace
from rdflib.namespace import DCTERMS, OWL, RDF, RDFS

from src.scripts.common.raw_writer import REPO_ROOT
from src.scripts.mapping import build_rdf

KG = Namespace("https://w3id.org/kg-sardegna-health/ontology#")
CLV = Namespace("https://w3id.org/italia/onto/CLV/")
ONTOLOGY = REPO_ROOT / "Phase 3 - Knowledge Definition/kg-sardegna-health.ttl"


class MappingTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.out = Path(tmp.name)
        build_rdf.run(cls.out)
        cls.territory = Graph().parse(cls.out / "territory.ttl")
        cls.births = Graph().parse(cls.out / "births.ttl")
        cls.g = cls.territory + cls.births
        cls.onto = Graph().parse(ONTOLOGY)

    def count(self, cls):
        return len(set(self.g.subjects(RDF.type, cls)))

    def test_instances_per_class(self):
        expected = {CLV.City: 377, CLV.Province: 6, CLV.MetropolitanCity: 2, CLV.Region: 1,
                    KG.Hospital: 11, KG.MaternityUnit: 11, KG.DeliveryObservation: 40}
        self.assertEqual({c: self.count(c) for c in expected}, expected)

    def test_totals_match_d36(self):
        totals = [int(self.g.value(o, KG.deliveryCount))
                  for o in self.g.subjects(RDF.type, KG.DeliveryObservation)
                  if self.g.value(o, KG.deliveryMethod) is None]
        self.assertEqual((len(totals), sum(totals), sum(t > 500 for t in totals)), (8, 2327, 1))

    def test_every_own_predicate_and_method_is_declared(self):
        used = {p for p in self.g.predicates() if str(p).startswith(str(KG))}
        used |= set(self.g.objects(None, KG.deliveryMethod))
        self.assertEqual({t for t in used if (t, RDF.type, None) not in self.onto}, set())

    def test_links_point_to_typed_entities_in_the_right_direction(self):
        allowed = {(KG.locatedIn, KG.Hospital, CLV.City), (KG.locatedIn, KG.MaternityUnit, CLV.City),
                   (KG.observedUnit, KG.DeliveryObservation, KG.MaternityUnit),
                   (DCTERMS.isPartOf, KG.MaternityUnit, KG.Hospital),
                   (DCTERMS.isPartOf, CLV.City, CLV.Province),
                   (DCTERMS.isPartOf, CLV.City, CLV.MetropolitanCity),
                   (DCTERMS.isPartOf, CLV.Province, CLV.Region),
                   (DCTERMS.isPartOf, CLV.MetropolitanCity, CLV.Region)}
        found = {(p, self.g.value(s, RDF.type), self.g.value(o, RDF.type))
                 for p in (KG.locatedIn, KG.observedUnit, DCTERMS.isPartOf)
                 for s, o in self.g.subject_objects(p)}
        self.assertEqual(found - allowed, set())
        self.assertEqual(len(list(self.g.subject_objects(DCTERMS.isPartOf))), 377 + 8 + 11)

    def test_literal_types_follow_the_ontology_ranges(self):
        for s, p, o in self.g:
            expected = self.onto.value(p, RDFS.range)
            if isinstance(o, Literal) and expected:
                actual = RDF.langString if o.language else (o.datatype or OWL.real)
                if expected != actual:
                    plain_string = not o.language and not o.datatype and str(expected).endswith("#string")
                    self.assertTrue(plain_string, (s, p, o))

    def test_no_blank_nodes(self):
        self.assertFalse([t for t in self.g if any(isinstance(x, BNode) for x in t)])

    def test_output_is_reproducible(self):
        before = {p.name: p.read_text(encoding="utf-8") for p in self.out.iterdir()}
        build_rdf.run(self.out)
        self.assertEqual(before, {p.name: p.read_text(encoding="utf-8") for p in self.out.iterdir()})


if __name__ == "__main__":
    unittest.main()
