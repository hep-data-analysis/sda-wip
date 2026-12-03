# Lab 4 · Esercizio A1 v3: un modello, tre modi

Scheda di lavoro del docente. Stato: **bozza, mai eseguita** (analisi statica). File: `course/lab4/ex_A1_v3.ipynb`, soluzione `course/solutions/lab4/ex_A1_v3_solution.ipynb`. Le versioni v1 (template da numpy) e v2 (funzioni parallele analitico/HistFactory) restano separate.

## 1. Idea e scelte

- **Codice lineare**: nessuna funzione che costruisce oggetti. Il modello si legge come sequenza di chiamate RooFit, dal singolo parametro fino al modello completo. Unica funzione: `analyse`, che ripete le chiamate dei calcolatori (non costruisce il modello).
- **Parte 1, modello analitico**: segnale e fondo, regione di controllo, signal strength, due nuisance con vincoli gaussiani e osservabili globali. Fit, workspace, `ModelConfig`, tre calcolatori RooStats.
- **Parte 2, template (dati, non parte dell'esercizio)**: `generateBinned` con `ExpectedData(True)`; si sposta `alpha_shape` a +1/-1 per i template up/down. Alternativa veloce con `RDataFrame.Vary`, citata ma non usata.
- **Parte 3, HistFactory dai template**: nella realtà il modello analitico quasi non esiste, gli esperimenti producono template da simulazione. Si costruisce l'analogo HistFactory del modello 1 e si rifanno passare gli stessi calcolatori.
- **Fit binnato**: opzionale, in fondo (`IntegrateBins`).
- **Poche cose agli studenti**: 9 righe di TODO.

## 2. Corrispondenza analitico / HistFactory

|  | RooFit, analitico | HistFactory, template |
| --- | --- | --- |
| resa del segnale | nu\_s = mu N\_s (1 + 0.1 alpha\_eff) | `NormFactor` mu x `OverallSys` eff |
| forma del fondo | `RooExponential`, pendenza c0 + dc alpha\_shape | `HistoSys` shape (template a alpha = +-1) |
| rate del fondo | nu\_b = kb N\_b; nu\_CR = tau kb N\_b | `NormFactor` kb, stesso nome in SR e CR |
| vincoli | `RooGaussian` + osservabili globali | automatici: alpha\_eff, alpha\_shape |
| dati | eventi | conteggi per bin |

Stessi nomi dei parametri sui due lati: `mu`, `kb`, `alpha_eff`, `alpha_shape`. Numeri: N\_sig = 100, N\_bkg = 2000, tau = 0.25, picco 125 GeV, sigma 3 GeV, m in \[100, 160\], 30 bin.

## 3. Struttura del notebook

| Passo | Contenuto | TODO |
| --- | --- | --- |
| 1.1 | osservabile m, parametri mu, kb, alpha\_eff, alpha\_shape, costanti |  |
| 1.2 | segnale e fondo in SR: `RooFormulaVar` per le rese, `RooGaussian`, `RooExponential`, `RooAddPdf` estesa |  |
| 1.3 | regione di controllo: `RooUniform` estesa con resa tau kb N\_b | `ncr` |
| 1.4 | vincoli gaussiani con osservabili globali | `constr_shape` |
| 1.5 | `RooSimultaneous` (SR, CR) per i vincoli con `RooProdPdf` |  |
| 1.6 | dati generati per canale (`Extended`), dataset con `Index/Import`, `fitTo`, tabella dei parametri, plot |  |
| 1.7 | `RooWorkspace` e `ModelConfig` (pdf, POI, nuisance, osservabili, osservabili globali) |  |
| 1.8a | `ProfileLikelihoodCalculator`: intervallo al 68 % e significatività |  |
| 1.8b | `AsymptoticCalculator`: significatività, due `ModelConfig` con snapshot di mu | calcolatore |
| 1.8c | `HypoTestInverter` con CLs: limite superiore | `SetFixedScan` |
| 2 | template: `generateBinned`, up/down, CR a un bin, istogramma dei dati |  |
| 3 | `Measurement`, canali SR e CR, sample, modificatori; fit; tabella analitico/HF | 6 righe |
| 3.2 | `analyse` sul modello HF e confronto di intervallo, Z0 (due modi), limite |  |
| Opz. | fit binnato del modello analitico con `IntegrateBins`, solo SR, nuisance fissi |  |

## 4. TODO e soluzioni (9 righe)

- `ncr = ROOT.RooFormulaVar('ncr', '@0*%g' % (TAU * N_BKG0), ROOT.RooArgList(kb))`
- `constr_shape = ROOT.RooGaussian('constr_shape', 'constr_shape', nom_shape, alpha_shape, one)`
- `ac = ROOT.RooStats.AsymptoticCalculator(data_ws, mc, mc_b)` (dati, alternativa S+B, null B)
- `inv.SetFixedScan(30, 0.0, 3.0)`
- `s_sig.AddNormFactor('mu', 1, 0, 5)`
- `s_sig.AddOverallSys('eff', 1 - EFF, 1 + EFF)`
- `s_bkg.AddNormFactor('kb', 1, 0.1, 3)`
- `hs = HF.HistoSys('shape'); hs.SetHistoLow(h_bkg_dn); hs.SetHistoHigh(h_bkg_up); s_bkg.AddHistoSys(hs)`
- `s_cr.AddNormFactor('kb', 1, 0.1, 3)`

(Nel notebook le stringhe usano le virgolette doppie.)

## 5. Calcolatori RooStats

| Domanda | Calcolatore | Nota |
| --- | --- | --- |
| quanto vale mu? c'è segnale? | `ProfileLikelihoodCalculator` | intervallo e Z0, come nel Lab 3 |
| c'è segnale (asintotico)? | `AsymptoticCalculator(data, S+B, B)`, `SetOneSided(True)` | richiede gli snapshot mu = 1 e mu = 0 |
| quanto può valere mu? | `HypoTestInverter(AsymptoticCalculator(data, B, S+B))`, `UseCLs(True)` | **ordine degli argomenti invertito** rispetto al precedente |

I dati contengono un segnale: il limite osservato è sopra quello atteso (domanda 3). Con dati di solo fondo servirebbe un secondo dataset.

## 6. Controlli e tolleranze (provvisorie)

- Fit analitico: converge, mu e kb entro 4 sigma dalla verità.
- Intervallo contiene il best fit; Z0 del calcolatore a profilo e di quello asintotico entro 0.5; limite osservato > atteso.
- Template: rese attese entro 1 %, up/down con lo stesso totale, up diverso dal nominale, chi2/NB dei dati sui template < 2.
- HF contro analitico: stesso valore entro 0.5 sigma e stesso errore entro 15 % per mu e kb; estremi dell'intervallo entro 0.1; Z0 entro 0.3; limiti entro 15 %.

## 7. Rischi tecnici da verificare (nulla è stato eseguito)

1. `RooSimultaneous` con `Index/Import` di due dataset sulla stessa osservabile m (la CR usa una pdf piatta in m) e `fitTo` di un `RooProdPdf` con vincoli.
2. `createHistogram` da `RooDataHist` e da `RooDataSet`: numero di bin ereditato da `m.setBins(30)`.
3. Snapshot e `ModelConfig`: `GetWS()` dentro `analyse`, ordine degli argomenti, nomi dei parametri HistFactory uguali a quelli analitici.
4. Interpolazione di `HistoSys` e `OverallSys` contro l'esponenziale esatto: piccole differenze attese, non un errore.
5. Eventi (analitico) contro conteggi (HF): l'errore del fit non binnato è leggermente più piccolo. La cella opzionale mostra il fit binnato con `IntegrateBins`.
6. Cella di plot con `Slice` e `ProjWData`: non essenziale, si può togliere.
7. Durata: due scan CLs di circa un minuto ciascuno. Stima totale dell'esercizio 75-90 minuti, da verificare.

## 8. Confronto fra le tre versioni

|  | v1 | v2 | v3 |
| --- | --- | --- | --- |
| modello analitico | no | sì, nelle funzioni | sì, riga per riga |
| template | numpy | integrali della pdf | `generateBinned` |
| tre fit (non binnato, binnato, HF) | no | sì, a ogni passo | no (binnato opzionale) |
| StatError | sì | sì | no |
| funzioni che costruiscono oggetti | sì | sì | no |
| calcolatori RooStats | PLC, CLs | MINOS, Z0 manuale, CLs | PLC, asintotico, CLs |

## 9. Manca

- Slide e script del docente per la v3 (scaletta: Talk A più corto, un solo A1 in tre parti, live coding su `ncr` e sul vincolo).
- Eseguire il notebook nel Codespace e tarare i controlli.
- Cella opzionale con StatError (template da MC finito), se serve.
- Aggiornare `apply_lab4_edits.py`, `course/README.md`, `topics.md` e `PROJECT_CONTEXT_corso.md` secondo la versione scelta.
- Riferimenti da verificare: CERN-OPEN-2012-016, Barlow-Beeston, Conway, Read.

## 10. Domande agli studenti

1. Per ogni modificatore HistFactory, quale riga della parte 1 gli corrisponde? Dov'è la regione di controllo nei due modelli?
2. Le due significatività della 1.8 sono uguali? Perché sono vicine?
3. Perché il limite osservato è sopra quello atteso? Cosa aspettarsi con dati di solo fondo?
4. Quali differenze tra analitico e HF sono attese? Cosa mostra la cella opzionale?
5. Se il fondo non avesse una forma analitica, cosa si potrebbe ancora fare?
6. Quale ingrediente non si scrive con i modificatori HistFactory se la forma del segnale dipende da delta m al quadrato (A2)?
