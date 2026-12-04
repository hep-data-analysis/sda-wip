# BACKLOG, VERIFICHE E NON FATTO

## Liste da riproporre al docente su richiesta
- **Dispense:** 1 capitolo per lab basato su `course/topics.md` (struttura: *problema $\rightarrow$ concetto $\rightarrow$ strumento RooFit/ROOT*).

## Da controllare (Docente)
- **Lab 4 (su `main`, soluzione eseguita: 36/36 PASS con ROOT 6.40.04):**
  - Eseguire `exercise.ipynb` con i TODO riempiti (mai fatto); rivedere le tolleranze dei check con i numeri del contesto.
  - Interpolazione di default di `OverallSys`/`HistoSys` in ROOT 6.40 (lo script docente dice "esponenziale" per `OverallSys`): verificare; le slide non lo dicono di proposito.
  - Margini Marp delle slide 23–26 dopo il riordino del Talk C (soprattutto la 26, `tight` con figura).
  - `optional_oscillations` (convergenza, valori di partenza) e `optional_cms_h4l` (numeri di riferimento): mai eseguiti.
- **Lab 3 (materiale già consegnato):** testo di `ex_A.ipynb` lasciato com'è per scelta del docente: "(DONE)", "TO DO:", refusi ("We generate a the", "probleam", "not not", `\$`), `$n_{\\rm off}$` nella domanda 1, notazione $\nu_B, n_B$ diversa dal codice, sezioni "A)"/"B)" senza A1. Da sistemare per la prossima edizione.
- **RooFit e Codice:**
  - Live coding Lab 2 (`A1/B1/C1`), Lab 3 (setter `ModelConfig` e `factor`), Lab 4 (CR in Part A; `AddNormFactor` + `AddOverallSys` in Part C).
  - Demo range Lab 1 ($\sigma$ vicino al limite ed errore) e numeri di riferimento ROOT 6.40.
  - Passo A3 e soluzioni `ex_A`, `ex_B`, `ex_C` Lab 2 (inclusa modifica `prof_min` in `ex_B`).
  - Key Takeaways Lab 1, 3.
- **Link, Bibliografia e Testi:**
  - Link esterni non aperti: `Minuit2Page`, manuale RooFit, `rf602`, `rf614`, PDG home, ROOT, classi RooFit, arXiv, `iminuit`, guide installazione, tarball ROOT (verificati: `root-project/ROOTAdvancedCourse` e `root-project/root-cpp-course`).
  - Lab 4: `https://pdg.lbl.gov/2026/reviews/rpp2026-rev-statistics.pdf` (schema del nome dedotto, non aperto), `https://www.hepdata.net`, CERN-OPEN-2012-016 (forme di $\eta$, $\sigma$; $\gamma$ per sample vs per canale), `pyhf` v0.7.6 docs, Barlow–Beeston CPC 77 (1993) 219, Conway arXiv:1103.0354, Read J. Phys. G 28 (2002) 2693, arXiv:1007.1727, arXiv:1207.7235.
  - Lab 3, B5: `https://github.com/gabriele-sirri/sda2025/blob/main/exercises/3.6-roostats.md`.
  - Lab 4, slide 21: affermazioni su CMS Combine, HistFitter, TRExFitter, likelihood ATLAS su HEPData, sviluppi RooFit (back-end, AD, HS3): rileggere.
  - Bibliografia: James & Roos 1975, Cowan (libro), EPJ C 71 (2011) 1554, Baker & Cousins 1984.
  - Backup Lab 2 su MINUIT; README LHCb ("una su ottanta milioni", "rarest $B^0$ decay observed to date").
  - Licenza CC0 CMS Open Data; termini IceCube ("see the release page"); righe `gallery/data/DATA.md`.
- **Rendering e Configurazione:**
  - Marp: slide 11, 21, 22 Lab 1; nuove slide Lab 2–4; tabelle.
  - `docs/python_cpp_roofit.md` (verificati solo graffe e `auto`); descrizione di `fitParDataSet().Print("v")`; nome ramo `solutions`.

## Decisioni aperte
- Tenere o no `upper_limit_cls.ipynb` e il notebook `hf_numpy_templates` in `course/optional/`.
- `copy-sda.cmd` usa `/MIR`: verificare che script privati e `solutions` non finiscano nel repo pubblico (aggiunto solo `/XD _agent`).

