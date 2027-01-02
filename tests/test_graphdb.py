"""The local GraphDB repository holds the versioned graphs and answers like rdflib.

Skipped if GraphDB is not running, has no repository or no licence (see infra/graphdb/README.md).
"""

import unittest

import requests
from rdflib import Graph

from src.scripts.common.raw_writer import REPO_ROOT
from src.scripts.graphdb import load


def available() -> bool:
    try:
        # a real query: without a licence the repository exists but does not answer
        return requests.get(load.REPOSITORY, params={"query": "ASK {}"}, timeout=2).ok
    except requests.ConnectionError:
        return False


@unittest.skipUnless(available(), "local GraphDB not running, without repository or licence")
class GraphDBTest(unittest.TestCase):
    def select(self, query):
        response = requests.post(load.REPOSITORY, data={"query": query},
                                 headers={"Accept": "application/sparql-results+json"}, timeout=30)
        response.raise_for_status()
        return [{k: v["value"] for k, v in b.items()} for b in response.json()["results"]["bindings"]]

    def test_each_named_graph_holds_its_file(self):
        for name, path in load.GRAPHS.items():
            rows = self.select(f"SELECT (COUNT(*) AS ?n) WHERE {{ GRAPH <{load.GRAPH_BASE}{name}> {{ ?s ?p ?o }} }}")
            self.assertEqual(int(rows[0]["n"]), len(Graph().parse(path)), name)

    def test_rdfs_inference_finds_every_health_facility(self):
        rows = self.select("PREFIX kg: <https://w3id.org/kg-sardegna-health/ontology#> "
                           "SELECT (COUNT(DISTINCT ?f) AS ?n) WHERE { ?f a kg:HealthFacility }")
        self.assertEqual(rows[0]["n"], "22")

    def test_competency_queries_answer_like_rdflib(self):
        local = Graph()
        for name in ("territory", "births"):
            local.parse(load.GRAPHS[name])
        for path in sorted((REPO_ROOT / "Evaluation/queries").glob("*.rq")):
            query = path.read_text(encoding="utf-8")
            expected = [{str(k): str(v) for k, v in row.asdict().items()} for row in local.query(query)]
            self.assertEqual(self.select(query), expected, path.name)


if __name__ == "__main__":
    unittest.main()
