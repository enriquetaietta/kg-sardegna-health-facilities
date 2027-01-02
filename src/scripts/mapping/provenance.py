"""Says, for each generated graph, which raw files it comes from (PROV-O, D-60).

build_rdf calls header("births") and writes the result in data/rdf/births.ttl, together with the data:

    <.../graph/births>  prov:wasDerivedFrom  <.../data/source/sardegnasalute/.../file.csv> .
    <.../data/source/sardegnasalute/.../file.csv>
        prov:generatedAtTime   "when it was downloaded" ;
        prov:hadPrimarySource  <URL of the publisher> ;
        dct:rights             "licence, only if recorded" .

Nothing to maintain here. The raw files are found automatically:
    rules file  ->  derived tables it reads (rml:source)  ->  raw files recorded in data/derived/sources.json
(the transformation steps write that file).

Dates, URLs and licences are read from the provenance sidecars written at download time, so the output
changes only when a source does.
"""

import json
from pathlib import Path

from rdflib import Graph, Literal, URIRef
from rdflib.namespace import DCTERMS, PROV, RDF, XSD

from src.scripts.common import tables

GRAPH_BASE = "https://w3id.org/kg-sardegna-health/graph/"
SOURCE_BASE = "https://w3id.org/kg-sardegna-health/data/source/"
RML_SOURCE = URIRef("http://semweb.mmlab.be/ns/rml#source")


def tables_read_by(rules_file: Path) -> set[str]:
    """Names of the derived tables a rules file maps, e.g. {"hospitals", "maternity_units"}."""
    rules = Graph().parse(rules_file, format="turtle")
    return {Path(str(source)).stem for source in rules.objects(None, RML_SOURCE)}


def raw_files_behind(rules_file: Path) -> list[str]:
    raw_files = set()
    for table in tables_read_by(rules_file):
        raw_files.update(tables.sources_of(tables.DERIVED, table))
    return sorted(raw_files)


def read_sidecar(raw_file: str) -> dict:
    """The <file>.provenance.json written next to a downloaded file."""
    path = tables.RAW / f"{raw_file}.provenance.json"
    return json.loads(path.read_text(encoding="utf-8"))


def add_source(graph: Graph, generated_graph: URIRef, raw_file: str) -> None:
    """Statements about one raw file used by `generated_graph`."""
    sidecar = read_sidecar(raw_file)
    # this IRI stands for our downloaded copy, not for the file on the publisher's site
    copy = URIRef(SOURCE_BASE + raw_file)
    publisher_url = URIRef(sidecar["url"])
    downloaded_at = Literal(sidecar["retrieved_at"], datatype=XSD.dateTime)

    graph.add((generated_graph, PROV.wasDerivedFrom, copy))
    graph.add((copy, RDF.type, PROV.Entity))
    graph.add((copy, PROV.hadPrimarySource, publisher_url))
    graph.add((copy, PROV.generatedAtTime, downloaded_at))

    # no licence is inferred: it is written only if the sidecar records one
    if "license" in sidecar:
        graph.add((copy, DCTERMS.rights, Literal(sidecar["license"], lang="it")))


def header(rules_file: Path) -> Graph:
    """Provenance of the graph built by `rules_file` ("births.rml.ttl" -> graph "births")."""
    graph = Graph()
    generated_graph = URIRef(GRAPH_BASE + rules_file.name.removesuffix(".rml.ttl"))
    graph.add((generated_graph, RDF.type, PROV.Entity))
    for raw_file in raw_files_behind(rules_file):
        add_source(graph, generated_graph, raw_file)
    return graph
