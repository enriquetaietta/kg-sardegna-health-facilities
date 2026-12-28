# Profilo Sardegna Salute

<!-- generato da src.scripts.sardegnasalute.describe: non modificare a mano -->

Fonte: Regione Autonoma della Sardegna, portale Sardegna Salute. Perimetro: Sardegna. Metodo: download con `src/scripts/sardegnasalute/download.py`.

## Strutture sanitarie e socio-sanitarie private accreditate

`strutture-private-accreditate/9_463_20260923171504.xlsx`: 880 righe. Formato: XLSX. Licenza: non trovata.

- Solo strutture private: le pubbliche non ci sono.
- Più righe per lo stesso `NR. REGISTRO REGIONALE`: una riga non è una struttura.
- `ASL` va da 1 a 8: non sono i codici azienda usati negli open data.
- Comune solo per nome: va ricondotto al codice ISTAT.

| Colonna | Descrizione della fonte | Non vuoti | Distinti | Esempio |
|---|---|---|---|---|
| `ASL` |  | 880/880 | 8 | 1 |
| `NR. REGISTRO REGIONALE` |  | 880/880 | 406 |  |
| `TITOLARE` |  | 880/880 | 278 |  |
| `P.IVA / C.F.` |  | 880/880 | 271 |  |
| `COMUNE` |  | 880/880 | 94 | Sassari |
| `INDIRIZZO` |  | 880/880 | 382 |  |
| `DENOMINAZIONE` |  | 393/880 | 139 |  |
| `ATTIVITA'` |  | 880/880 | 18 | Casa di Cura Degenze |
| `TIPOLOGIA ATTIVITA'` |  | 870/880 | 135 |  |
| `PARAMETRO PROGRAMMAZIONE` |  | 875/880 | 10 | P.L. |
| `VOLUME [PREST./ANNO - P.L. - PAZ/DIE]` |  | 567/880 | 71 |  |
| `ACCESSI/POSTI RENE` |  | 323/880 | 130 |  |
| `C.U. SUAPE` |  | 810/880 | 375 |  |
| `ENTE COMPETENTE` |  | 800/880 | 96 |  |
| `PROVVEDIMENTO` |  | 813/880 | 369 |  |
| `SCADENZA` |  | 877/880 | 298 |  |
| `NOTE PUBBLICAZIONE` |  | 547/880 | 280 |  |

Valori:

- `ASL`: 1, 2, 3, 4, 5, 6, 7, 8
- `ATTIVITA'`: Ambulatoriale - Ambulatorio, Ambulatoriale - Ambulatorio Chirurgico Avanzato, Ambulatoriale - Centro Dialisi, Ambulatoriale - Diagnostica di Laboratorio, Ambulatoriale - Diagnostica per Immagini, Ambulatoriale - Fisiochinesiterapia, Ambulatoriale - PMA, Ambulatoriale - Studio Professionale Medico, CURE AIDS/HIV L.135/1990, Casa di Cura Degenze, Centro Hospice, Centro Termale, Cure Domiciliari, Residenza Sanitaria Assistita (RSA), Residenza Sanitaria Assistita (RSA) e Centro Diurno, Riabilitazione Territoriale, Salute Mentale, Trattamento delle Dipendenze Patologiche
- `PARAMETRO PROGRAMMAZIONE`: P.L., accessi, cicli, cicli / prestazioni, p.l., paz./die, paz/die, posti, prest., tratt./anno

## Anagrafica delle strutture sanitarie (STS11)

`dati-anagrafici-delle-strutture-sanitarie/STS11_Anagrafica_Strutture_Sanitarie.csv`: 2305 righe. Formato: CSV, separatore `;`. Codifica: cp1252. Licenza: Creative commons 4.0 (come dichiarato sulla pagina; variante non specificata).

- Senza comune, indirizzo e tipo di struttura.
- `CODICE STS11` si ripete tra aziende: la chiave è `CODICE AZIENDA` + `CODICE STS11` (D-35).
- In osservazione, non usato come anagrafica (D-35).

| Colonna | Descrizione della fonte | Non vuoti | Distinti | Esempio |
|---|---|---|---|---|
| `CODICE AZIENDA` | Il codice dell'azienda sanitaria di riferimento | 2305/2305 | 20 | 201 |
| `CODICE STS11` | Il codice STS11 si riferisce alle anagrafiche delle strutture di assistenza territoriale; ed e' univoco | 2305/2305 | 1053 | 020999 |
| `DENOMINAZIONE STRUTTURA` | Descrizione della struttura erogatrice | 2305/2305 | 1544 |  |
| `DATA INIZIO VALIDITA'` | Data inizio validita' del record | 2305/2305 | 360 | 2017-01-01 |
| `DATA FINE VALIDITA'` | Data fine validita' del record | 2305/2305 | 115 | 2021-12-31 |
| `RAPPORTO CON IL SSN` |  | 2305/2305 | 2 | Privata |
| `DATA AGGIORNAMENTO` | Rappresenta la data di aggiornamento del dataset | 2305/2305 | 1 | 2026-11-15 |

