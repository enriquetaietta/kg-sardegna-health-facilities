# Local GraphDB

1. Start, from the repository root: `docker compose -f infra/graphdb/docker-compose.yml up -d`
2. Licence (required since GraphDB 11, Free edition included): request it from Ontotext/Graphwise, then upload
   it in the Workbench at <http://localhost:7200>, *Setup → Licenses*. Never version the licence file.
3. Load: `python -m src.scripts.graphdb.load` (validates the graphs first)
4. Check: `python -m unittest tests.test_graphdb`
5. Stop: `docker compose -f infra/graphdb/docker-compose.yml down`

The repository uses RDFS inference. Named graphs: `ontology`, plus one per file in `data/rdf/`.

In the Workbench: *Explore → Graphs overview* for the named graphs, *Explore → Visual graph* starting from
`https://w3id.org/kg-sardegna-health/data/municipality/cagliari`, *SPARQL* for the queries in
`Evaluation/queries/`. The page of a whole graph lists only part of its triples: to inspect a resource, open
its own page or use SPARQL.
