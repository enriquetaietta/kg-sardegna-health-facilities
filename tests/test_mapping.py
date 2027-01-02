"""The graph produced by the RML rules has the expected counts and uses the ontology in the right direction."""

import tempfile
import unittest
from pathlib import Path

from rdflib import BNode, Graph, Literal, Namespace
from rdflib.namespace import DCTERMS, OWL, PROV, RDF, RDFS, XSD

from src.scripts.common.raw_writer import REPO_ROOT
from src.scripts.mapping import build_rdf, provenance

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

    def sources_of(self, name, graph):
        iri = provenance.GRAPH_BASE + name
        return {str(s).split("/data/source/")[1]: s
                for s in graph.objects(Namespace(iri)[""], PROV.wasDerivedFrom)}

    def test_each_graph_says_where_it_comes_from(self):
        situas = "istat/situas/2026/pfun-{}.reg20.json"
        cedap = "sardegnasalute/opendata/volume-di-parti-per-{0}/CEDAP_Volume_Parti_Per_{1}.csv"
        expected = {"territory": {situas.format(61), situas.format(73)},
                    "births": {situas.format(61), situas.format(73), cedap.format("punto-nascita", "Punto_Nascita"),
                               cedap.format("modalita-e-per-punto-nascita", "Punto_Nascita_E_Modalita")}}
        for name, graph in (("territory", self.territory), ("births", self.births)):
            sources = self.sources_of(name, graph)
            self.assertEqual(set(sources), expected[name], name)
            for source in sources.values():
                self.assertTrue(str(graph.value(source, PROV.hadPrimarySource)).startswith("https://"))
                self.assertEqual(graph.value(source, PROV.generatedAtTime).datatype, XSD.dateTime)

    def test_rights_appear_only_where_the_source_declares_them(self):
        declared = {name for name, s in self.sources_of("births", self.births).items()
                    if self.births.value(s, DCTERMS.rights)}
        self.assertEqual({n.split("/")[0] for n in declared}, {"sardegnasalute"})
        self.assertEqual(len(declared), 2)

    def header_of(self, table):
        with tempfile.TemporaryDirectory() as tmp:
            rules = Path(tmp, "new.rml.ttl")
            rules.write_text("<urn:m> <http://semweb.mmlab.be/ns/rml#logicalSource> [ "
                             f'<http://semweb.mmlab.be/ns/rml#source> "data/derived/{table}.csv" ] .', encoding="utf-8")
            return provenance.header(rules)

    def test_a_new_graph_gets_its_sources_without_any_list_to_update(self):
        graph = self.header_of("municipalities")
        sources = set(graph.objects(Namespace(provenance.GRAPH_BASE + "new")[""], PROV.wasDerivedFrom))
        self.assertEqual(len(sources), 2)

    def test_a_table_without_recorded_sources_is_an_error(self):
        with self.assertRaisesRegex(SystemExit, "no sources recorded"):
            self.header_of("unknown")

    def test_output_is_reproducible(self):
        before = {p.name: p.read_text(encoding="utf-8") for p in self.out.iterdir()}
        build_rdf.run(self.out)
        self.assertEqual(before, {p.name: p.read_text(encoding="utf-8") for p in self.out.iterdir()})


if __name__ == "__main__":
    unittest.main()
