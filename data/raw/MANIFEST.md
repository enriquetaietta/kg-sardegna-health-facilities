# Raw data manifest

One entry per source: URL, license, download date, checksum, script that fetches it.
Raw files are not committed; run the download scripts in `src/` to rebuild them.

## istat / situas (anno 2026, `pdata` = 01/01/2026)

Fonte: ISTAT, SITUAS (API pubbliche `situas-servizi.istat.it/publish`). Licenza: **non trovata** (nessun riferimento diretto a SITUAS o alla sua API). Profilo: `data/profile/istat/situas.md`; DCAT: `Metadata/datasets/istat-situas.ttl` (rigenerabili con `python -m src.scripts.istat.situas.describe`).

**Selezione del progetto**: `python -m src.scripts.istat.situas.download`, senza argomenti, scarica per la Sardegna `pfun-61` 2010-2026 e `pfun-129` fino alla data di lancio (`--alla-data gg/mm/aaaa` per fissarla; quelli versionati sono del 29/11/2026). I file presenti non vengono riscaricati.

| File | Contenuto | Record | Versionato | Comando (`python -m src.scripts.istat.situas.download ...`) |
|---|---|---|---|---|
| `catalogue.json` | catalogo dataset SITUAS | 77 | no | `--catalogue` |
| `pfun-61.json` | codici e denominazioni unità territoriali (comuni) | 7896 | no | `--pfun 61 --anno 2026 --nazionale` |
| `pfun-73.json` | Comuni – caratteristiche del territorio | 7896 | no | `--pfun 73 --nazionale` |
| `pfun-74.json` | Comuni – dimensione | 7896 | no | `--pfun 74 --nazionale` |
| `pfun-61.reg20.json` | come sopra, solo Sardegna (`COD_REG == 20`) | 377 | sì | nessun argomento |
| `pfun-73.reg20.json` | idem | 377 | sì | `--pfun 73` (a richiesta, D-34) |
| `pfun-74.reg20.json` | idem | 377 | sì | `--pfun 74` (a richiesta, D-34) |

Percorso: `istat/situas/2026/`. Ogni file ha il sidecar `*.provenance.json` (URL, data scarico, sha256, n. record, filtro applicato). Per i pfun c'è anche `pfun-N.columns.json` (metadati di colonna dall'API, versionato).

### Variazioni amministrative e snapshot storici (riconciliazione territoriale al 2026)

`pfun-129` è nella selezione di default; gli altri si scaricano con `--variazioni` o `--pfun <id>` (tutti scaricati il 2026-11-29, in `istat/situas/2026/`).
I dataset di variazioni non hanno `COD_REG`: l'estratto Sardegna è filtrato per sigla automobilistica delle province sarde (SS NU CA OR OT OG VS CI MD SU), lato evento o `_REL`.

| File | Contenuto | Record Sardegna | Versionato |
|---|---|---|---|
| `pfun-129.reg20.json` | variazioni dei comuni dal 1991 (AP, RN, CS, ES, CE, AQ, CD, AQES, CECS) | 687 | sì |
| `pfun-98.reg20.json` | comuni soppressi (con COD_CATASTO) | 114 | sì |
| `pfun-104.reg20.json` | cambi di denominazione | 43 | sì |
| `pfun-105.reg20.json` | cambi di codice | 932 | sì |
| `pfun-112.reg20.json` / `pfun-113.reg20.json` / `pfun-114.reg20.json` | province soppresse / costituite / cambi denominazione | 14 / 21 / 0 | sì |

Snapshot `pfun-61.reg20.json` per gli anni 2010-2025 (377 comuni ciascuno), in `istat/situas/<anno>/`:
Sono compresi nella selezione di default.

Verifica: il codice catastale dei 377 comuni è identico in tutti gli anni; nessun `PRO_COM_T` 2025 coincide con il 2026 (rinumerazione per la riforma delle province), ma tutti i 377 si risolvono al 2026 seguendo la catena AP/RN del dataset 129.


## sardegnasalute (nuovo portale, senza cartella dell'anno)

Fonte: Sardegna Salute, https://www.sardegnasalute.it/sistema-sanitario-regionale. Sostituisce la vecchia pagina `opendata.html` (D-32).
Profilo: `data/profile/sardegnasalute.md`; DCAT: `Metadata/datasets/sardegnasalute.ttl` (rigenerabili con `python -m src.scripts.sardegnasalute.describe`).
Percorso: `sardegnasalute/<sezione>/<dataset>/`. Comando: `python -m src.scripts.sardegnasalute.download` (tutti) oppure `--dataset <nome> --force`.

| Dataset | File | Record | Licenza | Versionato |
|---|---|---|---|---|
| `strutture-private-accreditate` (det. n. 1176 del 23/09/2026) | `9_463_20260923171504.xlsx` | 883 righe non vuote, intestazioni comprese | non trovata | sì, deroga a D-06 (D-33): contiene titolari e codici fiscali |
| `dati-anagrafici-delle-strutture-sanitarie` (STS11) | CSV, descrizione, nota metodologica (PDF) | 2305 | Creative commons 4.0 (dichiarata; variante non specificata) | sì; il CSV per deroga a D-06 (D-33) |
| `dati-anagrafici-delle-strutture-di-ricovero` (HSP11) | CSV, descrizione, nota metodologica (PDF) | 92 | come sopra | sì |
| `volume-di-parti-per-punto-nascita` | CSV, descrizione, nota metodologica (PDF) | 651 | Creative commons 4.0 (dichiarata; variante non specificata) | sì |
| `volume-di-parti-per-modalita-e-per-punto-nascita` | CSV, descrizione, nota metodologica (PDF) | 1934 | come sopra | sì |

Parti: dati mensili 2021-2026 (al momento dello scarico il 2026 arriva ad agosto). Aggiornamento dei dataset open data: 2026-11-15 (STS11 e HSP11 riscaricati il 2026-12-28: rispetto alla copia del 2026-11-29, aggiornata al 2026-10-15, cambia solo `DATA AGGIORNAMENTO`).

