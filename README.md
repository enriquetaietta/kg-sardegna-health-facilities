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

- `data/raw/`: downloaded source files (not committed, see `data/raw/MANIFEST.md`)
- `data/profile/`: per-dataset profiles (columns, types, sample values)
- `data/derived/`: cleaned and derived datasets, RDF (Turtle)
- `src/`: scripts for download, profiling, cleaning, mapping, loading
- `infra/`: GraphDB setup (docker compose, repository configuration)
- `notebooks/`: exploration

## Rules

- No personal data in the repository, including raw files and history. Only aggregated outputs.
- Every dataset has a metadata sheet (source, URL, license, download date, version, limitations).
- DuckDB files and GraphDB storage are not committed; they are rebuilt from scripts and Turtle files.

## License

Apache-2.0, as in the course template.
