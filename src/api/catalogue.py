"""The questions offered to the user: one per query in Evaluation/queries.

`<id>.rq` is the query, `<id>.json` holds its texts in Italian and English. To add a question, add both files.
"""

import json
from pathlib import Path

from src.scripts.common.raw_writer import REPO_ROOT

QUERIES = REPO_ROOT / "Evaluation/queries"


def questions(folder: Path = QUERIES) -> dict[str, dict]:
    """{id: the content of `<id>.json` plus "query", the text of `<id>.rq`}, sorted by id."""
    catalogue = {}
    for query in sorted(folder.glob("*.rq")):
        texts = query.with_suffix(".json")
        if not texts.exists():
            raise ValueError(f"{query.name} has no texts: add {texts.name}")
        entry = json.loads(texts.read_text(encoding="utf-8"))
        entry["query"] = query.read_text(encoding="utf-8")
        catalogue[query.stem] = entry
    return catalogue