## Non fatto (TODO)
- **Nuove aggiunte (ROOT Moderno e HS3):**
  - Inserire citazione serializzazione HS3 JSON (`RooJSONFactoryWSTool`) nelle slide del Lab 3 (workspace) e, eventualmente, task opzionale di round-trip (`exportJSON` $\rightarrow$ fresh `RooWorkspace` $\rightarrow$ closure check) nel Lab 4 (non presente).
  - Integrare le referenze `root-project/ROOTAdvancedCourse` e `root-project/root-cpp-course` nelle risorse del corso (`docs/python_cpp_roofit.md` e slide di risorse).
  - Inserire nelle slide/esempi workflow implicito di ROOT moderno (`RDataFrame`, `RVec`, `RHist`, C++ moderno) senza polemica verso le classi legacy.
- **Lab 4:**
  - Questionario Lab 4 (10 min a fine lab, 12:50–13:00).
  - Pagina del sito "Beyond this course" con riferimenti per ogni voce (LEE, Feldman–Cousins, unfolding, combinazioni, MVA, GoF, sPlot, ABCD, eventi pesati, finite MC statistics).
- **Gallery:**
  - Aggiornare segnaposto `<!-- FIGURE: ... -->` in `gallery/README.md` da `<caso>/fit_result.png` a `img/<caso>.png`.
  - Completare tutti e 9 i `caso-tema.md` (titolo, elementi RooFit/RooStats, abstract fisica originale, figura finale, testo guidato modernizzato) e produrre le 8 figure mancanti.
- **Lab e Ambiente:**
  - Integrare kick-off dentro `lab1.md`.
  - Rinominare `b0_invariant_mass.root` $\rightarrow$ `bs_invariant_mass.root` e istogramma `h_mass_Bs`.
  - Fissare la versione di Python in `environment.yml` (ROOT fissato a 6.40); aggiungere sezione troubleshooting Python/ROOT e guida Windows nativo.
- **Didattica e Repository:**
  - Decidere su "New phrases for today" negli script e slide limite fisico/numerico (Lab 2).
  - Scrivere testo per Virtuale (regola 2 su 3; Lab 4 solo `exercise.ipynb`).
  - Inviare questionari Lab 2, 3, 4 e rileggere flusso logico Lab 3 post-questionario.
  - Finalizzare divisione repository (inclusa destinazione `gallery/solutions/`).

## Fatto (sessione dicembre 2026, Lab 4)
- `lab4.md` riscritto (Talk A/B/C, Key Takeaways, slide saltabili, slide LHC, slide finali, PDG); `lab4_cls.md`, `lab4_parallel.md`, `lab4-exA1-un-modello-tre-modi.md` eliminati.
- `exercise.ipynb` + soluzione (Part A/B/C), notebook rinominati (`exercise`, `optional_oscillations`, `optional_cms_h4l`), titoli opzionali marcati "not required".
- Script docente Lab 4 riscritto; `make_lab4_figures.py`.
- Riferimenti ai vecchi nomi aggiornati: `README.md`, `course/README.md`, `course/topics.md`, `gallery/cms-higgs-4l.md`, `course/optional/README.md`, script Lab 1; frase di `lab3.md` (riga 326) corretta.

## Fatto (sessione 4 dicembre 2026, Lab 3–4)
- Lab 4, slide confrontate con il DRAFT: recap sul Lab 3, soluzioni del Lab 3, simboli $N_s, N_b, \tau$, esempio giocattolo, global observable come proxy, slide `ModelConfig`, "After the fit", inversa della standardizzazione, "continuous → templates"; tre slide accorpate (35 in totale); figure inserite e margini sistemati (classe `tight`).
- Lab 4, notebook: costanti `N_S, N_B, TAU`, struttura `RooSimultaneous` in cima, correzioni ROOT 6.40 (Z0, HistFactory API), domanda 3 della Part A su $\hat\epsilon$; opzionale CMS corretto ma non eseguito.
- Lab 3: B1 corretta (`w.Import(pdf)`, `w.Import(data)`), B5 riscritta; soluzioni: MATRICOLA in A, risposte alle domande di A, note di C in inglese con i numeri eseguiti.
- `environment.yml`: `root=6.40`. `CLAUDE.md`: regola di notazione (costanti in lettere romane). Contesto: due modi di introdurre le sistematiche (misura ausiliaria / vincolo esterno).
- Merge di `lab4-revision` su `main` (`0a0a6f1`); margini Marp delle slide 11, 13, 23, 24, 34 controllati dal docente.
- Talk C riordinato dal generale al particolare (`31bd6db`): likelihood binnata, modifier, standardizzazione, template up/down; "continuous → templates" e "Rate or shape" unite (34 slide); titoli "From X to Y" sostituiti (slide 7, sottotitoli Talk B e C, schedula); script docente riordinato e rinumerato.
- `course/_DRAFT_/` eliminata (`17ca157`): confronto concluso; non ripresi lo schema SR/CR di HistFactory e "What you should be able to explain".
