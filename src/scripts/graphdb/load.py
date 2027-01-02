"""Creates the local GraphDB repository if missing and reloads one named graph per file.

    python -m src.scripts.graphdb.load
"""

import requests

from src.scripts.common.raw_writer import REPO_ROOT
from src.scripts.validation import validate

SERVER = "http://localhost:7200"
REPOSITORY = f"{SERVER}/repositories/sardegna-kg"
CONFIG = REPO_ROOT / "infra/graphdb/repository-config.ttl"
GRAPH_BASE = "https://w3id.org/kg-sardegna-health/graph/"
# one named graph per file, named after it: the ontology, then every file in data/rdf/ (D-58)
GRAPHS = {"ontology": validate.ONTOLOGY} | {path.stem: path for path in validate.data_files()}


def _check(response: requests.Response) -> None:
    if not response.ok:
        raise SystemExit(f"GraphDB answered {response.status_code}: {response.text.strip()}")


def run() -> None:
    # only a graph that respects the shapes goes into GraphDB
    found = validate.violations(validate.data_graph())
    if found:
        raise SystemExit(f"Graph not conforming ({len(found)} violations): python -m src.scripts.validation.validate")
    if not requests.get(f"{REPOSITORY}/size", timeout=10).ok:
        with open(CONFIG, "rb") as config:
            _check(requests.post(f"{SERVER}/rest/repositories", files={"config": config}, timeout=60))
    for name, path in GRAPHS.items():
        # PUT replaces the graph content: reloading is repeatable
        _check(requests.put(f"{REPOSITORY}/rdf-graphs/service", params={"graph": GRAPH_BASE + name},
                            data=path.read_bytes(), headers={"Content-Type": "text/turtle"}, timeout=60))
        print(f"loaded {name}")


if __name__ == "__main__":
    run()