Valori:

- `CODICE AZIENDA`: 101, 102, 103, 104, 105, 106, 107, 108, 201, 301, 302, 303, 304, 305, 306, 307, 308, 904, 905, 906
- `RAPPORTO CON IL SSN`: Privata, Pubblica

## Anagrafica delle strutture di ricovero (HSP11)

`dati-anagrafici-delle-strutture-di-ricovero/HSP11_Anagrafica_Strutture_Ricovero.csv`: 92 righe. Formato: CSV, separatore `;`. Codifica: utf-8. Licenza: Creative commons 4.0 (come dichiarato sulla pagina; variante non specificata).

- Senza comune e indirizzo.
- Il flag `PUNTO NASCITA` non descrive l'attività effettiva (D-37).
- In osservazione, non usato come anagrafica (D-35).

| Colonna | Descrizione della fonte | Non vuoti | Distinti | Esempio |
|---|---|---|---|---|
| `CODICE AZIENDA` | Il codice dell'azienda sanitaria di riferimento | 92/92 | 20 | 108 |
| `CODICE HSP11` | Il codice HSP11 si riferisce alle anagrafiche dei presidi di assistenza territoriale; ed e' univoco | 92/92 | 48 | 200040 |
| `SUBCODICE HSP11` | Il sub codice HSP11 si riferisce al sotto codice che distingue il presidio | 92/92 | 4 | 00 |
| `DENOMINAZIONE PRESIDIO` | Descrizione del presidio erogatore | 92/92 | 53 |  |
| `TIPO PRESIDIO` | Tipologia della presidio erogatrice | 92/92 | 4 | Case di Cura Accreditate |
| `PRONTO SOCCORSO` | Indica se il presidio ha un pronto soccorso | 92/92 | 2 | NO |
| `PUNTO NASCITA` | Indica se il presidio ha un punto nascita | 92/92 | 2 | SI |
| `DATA INIZIO VALIDITA'` | Data inizio validita' del record | 92/92 | 8 | 1900-01-01 |
| `DATA FINE VALIDITA'` | Data fine validita' del record | 92/92 | 11 | 2021-12-31 |
| `DATA AGGIORNAMENTO` | Rappresenta la data di aggiornamento del dataset | 92/92 | 1 | 2026-11-15 |

Valori:

- `CODICE AZIENDA`: 101, 102, 103, 104, 105, 106, 107, 108, 301, 302, 303, 304, 305, 306, 307, 308, 903, 904, 905, 906
- `SUBCODICE HSP11`: 00, 01, 02, 03
- `TIPO PRESIDIO`: Aziende Ospedaliere, Case di Cura Accreditate, Istituti a Carattere Scientifico, Ospedali a gestione diretta
- `PRONTO SOCCORSO`: NO, SI
- `PUNTO NASCITA`: NO, SI
- `DATA INIZIO VALIDITA'`: 1900-01-01, 2000-01-01, 2015-07-01, 2015-12-28, 2016-01-01, 2019-07-01, 2022-01-01, 2026-01-01
- `DATA FINE VALIDITA'`: 2010-10-08, 2011-01-31, 2012-01-01, 2012-06-30, 2012-12-31, 2015-06-30, 2015-12-31, 2021-12-31, 2022-03-31, 2025-12-31, 2100-01-01

## Volume di parti per punto nascita (CEDAP)

`volume-di-parti-per-punto-nascita/CEDAP_Volume_Parti_Per_Punto_Nascita.csv`: 651 righe. Formato: CSV, separatore `;`. Codifica: utf-8. Licenza: Creative commons 4.0 (come dichiarato sulla pagina; variante non specificata).

- Dati mensili; l'anno in corso è parziale (D-36).
- Il punto nascita è identificato solo dal nome, senza codice struttura né comune.

| Colonna | Descrizione della fonte | Non vuoti | Distinti | Esempio |
|---|---|---|---|---|
| `CODICE AZIENDA SANITARIA` | Codice che identifica univocamente l'Azienda sanitaria di riferimento | 651/651 | 19 | 303 |
| `AZIENDA SANITARIA` | Denominazione dell'Azienda sanitaria di riferimento | 651/651 | 11 | ASL3 di Nuoro |
| `ANNO` | Anno di riferimento a cui si riferisce il dato | 651/651 | 6 | 2025 |
| `MESE` | Mese di riferimento a cui si riferisce il dato | 651/651 | 12 | 01 |
| `PUNTO DI NASCITA` | Descrizione del punto nascita | 651/651 | 11 | P.O. SAN FRANCESCO - NUORO |
| `VOLUME DEI PARTI` | Numero di parti per punto nascita | 651/651 | 142 | 63 |
| `DATA AGGIORNAMENTO` | Rappresenta la data di aggiornamento del dataset | 651/651 | 1 | 2026-11-15 |

Valori:

