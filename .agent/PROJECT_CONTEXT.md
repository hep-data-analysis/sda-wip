# PROJECT CONTEXT: Statistical Data Analysis for Nuclear and Subnuclear Physics (UNIBO)

- **Docente:** Gabriele Sirri | **Formato:** 1 CFU, 4 lab da 4h, ogni 2 settimane, in inglese. Lab 4: 9:15–13:00, ultimi 10 min questionario.
- **Setup studenti:** Portatile (conda, WSL, Windows, Codespaces, Binder).
- **Stack tecnico (standard PHYSTATS/HEP):** RooFit, RooStats, HistFactory, RDataFrame, ROOT Moderno (v6.40). TMVA ammesso (o altro ML se tradotto in efficienza, background rejection, purity).
- **Lingua:** Tutto il materiale pubblico e gli script del docente in **inglese**. Ammesse note in italiano (`IT:`) per sezione negli script privati. Risposte in chat in italiano.

## Regole Operative per l'Assistente
- Lavorare solo sui file indicati dal docente; non rileggere l'intero repo (se manca qualcosa, chiedere).
- **Mai eseguire codice né installare librerie** (ROOT, RooFit), salvo autorizzazione esplicita del docente per un compito preciso (concessa a dicembre 2026 per eseguire le soluzioni dei Lab 3–4, le figure e il rendering Marp). Altrimenti solo analisi statica (sintassi, pyflakes ammessi).
- Iterazione: mostrare solo diff/blocchi modificati con indicazione di dove vanno. File intero solo su comando esplicito ("dammi il file intero" / "applica le modifiche"). Consegnare solo i file modificati. Se il docente lo chiede, si salta la fase di diff e si va diretti al push.
- **Git:** l'agente lavora su un ramo (es. `lab4-revision`), fa commit e push su `hep-data-analysis/sda-wip`; il merge su `main` lo fa il docente. Mai push su `main`.
- **Cartella di lavoro dell'agente:** `.agent/` nella root del repo (questo file e `TODO.md`). Esclusa da `copy-sda.cmd`. Aggiornare i due file a fine sessione, mostrando le differenze. Commit separati da quelli di contenuto del corso. Il push lo fa il docente da VS Code (in WSL mancano le credenziali GitHub).

