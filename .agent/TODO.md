# BACKLOG, VERIFICHE E NON FATTO

## Liste da riproporre al docente su richiesta
- **Dispense:** 1 capitolo per lab basato su `course/topics.md` (struttura: *problema $\rightarrow$ concetto $\rightarrow$ strumento RooFit/ROOT*).

## Da controllare (Docente)
- **Lab 4: esecuzione e calibrazione (nulla è stato eseguito; ramo `lab4-revision`):**
  - Merge di `lab4-revision` su `main`.
  - Eseguire `course/solutions/lab4/exercise_solution.ipynb` dall'inizio nel Codespace; poi `exercise.ipynb` con i TODO riempiti. Ricalibrare le tolleranze dei check (0.5σ e 15 % su `mu`/`kb`, 0.5 su $\alpha$, 0.1 sugli estremi dell'intervallo, 0.3 su $Z_0$, 15 % sui limiti) e i numeri "to verify" dello script docente.
  - Part A: `RooSimultaneous` con `Index`/`Import`; CR con `RooUniform` + `RooAddPdf` a un componente (estesa, `canBeExtended`); `model.getPdf("SR").GetName()` nel check; vincoli `RooGaussian(glob, par, sigma)` su `eps` e `slope`; fit con `GlobalObservables`.
  - Part B: cella RooStats (snapshot, ordine argomenti, `SetFixedScan(30, 0.0, 3.0)`, tempo ~1 min); `HypoTestInverterPlot.Draw("2CL")`; check "observed above expected".
  - Part C: `generateBinned(ExpectedData)` + `createHistogram`; template up/down con `slope = -0.030 ± 0.005`; API HistFactory con istogrammi in memoria (`SetOwnership`); nomi nel workspace (`alpha_eff`, `alpha_shape`, `nom_alpha_*`, `kb`, `mu`); check "3 nuisance parameters".
  - Part C, conversione $\hat\epsilon,\hat\lambda\to\hat\alpha$: compatibilità con l'interpolazione di default di `OverallSys` (esponenziale, non lineare in $\epsilon$) e soglia 0.5.
  - Plot di confronto C.4: nomi HistFactory `channelCat`, `obs_x_SR`, `obsData`; plot di `simPdf` con `Slice`/`ProjWData` su dati binnati.
  - Cella opzionale fit binnato (`IntegrateBins`) con `eps`, `slope` fissati.
  - Generare le figure: `cd course/slides/img; python make_lab4_figures.py`; poi togliere i commenti `<!-- FIGURE: ... -->` in `lab4.md` (slide 8, 16, 23). Verificare impaginazione (slide 8 con figura + testo; slide 23 figura + tabella).
  - Rendering Marp di `lab4.md`: blocchi di codice-diagramma (slide 9, 19), tabelle con `\vert`, intestazioni "optional: can be skipped"; numerazione citata nello script docente.
  - `optional_oscillations` (ex A2): convergenza ($\Delta m^2$ multimodale), valori di partenza; `optional_cms_h4l` (ex B): numeri di riferimento.
- **RooFit e Codice:**
  - Live coding Lab 2 (`A1/B1/C1`), Lab 3 (setter `ModelConfig` e `factor`), Lab 4 (CR in Part A; `AddNormFactor` + `AddOverallSys` in Part C).
  - Demo range Lab 1 ($\sigma$ vicino al limite ed errore) e numeri di riferimento ROOT 6.40.
  - Passo A3 e soluzioni `ex_A`, `ex_B`, `ex_C` Lab 2 (inclusa modifica `prof_min` in `ex_B`).
  - Key Takeaways Lab 1, 3.
