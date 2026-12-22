# Language Definition

Quando: LTLO e dizionario colonne (Fase 2).

- [ ] [check] Un solo `mapping/column_dictionary.csv` con datatype, valori sentinella, CRS e note; la pulizia fallisce su colonne non presenti — [[KG-L4 KG Mappings]] «un solo file `mapping/column_dictionary.csv`»; [[KG - Piano generale]] «Dizionario colonne unico»
- [ ] Nomi sorgente italiani rinominati in termini inglesi solo tramite il dizionario; etichette `@en` e `@it` — [[KG-L4 KG Mappings]] «Source data may contain Italian text»
- [ ] [check] Colonna `concept_ref` per ogni termine: ID UKC oppure «gap» con definizione locale — [[KG-L9 KGs - Our View - 1]] «aggiungere la colonna `concept_ref`»; [[KG - Piano generale]] «Colonna `concept_ref`»
- [ ] Per i termini ambigui registrare parola → senso → ID concetto — [[KG-L10 KGs - Our View - 2]] «nel TODO UKC della Fase 2»; [[KG - Piano generale]] «Parola → senso → concetto»
- [ ] Una classe per concetto: nessuna coppia di classi che sia traduzione l'una dell'altra — [[KG-L10 KGs - Our View - 2]] «una classe per concetto, etichette in entrambe le lingue»
- [ ] Lexical gap (ASL, IRCCS, semiresidenziale, parafarmacia): UKC ne segnala le asimmetrie; mappare la struttura, non cercare la traduzione — [[KG-L5 KG Tools Part 1]] «The UKC records these asymmetries»
- [ ] Documentare i lexical gap con `skos:scopeNote`, colonna `note`, elenco nel report (da confermare con i docenti) — [[KG - Piano generale]] «Lexical gap** (ASL»; [[KG - Checklist qualità progetto]] «Lexical gap documentati»
- [ ] Gloss di WordNet/UKC come definizioni (`rdfs:comment`), con la fonte citata — [[KG-L5 KG Tools Part 1]] «WordNet's glosses provide natural language definitions»
- [ ] [check] Ancoraggio esterno dichiarato per le classi principali, misurato in % — [[KG-L5 KG Tools Part 1]] «These anchors enable semantic search engines»
- [ ] [check] Datatype XSD dichiarato per ogni proprietà dati — [[KG-L5 KG Tools Part 1]] «Proper datatype selection enables validation»
- [ ] Un solo termine `identifier` per i codici di struttura; IRI con prefisso di fonte — [[KG-L5 KG Tools Part 1]] «aligned COD_OSP, COD_FARMACIA, and COD_STRUTTURA»