## Regole di Stile e Formattazione
- **Tono:** Sobrio, schematico, non enfatico, naturale (non deve sembrare scritto da un'IA). Niente titoli ad effetto o "from X to Y".
- **ROOT Moderno (approccio implicito):** Promuovere l'abbandono delle vecchie classi ROOT (`TTree::Draw`, `TH1F` manuale, puntatori raw `new`) senza mai criticarle apertamente: usare direttamente `RDataFrame`, `RVec`, `RHist` (dove applicabile) e C++ moderno (`auto`, `{...}`) come standard naturale negli esempi e nelle slide.
- **File pubblici:** Zero frasi di servizio (es. "to add", "replace when you have"). Usare segnaposto invisibili `<!-- FIGURE: percorso -->` e tracciare altrove i "non fatto".
- **Link:** Interni al repo sempre relativi. Esterni non verificati via web: elencarli in risposta per verifica del docente.
- **Figure:** ROOT + RooPlot, stile RooFit default (blu = curva principale, rosso tratteggiato = secondo elemento, legenda `"data"`, asse y default). Lettura `.dat` con `RooDataSet.read(...)`. Script (`make_*.py`) accanto alle figure in `course/slides/img/`, lanciati da quella cartella con percorsi relativi ad essa.
- **Slide (Marp):** Frasi in inglese corte e chiare, passaggi semplici. Niente tagli drastici per accorciare i talk. Niente file di slide separati o backup che non si mostrano: le slide saltabili stanno nel file principale con `<!-- _header: "Statistical Data Analysis — Lab 4 · optional: can be skipped" -->`.
- **Formule:** inline `$...$`, display `$$...$$` (mai `\(...\)`, `\[...\]`). Grafia britannica (*normalisation*, *standardised*).
- **Key Takeaways:** dopo ogni hands-on, due blocchi: **Statistics** e strumenti (RooFit / RooStats / HistFactory).
- **Notebook:** lineari, nessuna funzione che costruisce oggetti (unica eccezione: `check`). TODO che indicano classe e argomenti ma **non** contengono la riga di soluzione; check `PASS/FAIL` subito dopo ogni TODO; celle di plot già pronte. Nei `RooFormulaVar` poche costanti con nome e f-string (`f"{N_S}*@0*@1"`), come nelle slide.
- **Terminologia:** Definire "yield" alla slide 7 del Lab 1 (`expected number of events (yield) -> rate`), poi usare con parsimonia.

## Convenzioni Notazionali e Strutturali
- **Simboli:** Lettere romane = osservabili/dati ($x, n, m$), global observable ($b_0$, $a_\epsilon$) e costanti fissate. Lettere greche = parametri, liberi o vincolati ($\mu, \sigma, \theta, \epsilon, \lambda$). Cappello ($\hat{\theta}$) = stima. Yield attesi, funzioni dei parametri: $\nu_s, \nu_b$; yield nominali, costanti: $N_s, N_b$ (codice `N_S`, `N_B`). Eccezione: $\tau$ (rapporto CR/SR, costante) resta greca, come nell'on/off del Lab 2. Vincolo: $\text{Gauss}(a\,|\,\theta,\sigma)$.
- **Definizioni:**
  - *Canale:* sottoinsieme dati da selezione (es. "$B^0$ candidates"), non esperimento né decay channel.
  - *Componente:* parte del modello per processo fisico (somma in `RooAddPdf`; in HistFactory = *sample*).
  - *Sistematiche: due modi distinti di entrare nella likelihood* (tenerli sempre separati, nelle slide, nei notebook e nelle soluzioni):
    a) **Misura ausiliaria** (control region, on/off, sideband): i dati li abbiamo e li controlliamo; si aggiungono alla likelihood come **canale** (es. $\text{Pois}(n_{\rm off}\,|\,\tau b)$), con un parametro condiviso con la signal region.
    b) **Vincolo esterno** (risultato di un articolo, di un altro gruppo, del PDG): la misura ausiliaria non l'abbiamo e non possiamo ripeterla. Il valore pubblicato è un **proxy** di quella misura: è un **global observable** ($b_0$, $a_\epsilon$), costante nel fit e rigenerato nei toy, e si aggiunge alla likelihood un termine di vincolo (Gauss, log-normale, Gamma) che dà un'interpretazione frequentista a una misura che non abbiamo. Non dire che il global observable è "il risultato di una misura ausiliaria" nostra.
    Il vincolo b) approssima la likelihood che a) darebbe se avessimo i dati (Lab 3, Exercise A: con pochi eventi nella CR la gaussiana sovrastima la significatività).
- **Fit & RooFit:** Fit esteso (shape + rate) usa $\nu_s, \nu_b$; shape-only usa frazioni (1 parametro in meno). `RooAddPdf` con $N$ coeff per $N$ pdf = esteso; con $N-1$ = frazioni. Osservabile ha un *range* (definisce il modello); parametro ha *valore iniziale e limiti* (guida il minimizzatore).
- **Percorsi relativi alla root del repo:**
  - Da `course/labN/`: `../../`
  - Da `course/solutions/labN/`: `../../../`
  - Da `course/slides/`: `../../` (soluzioni in `../solutions/`)
- **Gallery:** Un markdown per caso (`gallery/<caso>.md`), dati in `gallery/data/` + `gallery/data/DATA.md` (contenuto/licenza), figure e script (`make_lhcb_figure.py`, lanciato da lì) in `gallery/img/`.

## Valutazione e Consegne
- **Esito:** Nessun voto, solo "lavoro svolto" (accesso allo scritto) o "non ancora consegnato".
- **Regola:** Lab 1–3: 2 notebook su 3 (A, B, C); **Lab 4: solo `exercise.ipynb` (Parts A, B, C)**. Tutto ciò che è marcato *optional* non è richiesto. Formato libero (notebook, script, macro C++) su Virtuale, nessuna scadenza rigida. Seed toy = `MATRICOLA`.
- **Soluzioni:** Nel ramo `solutions` (`course/solutions/labN/`), viste a inizio lab successivo (5 min recap + 15 min soluzioni), poi pubblicate. Per il Lab 4 pubblicate dopo il lab.
- **Vincolo:** Un "progetto" era stato valutato e scartato (mai reso pubblico): **non nominarlo mai**.

