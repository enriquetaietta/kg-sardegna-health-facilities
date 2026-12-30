# Knowledge Definition: first round (deliveries and territories)

Ontology: `kg-sardegna-health.ttl`. SHACL shapes: `Evaluation/shapes.ttl`. Checks: `python -m unittest tests.test_ontology`.

## Etypes

| Etype | Level | Subclass of | Relations (direction, cardinality) |
|---|---|---|---|
| `HealthFacility` | core | `schema:MedicalOrganization` | `locatedIn` → `City` (1) |
| `Hospital` | core | `HealthFacility`, `schema:Hospital` | none |
| `MaternityUnit` | core | `HealthFacility` | `dct:isPartOf` → `Hospital` (0..1) |
| `DeliveryObservation` | contextual | `schema:Observation` | `observedUnit` → `MaternityUnit` (1); `deliveryMethod` → `DeliveryMethod` (0..1) |
| `DeliveryMethod` | contextual | `skos:Concept` | none |
| `City` | common | OntoPiA CLV | `dct:isPartOf` → `Province` (1) |
| `Province`, `MetropolitanCity` | common | OntoPiA CLV | `dct:isPartOf` → `Region` (1) |
| `Region` | common | OntoPiA CLV | none |

## Properties without a standard parent

`deliveryCount`, `monthsCovered`, `referenceYear`, `deliveryMethod`, `isCoastal`, `provinceType`: no plausible
parent found so far in the reused vocabularies.

## Rules

- An observation without `deliveryMethod` is the total number of deliveries; an empty value in the source becomes
  `deliveryMethodNotSpecified`. Do not add totals to partial counts.
- Data IRIs: `https://w3id.org/kg-sardegna-health/data/<type>/<slug>`, without the ISTAT code
  (e.g. `municipality/alghero`, `maternity-unit/cedap-alghero-civile`). The `w3id.org` prefix is not registered.
- CQ 2.1, "near": same municipality or same province. CQ 2.3 (epidural): cannot be answered, no source.

## Open

- Five-criteria table for the candidate ontologies.
- Ontology metadata: creator, publisher, licence; record in `Metadata/`.
- `xsd:gYear` is not in the OWL 2 datatype map: to be revisited if an OWL reasoner is used.
- Whether to split the ontology into several files (D-45).