- **Link, Bibliografia e Testi:**
  - Link esterni non aperti: `Minuit2Page`, manuale RooFit, `rf602`, `rf614`, PDG home, ROOT, classi RooFit, arXiv, `iminuit`, guide installazione, tarball ROOT (verificati: `root-project/ROOTAdvancedCourse` e `root-project/root-cpp-course`).
  - Lab 4: `https://pdg.lbl.gov/2026/reviews/rpp2026-rev-statistics.pdf` (schema del nome dedotto, non aperto), `https://www.hepdata.net`, CERN-OPEN-2012-016 (forme di $\eta$, $\sigma$; $\gamma$ per sample vs per canale), `pyhf` v0.7.6 docs, Barlow–Beeston CPC 77 (1993) 219, Conway arXiv:1103.0354, Read J. Phys. G 28 (2002) 2693, arXiv:1007.1727, arXiv:1207.7235.
  - Lab 4, slide 19: affermazioni su CMS Combine, HistFitter, TRExFitter, likelihood ATLAS su HEPData, sviluppi RooFit (back-end, AD, HS3): rileggere.
  - Bibliografia: James & Roos 1975, Cowan (libro), EPJ C 71 (2011) 1554, Baker & Cousins 1984.
  - Backup Lab 2 su MINUIT; README LHCb ("una su ottanta milioni", "rarest $B^0$ decay observed to date").
  - Licenza CC0 CMS Open Data; termini IceCube ("see the release page"); righe `gallery/data/DATA.md`.
- **Rendering e Configurazione:**
  - Marp: slide 11, 21, 22 Lab 1; nuove slide Lab 2–4; tabelle.
  - `docs/python_cpp_roofit.md` (verificati solo graffe e `auto`); descrizione di `fitParDataSet().Print("v")`; nome ramo `solutions`.

## Decisioni aperte
- Eliminare `course/_DRAFT_/` (bozze Lab 4 superate dalla revisione).
- Tenere o no `upper_limit_cls.ipynb` e il notebook `hf_numpy_templates` in `course/optional/`.
- `copy-sda.cmd` usa `/MIR`: verificare che `_DRAFT_`, script privati e `solutions` non finiscano nel repo pubblico (aggiunto solo `/XD _agent`).

## Non fatto (TODO)
- **Nuove aggiunte (ROOT Moderno e HS3):**
  - Inserire citazione serializzazione HS3 JSON (`RooJSONFactoryWSTool`) nelle slide del Lab 3 (workspace) e, eventualmente, task opzionale di round-trip (`exportJSON` $\rightarrow$ fresh `RooWorkspace` $\rightarrow$ closure check) nel Lab 4 (non presente).
  - Integrare le referenze `root-project/ROOTAdvancedCourse` e `root-project/root-cpp-course` nelle risorse del corso (`docs/python_cpp_roofit.md` e slide di risorse).
  - Inserire nelle slide/esempi workflow implicito di ROOT moderno (`RDataFrame`, `RVec`, `RHist`, C++ moderno) senza polemica verso le classi legacy.
- **Lab 4:**
  - Questionario Lab 4 (10 min a fine lab, 12:50–13:00).
  - Pagina del sito "Beyond this course" con riferimenti per ogni voce (LEE, Feldman–Cousins, unfolding, combinazioni, MVA, GoF, sPlot, ABCD, eventi pesati, finite MC statistics).
  - `apply_lab4_edits.py`: obsoleto; non usare, rimuovere se presente.
- **Gallery:**
  - Aggiornare segnaposto `<!-- FIGURE: ... -->` in `gallery/README.md` da `<caso>/fit_result.png` a `img/<caso>.png`.
  - Completare tutti e 9 i `caso-tema.md` (titolo, elementi RooFit/RooStats, abstract fisica originale, figura finale, testo guidato modernizzato) e produrre le 8 figure mancanti.
- **Lab e Ambiente:**
  - Integrare kick-off dentro `lab1.md`.
  - Rinominare `b0_invariant_mass.root` $\rightarrow$ `bs_invariant_mass.root` e istogramma `h_mass_Bs`.
  - Fissare versioni Python/ROOT in `environment.yml`; aggiungere sezione troubleshooting Python/ROOT e guida Windows nativo.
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