## Struttura e Programma dei Lab
1. **File per Lab:** Slide Marp (`course/slides/labN.md`), notebook con `TODO` e check `PASS/FAIL` (`course/labN/`), soluzioni (`course/solutions/labN/`), script docente (`course/speaker-scripts/labN-speaker-script-private.md`), file comune `how-to-use-and-pronunciation-private.md`.
2. **Scaletta:** Apertura (recap a coppie + soluzioni lab precedente) $\rightarrow$ 3 Talk time-boxed $\rightarrow$ Live coding 5 min prima degli hands-on (primo passo esercizio, nello script docente, non in schedula) $\rightarrow$ Post hands-on: slide "Key Takeaways" $\rightarrow$ chiusura. Backup in `labN_backup.md` (Lab 1–3) o `course/optional`.
3. **Contenuti:**
   - *Lab 1:* Modello e fit (RooFit, binned/unbinned, esteso, range).
   - *Lab 2:* Errori e validazione (MINUIT, HESSE/MINOS, profilo, on/off, toy MC, pull).
   - *Lab 3:* Sistematiche e inferenza (vincoli, `ModelConfig`, RooStats, covarianze; citazione serializzazione `RooWorkspace` in HS3 JSON).
   - *Lab 4:* vedi sezione dedicata.

## Lab 4: Impianto Corrente (revisione dicembre 2026, ramo `lab4-revision`)
- **File:** `course/slides/lab4.md` (34 slide; saltabili 17, 30, 31), `course/slides/img/make_lab4_figures.py` (3 figure nelle slide 8, 18, 26: `lab4_sr_model.png`, `lab4_cls_scan.png`, `lab4_modifiers.png`), `course/lab4/exercise.ipynb` + `course/solutions/lab4/exercise_solution.ipynb` (tenuti allineati cella per cella, modificati insieme), opzionali `optional_oscillations.ipynb` e `optional_cms_h4l.ipynb` con soluzioni, script `lab4-speaker-script-private.md`. Le bozze (`course/_DRAFT_/`) sono state confrontate ed eliminate (dicembre 2026).
- **Idea:** un modello scritto **due** volte. Non "tre modi": i template sono un passaggio intermedio (input di HistFactory; nella realtà vengono dalla simulazione).
- **Orario:** 9:15 recap + soluzioni Lab 3 · 9:35 Talk A + live coding · 10:00 Hands-on A (35') · 10:35 pausa · 10:45 Talk B (10') + Hands-on B (15') · 11:10 Talk C + live coding · 11:35 Hands-on C (1) 30' · 12:05 pausa · 12:15 Hands-on C (2) 25' · 12:40 slide finali · 12:50 questionario.
- **Part A (analitico, RooFit):** esempio giocattolo tipo Higgs. SR: Gauss(125, 3) + esponenziale con pendenza $\lambda$; $\nu_s=\mu\,\epsilon\,N_s$, $\nu_b=k_b N_b$ con `N_S, N_B, TAU = 100.0, 2000.0, 0.25`. CR = **canale** (on/off del Lab 2), `RooUniform` + `RooAddPdf` con un yield, $\nu_{\rm CR}=\tau k_b N_b$, stesso `kb`. Nuisance **fisici**: `eps` ($a_\epsilon=1\pm0.10$), `slope` ($a_\lambda=-0.030\pm0.005$), global observable `glob_eps`, `glob_slope` (proxy di misure ausiliarie non fatte, da risultati esterni). Struttura: `RooSimultaneous` **in cima**, vincoli moltiplicati una volta nel canale SR (`model_sr_c = RooProdPdf(model_sr, constr_eps, constr_slope)`), come in HistFactory. Slide 11: ruoli `ModelConfig`; slide 13: cosa guardare dopo il fit ($\hat\epsilon=1.00\pm0.10$ = vincolo, perché i dati vedono solo $\mu\epsilon$; $\lambda$ misurato dai dati meglio del vincolo; pull $(\hat\theta-a)/\sigma$).
- **Part B:** cella RooStats già scritta: `ProfileLikelihoodCalculator` (intervallo 68 %, $Z_0$ con `SetNullParameters(mc_b.GetSnapshot())`), `AsymptoticCalculator(data, mc, mc_b)` con `SetOneSidedDiscovery(True)` ($q_0$), `HypoTestInverter(AsymptoticCalculator(data, mc_b, mc))` con `SetOneSided(True)` ($q_\mu$), `UseCLs`, `SetFixedScan(30, 0.0, 3.0)`; snapshot $\mu=1$/$\mu=0$. Studenti: eseguono e rispondono a 4 domande.
- **Part C:** standardizzazione $\epsilon=\epsilon_0(1+\delta_\epsilon\alpha_{\rm eff})$, $\lambda=\lambda_0+\sigma_\lambda\alpha_{\rm shape}$ e inversa $\alpha=(\hat\theta-\theta_0)/\sigma$ (= pull); non è la diagonalizzazione. Talk C dal generale al particolare: likelihood binnata (slide 23), modifier del nostro modello (24), standardizzazione (25), template up/down con la figura `OverallSys`/`HistoSys` (26: variazione continua → tre template, HistFactory interpola). Template con `generateBinned(ExpectedData)` a $\alpha=0,\pm1$; HistFactory: `NormFactor` `mu`, `kb` (stesso nome in SR e CR), `OverallSys` `eff` (0.90, 1.10), `HistoSys` `shape` (`HistoSys()` + `SetName`). Confronto C.4–C.5; slide "Same likelihood?" (28) all'inizio della seconda metà di Hands-on C.
- **Nomi:** `mu`, `kb` identici nei due modelli; `eps`/`slope` (RooFit) ↔ `alpha_eff`/`alpha_shape` (HistFactory) tramite conversione.
- **Opzionali (non richiesti):** fit binnato con `IntegrateBins`; domande su `StatError` (`SetStatErrorConfig(0.0, "Poisson")`, soglia 0.05, Barlow–Beeston); notebook oscillazioni (`RooHistFunc`, `RooWrapperPdf`, `RooFormulaVar`) e CMS $H\to4\ell$.
- **Messaggio ricorrente:** RooFit/RooStats/HistFactory sono i motori dei framework statistici LHC (CMS Combine, HistFitter, TRExFitter; pyhf/HEPData; HS3), per questo sviluppati e testati di continuo (slide 16, 21, 29, 32 e script).
- **Slide finali:** calcolatori RooStats ("you have the model, now explore it"; credible ≠ confidence), "Beyond this course" (LEE, Feldman–Cousins, unfolding, combinazioni, MVA, GoF, sPlot, ABCD, eventi pesati), PDG cap. 40 *Statistics* (ed. 2026, F. Takahashi et al., IJMPA 41 (2026) 2630011).
- **Riferimenti:** CERN-OPEN-2012-016; `pyhf` v0.7.6; `root-project/ROOTAdvancedCourse` (`05-roofit.ipynb`); Barlow–Beeston, CPC 77 (1993) 219; Conway arXiv:1103.0354; Read, J. Phys. G 28 (2002) 2693; Cowan et al. arXiv:1007.1727. Citazioni OPERA rimosse.
- **Verifiche:** soluzione eseguita con ROOT 6.40.04 (seed 12345, 777, 2024: 36/36 PASS). Non eseguiti: `exercise.ipynb` con i TODO riempiti, notebook opzionali. Vedi `.agent/TODO.md`.

## Fatti Tecnici Verificati (ROOT 6.40)
- **HS3 Serialization:** `tool = ROOT.RooJSONFactoryWSTool(ws); tool.exportJSON("workspace.json")` (evitare commenti ironici sul nome classe nelle slide pubbliche).
- **RooMCStudy:** Non ha `pullDist`. Colonne di `fitParDataSet()`: `nsig`, `nsigerr`, `nsigpull` (`Print("v")` le elenca). Fit falliti = `toy - righe`. Non passare `Save`/`PrintLevel` in `FitOptions` (avvisi duplicati). `Silence()` + `RooMsgService.instance().getStream(0).minLevel = WARNING` sopprimono output avanzamento. Genera con valori correnti dei parametri, single-process. Stesso seed = stessi toy; `SetSeed(0)` = seed diverso ogni run.
- **RooProfileLL:** `prof.getVal()` è già relativo al minimo: usare `prof_min = prof.getVal()` al minimo (non `nll_min`).
- **RooAddPdf & C++:** Accetta liste Python (`[sig, bkg], [nsig, nbkg]`); in C++ usare `{...}` e `auto` per i puntatori; ultimo argomento intero `0` in `RooRealVar` è ambiguo (scrivere `0.`).
- **I/O:** `RooDataSet.read(file, RooArgList(x))` scarta eventi fuori range (LHCb: 165 eventi).
- **Jupyter:** `%jsroot on` va su riga isolata (commenti sulla stessa riga rompono la magic).
- **Marp:** `---` con spazi finali è valido; contare slide con regola Marp. Nelle tabelle `|` spezza la colonna: usare `\lvert \rvert` o `\vert` nelle formule.
- **Ambiente:** `environment.yml` fissa `root=6.40` (Python non fissato).
- **ROOT 6.40, insidie (Lab 4):** `RooProdPdf(RooSimultaneous, vincoli)` rompe il backend di default (osservabile `_SR_m` flottante): `RooSimultaneous` in cima. $Z_0$ asintotico: `SetOneSidedDiscovery(True)` (`SetOneSided` dà $Z_0=0$). `SetNullParameters` con un `RooRealVar` senza range dà $Z_0=\infty$: usare `mc_b.GetSnapshot()`. HistFactory: `Measurement.SetExportOnly` rimosso; `HistoSys("nome")` non esiste più (`HistoSys()` + `SetName`).
- **Rendering Marp da WSL:** Marp CLI in WSL non trova Chrome; si usa `marp --html` e poi `chrome.exe --headless --print-to-pdf` (o `--screenshot` per slide `#N`) di Windows, con file sotto `C:`. Classe `section.tight` (22px) nel front matter di `lab4.md` per le slide dense.

## Numeri di Riferimento (ROOT 6.40, da ricontrollare)
- **LHCb (Lab 1 C):** $\nu_s = 33.4 \pm 7.9$ (HESSE), MINOS $-7.5 / +8.3$.
- **On/Off (17, 40, $\tau = 10.53$):** $\hat{b} = 3.80 \pm 0.60$, $\hat{s} = 13.2$, profilo $[9.4; 17.6]$.
- **Toy (1000 per caso):** $\nu_s = 33 \rightarrow$ pull mean $-0.02$, RMS $1.07$, copertura $0.69$; $\nu_s = 5 \rightarrow$ mean $+0.45$, RMS $0.80$, 3 fit falliti.
- **CMS $H\to4\ell$ (optional_cms_h4l, da verificare):** $\hat\mu\approx0.98$, $\hat k_{ZZ}\approx0.90$, $Z\approx3.5$, intervallo $[0.62, 1.43]$; senza CR $\hat\mu\approx0.92$, $Z\approx3.3$. SR 37 bin (102 eventi), CR 1 bin (176 eventi).
- **Lab 4 exercise (seed 12345, analitico | HistFactory):** $\hat\mu$ 0.629 ± 0.231 | 0.634 ± 0.232; intervallo [0.40, 0.87] | [0.41, 0.88]; $Z_0$ 2.92 | 2.96; limite osservato 1.04 | 1.06, atteso 0.44 | 0.44; $\hat k_b$ 0.986 ± 0.022.
- **Lab 3 (eseguito, ROOT 6.40.04):** A: $Z_0$ 4.57 (Poisson) / 4.62 (Gauss), CR povera 3.06 / 3.54. B: intervallo 68 % [9.35, 17.71], $Z$ = 4.62, $Z_A$ = 4.95. C: $\rho=0, 0.5, 1$: larghezza 1.07, 1.22, 1.36; $Z_0$ 2.20, 1.91, 1.71.

## Struttura File, Cartelle e Infrastruttura
- **Utilità locale:** `copy-sda.cmd` copia via `robocopy /MIR` (escludendo `.git` e `_agent`) i file dallo sviluppo alle cartelle pubbliche; non fa parte del corso.
- **Licenze e Dati:** Codice sotto `EUPL-1.2` (`LICENSE`); dataset in `gallery/data/` con licenza originale documentata in `gallery/data/DATA.md`.
- **Divisione:** `course/...` (lezioni ed esempi dei Lab) vs `gallery/` (casi di autoapprendimento ispirati a plot reali; vecchie macro in `gallery/solutions/`, da convertire anche in `.ipynb`).
- **Accesso studenti:** Binder (`docs/root_on_binder.md`), badge Codespaces e SWAN, più QR code (`course/slides/img/qr-course.png` in `kickoff.md`) puntano tutti al repo pubblico.
- **Repository del corso:** `hep-data-analysis/sda-wip` (privato, completo; l'agente ha accesso in push) vs `gabriele-sirri/statistical-data-analysis` (pubblico studenti, senza `solutions`, aggiornato il giorno prima del lab).
- **Referenze ufficiali ROOT Moderno (da citare nelle risorse):** `root-project/ROOTAdvancedCourse` (UHI, RooFit, RNTuple, RDataFrame, ROOT $\ge$ 6.38); `root-project/root-cpp-course` (C++ moderno compilato con ROOT, RDataFrame, TTree/RNTuple, RooFit in C++).
- **Feedback Lab 1 (15 risposte):** ROOT noto a 8/15; RDataFrame ignoto a 10/15; WSL usato da 8/15; 6 problemi installazione; hands-on corto per 7; richiesto live coding nei passi difficili e più supporto C++ (`docs/python_cpp_roofit.md`). Questionario Lab 2 pronto (`lab2-feedback-questionnaire.md`).
