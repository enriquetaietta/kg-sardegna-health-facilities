# Knowledge Definition

Quando: ontologie, KTLO, IRI (Fase 3).

- [ ] Cinque criteri (coverage, adozione, espressività, licenza, stabilità) per ogni ontologia candidata, in tabella — [[KG-L5 KG Tools Part 1]] «FONDAMENTALE TENERE A MENTE I 5 PASSAGGI»; [[KG - Piano generale]] «Scelta delle ontologie con i 5 criteri»
- [ ] Pattern 2+3+4+5: allineare senza import integrale, SKOS per le liste, versioni fissate — [[KG-L5 KG Tools Part 1]] «Molto importante da tenere a mente»
- [ ] Concetti derivati dalle CQ e scelte di modello motivate — [[KG-L10 KGs - Our View - 2]] «i concetti si derivano dalle CQ»
- [ ] [check] Gerarchia a profondità massima 2, nessuna istanza tra le classi — [[KG-L10 KGs - Our View - 2]] «i concetti si derivano dalle CQ»
- [ ] Tabella etype: classe, core/contextual/common, domain, range, cardinalità, direzione — [[KG-L10 KGs - Our View - 2]] «tabella etype per report e Fase 3»; [[KG - Piano generale]] «Tabella etype»
- [ ] [check] Ogni proprietà del KTLO è richiesta da una persona o CQ, altrimenti esce; niente dati in tempo reale senza fonte aggiornata — [[KG-L11 KGs - Our View - 3]] «test di necessità applicato a ogni proprietà»
- [ ] [check] Ogni classe custom sotto una standard; proprietà custom sotto una standard dove c'è un genitore plausibile, altrimenti elencate con motivazione; proprietà comuni sempre standard; tipo di allineamento motivato; due percentuali nel report — [[KG-L10 KGs - Our View - 2]] «nella tabella degli allineamenti del report»; [[KG - Piano generale]] «Allineamento di classi e proprietà custom»
- [ ] Tabella di ancoraggio concettuale per classi di vertice e riusate — [[KG-L9 KGs - Our View - 1]] «tabella di ancoraggio concettuale nel report»; [[KG - Piano generale]] «Tabella di ancoraggio concettuale»
- [ ] Nessun artefatto di concetti separato (da confermare con i docenti se attendono un concept layer) — [[KG-L9 KGs - Our View - 1]] «nessun artefatto di concetti separato»
- [ ] [check] `latitude`/`longitude` come `xsd:decimal`; `geo:asWKT` solo se una CQ lo richiede, ordine lon lat (da confermare) — [[KG-L6 KG Tools Part 2]] «tenere `latitude`/`longitude` come `xsd:decimal`»; [[KG - Piano generale]] «Coordinate**: `latitude`/`longitude`»
- [ ] Ontologie in Turtle; formato scelto per fase — [[KG-L4 KG Mappings]] «Importante per i vari step del progetto»
- [ ] [check] IRI secondo lo schema: `kg:`/`kgd:`, opachi con prefisso di fonte per le strutture, slug per i comuni, mai il codice ISTAT — [[KG - Piano generale]] «**schema degli IRI**»
- [ ] [check] Nessun blank node per gli indirizzi — [[KG - Piano generale]] «Indirizzi senza blank node»
