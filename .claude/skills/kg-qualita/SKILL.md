---
name: kg-qualita
description: Da usare prima di iniziare o chiudere un passo del progetto KG sanità Sardegna - profilazione di un dataset, CQ e personas, LTLO e dizionario colonne, ontologia, pulizia, mapping e caricamento, revisione iTelos, valutazione, metadati e report.
---

# Qualità del progetto KG

Note sulla qualità da tenere presenti, per passo di lavoro. La fonte di verità sono le pagine in `~/logseq-unitn/pages/`: qui ci sono controlli brevi e rimandi.

## Come si usa

1. Individua il passo e leggi **solo** il file corrispondente. Se la richiesta è generica e il passo non si capisce dal contesto, chiedilo.
2. Elenca all'utente le voci che si applicano al lavoro di ora, prima di iniziare; in chiusura ricontrollale e dichiara quelle non soddisfatte.
3. Per il dettaglio apri la pagina `[[nome]]` e cerca la «frase». Se la pagina non è accessibile, avvisa: serve `/add-dir ~/logseq-unitn` (o `claude --add-dir`). Le voci che rimandano a un elenco nelle note, come la «Verifica finale», vanno dichiarate non fatte.
4. «(da confermare)» indica un punto aperto, non una regola.

Le caselle non si spuntano in questi file. Personas, scenari, CQ ed ER li scrive l'autore (D-18): le voci servono a controllare, non a decidere.

## Passi

| Momento | File |
|---|---|
| acquisizione e profilazione di un dataset | `passi/fonti-profilazione.md` |
| personas, scenari, CQ, ER | `passi/purpose.md` |
| LTLO, dizionario colonne | `passi/language.md` |
| ontologie, KTLO, IRI | `passi/knowledge.md` |
| pulizia e regole di scarto | `passi/pulizia.md` |
| mapping, RDF, identità, link, GraphDB | `passi/mapping-caricamento.md` |
| chiusura di una revisione iTelos e tag | `passi/revisione.md` |
| valutazione, metadati, report | `passi/valutazione-consegna.md` |

## Valide sempre

- [ ] Purpose-first: nel grafo non entra nessun dataset, etype o proprietà senza CQ; acquisizione e profilazione procedono in parallelo (D-18) — [[KG-L11 KGs - Our View - 3]] «nessun dataset, etype o proprietà senza CQ di riferimento»
- [ ] Ogni valore conserva la provenienza — [[KG-L1 Data Reuse]] «The Provenance Chain Key for Data Integration?»
- [ ] Copertura e lettura OWA/CWA dichiarate — [[KG-L0 Course Introduction]] «KG in OWA di default»
- [ ] Tutto ciò che è derivato si rigenera da comando — [[KG - Piano generale]] «**Rigenerabilità**»
- [ ] Ogni uso dell'LLM è registrato in `Documentation/decision-log.md` e dichiarato nel report — [[KG - Checklist qualità progetto]] «Dichiarazione d'uso LLM nel report»
- [ ] FAIR dall'inizio: IRI persistenti, licenza, provenienza e metadati a ogni passo — [[KG-L4 KG Mappings]] «FAIR PRINCIPLES FOR DATA»

## TODO: controlli in `make check`

**Non realizzato.** Le voci marcate `[check]` sono automatizzabili; finché non esistono `Makefile` e pipeline si controllano a mano. Candidati:

- shape SHACL: domain e range, direzione di `locatedIn`, box delle coordinate
- tracciabilità CQ, scenario, persona e proprietà
- colonne non presenti nel dizionario
- rigenerabilità e conteggi di triple per grafo
- CQ sentinella sulla connettività
