"""Builds the RDF graphs from the tables in data/derived/.

    python -m src.scripts.mapping.build_rdf

This script holds no mapping rules: they are in mapping/rml/, written in RML (RDF Mapping Language), and
Morph-KGC is the engine that applies them. Each rules file produces one Turtle file with the same name:

    mapping/rml/territory.rml.ttl  ->  data/rdf/territory.ttl
    mapping/rml/births.rml.ttl     ->  data/rdf/births.ttl

Each file also says which raw files it comes from (PROV-O, src.scripts.mapping.provenance).

The transformation steps must run first (src.scripts.istat.situas.transform, then
src.scripts.sardegnasalute.transform).
"""

from contextlib import chdir
from pathlib import Path

import morph_kgc
from rdflib import Graph

from src.scripts.common.raw_writer import REPO_ROOT
from src.scripts.mapping import provenance

RULES_FOLDER = REPO_ROOT / "mapping/rml"
OUTPUT_FOLDER = REPO_ROOT / "data/rdf"

# short names used in the Turtle output, only for readability
PREFIXES = {
    "kg": "https://w3id.org/kg-sardegna-health/ontology#",
    "clv": "https://w3id.org/italia/onto/CLV/",
    "dct": "http://purl.org/dc/terms/",
    "prov": "http://www.w3.org/ns/prov#",
}


def morph_kgc_configuration(rules_file: Path) -> str:
    """Morph-KGC reads its settings as the text of an INI file."""
    lines = [
        "[CONFIGURATION]",
        "number_of_processes: 1",  # the tables are small: one process is enough
        "logging_level: WARNING",  # show only warnings and errors
        "na_values:",  # left empty: only an empty cell counts as missing, and produces no triple
        "",
        "[source]",
        f"mappings: {rules_file}",
    ]
    return "\n".join(lines)


def apply_rules(rules_file: Path) -> Graph:
    """Graph produced by one rules file."""
    # the rules point to the CSV files with paths relative to the repository root
    with chdir(REPO_ROOT):
        return morph_kgc.materialize(morph_kgc_configuration(rules_file))


def save_as_turtle(graph: Graph, path: Path) -> None:
    for prefix, namespace in PREFIXES.items():
        graph.bind(prefix, namespace)
    graph.serialize(path, format="turtle", encoding="utf-8")


def run(output_folder: Path = OUTPUT_FOLDER) -> None:
    # absolute path, because apply_rules changes the working directory
    output_folder = output_folder.resolve()
    output_folder.mkdir(parents=True, exist_ok=True)

    for rules_file in sorted(RULES_FOLDER.glob("*.rml.ttl")):
        name = rules_file.name.removesuffix(".rml.ttl")  # "births.rml.ttl" -> "births"
        graph = apply_rules(rules_file)
        graph += provenance.header(rules_file)
        save_as_turtle(graph, output_folder / f"{name}.ttl")


if __name__ == "__main__":
    run()
