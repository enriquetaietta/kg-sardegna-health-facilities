# Mapping e caricamento

Quando: mapping, RDF, identità, link, GraphDB (Fase 4).

- [ ] Il mapping dice cosa significa ogni colonna: in git, grafo rigenerabile da un comando — [[KG-L6 KG Tools Part 2]] «Karma mapping models encode the semantic contract»
- [ ] [check] Dal clone pulito `make` rigenera tutti i Turtle con gli stessi conteggi per grafo — [[KG-L6 KG Tools Part 2]] «già coperto dal piano (RML in git»; [[KG - Piano generale]] «**Rigenerabilità**»
- [ ] [check] Intestazione di ogni mapping: autore, data, fonte, versione del dizionario — [[KG-L4 KG Mappings]] «Documentazione dei mapping»
- [ ] [check] `rr:language "it"` sui nomi — [[KG-L4 KG Mappings]] «**Language tag**»
- [ ] Identità tra fonti: stesso codice ufficiale → stessa entità; nome+indirizzo+comune → solo candidato, mai fusione automatica; nessuna fusione tra tipi diversi; criterio di ogni fusione nel log — [[KG-L10 KGs - Our View - 2]] «regola in cascata»; [[KG - Piano generale]] «Regola di identità»
- [ ] Il codice di struttura ancora l'identità (presenza da verificare); dichiarare il bias della fonte — [[KG-L10 KGs - Our View - 2]] «**Identificatori standard**»
- [ ] Conservare la tipologia sorgente; per link e riconciliazioni registrare metodo e confidenza — [[KG-L10 KGs - Our View - 2]] «tipologia sorgente conservata nel grafo dati»
- [ ] [check] Direzione delle proprietà: SHACL su domain e range più campione visivo per tipo — [[KG-L6 KG Tools Part 2]] «la **direzione delle proprietà** si controlla»; [[KG - Piano generale]] «**Direzione delle proprietà**»
- [ ] [check] PROV-O per ogni grafo: derivazione, run, data, licenza — [[KG-L4 KG Mappings]] «PROV-O -> documentazione di provenienza?»
- [ ] Link esterni: comuni verso OntoPiA (IRI e versioni 2026 da verificare) e Wikidata; ASL e grandi strutture dove esistono; % entità per tipo con link; licenza aperta sul nostro output — [[KG-L2 Linked Data]] «Checklist 5 stelle per il progetto»
- [ ] [check] Grafo `territory` caricato per primo — [[KG - Piano generale]] «**Ordine di caricamento**»
- [ ] [check] `pyshacl` prima del caricamento — [[KG - Piano generale]] «Validazione SHACL»
- [ ] [check] Triple per grafo confrontate con i conteggi sorgente — [[KG - Piano generale]] «Verifica del caricamento»
