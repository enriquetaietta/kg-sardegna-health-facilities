# Pulizia

Quando: pulizia e regole di scarto (Fase 4).

- [ ] [check] Sentinella → NULL solo secondo la lista per colonna del dizionario (`0` può essere un valore vero); NULL = nessuna tripla, la riga resta — [[KG-L4 KG Mappings]] «Null values in source data should not generate triples.»
- [ ] Righe senza identificatore o senza comune risolvibile al 2026: scartate e registrate con conteggio per fonte — [[KG - Piano generale]] «Regole nulli e scarti»
- [ ] Nessuna fusione di dataset che perda il tipo; rinomine solo dal dizionario; costanti dichiarate; ricontrollare a ogni review — [[KG-L6 KG Tools Part 2]] «merged pharmacy and para-pharmacy datasets»
- [ ] [check] Log per regola con righe toccate e conteggi prima/dopo; costanti e derivati dichiarati — [[KG-L6 KG Tools Part 2]] «ogni passo di pulizia produce un **log**»; [[KG - Piano generale]] «Log di pulizia»