- `CODICE AZIENDA SANITARIA`: 101, 102, 103, 104, 105, 106, 107, 108, 301, 302, 303, 304, 305, 306, 307, 308, 904, 905, 906
- `AZIENDA SANITARIA`: AOU Cagliari, AOU Sassari, ARNAS G. Brotzu, ASL1 di Sassari, ASL2 della Gallura, ASL3 di Nuoro, ASL4 dell Ogliastra, ASL5 di Oristano, ASL6 del Medio Campidano, ASL7 del Sulcis-Iglesiente, ASL8 di Cagliari
- `ANNO`: 2021, 2022, 2023, 2024, 2025, 2026
- `MESE`: 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12
- `PUNTO DI NASCITA`: AZIENDA OSPEDALIERA G.BROTZU - P. O. SAN MICHELE, AZIENDA OSPEDALIERO UNIVERSITARIA CAGLIARI - POLICLINICO MONSERRATO, AZIENDA OSPEDALIERO UNIVERSITARIA SASSARI - CLINICHE, OSPEDALE CIVILE - ALGHERO, P.O. CTO - IGLESIAS, P.O. GIOVANNI PAOLO II - OLBIA, P.O. N.S. DI BONARIA - SAN GAVINO, P.O. NOSTRA SIGNORA DELLA MERCEDE - LANUSEI, P.O. SAN FRANCESCO - NUORO, P.O. SAN MARTINO - ORISTANO, P.O. SS. TRINITA'

## Volume di parti per modalità e punto nascita (CEDAP)

`volume-di-parti-per-modalita-e-per-punto-nascita/CEDAP_Volume_Parti_Per_Punto_Nascita_E_Modalita.csv`: 1934 righe. Formato: CSV, separatore `;`. Codifica: utf-8. Licenza: Creative commons 4.0 (come dichiarato sulla pagina; variante non specificata).

- Dati mensili per modalità; i totali coincidono con il volume di parti per punto nascita.
- La descrizione della fonte parla di parto spontaneo o indotto; i valori di `TIPOLOGIA PARTO` sono le modalità in tabella.

| Colonna | Descrizione della fonte | Non vuoti | Distinti | Esempio |
|---|---|---|---|---|
| `CODICE AZIENDA SANITARIA` | Codice che identifica univocamente l'Azienda sanitaria di riferimento | 1934/1934 | 19 | 307 |
| `AZIENDA SANITARIA` | Denominazione dell'Azienda sanitaria di riferimento | 1934/1934 | 11 | ASL7 del Sulcis-Iglesiente |
| `ANNO` | Anno di riferimento a cui si riferisce il dato | 1934/1934 | 6 | 2024 |
| `MESE` | Mese di riferimento a cui si riferisce il dato | 1934/1934 | 12 | 02 |
| `PUNTO DI NASCITA` | Descrizione del punto nascita | 1934/1934 | 11 | P.O. CTO - IGLESIAS |
| `TIPOLOGIA PARTO` | Tipologia di parto spontaneo o indotto | 1926/1934 | 5 | CON USO DI VENTOSA |
| `NUMERO PARTI` | Numerosità di parti in funzione della tipologia | 1934/1934 | 92 | 1 |
| `DATA AGGIORNAMENTO` | Rappresenta la data di aggiornamento del dataset | 1934/1934 | 1 | 2026-11-15 |

Valori:

- `CODICE AZIENDA SANITARIA`: 101, 102, 103, 104, 105, 106, 107, 108, 301, 302, 303, 304, 305, 306, 307, 308, 904, 905, 906
- `AZIENDA SANITARIA`: AOU Cagliari, AOU Sassari, ARNAS G. Brotzu, ASL1 di Sassari, ASL2 della Gallura, ASL3 di Nuoro, ASL4 dell Ogliastra, ASL5 di Oristano, ASL6 del Medio Campidano, ASL7 del Sulcis-Iglesiente, ASL8 di Cagliari
- `ANNO`: 2021, 2022, 2023, 2024, 2025, 2026
- `MESE`: 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12
- `PUNTO DI NASCITA`: AZIENDA OSPEDALIERA G.BROTZU - P. O. SAN MICHELE, AZIENDA OSPEDALIERO UNIVERSITARIA CAGLIARI - POLICLINICO MONSERRATO, AZIENDA OSPEDALIERO UNIVERSITARIA SASSARI - CLINICHE, OSPEDALE CIVILE - ALGHERO, P.O. CTO - IGLESIAS, P.O. GIOVANNI PAOLO II - OLBIA, P.O. N.S. DI BONARIA - SAN GAVINO, P.O. NOSTRA SIGNORA DELLA MERCEDE - LANUSEI, P.O. SAN FRANCESCO - NUORO, P.O. SAN MARTINO - ORISTANO, P.O. SS. TRINITA'
- `TIPOLOGIA PARTO`: ALTRO MODO, CESAREO, CON USO DI FORCIPE, CON USO DI VENTOSA, SPONTANEO
