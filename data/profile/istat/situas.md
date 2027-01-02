# Profilo SITUAS

<!-- generato da src.scripts.istat.situas.describe: non modificare a mano -->

Fonte: ISTAT, SITUAS, API pubblica. Perimetro: Sardegna. Metodo: download con `src/scripts/istat/situas/download.py`, filtro lato client.

Licenza: non trovata (nessun riferimento diretto a SITUAS o alla sua API).

## Comuni: codici e denominazioni (SITUAS pfun-61)

Annate: 2010-2026 (17 file). Colonne descritte sul file 2026, 377 righe.

- Una riga per comune; chiave `PRO_COM_T`, controllo `COD_CATASTO`.
- Il KG usa i comuni 2026; le annate precedenti servono alla riconduzione dei codici (D-28).
- Nessuna coordinata né confine: non basta per le distanze tra comuni.

| Colonna | Etichetta della fonte | Non vuoti | Distinti | Esempio |
|---|---|---|---|---|
| `COD_RIP` | Codice Ripartizione geografica | 377/377 | 1 | 5 |
| `COD_REG` | Codice Regione | 377/377 | 1 | 20 |
| `COD_PROV_STORICO` | Codice Provincia (Storico) | 377/377 | 8 | 112 |
| `COD_UTS` | Codice Provincia/Uts | 377/377 | 8 | 312 |
| `PRO_COM_T` | Codice Comune (alfanumerico) | 377/377 | 377 | 112001 |
| `PRO_COM` | Codice Comune (numerico) | 377/377 | 377 | 112001 |
| `COMUNE` | Comune | 377/377 | 377 | Alghero |
| `COMUNE_IT` | Comune (dizione italiana) | 377/377 | 377 | Alghero |
| `DEN_RIP` | Ripartizione geografica | 377/377 | 1 | Isole |
| `DEN_REG` | Regione | 377/377 | 1 | Sardegna |
| `DEN_UTS` | Provincia/Uts | 377/377 | 8 | Sassari |
| `TIPO_UTS` | Tipologia Provincia/Uts | 377/377 | 2 | 3 |
| `CC_REG` | Capoluogo di regione | 377/377 | 2 | 0 |
| `CC_UTS` | Capoluogo di provincia/uts | 377/377 | 2 | 0 |
| `SIGLA_AUTOMOBILISTICA` | Sigla automobilistica | 377/377 | 8 | SS |
| `COD_CATASTO` | Codice catasto | 377/377 | 377 | A192 |
| `COD_COM_FISCALE` | Codice fiscale | 377/377 | 377 | 00249350901 |
| `COM_NUTS1_2024` | Codice NUTS1 2024 | 377/377 | 1 | ITG |
| `COM_NUTS2_2024` | Codice NUTS2 2024 | 377/377 | 1 | ITG2 |
| `COM_NUTS3_2024` | Codice NUTS3 2024 | 377/377 | 5 | ITG2D |

## Comuni: caratteristiche del territorio (SITUAS pfun-73)

Annate: 2026-2026 (1 file). Colonne descritte sul file 2026, 377 righe.

- Una riga per comune; chiave `PRO_COM_T`.
- Il KG usa solo il comune litoraneo (`COM_LIT`).

