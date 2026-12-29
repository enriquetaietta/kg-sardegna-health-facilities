# Diario delle decisioni e registro d'uso dell'LLM

Progetto "Territory and Health Facilities", focus Sardegna. Fonte di appunti per il report: **non è testo del report** (il report va scritto in prima persona dall'autore, vedi sezione 2).

---

## 1. Diario delle decisioni

Una voce per decisione, in ordine cronologico. Campi: decisione, perché, alternative scartate, fonte/verifica. Ogni voce aggiunta va datata. Il tag `#riportare-nel-report` segna le decisioni da riprendere nel testo del report. Stato: `presa` | `aperta` | `superata (da D-xx)`.

### D-01 · 2026-11-28 · Perimetro: Sardegna
- **Decisione:** focus sulla Sardegna, con dataset regionali e dataset nazionali filtrati sulla regione e incrociati.
- **Perché:** perimetro gestibile; permette di usare sia fonti regionali (Sardegna Salute, ASL) sia nazionali (ISTAT, Ministero della Salute).
- **Alternative scartate:** progetto nazionale puro.
- **Verifica:** da chiedere ai docenti se il perimetro regionale e il numero minimo di dataset sono accettabili (aperto, vedi Domande aperte).
- **Stato:** presa.

### D-02 · 2026-11-28 · Territorio: solo anno 2026, riconciliazione dei dati di altre date
- **Decisione:** struttura territoriale della Sardegna gestita con dataset dedicati, solo anno 2026. I dataset con altre date si riconciliano ai comuni 2026.
- **Perché:** un unico riferimento territoriale per tutto il progetto.
- **Stato:** presa. Raffinata da D-10, D-11, D-28.

### D-03 · 2026-11-28 · Repository nuovo e privato, non fork
- **Decisione:** repository `kg-sardegna-health-facilities` nuovo, privato, con la struttura del template del corso copiata (cartelle `Documentation`, `Evaluation`, `Metadata`, `Phase 1-4`, licenza Apache-2.0). Pubblico solo dopo una revisione.
- **Perché:** il repository contiene più del template (dati, script, infra); il fork non aggiunge nulla.
- **Alternative scartate:** fork del template.
- **Stato:** presa.

### D-04 · 2026-11-28 · I dati stanno in `data/`, fuori dalle cartelle di fase
- **Decisione:** `data/raw`, `data/profile`, `data/derived`, `src/`, `infra/`, `notebooks/` alla radice, senza toccare le cartelle del template.
- **Perché:** i dati servono a Language e Knowledge, non solo alla fase Entity; nella stessa area ci saranno script, DuckDB e GraphDB.
- **Alternative scartate:** dataset sotto `Phase 4 Entity Definition`.
- **Stato:** presa.

### D-05 · 2026-11-28 · Cosa va in git
- **Decisione:** file DuckDB, volume e storage di GraphDB fuori da git. I grezzi completi fuori da git (manifest + script che li rigenerano); versionati solo gli estratti Sardegna `*.reg20.*`, i `*.columns.json` e i sidecar di provenienza.
- **Perché:** i binari non sono diffabili e gonfiano la storia; con manifest e script si rigenera tutto. Gli estratti Sardegna sono piccoli (decine-centinaia di KB).
- **Stato:** presa (la parte sugli estratti: 2026-11-29).

### D-06 · 2026-11-28 · Dati personali dei medici
- **Decisione:** nomi, telefoni e orari di singoli professionisti non entrano mai nel repository, nemmeno nel grezzo. Nel repo solo output aggregati (comune, tipologia, conteggio, data, fonte).
- **Perché:** il repository sarà pubblico; ciò che entra in git resta nella storia.
- **Stato:** presa.

### D-07 · 2026-11-28 · Scraping delle ASL per comune, non per distretto
- **Decisione:** si va per comune. Il distretto resta nel grezzo ma non entra nel KG né nei criteri di aggregazione. Chiave: codice ISTAT del comune.
- **Perché:** il comune è l'informazione che serve alle CQ; i distretti non sono comparabili tra ASL e generano incongruenze (es. Carloforte tra distretto Carbonia e Isole).
- **Stato:** presa.

### D-08 · 2026-11-29 · I dati SITUAS si scaricano direttamente dalle API ISTAT
- **Decisione:** script propri sotto `src/scripts/<fonte>/<portale>/`, con salvataggio in `data/raw/<fonte>/<portale>/<anno>/`, sidecar di provenienza (URL, data, sha256, n. record). Nessuna dipendenza dall'infrastruttura di MAPS.
- **Perché:** il repository deve essere autonomo e riproducibile.
- **Verifica:** conteggio record = conteggio dell'API; 7.896 comuni in Italia, 377 in Sardegna.
- **Stato:** presa.

### D-09 · 2026-11-29 · Filtro Sardegna opzionale nello script di download
- **Decisione:** parametro `--regione 20`: l'API non filtra lato server, quindi si scarica l'intero dataset e si salva solo l'estratto `*.reg20.json`. Per le variazioni (senza `COD_REG`) il filtro è per sigla delle province sarde, lato evento o `_REL`.
- **Perché:** estratti piccoli e committabili.
- **Stato:** presa.

### D-10 · 2026-11-29 · Licenza come metadato, non come vincolo
- **Decisione:** la licenza di ogni fonte si registra in scheda metadati e `MANIFEST.md`; se non dichiarata, "non dichiarata dalla fonte". Nessuna verifica bloccante. Vincolo reale solo sui dati personali (D-06).
- **Perché:** il corso richiede la licenza come metadato (L4 p.59, 61, 79; L5 p.14), non come condizione d'uso; progetto universitario.
- **Stato:** presa.

### D-11 · 2026-11-29 · Riconciliazione territoriale: variazioni da SITUAS, catena AP/RN
- **Decisione:** variazioni da SITUAS (pfun 129, 98, 104, 105, 112-114). La corrispondenza dei codici si ottiene seguendo gli eventi AP (cambio provincia) e RN (rinumerazione). Il codice catastale è il controllo di coerenza.
- **Perché:** il codice ISTAT di 6 cifre include la provincia; la riforma delle province sarde nel 2026 (155 AP, 222 RN) cambia i codici di tutti i 377 comuni. Nessun codice 2025 coincide con il 2026.
- **Verifica:** tutti i 377 comuni di ogni snapshot 2010-2025 si risolvono al 2026 via catena (controllo ad hoc, da formalizzare nei test); catastale identico.
- **Stato:** presa.

### D-12 · 2026-11-29 · Nessuna fusione/costituzione/estinzione da gestire dal 2022
- **Decisione:** per i comuni sardi dal 2022 gli unici eventi sono AP/RN del 2026; gli eventi non AP/RN (scambi di territorio Tresnuraghes–Magomadas, Posada→Budoni, ecc.) sono precedenti al 2022 e documentati ma non gestiti.
- **Perché:** controllo sui dataset 129, 105, 98, 104 filtrati Sardegna. Riscaricare il 129 a fine progetto per intercettare eventuali nuove variazioni.
- **Stato:** presa.

### D-13 · 2026-11-29 · Range di anni: 2020-2026 (da confermare sui dataset)
- **Decisione:** la tabella di corrispondenza copre solo 2020-2026, parametro unico `ANNO_MIN`; snapshot 2010-2019 eliminati. Tabella per anno (snapshot al 1° gennaio) e non per periodi di validità.
- **Perché:** i dataset considerati sono nel range; la catena dal 2020 usa solo eventi successivi al 1° gennaio 2020.
- **Effetto:** il dataset #17 (2010-2019) esce o richiede un range più ampio; #16 (2010-2022) solo 2020-2022.
- **Stato:** superata (da D-28).

### D-14 · 2026-11-29 · Ordine di lavoro: piano per gli script 1-2, poi verifica dei dataset
- **Decisione:** prima il piano con superpowers (`docs/superpowers/plans/2026-11-29-tabella-corrispondenza-comuni.md`) per tabella e resolver (file locale, non versionato, D-27), poi la verifica dei dataset da usare davvero.
- **Stato:** presa.

### D-15 · 2026-11-29 · Fonti dal portale www.salute.gov.it: download manuale, link tracciati
- **Decisione:** i cinque dataset segnalati (elenco ASL e strutture di ricovero; corrispondenze ASL-comuni e popolazione; rete emergenza ospedaliera; SerD; DSM) si registrano subito con i link e si verificano uno per uno quando si arriva al dataset. Scaricamento a mano dal browser, perché il portale blocca gli accessi automatici (403): non si aggira.
- **Perché:** il portale potrebbe fornire il legame comune → ASL che ci manca a livello nazionale (D-07 usa per ora le tassonomie dei siti ASL).
- **Fonte:** link nella pagina Logseq "KG - Fase dati e territori" (C3b) e nelle note di lavoro (§8h). Nota: il contenuto dell'"Elenco ASL" contrasta con quanto annotato su #10 (solo comune della sede): da verificare.
- **Stato:** aperta.

### D-16 · 2026-11-29 · Sardegna Salute (STS11, HSP11): download dagli href, nessuna cartella dell'anno
- **Decisione:** script `src/scripts/sardegnasalute/opendata/download.py` con gli URL degli href della pagina (nessun parsing HTML, la pagina non ha riferimenti stabili). Per ciascun dataset si scaricano dataset (CSV), descrizione (CSV) e nota metodologica (PDF). Licenza "Creative Commons 4.0" registrata nel sidecar e nel manifest. File in `data/raw/sardegnasalute/opendata/<dataset>/`, **senza cartella dell'anno**; versionati per intero.
- **Perché:** i CSV sono già temporali (ogni record ha `DATA INIZIO VALIDITA'` e `DATA FINE VALIDITA'`, più `DATA AGGIORNAMENTO`): una cartella per anno sarebbe superflua e darebbe l'idea di più versioni. La regola vale in generale: cartella dell'anno solo per snapshot o file scorporabili per anno. Piccoli (229 KB e 12 KB) e già a perimetro Sardegna, quindi estendono D-05 e si possono committare.
- **Verifica:** STS11 2.305 record, HSP11 92 record, aggiornamento 2026-10-15.
- **Stato:** presa. Il file è aggiornato dalla fonte: per confrontare versioni servono sha256 e data di scarico nel sidecar.

### D-17 · 2026-11-29 · Dataset di attività di Sardegna Salute (SISAR-opendata-2…20) fuori dal nucleo
- **Decisione:** i 20 dataset di attività (pronto soccorso, parti, ricoveri, ADI, specialistica ambulatoriale) non entrano nel nucleo del progetto: non si scaricano né si schedano.
- **Perché:** le CQ del progetto 3 (L13 p.5) riguardano presenza e localizzazione delle strutture, non volumi; i conteggi richiederebbero un modello statistico (osservazioni nel tempo) oltre a quello delle entità; il legame con il comune è debole (i codici struttura STS11/HSP11 non hanno comune, indirizzo o coordinate); il minimo di 3 dataset (L13 p.2) è già coperto. L'informazione sul tipo di servizio (pronto soccorso, punto nascita) è già nelle colonne di HSP11.
- **Riapribile se:** le CQ definitive (fase Purpose) chiedono volumi o capacità reale. Possibile estensione: una sola CQ (es. parti per ospedale) con un solo dataset.
- **Nel report:** citarli come dataset scartati con la motivazione.
- **Stato:** presa, riapribile.

### D-18 · 2026-11-29 · Rapporto tra CQ e dati: acquisizione in parallelo, CQ scritte dall'autore a partire dai dataset
- **Decisione:** non si chiudono prima le CQ per poi cercare i dati. L'acquisizione e la profilazione dei dataset proseguono in parallelo; personas, scenari, CQ ed ER vengono scritti **dall'autore, partendo dai dataset**, non dall'LLM. La scelta finale dei dataset, la pulizia e il modello restano subordinati alle CQ e sono riapribili.
- **Perché:** il corso lega CQ e dati in modo iterativo: le CQ definiscono cosa catturare e i dataset forniscono i valori (L15 p.44); l'Information Gathering è un passo della fase Purpose (L15 pp.34-36); le CQ "evolvono da versioni iniziali a versioni che corrispondono alla disponibilità reale dei dati" e quelle non soddisfacibili si documentano come open issue (L12 p.19). Scriverle senza conoscere cosa esiste per la Sardegna sarebbe poco realistico. Inoltre il corso vieta all'LLM di decidere perimetro e CQ finali (L0 pp.20-24).
- **Effetto:** l'acquisizione e la profilazione non sono lavoro buttato se le CQ cambiano; D-13 (range di anni) e D-17 (dataset di attività) si rivedono quando le CQ sono scritte.
- **Stato:** presa.

### D-19 · 2026-11-29 · Elenco preliminare dei dataset candidati
- **Decisione:** si fissa in `Documentation/elenco-dataset-candidati.csv` (31 voci; inizialmente un .txt nome | URL, poi convertito in CSV per poterci lavorare) l'**analisi preliminare** dei dataset trovati che potrebbero essere utili: territorio (SITUAS), regionali Sardegna, nazionali da filtrare (MAPS, dati.salute.gov.it), banche dati www.salute.gov.it da scaricare a mano. Parte da una fotografia al 2026-11-29 e diventa il file di lavoro: le colonne `tema`, `microtema`, `motivazione`, `note` e `stato` si compilano via via. Le decisioni di selezione e di scarto vanno comunque annotate nel diario.
- **Perché:** il corso chiede di documentare la raccolta delle risorse (Information Gathering, L15 pp.34-36) e le decisioni a ogni fase (L12 p.17). L'elenco è il punto di partenza della selezione, fatta poi sulle CQ (D-18). Serve anche per classificare i dataset per tema e microtema.
- **Colonne:** `id` (T = territorio, R = regionali, N = nazionali con il numero delle note #1-#17, S = salute.gov.it), `gruppo`, `nome`, `url`, `fonte`, `stato` (candidato/scartato), poi vuote `tema`, `microtema`, `motivazione`, `note`, da compilare dall'autore.
- **Stato:** presa.

### D-20 · 2026-11-29 · AGENAS Trova Strutture: API JSON, senza anno nel percorso, Excel escluso
- **Decisione:** script `src/scripts/agenas/trovastrutture/download.py` sulle API JSON pubbliche del portale (api-data-territoriale per 5 dataset territoriali; api-list-indicatori e api-data-indicatore per pronto soccorso). Filtro `--regione 20` come per SITUAS (cod_regione '200'). File in `data/raw/agenas/trovastrutture/<dataset>/`, senza cartella dell'anno (l'anno è un campo; anziani ne ha due), anni nel sidecar. L'export Excel del portale non è scaricabile via URL e non si usa.
- **Perché:** l'API restituisce record per struttura con coordinate e codice comune, già sufficienti; l'Excel richiede un'azione manuale. Estratti Sardegna piccoli (11-119 KB) e versionabili.
- **Verifica:** Sardegna: anziani 37 record, cure palliative 8, dipendenze 25, disturbi alimentari 10, salute mentale 62, 21 pronto soccorso. `cod_comune` è il codice dell'epoca (es. 090055): da riconciliare al 2026 (D-11). **Correzione (2026-11-30):** telefono ed e-mail non sono tutti istituzionali: nei file sardi ci sono indirizzi nominativi di persone (circa 105 e-mail distinte, alcune del tipo nome.cognome@…). Conflitto con D-06: gli estratti AGENAS non vanno in git così come sono; da decidere se non versionarli o togliere `e_mail` e `telefono`.
- **Aperto:** licenza non dichiarata; gli indicatori di pronto soccorso sono in gran parte misure di attività (accessi, tempi), da valutare con D-17 (il solo "livello di emergenza" classifica la struttura).
- **Stato:** presa.

### D-21 · 2026-11-29 · Ministero della Salute (dati.salute.gov.it): link letti dalle pagine, TLS ridotto per un solo host
- **Decisione:** script `src/scripts/ministero_salute/dati_salute/download.py` per i dataset #10-#17. Per ciascuno si legge la pagina del dataset e si scarica il CSV corrente e la documentazione PDF (dizionario dei dati); JSON e XML esclusi perché copie dello stesso dato. Filtro `--regione 20` sul codice regionale '200'. File in `data/raw/ministero-salute/dati-salute/<dataset>/`, senza cartella dell'anno (anno o date di validità sono nei record). Licenza IODL 2.0, dichiarata sulle pagine.
- **Perché:** il nome del CSV cambia a ogni aggiornamento (es. `FRM_FARMA_5_20261129.csv` al posto di quello del 20260508 usato altrove; `ASL_2010-2026.csv` al posto di `ASL 2010-2025.csv`), quindi gli URL fissi si rompono. Le pagine non sono bloccate (a differenza di www.salute.gov.it).
- **Compromesso di sicurezza:** il server accetta solo cifrari TLS datati; `requests` fallisce con SSLV3_ALERT_HANDSHAKE_FAILURE. La sessione abbassa il livello di sicurezza OpenSSL a 1 solo per l'host dati.salute.gov.it; certificato e nome host restano verificati; sha256 nel sidecar. Sono dati pubblici.
- **Verifica:** Sardegna: ASL 101 righe (2010-2026, 8 ASL nel 2026), farmacie 2.156, parafarmacie 748, consultori 72 (solo 2019), apparecchiature 97 (43 strutture), strutture e attività ASL 8 (2022), AO/AOU/IRCCS 42 (3 aziende nel 2022), posti letto 571 (2010-2019).
- **Effetto sul range (D-13):** #17 (2010-2019) è fuori dal range 2020-2026, #16 (2010-2022) solo in parte, #13 e #15 sono un solo anno (2019, 2022). Da decidere con la selezione dei dataset.
- **Stato:** presa.

### D-22 · 2026-11-29 · ISTAT #7 e #8: API databrowser con filtro Sardegna lato server; MUR #9
- **Decisione:** `src/scripts/istat/databrowser/download.py` riprende il ciclo delle pipeline di riferimento (structure → data info → export per anno) per ASTER (#7, `IT1,43_994,1.0`) ed Esploradati (#8, `IT1,43_994_DF_DCIS_OSPED_COM_2,1.0`), senza orchestratore. Il filtro territoriale è nella richiesta di export (i soli comuni sardi, codici da SITUAS pfun-61 e pfun-129). Un file per anno in `data/raw/istat/<portale>/<dataset>/<anno>/` (qui la cartella dell'anno è giusta: ISTAT esporta per anno). Header HTTP con identificazione onesta del client (non un browser). MUR #9: `src/scripts/mur/irccs/download.py`, PDF in `data/raw/mur/irccs/2023/`.
- **Perché:** riusare la logica già validata invece di reinventarla; filtrare a monte evita di scaricare dati nazionali.
- **Verifica:** #7: 10 anni (2014-2023), circa 21 comuni sardi per anno; #8: 20 file (2 indicatori × 10 anni), 1.402 righe. I codici comune sono quelli dell'epoca (es. Sassari 090064): da riconciliare al 2026.
- **Aperto:** #9 è un PDF secondo note e catalogo: se esiste una fonte tabellare (CSV), sostituirla. Licenza ISTAT e MUR da verificare. #7 e #8 coprono 2014-2023 (range D-13 solo dal 2020).
- **Stato:** presa.

### D-23 · 2026-11-29 · salute.gov.it: S1 scartato come refuso; S2 (corrispondenze ASL-comuni) con riferimento 2024
- **Decisione:** la pagina "Elenco ASL e strutture di ricovero" (S1) si salta: verificata dall'autore, è un refuso della stessa fonte del #10 (ASL), già scaricato. La pagina "Corrispondenze ASL-comuni e popolazione residente" (S2) offre `ASL_comuni_popolazione_2024.xlsx` (anno di riferimento 2024, pubblicato 2026-05) e il PDF dei metadati v. 1.4: da scaricare a mano (403 anti-bot).
- **Perché il riferimento 2024 non preoccupa per ora:** nel #10 le ASL sarde sono identiche (8, codici 301-308) dal 2022 al 2026; prima del 2022 c'era una sola Azienda (codice 201), quindi per 2020-2021 non esiste un'associazione comune → 8 ASL. L'ASL di un comune quindi non dovrebbe cambiare tra 2022 e 2026 (da verificare sul file e con una seconda fonte). I codici comune del file sono quelli del 2024: si riconciliano al 2026.
- **Stato:** presa (S1), aperta (S2 finché il file non è letto).

### D-24 · 2026-11-30 · Corrispondenza comune → ASL: fonte ufficiale trovata su dati.salute.gov.it (N18)
- **Decisione:** si usa il dataset "Corrispondenze ASL-comuni e popolazione residente, anno 2024" di dati.salute.gov.it (stesso file di S2 su www.salute.gov.it, che blocca gli accessi automatici), scaricato con lo script del Ministero (`--dataset corrispondenze-asl-comuni-2024`) più il PDF di documentazione. È la fonte nazionale che mancava per il legame comune → ASL; sostituisce come fonte principale le tassonomie dei siti ASL (D-07), che restano come controllo. S2 è quindi scartato come duplicato.
- **Verifica:** 377 comuni sardi, 8 ASL (301-308, ASL n. 1 Sassari … n. 8 Cagliari); i 377 codici comune coincidono con quelli dello snapshot SITUAS 2024; Sulcis = 23 comuni (come la tassonomia del sito ASL) e Carloforte risulta in ASL n. 7 del Sulcis (ipotesi iniziale confermata); popolazione per sesso per comune. Licenza IODL 2.0.
- **Limite:** anno di riferimento 2024. Le ASL sarde sono identiche dal 2022 al 2026 (#10) e i codici si riconciliano al 2026; per 2020-2021 c'era una sola Azienda (201): nessuna corrispondenza a 8 ASL.
- **Da fare:** confronto con la tassonomia dei siti ASL per le altre 7 ASL; riconciliare i codici 2024 → 2026.
- **Stato:** presa.

### D-25 · 2026-11-30 · Rete emergenza ospedaliera (S3): download manuale, 22 strutture sarde
- **Decisione:** `Strutture_Emergenza_2025.xlsx` (strutture attive al 31/12/2025) e il dizionario dati v. 1.2 sono stati scaricati a mano dal browser (403 anti-bot, non aggirato) e spostati in `data/raw/ministero-salute/banche-dati/rete-emergenza-ospedaliera/2025/`, con sidecar di provenienza prodotto da `register_manual`. Cartella dell'anno 2025: istantanea a quella data.
- **Contenuto (Sardegna):** 22 strutture su 606: PS 10, DEA di primo livello 8, DEA di secondo livello 4; pronto soccorso pediatrico 4. Livello di emergenza e comune per nome (senza codice ISTAT): l'aggancio al comune richiede il confronto per nome; il codice struttura (200xxx) è dello stesso tipo del codice HSP11 (join da verificare). Complementa AGENAS PS/DEA (#1).
- **Stato:** presa. Licenza e pagina gemella su dati.salute.gov.it da verificare.

### D-26 · 2026-11-30 · SerD (S4) acquisito, DSM (S5) scartato
- **Decisione:** `Anagrafica_SERD_2025.xlsx` (anno 2025) scaricato a mano e spostato in `data/raw/ministero-salute/banche-dati/anagrafe-serd/2025/`, con sidecar `register_manual`. Il dataset delle anagrafe dei dipartimenti di salute mentale (DSM, S5) è **scartato**: pochissimi dati, non utile al progetto (decisione dell'autore).
- **Contenuto SerD (Sardegna):** 18 sedi su 629, tutte con dipendenza trattata `A,G,S` (alcol, gioco d'azzardo, sostanze); codice ASL 301-308 e comune per nome (senza codice ISTAT). Si complementa con AGENAS dipendenze patologiche (#5, 25 strutture).
- **Dati personali (D-06):** la colonna Email contiene almeno un indirizzo nominativo (di una persona). Il file resta fuori da git (`.gitignore` esclude `data/raw` salvo le eccezioni, e i `.xlsx` del Ministero non sono tra queste) e ogni estratto versionato deve togliere la colonna Email; telefono e indirizzo della sede, istituzionali, si possono tenere.
- **Stato:** presa. Licenza e pagina gemella su dati.salute.gov.it da verificare.

### D-27 · 2026-12-22 · Skill di progetto `kg-qualita` per le note sulla qualità
- **Decisione:** i punti di qualità delle note Logseq sono richiamati per passo di lavoro da `.claude/skills/kg-qualita/` (commit `af97562`, `d44e51d`). Le pagine Logseq restano la fonte di verità. I controlli automatici in `make check` sono un TODO, da riprendere quando esisteranno `Makefile` e pipeline. Design e piani (`docs/superpowers/`) restano locali, non versionati.
- **Perché:** la checklist in Logseq raccoglie i punti per pagina, utile a fine progetto ma non durante il lavoro; design e piani sono appunti di processo.
- **Stato:** presa.

### D-28 · 2026-12-23 · Il KG è una fotografia al 2026, non una serie storica #riportare-nel-report
- **Decisione:** il KG rappresenta il territorio alla data del 2026 (snapshot): comuni 2026, nessuna serie storica dei comuni nel grafo. Le annate precedenti e le variazioni servono solo a ricondurre i codici al 2026. È una decisione a livello di KG.
- **Perché:** serve un unico riferimento territoriale; i dataset usano codici di annate diverse.
- **File:** si tengono le annate SITUAS `pfun-61` 2010-2026 già scaricate (supera D-13, che le dava come ridotte al 2020-2026).
- **Verifica (2026-12-23, controllo ad hoc da formalizzare nei test):** per i comuni sardi le annate 2010-2026 contengono tre soli insiemi di codici (2010-2016, 2017-2025, 2026). Il dataset 129 con l'anagrafica 2026 risolve i 561 codici distinti dei CSV del Ministero, di AGENAS e di ISTAT. L'anno del dato non indica l'annata dei codici: 135 dei 374 codici delle farmacie attive non sono nelle annate 2017-2026.
- **Aperto:** come trattare i dati non territoriali fermi prima del 2026 (es. consultori 2019, ISTAT 2023). Proposta dell'LLM, non ancora approvata: ultimo anno disponibile, con anno di riferimento dichiarato.
- **Stato:** presa.

### D-29 · 2026-12-23 · SITUAS pfun-73 e pfun-74 esclusi dai passi successivi #riportare-nel-report
- **Decisione:** facendo una raccolta «massimalista» di cosa poteva essere interessante dal portale SITUAS, si era scelto inizialmente di recuperare pfun-73 e pfun-74, ma a seguito della stesura e conferma della prima versione della purpose e delle CQ per il momento è stato deciso di scartarli per i passi successivi.
- **Perché:** nessuna CQ usa le loro colonne (73: caratteristiche del territorio; 74: popolazione e superficie).
- **File:** gli estratti Sardegna restano nel repository come traccia della raccolta; non entrano in profilazione, modello e grafo.
- **Riapribile se:** una CQ richiede popolazione, superficie o caratteristiche del territorio.
- **Stato:** superata da D-34.

### D-30 · 2026-12-23 · Script di download autonomi per default
- **Decisione:** senza argomenti ogni script di download scarica ciò che serve al progetto, così da girare in una pipeline senza input umano (o ridotto al minimo). Gli altri dataset restano scaricabili a richiesta.
- **Applicata a:** SITUAS (`pfun-61` 2010-2026 e `pfun-129`, Sardegna, variazioni fino alla data di lancio se non si passa `--alla-data`; conteggio diverso dall'atteso = errore). Gli altri script si rivedono uno per volta nella verifica per dataset.
- **Stato:** presa.

### D-31 · 2026-12-23 · SITUAS: licenza, profilo e metadati
- **Licenza:** **non trovata**. Regola: senza un riferimento diretto alla fonte la licenza si registra come sconosciuta o non trovata, non si deduce. Cercato il 2026-12-23: il portale SITUAS non restituisce testo alla lettura automatica; le note legali generali di istat.it non nominano SITUAS né l'API. Il «CC 4.0» annotato in precedenza (catalogo dati del progetto) non ha un riferimento diretto e non si usa.
- **Profilo e metadati:** generati da `src/scripts/istat/situas/describe.py` per i soli dataset della selezione (`pfun-61`, `pfun-129`): `data/profile/istat/situas.md` e `Metadata/datasets/istat-situas.ttl` (DCAT). I sidecar scaricati prima di oggi non hanno il campo licenza e non sono stati modificati.
- **Aperto:** IRI provvisori `urn:kg-sardegna:...` fino allo schema degli IRI; formato richiesto dai docenti; profilo DCAT-AP_IT non validato.
- **Stato:** presa.

### D-32 · 2026-12-28 · Sardegna Salute: si passa al nuovo portale #riportare-nel-report
- **Fatto:** il portale è stato rifatto dopo il download del 2026-11-29: `opendata.html` restituisce solo il guscio dell'applicazione JavaScript. La pagina open data esiste ora in `/sistema-sanitario-regionale/open-data`, con i file sullo stesso bucket e licenza «Creative commons 4.0» dichiarata per dataset.
- **Decisione (autore):** il riferimento è il nuovo portale. Lo script è riscritto (`src/scripts/sardegnasalute/download.py`) e scarica di default: XLSX delle strutture private accreditate (anagrafica), volume di parti per punto nascita, volume di parti per modalità e per punto nascita, STS11 e HSP11. Sostituisce D-16; riapre D-17 per i soli due dataset sui parti. La pagina delle aziende sanitarie è il riferimento per le ASL (script da valutare).
- **URL:** scritti nello script, perché la pagina è composta in JavaScript. Il secret del CMS presente nel codice pubblico del sito non si usa. L'URL dell'XLSX cambia a ogni nuova determinazione.
- **Dati personali:** l'XLSX ha titolari, P.IVA/codici fiscali e titoli professionali nei testi, il CSV di STS11 ha nomi di professionisti nelle denominazioni: versionati per deroga a D-06 (D-33).
- **Licenza XLSX:** non trovata (D-31).
- **Stato:** presa.

### D-33 · 2026-12-28 · Deroga a D-06 per XLSX delle strutture private e CSV STS11 #riportare-nel-report
- **Decisione (autore):** i due grezzi si versionano per intero.
- **Perché:** sono dataset pubblicati dalla Regione e scaricati dai suoi link, non raccolti con scraping.
- **Conseguenza:** contengono dati personali (titolari, un codice fiscale di persona fisica rilevato nell'XLSX, nomi e titoli professionali nei testi) che restano nella storia git. Da rivedere prima di rendere pubblico o consegnare il repository. D-06 resta valida per le altre fonti e per il grafo.
- **Licenza:** invariata (XLSX: non trovata, D-31).
- **Stato:** presa.

### D-34 · 2026-12-28 · SITUAS pfun-73 e pfun-74 tenuti a disposizione (supera D-29) #riportare-nel-report
- **Uso:** CQ 5.1. Nello scenario S05 (gita in barca lungo le coste) i comuni dell'itinerario sono implicitamente quelli bagnati dal mare.
- **Decisione (autore):** pfun-73 può servire a CQ legate al mare, perché identifica i comuni litoranei (`COM_LIT`); l'utilità di pfun-74 è incerta, ma si tiene a portata di mano per un eventuale uso successivo.
- **Cosa cambia:** tornano nella vista d'insieme. Il download resta a richiesta. Entrano nel modello e nel grafo solo quando una CQ usa le loro colonne.
- **Stato:** presa.

### D-35 · 2026-12-28 · HSP11 e STS11 in osservazione; primo giro completo sulle strutture private accreditate #riportare-nel-report
- **Decisione (autore):** HSP11 e STS11 non si scartano e non si usano per ora: si valuta se altre anagrafiche li rendono superflui. Il primo giro completo (dizionario, modello, pulizia, RDF) usa come anagrafica `strutture-private-accreditate`.
- **Verifica sui codici (LLM, confronto esatto con i file del Ministero in locale, filtrati sulla Sardegna):** i codici non sono solo interni al portale. `CODICE HSP11` = `Codice struttura`: 45 su 45 in «posti letto per struttura ospedaliera» (denominazioni concordanti nel campione letto); 15 su 43 in «apparecchiature» (tutti i codici che iniziano per 200; gli altri seguono schemi diversi). `CODICE STS11` = `Codice struttura` dei consultori: 72 su 72, ma il codice STS11 da solo si ripete tra aziende: la chiave è `CODICE AZIENDA` + `CODICE STS11` (dal lato Ministero `Codice ASL territoriale`, coerente nel campione letto).
- **Limite:** l'anagrafica privata non contiene gli ospedali pubblici, quindi non gli 11 punti nascita dei dati CEDAP.
- **Stato:** presa, da rivedere dopo il primo giro.

### D-36 · 2026-12-28 · Parti: totale annuo, solo 2026, parzialità dichiarata come limite #riportare-nel-report
- **Decisione (autore):** i dati dei parti si sommano in un totale per anno e si considera solo il 2026 (coerente con D-28). Il dato parziale è un limite da dichiarare nelle note e nel report.
- **Limite rilevato (CSV «volume di parti per punto nascita»):** il 2026 arriva al più a 8 mesi e la copertura non è uniforme: 8 punti nascita (2.327 parti), Sassari Cliniche con 2 mesi soli (216), San Gavino con 7. Policlinico di Monserrato (1.054 parti nel 2025) e Ospedale Civile di Alghero non hanno righe 2026. Nel 2025 i punti erano 10 (6.282 parti).
- **Limite di aggiornamento (nota metodologica del dataset, letta il 2026-12-29):** il 15 di ogni mese si aggiornano i dati degli ultimi 15 mesi, fino al terzo mese precedente; la fonte li definisce dinamici. I valori del 2026 possono quindi cambiare dopo lo scarico.
- **Effetto sulla CQ 2.6 (oltre 500 parti):** 1 punto nascita con i dati 2026 contro 5 con il 2025. La risposta va data con mesi coperti e punti mancanti.
- **CQ riformulate (approvate dall'autore):** 2.2, 2.4 e 2.6 chiedono quanto registrato «so far in 2026».
- **Stato:** presa.

### D-37 · 2026-12-28 · CQ 2.5: «punto nascita» = struttura con parti registrati nel 2026 #riportare-nel-report
- **Decisione (autore):** per la CQ 2.5 una struttura ha un punto nascita se ha parti registrati nel 2026 (dati CEDAP), coerente con D-36. Con i dati attuali sono 8. Il Policlinico di Monserrato (1.054 parti nel 2025, nessuna riga 2026) è dichiarato come mancante.
- **Perché:** il flag `PUNTO NASCITA` di HSP11 (17 strutture attive) non descrive l'attività: 7 non compaiono mai nei parti 2021-2026, Lanusei e Alghero hanno cessato o quasi, il CTO di Iglesias ha parti ma flag `NO`.
- **Verifica (LLM):** aggancio tra nomi CEDAP e codici HSP11 fatto a mano. I file del Ministero in locale non confermano i punti nascita (posti letto fino al 2019 senza reparto; rete di emergenza 2025 senza parti).
- **Iglesias (conferma dell'autore):** il CTO (200030) è un punto nascita; conta per i suoi parti 2026, nonostante il flag `NO` in HSP11.
- **Aperto:** conferma da fonte regionale per Monserrato e Lanusei.
- **Stato:** presa.

### Domande aperte
- Ai docenti: perimetro regionale accettabile; numero minimo di dataset; come si consegna il repository e se la struttura aggiuntiva è accettata; formato della scheda metadati in `Metadata/`.
- Quali dataset entrano davvero (decidono le CQ scritte dall'autore, D-18).
- Cosa significa "capacità" nelle CQ di riferimento di Trento (12 CQ includono la "pianificazione della capacità", L12 p.19): posti letto/apparecchiature (#17, #14) o volumi di attività? Da chiarire quando si scrivono le CQ; incide su D-17.
- Legame comune → ASL: fonte trovata (D-24); resta il confronto con le tassonomie dei siti ASL per le altre 7 ASL.
- Licenza SITUAS non trovata (D-31): da cercare sul portale dal browser o chiedere a ISTAT.
- TODO (2026-12-23) Tre requisiti per CQ: tabella `cq_id | hierarchy | reference_year | spatial` (none/containment/distance) in `1.2-competency-questions/`; `traceability.csv` invariata. Da decidere: campi vuoti o valori proposti.
- TODO (2026-12-23) «Near» (CQ 2.1): distanza calcolata fuori dal KG (proposta) o `bordersWith` (solo con una CQ; isole senza confinanti, es. Carloforte). Confini ISTAT non ancora scaricati.

### D-38 · 2026-12-29 · Chiavi di collegamento tra i dataset #riportare-nel-report
- **Comune:** `PRO_COM_T` 2026. Aggancio per nome, senza differenze di maiuscole, spazi e apostrofi, più due alias: `Cortoghiana` → Carbonia (frazione), `Quatucciu` → Quartucciu (refuso).
- **ASL:** codice attuale 301–308; il valore n della colonna `ASL` dell'anagrafica privata corrisponde a 30n. Si conserva il valore della fonte, non lo si ricava dal comune. I codici 101–108 (solo 2021) non servono per il 2026. Le aziende ospedaliere 904–906 sono entità a parte.
- **Punto nascita:** identificativo nostro in una tabella curata a mano (nome CEDAP → comune, codice `HSP11` come riferimento incrociato). Comuni di Brotzu e SS. Trinità: Cagliari; Policlinico di Monserrato: Monserrato (conferma dell'autore); per gli altri 8 il comune si legge nel nome.
- **Sede privata:** `NR. REGISTRO REGIONALE` + comune + indirizzo (414 sedi). Nessuna fusione per solo indirizzo. Il codice fiscale non entra negli IRI.
- **Perché:** i dataset committati non hanno un codice comune; CEDAP non ha codice struttura né comune.
- **Verifica (LLM, sui dati committati):** comuni dell'XLSX 873 righe su 880 con la regola, 880 con gli alias; `ASL` n coerente con la geografia in 879 righe su 880 (eccezione: cure domiciliari HIV, ASL 8, Sassari); 0 numeri di registro con titolari diversi, 6 con più indirizzi; 9 coppie comune + indirizzo con più titolari. Alias e comuni degli ospedali proposti dall'LLM e confermati dall'autore.
- **Dove:** tabelle in `mapping/` (CSV), aggancio in `src/scripts/keys/resolve.py`. Il passaggio a un database con migrazioni yoyo è rimandato (issue #1, proposta dell'autore).
- **Aperto:** stabilità di `NR. REGISTRO` tra determinazioni; schema degli IRI (fase Knowledge).
- **Stato:** presa.

### D-39 · 2026-12-29 · Anagrafica delle strutture private accreditate scartata e rollback; si usano AGENAS e Ministero #riportare-nel-report
- **Decisione (autore):** il dataset non aiuta e si scarta. Le anagrafiche si prendono da AGENAS e dal Ministero della Salute.
- **Perché:** emerso nel dizionario colonne: `DENOMINAZIONE` vuota in 487 righe su 880, il titolare può essere una persona, 89 righe con scadenza passata, licenza non trovata, solo strutture private.
- **Cosa cambia:** supera D-35 per il primo giro sulle strutture private; di D-38 decadono la chiave di sede privata e la conversione dei valori `ASL` 1–8. Esce da download, profilo, DCAT, dizionario e `source_columns` (CQ 1.1, 1.3, 3.1).
- **Percorso fatto prima dello scarto:** 2026-12-28 scaricato come anagrafica e versionato per intero (D-33, commit `058a44d`), profilato (`1c2b0c5`), scelto per il primo giro completo (D-35), usato per definire le chiavi (D-38, `df18808`). 2026-12-29 scartato mentre si compilava il dizionario colonne.
- **Rollback (cosa è stato disfatto):** voce nello script di download; sezione del profilo e dataset DCAT; conversione dei valori `ASL` 1–8 (8 righe di `mapping/asl.csv`); chiave di sede (`site_key`) e suoi test; righe del dizionario; `source_columns` delle CQ 1.1, 1.3 e 3.1; dipendenza `openpyxl`; file XLSX e sidecar (`git rm`).
- **Cosa resta:** i commit precedenti e il file nella storia git; i due alias di comune in `mapping/comune_aliases.csv`, nati da questo dataset; D-33 vale ora solo per il CSV di STS11.
- **Cosa si è imparato:** il profilo del 2026-12-28 riportava già `DENOMINAZIONE` compilata in 393 righe su 880, prima delle chiavi. Prima di scegliere un'anagrafica vanno controllate completezza delle colonne che servono alle CQ (nome, comune, tipo), licenza e copertura.
- **Aperto:** copertura delle CQ 1.1, 1.3 e 3.1 con le nuove fonti da verificare; HSP11 e STS11 restano in osservazione.
- **Stato:** presa.

### D-40 · 2026-12-29 · Nome della proprietà per `TIPOLOGIA PARTO`: `deliveryMethod` #riportare-nel-report
- **Decisione (autore):** `deliveryMethod` (etichette «delivery method» e «modalità del parto»), al posto di `deliveryMode` della prima bozza.
- **Riferimento:** NHS Data Dictionary, attributo «Delivery Method», definito come «The method by which a baby is delivered, which is a REGISTRABLE BIRTH»: https://archive.datadictionary.nhs.uk/DD%20Release%20July%202026/attributes/delivery_method.html (archivio al 15/07/2026, © NHS England, letto il 2026-12-29).
- **Perché:** la traduzione «delivery mode» non convinceva l'autore; UKC (risorsa linguistica prevista) non era raggiungibile.
- **Cosa si riusa:** il nome e il riferimento alla definizione. Non i codici NHS (0–9, nazionali inglesi; condizioni d'uso non lette). I valori restano quelli della fonte sarda.
- **Altre fonti guardate:** SNOMED CT (terminology server HL7) ha le singole procedure ma nessun concetto «modalità del parto» tra quelli trovati, e l'Italia non compare nell'elenco dei paesi membri; MeSH D036861 indica il parto assistito, non la modalità; il nome LOINC 57071-3 «Obstetric delivery method» è visto solo su siti di terzi (loinc.org risponde 403).
- **Aperto:** `concept_ref` UKC da compilare quando il servizio torna.
- **Stato:** presa.

---

## 2. Registro d'uso dell'LLM

Base: L0 p.19 (uso ammesso se riconosciuto e documentato) e L0 p.26 (dichiarazione obbligatoria nel report: nome e versione dell'LLM, compiti, verifica indipendente, responsabilità dell'autore). L0 pp.20-24: nessun RDF/TTL, R2RML, mapping Karma, SPARQL, OWL o metriche senza controllo umano; nessun fatto o ID inventato.

**Strumento:** Claude Code, modello Claude Sonnet 5.5 (versione da riverificare e aggiornare se cambia). Dal 2026-12-22: Claude Sonnet 5.6.

**Regola su CQ e modello:** personas, scenari, CQ definitive ed ER sono scritti dall'autore partendo dai dataset (D-18); l'LLM non decide perimetro né CQ finali (L0 pp.20-24). Eventuali suggerimenti dell'LLM su CQ o modello, se ci saranno, vanno registrati nella tabella.

**Regola sul testo:** note, pagine Logseq, README e questo diario sono stati redatti con l'LLM come appunti di lavoro. Il testo del report è scritto dall'autore; ciò che deriva da una bozza dell'LLM va dichiarato.

| Data | Compito svolto con l'LLM | Dove | Come è stato verificato (e da chi) |
|---|---|---|---|
| 2026-11 (varie) | Organizzazione delle pagine Logseq (lezioni, piano, checklist) e risposte brevi alle domande negli appunti L0/L1 | `~/logseq-unitn` (fuori dal repo) | Letto e corretto dall'autore (es. errori su MMG/PLS e codici ASL corretti dopo verifica) |
| 2026-11 | Ricerca fonti (portali dati, ASL sarde, API WordPress), note di lavoro | `KG26_Progetto3_Health_note.md` (fuori dal repo) | Conteggi e URL controllati sulle fonti; incertezze marcate `[?]` |
| 2026-11-29 | Creazione del repository, `README.md`, `.gitignore`, struttura cartelle | repo, commit `eaddd83` | Struttura confrontata con il template del corso |
| 2026-11-29 | Script di download SITUAS (client, `download.py`, `raw_writer.py`) | `src/scripts/` | Eseguiti; conteggio record = conteggio API; Sardegna = 377 comuni |
| 2026-11-29 | Analisi delle variazioni amministrative e verifica della catena AP/RN | `data/raw/istat/situas/` (sola analisi; la tabella sarà in `data/derived/`) | Controllo ad hoc su tutti gli snapshot 2010-2025; da formalizzare nei test |
| 2026-11-29 | Piano di implementazione per tabella di corrispondenza e resolver | `docs/superpowers/plans/` (locale, non versionato) | In attesa di revisione dell'autore |
| 2026-12-22 | Skill `kg-qualita`: design, piano, sintesi delle note Logseq in voci di controllo; revisione con un secondo agente LLM (Claude Opus) | `.claude/skills/kg-qualita/`, commit `af97562`, `d44e51d` | Script: ogni frase citata esiste nelle note e ogni riga `#checklist-progetto` è coperta o esclusa. L'autore ha approvato design e file prima dei commit; le correzioni dopo la revisione LLM sono state approvate senza un secondo controllo automatico |
| 2026-12-22 | Aggiornamento di questo diario (D-27, registro) e di una nota in `KG-L6 KG Tools Part 2` | `Documentation/decision-log.md`, `~/logseq-unitn` | Da verificare dall'autore |
| 2026-12-22 | Personas e scenari: schema vuoto, note di revisione, riferimenti di metodo; poi, su indicazione dell'autore, riscrittura in prima persona, ridistribuzione tra persona e scenario e traduzione in inglese; `purpose.md` tradotto dalla bozza dell'autore con l'aggiunta degli utenti professionali | `Phase 1 - Purpose Definition/` | Contenuto e scelte (luoghi, nomi, esigenze) dell'autore; testi inglesi da verificare dall'autore |
| 2026-12-23 | CQ scritte dall'autore: correzione ortografica e grammaticale (portata invariata), un file per CQ; controllo di qualità di personas, scenari e CQ; ricerca di termini per «guardia medica» (OntoPiA, Schema.org) | `Phase 1 - Purpose Definition/1.2-competency-questions/` | Poi, con l'ok dell'autore: modificate CQ 1.1, 2.1, 4.1, 5.1; aggiunte 2.4 (proposta LLM) e 1.4, 2.5, 2.6, 4.2 (contenuto dell'autore, resa in inglese); refusi nelle personas. Generato `Documentation/traceability.csv` dai file delle CQ. Testi da verificare dall'autore |
| 2026-12-23 | Fase dati: verifica di copertura CQ per CQ su colonne e join, controllo di dati personali e checksum, verifica della riconduzione dei codici comune al 2026; stesura di D-28 | `Documentation/decision-log.md` (nessuna modifica ai dati) | Script di controllo ad hoc eseguiti dall'LLM; decisione dell'autore; testo di D-28 da verificare dall'autore |
| 2026-12-23 | Script SITUAS: selezione di default, limite delle variazioni (data di lancio o `--alla-data`), test senza rete; aggiornamento del manifest | `src/scripts/istat/situas/download.py`, `tests/`, `data/raw/MANIFEST.md` | test senza rete eseguiti (prima falliti, poi passati); esecuzione di default senza modifiche ai grezzi; da rivedere dall'autore |
| 2026-12-23 | SITUAS: ricerca della licenza, generatore di profilo e DCAT, `source_columns` in `traceability.csv` | `src/scripts/istat/situas/`, `data/profile/`, `Metadata/`, `Documentation/` | Test senza rete; Turtle letto con `rdflib`; licenza non trovata (la proposta dell'LLM di dedurla da istat.it è stata respinta dall'autore); testi e scelta delle colonne da rivedere dall'autore |

**Da fare a fine progetto:** completare la tabella con ogni compito svolto con l'LLM (incluso SPARQL, mapping, ontologia, se usato) e la verifica umana indipendente, poi redigere la dichiarazione di p.26 sulla base di questa tabella.
| 2026-12-28 | Sardegna Salute: verifica del cambio di portale, lettura delle pagine con browser headless, riscrittura dello script e dei test, manifest e D-32 | `src/scripts/sardegnasalute/`, `tests/`, `.gitignore`, `Documentation/` | Test senza rete (prima falliti, poi passati); file scaricati e controllati dall'LLM; fonti e perimetro indicati dall'autore; da rivedere dall'autore |
| 2026-12-28 | Vista d'insieme di colonne e chiavi di collegamento tra dataset (generatore e test; diagramma Mermaid tolto su richiesta dell'autore) | `src/scripts/overview/`, `data/profile/overview.md` (locali, non versionati) | Test senza rete (prima falliti); esempi ricontrollati dall'LLM per dati personali; collegamenti dedotti dai nomi delle colonne, non verificati sui valori; da rivedere dall'autore |
| 2026-12-28 | Sardegna Salute: generatore di profilo e DCAT, note sui limiti dei dataset, `source_columns` per le CQ 1.1, 1.3, 2.1, 2.2, 2.4, 2.5, 2.6, 3.1 | `src/scripts/sardegnasalute/describe.py`, `tests/`, `data/profile/`, `Metadata/`, `Documentation/`, `data/raw/MANIFEST.md` | Test senza rete (prima falliti); Turtle letto con `rdflib`; coerenza tra i due file sui parti verificata; scelta delle colonne e note da rivedere dall'autore |
| 2026-12-29 | Chiavi di collegamento: misure sui join, proposta e testo di D-38 | `Documentation/decision-log.md` | Script di controllo ad hoc; alias, comuni degli ospedali e chiavi approvati dall'autore |
| 2026-12-29 | Tabelle di corrispondenza, funzione di aggancio con test, testo della issue #1 | `mapping/`, `src/scripts/keys/`, `tests/test_keys.py`, GitHub | Test sui grezzi versionati (prima falliti); corrispondenze approvate dall'autore; codice da rivedere dall'autore |
| 2026-12-29 | Dizionario colonne: bozza di termini, datatype, etichette, stato e motivo di esclusione; test di completezza | `mapping/column_dictionary.csv`, `tests/test_column_dictionary.py` | Test sui grezzi (prima falliti); `concept_ref` lasciato vuoto; l'autore ha distinto i mesi dal dato nel grafo: stati `usata`, `elaborazione`, `esclusa` e proprietà calcolata `monthsCovered` approvati; restanti termini da approvare |
| 2026-12-29 | Rimozione dell'anagrafica privata da script, test, profilo, DCAT, chiavi, dizionario e traceability; testo di D-39 | `src/`, `tests/`, `mapping/`, `Documentation/`, `Metadata/`, `data/` | Test senza rete (prima falliti); decisione dell'autore; modifiche da rivedere dall'autore |
| 2026-12-29 | Ricerca di riferimenti terminologici per la modalità del parto (ricerche web e lettura di pagine tramite agenti), testo di D-40 e del limite in D-36 | `Documentation/decision-log.md`, `mapping/column_dictionary.csv` | Pagina NHS aperta anche dall'autore, che ha deciso il nome; altri termini del dizionario committati come bozza, ancora da approvare |
