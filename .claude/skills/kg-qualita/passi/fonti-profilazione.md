# Fonti e profilazione

Quando: acquisizione e profilazione di un dataset (Fase D).

- [ ] [check] Grezzo immutabile, checksum, data di download, scheda metadati; anche i dataset prodotti da noi, con input, script e versione — [[KG - Fase dati e territori]] «Verifica standard per ogni dataset»
- [ ] [check] Dati personali dei professionisti mai in git, nemmeno nel grezzo: file non versionato o estratto senza quelle colonne — [[KG - Fase dati e territori]] «Regola dati personali»
- [ ] Licenza registrata, o «non dichiarata dalla fonte»; dizionario, colonne reali e modalità di accesso verificati — [[KG - Fase dati e territori]] «Verifica standard per ogni dataset»
- [ ] Aggancio al territorio: filtro Sardegna, chiave comune ISTAT, anno dei codici, coordinate, anno dei dati — [[KG - Fase dati e territori]] «Verifica standard per ogni dataset»
- [ ] salute.gov.it blocca gli accessi automatici: download a mano dal browser, senza aggirare il 403 — [[KG - Fase dati e territori]] «C3b. Banche dati www.salute.gov.it»
- [ ] Documentare contesto, metodi, semantica, provenance e limiti di ogni dataset — [[KG-L1 Data Reuse]] «What Data Documentation should Provide?»; [[KG - Checklist qualità progetto]] «Ogni dataset ha contesto, metodi, semantica, provenance e limiti documentati»
- [ ] Rendere esplicita la conoscenza di dominio: glossario sanitario e definizioni delle entità — [[KG-L1 Data Reuse]] «Making implict domain knowledge explicit»; [[KG - Checklist qualità progetto]] «Glossario di dominio e definizioni esplicite delle entità»
- [ ] Catena di provenienza: fonte conservata per ogni valore o dataset, con data e versione — [[KG-L1 Data Reuse]] «The Provenance Chain Key for Data Integration?»
- [ ] [check] CRS dichiarato o dedotto per ogni dataset; conversione a WGS84 in pulizia — [[KG-L6 KG Tools Part 2]] «il sistema di coordinate (CRS) di ogni dataset»; [[KG - Piano generale]] «Sistema di coordinate (CRS)»
- [ ] [check] Coordinate numeriche e nel box Sardegna, codici comune risolvibili al 2026 — [[KG - Piano generale]] «Controlli di qualità in `pandas`»
- [ ] [check] Connettività: % di strutture per tipo con comune risolvibile, prima di fissare le CQ — [[KG - Piano generale]] «Controllo di connettività»
