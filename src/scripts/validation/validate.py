"""Validates the generated graph against the SHACL shapes. Exits with an error if there are violations.

    python -m src.scripts.validation.validate
"""

from pathlib import Path

from rdflib import Graph
from rdflib.namespace import SH
from pyshacl import validate as shacl_validate

from src.scripts.common.raw_writer import REPO_ROOT

RDF_FOLDER = REPO_ROOT / "data/rdf"
SHAPES_FOLDER = REPO_ROOT / "Evaluation/shapes"
ONTOLOGY = REPO_ROOT / "Phase 3 - Knowledge Definition/kg-sardegna-health.ttl"


def data_files(folder: Path = RDF_FOLDER) -> list[Path]:
    """Decision (D-58): every Turtle file in data/rdf/ is a data graph, so all of them are validated.

    No list of graph names to maintain: a new graph is checked as soon as it is built. Keep only generated
    data graphs in that folder (the ontology and the shapes live elsewhere).
    """
    files = sorted(folder.glob("*.ttl"))
    if not files:
        # validating nothing would report success
        raise SystemExit(f"no Turtle files in {folder}: run python -m src.scripts.mapping.build_rdf")
    return files


def data_graph(folder: Path = RDF_FOLDER) -> Graph:
    graph = Graph()
    for path in data_files(folder):
        graph.parse(path)
    return graph


def shape_files(folder: Path = SHAPES_FOLDER) -> list[Path]:
    """One file per domain; every Turtle file of the folder is applied (D-59)."""
    files = sorted(folder.glob("*.ttl"))
    if not files:
        # without rules every graph would conform
        raise SystemExit(f"no shapes files in {folder}")
    return files


def violations(graph: Graph) -> list[tuple]:
    """(node, message) pairs. The ontology is needed for subclasses and delivery methods.

    No RDFS inference: it would infer types from domain and range, hiding wrong links.
    """
    # explicit union: with ont_graph pyshacl does not bring the delivery method concepts into the graph
    shapes = Graph()
    for path in shape_files():
        shapes.parse(path)
    _, report, _ = shacl_validate(graph + Graph().parse(ONTOLOGY), shacl_graph=shapes,
                                  inference="none", advanced=True)
    return sorted((report.value(r, SH.focusNode), str(report.value(r, SH.resultMessage)))
                  for r in report.subjects(SH.focusNode, None))


if __name__ == "__main__":
    found = violations(data_graph())
    for node, message in found:
        print(f"{node}: {message}")
    print(f"{len(found)} violations")
    raise SystemExit(1 if found else 0)