| Colonna | Etichetta della fonte | Non vuoti | Distinti | Esempio |
|---|---|---|---|---|
| `COD_RIP` | Codice Ripartizione geografica | 377/377 | 1 | 5 |
| `COD_REG` | Codice Regione | 377/377 | 1 | 20 |
| `COD_UTS` | Codice Provincia/Uts | 377/377 | 8 | 312 |
| `COD_PROV_STORICO` | Codice Provincia (Storico) | 377/377 | 8 | 112 |
| `PRO_COM_T` | Codice Comune (alfanumerico) | 377/377 | 377 | 112001 |
| `PRO_COM` | Codice Comune (numerico) | 377/377 | 377 | 112001 |
| `COMUNE` | Comune | 377/377 | 377 | Alghero |
| `SIGLA_AUTOMOBILISTICA` | Sigla automobilistica | 377/377 | 8 | SS |
| `COM_ISO` | Comune isolano | 377/377 | 2 | 0 |
| `COM_LIT` | Comune litoraneo | 377/377 | 2 | 1 |
| `ZONA_ALT` | Zona altimetrica | 377/377 | 4 | 5 |
| `ALT` | Altitudine (Municipio) | 377/377 | 274 | 38 |
| `ZONE_COST_2021` | Zone costiere 2021 | 377/377 | 2 | 1 |
| `DEGURBA_2021` | Degurba 2021 | 377/377 | 3 | 2 |
| `COD_ECO_DIV_2018` | Codice Ecoregioni - Divisioni | 377/377 | 1 | 2 |
| `DEN_ECO_DIV_2018` | Ecoregioni - Divisioni | 377/377 | 1 | Divisione Mediterranea |
| `COD_ECO_PRO_2018` | Codice Ecoregioni - Province | 377/377 | 1 | 2B |
| `DEN_ECO_PRO_2018` | Ecoregioni - Province | 377/377 | 1 | Provincia Tirrenica |
| `COD_ECO_SEZ_2018` | Codice Ecoregioni - Sezioni | 377/377 | 1 | 2B4 |
| `DEN_ECO_SEZ_2018` | Ecoregioni - Sezioni | 377/377 | 1 | Sezione Sarda |
| `COD_ECO_SSEZ_2018` | Codice Ecoregioni - Sottosezioni | 377/377 | 4 | 2B4b |
| `DEN_ECO_SSEZ_2018` | Ecoregioni - Sottosezioni | 377/377 | 4 | Sottosezione Sarda Nord-Occidentale |

## Variazioni amministrative dei comuni dal 1991 (SITUAS pfun-129)

Annate: 2026-2026 (1 file). Colonne descritte sul file 2026, 687 righe.

- Una riga per evento; la riconduzione segue `PRO_COM_T` → `PRO_COM_T_REL` in ordine di data.
- Estratto Sardegna filtrato per sigla delle province (il dataset non ha `COD_REG`).
- Non entra nel grafo (D-28).

| Colonna | Etichetta della fonte | Non vuoti | Distinti | Esempio |
|---|---|---|---|---|
| `ANNO` | Anno evento | 687/687 | 10 | 2026 |
| `DESC_COD_VARIAZIONE` | Tipo variazione | 687/687 | 7 | AP-Cambio appartenenza Provincia |
| `SIGLA_AUTOMOBILISTICA` | Sigla automobilistica | 687/687 | 9 | SS |
| `COD_UTS` | Codice Provincia/Uts | 687/687 | 10 | 090 |
| `PRO_COM_T` | Codice Comune | 687/687 | 609 | 090001 |
| `COMUNE` | Comune | 687/687 | 379 | Aggius |
| `COD_CATASTO` | Codice catasto | 687/687 | 377 | A069 |
| `COD_UTS_REL` | Codice Uts associato | 687/687 | 17 | 113 |
| `SIGLA_AUTOMOBILISTICA_REL` | Sigla automobilistica associata | 687/687 | 9 | OT |
| `PRO_COM_T_REL` | Codice Comune associato | 687/687 | 665 | 113001 |
| `COMUNE_REL` | Comune associato | 687/687 | 377 | Aggius |
| `COD_CATASTO_REL` | Codice catasto associato | 687/687 | 377 | A069 |
| `PROVVEDIMENTO` | Provvedimento e Documento | 687/687 | 14 | L. R. N. 7 del 12/04/2021; B.U.R.A.S. N. |
| `TESTO_PROVVEDIMENTO` | Contenuto del provvedimento | 687/687 | 16 | ISTITUITE LA CITTA' METROPOLITANA DI SAS |
| `DATA_INIZIO_AMMINISTRATIVA` | Data evento | 687/687 | 12 | 2026-01-01T00:00:00Z |
