"""Every source named in the graphs has a DCAT record in Metadata/datasets."""

import unittest
from pathlib import Path

from rdflib import Graph
from rdflib.namespace import DCAT, PROV

ROOT = Path(__file__).resolve().parents[1]


def load(folder: str) -> Graph:
    graph = Graph()
    for path in sorted((ROOT / folder).glob("*.ttl")):
        graph.parse(path)
    return graph


class DatasetMetadataTest(unittest.TestCase):
    def test_every_graph_source_has_a_dataset_record(self):
        sources = set(load("data/rdf").objects(predicate=PROV.hadPrimarySource))
        documented = set(load("Metadata/datasets").objects(predicate=DCAT.accessURL))
        self.assertTrue(sources)
        self.assertEqual(sorted(sources - documented), [])


if __name__ == "__main__":
    unittest.main()
