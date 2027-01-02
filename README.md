# KG Sardegna Health Facilities

Knowledge Graph on health facilities in Sardinia (Territory and Health Facilities), built following the iTelos methodology for the Knowledge Graphs course (UniTn, 2026).

Scope: Sardinia, combining regional datasets with national datasets filtered on the region; territorial reference year 2026.

## Structure

The course template folders are kept as they are:

- `Phase 1 - Purpose Definition/`, `Phase 2 - Language Definition/`, `Phase 3 - Knowledge Definition/`, `Phase 4 - Entity Definition/`: material for each iTelos phase
- `Evaluation/`: evaluation material
- `Metadata/`: metadata of all inputs and outputs
- `Documentation/`: report and final presentation

Added for the working pipeline:

- `data/raw/`: source files as downloaded, each with a `.provenance.json` sidecar; only some are versioned (see `data/raw/MANIFEST.md`)
- `data/profile/`: per-dataset profiles (columns, types, sample values)
- `data/derived/`: tables ready to be mapped, with one log per source
- `data/rdf/`: generated graphs (Turtle)
- `mapping/`: column dictionary, classes, key tables, RML rules (`mapping/rml/`)
- `src/scripts/`: scripts for download, profiling, transformation, mapping, validation, loading
- `infra/graphdb/`: local GraphDB (docker compose, repository configuration)
- `tests/`: tests of every step

## Setup

Python 3.11, from the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

All commands below are run from the repository root.

## Pipeline

```
download -> data/raw -> transform -> data/derived -> build_rdf -> data/rdf -> validate -> GraphDB
```

The raw files needed by the current graph are versioned, so you can start from step 2.

| Step | Command | What it does | Where to read the result |
|---|---|---|---|
| 1. Download | `python -m src.scripts.istat.situas.download` | ISTAT SITUAS: municipalities and their changes, Sardinia only | `data/raw/istat/situas/<year>/` |
| | `python -m src.scripts.sardegnasalute.download` | Sardegna Salute: facility registries and births | `data/raw/sardegnasalute/` |
| 1b. Profile (optional) | `python -m src.scripts.istat.situas.describe` | column profile and DCAT metadata | `data/profile/istat/situas.md`, `Metadata/datasets/istat-situas.ttl` |
| | `python -m src.scripts.sardegnasalute.describe` | same, for Sardegna Salute | `data/profile/sardegnasalute.md`, `Metadata/datasets/sardegnasalute.ttl` |
| 2. Transform territories | `python -m src.scripts.istat.situas.transform` | municipalities, provinces, region | `data/derived/{municipalities,provinces,regions}.csv`, `territories_log.md` |
| 3. Transform births | `python -m src.scripts.sardegnasalute.transform` | hospitals, maternity units, 2026 deliveries (needs step 2) | `data/derived/{hospitals,maternity_units,delivery_observations}.csv`, `births_log.md` |
| 4. Build graphs | `python -m src.scripts.mapping.build_rdf` | applies the RML rules of `mapping/rml/` and adds the PROV-O source header of each graph | `data/rdf/territory.ttl`, `data/rdf/births.ttl` |
| 5. Validate | `python -m src.scripts.validation.validate` | checks the graphs against the SHACL shapes | terminal, see below |
| 6. Load | `python -m src.scripts.graphdb.load` | validates, then replaces one named graph per file | GraphDB, see below |

**Adding a graph or a dataset.** Nothing to register: validation and the GraphDB load read every file of
`data/rdf/`, and the PROV-O header is derived from the rules file (the tables it maps) and from
`data/derived/sources.json` (the raw files each transformation read). A transformation step only has to collect the
raw files it reads and pass them to `tables.write`, and inherit the sources of any derived table it reads. Sources
are recorded per step, so a graph may list a file of which it uses no column. SHACL shapes for new classes
(`Evaluation/shapes/`) and expected counts (`tests/test_mapping.py`) are still written by hand.

Downloads skip files already present; use `--force` to download again and `--help` for the other options.
Transformation and build steps overwrite their outputs, and the same input gives the same files.

Hospitals are currently derived from the birth data: a temporary workaround until the Ministry of Health
registry is integrated.

## Reading the results

**Transformation logs** (`data/derived/*_log.md`): rows before and after each rule, and rows per table.

**Validation.** `0 violations` and exit code 0 mean that the graphs respect the shapes. Otherwise there is one
line per violation, `<node IRI>: <message>`, then the total, and the exit code is 1. The rules are in
`Evaluation/shapes/` (one file per domain). Validation checks the shape of the data, not whether the values are correct.

**Competency questions.** The SPARQL queries are in `Evaluation/queries/`, one file per question. Run them in
the GraphDB Workbench, or without GraphDB:

```bash
python - <<'PY'
from rdflib import Graph
g = Graph().parse("data/rdf/territory.ttl") + Graph().parse("data/rdf/births.ttl")
for row in g.query(open("Evaluation/queries/cq_2.2.rq").read()):
    print(*row, sep=" | ")
PY
```

Figures for 2026 are partial: `monthsCovered` says how many months each maternity unit has.

## GraphDB

Setup and licence: `infra/graphdb/README.md`. In short:

```bash
docker compose -f infra/graphdb/docker-compose.yml up -d
python -m src.scripts.graphdb.load
```

Then open <http://localhost:7200>, repository `sardegna-kg`.

## Tests

```bash
python -m unittest discover -s tests
```

GraphDB tests are skipped if the local instance is not available. Two SITUAS download tests currently fail
because they assume that the launch year is 2026 (issue #3).

## Rules

- No personal data in the repository, including raw files and history. Only aggregated outputs.
- Every dataset has a metadata sheet (source, URL, license, download date, version, limitations).
- DuckDB files and GraphDB storage are not committed; they are rebuilt from scripts and Turtle files.

## License

Apache-2.0, as in the course template.
