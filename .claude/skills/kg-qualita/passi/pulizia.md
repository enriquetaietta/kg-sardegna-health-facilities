# Pulizia

Quando: pulizia e regole di scarto (Fase 4).

- [ ] [check] Nessuna tripla da valori nulli: sentinella (`0`, `-`, `N.D.`, 0,0) → NULL — [[KG-L4 KG Mappings]] «Null values in source data should not generate triples.»
- [ ] Righe senza identificatore o comune: scartate e registrate, non cancellate in silenzio — [[KG - Piano generale]] «Regole nulli e scarti»
- [ ] Fusione di dataset, rinomine e costanti iniettate decidono quali entità esistono: ricontrollarle a ogni review — [[KG-L6 KG Tools Part 2]] «merged pharmacy and para-pharmacy datasets»
- [ ] [check] Log per regola con righe toccate e conteggi prima/dopo; costanti e derivati dichiarati — [[KG-L6 KG Tools Part 2]] «ogni passo di pulizia produce un **log**»; [[KG - Piano generale]] «Log di pulizia»
