# Lab 4 — Speaker Script (v3: one model, three ways)

*Companion of lab4_v3.md (24 slides) and lab4_cls.md (Talk B, 5 slides). Notebook: ex_A1_v3.*

## Notes for today

*How to use the scripts, survival phrases and pronunciation help: see `how-to-use-and-pronunciation-private.md`.*

- Today: **one model written three ways**. First the analytic model in RooFit, line by line, with fit, workspace and three RooStats calculators. Then templates extracted from the model (given). Then the same model in HistFactory, with the same calculators. A2 and B are optional.
- Submission: **A1** on Virtuale. In total: 2 of 3 notebooks in Labs 1–3, plus A1.
- Guiding idea: the full model of Lab 3 and the binned model are the same likelihood. The notebook is linear on purpose: no function builds the model, so the students can follow the reasoning. The only function, `analyse`, repeats the calculators.
- Before the lab: run `ex_A1_v3` from the top in the Codespace. Delicate points: `RooSimultaneous` with `Index/Import`, `createHistogram` from `RooDataHist`/`RooDataSet`, the snapshots and the order of the arguments of the calculators, the HistFactory parameter names. The tolerances of the checks (0.5σ, 15 %, 0.1, 0.3) are provisional: recalibrate them on your numbers. In this script the numbers are marked "to verify".
- If you are late: skip the optional binned fit; the asymptotic calculator (1.8b) can be skipped in class.
- Words to add to the pronunciation file: snapshot = SNAP-shot, asymptotic = ass-im-TOT-ik, Barlow = BAR-low, Beeston = BEE-stun.

## New phrases for today

| Situation | Say | IT |
| --- | --- | --- |
| Run | Please run the notebook from the top. | Eseguite il notebook dall'inizio |
| Compare | Compare the two columns of the table. | Confrontate le due colonne della tabella |
| Read | Please read the first error line. | Leggete la prima riga dell'errore |
| Same | Are the two numbers the same? How close? | I due numeri coincidono? Quanto? |
| Why | Why do you think they differ? | Perché secondo voi differiscono? |
| Upload | Please upload notebook A1 on Virtuale. | Caricate il notebook A1 su Virtuale |
| Feedback | Please fill the short form before you leave. | Compilate il modulo prima di uscire |

---

## 0:00 — Recap and solutions of Lab 3 (slides 1–5, 20 min)

**SAY (slide 1):** Good morning, and welcome to the last lab. This is Lab 4: HistFactory, and the upper limit. Today we write one model in three ways. First with formulas. Then we take histograms out of it. Then we write the same model again, from the histograms, with HistFactory. If the results agree, we understand what HistFactory does. \[PAUSE\] Today you submit notebook A1.

*IT: ultimo lab; un modello scritto a formule, poi dai template con HistFactory; devono dare gli stessi risultati; si consegna A1.*

**\[DO\] slide 2 — Recap**

**SAY:** Three short questions. Please answer in pairs, for two minutes. One: constraint term, or auxiliary measurement. Which one do you use, and when? Two: one source of systematic uncertainty moves three channels. How many nuisance parameters do you need? Three: which tool for a discovery, which for an upper limit?

**Expected answers:**

1. Measurement if you have the control data; constraint if you only have its result.
2. One: a fully correlated source needs one nuisance parameter. In general, the rank of the covariance matrix.
3. Discovery: p-value of the background-only hypothesis. Upper limit: CLs, with the HypoTestInverter.

**\[DO\] slide 3 — Recap: answers (3 min)**

**SAY:** Here are the answers. \[PAUSE\] One: the auxiliary measurement when you have the control data, the constraint term when you only have its result. Two: one nuisance parameter if the source is fully correlated. In general, the rank of the covariance matrix. Three: a discovery is the p-value of the background-only hypothesis, an upper limit is CLs. **Today we use all three ideas in one model.**

*IT: risposte sulla stessa slide; oggi tutte e tre le idee in un solo modello.*

**\[DO\] slide 4 — Solutions of Lab 3 (15 min)**

**SAY:** Now the solutions of Lab 3. I show the cells that were the hardest for you. \[PAUSE\] Open the solution notebooks, run them from the top, and go to the key cells. One minute of explanation and one question for each.

- **Exercise A (4 min).** A1: the two model builders. A2: the significance. **Ask:** with a poor control region, what happens to the significance? **Expected:** it decreases, because the uncertainty on the background grows.
- **Exercise B (5 min).** B1: the workspace and the ModelConfig. B3: the significance of the background-only hypothesis. **Ask:** what is in a ModelConfig? **Expected:** the parameters of interest, the nuisance parameters, the observables, and the global observables.
- **Exercise C (6 min).** Two channels: C1 covariance and diagonalisation, C3 the scan of the correlation. **Ask:** how many nuisance parameters for rho equal to one? **Expected:** one, the rank of the covariance matrix.
- If a student asks for another cell, show it. The solutions are in the solutions branch, from today.

**\[DO\] slide 5 — Schedule**

**SAY:** This is our plan. Talk A. Then hands-on A1, in two parts, with a short talk on the upper limit in the middle. **Before each part, we write the first lines together, live, for five minutes.** Then the open lab: you finish A1, and if you want, the optional binned fit, A2 and exercise B. At a quarter to one, the wrap-up and the feedback form.

---

## 0:20 — Talk A: Why HistFactory (slides 6–14, 15 min)

*Time-box: 15 minutes, plus the 5-minute live coding. If you are late, say the bold line of each slide, skip slide 13 (finite MC statistics) and say slide 14 in ten seconds.*

**\[DO\] slide 7 — Why HistFactory**

**SAY:** This is the full model of Lab 3. A Poisson for the number of events, the product of the densities of the marks, and the constraints. \[PAUSE\] **To write it, we need the density f and the expected number nu in closed form.** In a real analysis we do not have them. The shape comes from a complex Monte Carlo simulation: only histograms. \[PAUSE\] Shape and normalisation change with the parameters. Every systematic has its own constraint. One source moves several samples and channels together. And the simulation has a finite number of events: the histogram itself is uncertain. \[PAUSE\] **HistFactory is the standard recipe that writes this likelihood from histograms.** The reference is the note CERN-OPEN-2012-016. The same model exists in Python, in pyhf.

*IT: modello completo richiede f e ν in forma chiusa; nella realtà solo istogrammi da MC; forma e normalizzazione dipendono dai parametri; sistematiche correlate; statistica finita. HistFactory = ricetta standard.*

**\[DO\] slide 8 — One model, three ways**

**SAY:** Today we do an experiment. Step one: we write a model with formulas, in RooFit. It has a signal, a background, a control region, the signal strength mu, and two nuisance parameters with constraints. We fit it. We build the workspace. And we run three RooStats calculators. \[PAUSE\] Step two: from this model we extract histograms. \[PAUSE\] Step three: we forget the formulas. We build the same model with HistFactory, from the histograms, and we run the same calculators. \[PAUSE\] **If we did it right, the two give the same result.** \[PAUSE\] And in a real analysis? **The analytic model almost never exists.** The simulation of the experiment produces the histograms. Step three is what you do then. \[PAUSE\] Look at the table. The signal yield: mu times N, times one plus ten percent of alpha. In HistFactory: a NormFactor, and an OverallSys. The shape of the background: an exponential whose slope depends on alpha. In HistFactory: a HistoSys. The background rate: a free scale factor k b, in the signal region and in the control region. In HistFactory: the same NormFactor, with the same name, in two channels. **Look at the names: mu, k b, alpha eff, alpha shape. The same on both sides.**

*IT: tre passi: modello analitico (fit, workspace, tre calcolatori), template estratti dal modello, stesso modello in HistFactory con gli stessi calcolatori. Nella realtà il modello analitico quasi non esiste. Tabella di corrispondenza, stessi nomi.*

**Ask the class:** Why do we do this, if in a real analysis we have only the histograms? **Expected:** to be sure that we understand what HistFactory computes: here we know the answer.

**\[DO\] slide 9 — From the full model to the binned model**

**SAY:** Now the dictionary. Events and marks become bins of a histogram. The Poisson for n, times the product of the densities, becomes a product of Poisson terms, one for each bin and each channel. The components of Lab 1 become samples. The analytic shape becomes a template histogram. \[PAUSE\] The parameters split in three kinds. Free parameters, phi. Constrained parameters, alpha, with a Gaussian. And gamma, for the finite statistics of the simulation, with a Poisson. \[PAUSE\] **Each sample, in each bin, is the template times a product of factors. One factor for each kind of parameter.**

*IT: dizionario: eventi → bin; prodotto di densità → prodotto di Poisson per bin e canale; componenti → sample; f analitica → template; φ liberi, α vincolati, γ statistica MC.*

**\[DO\] slide 10 — Reading nu: the modifiers**

**SAY:** The four factors. Phi: NormFactor, a free scale factor, with no constraint. Eta: OverallSys, the normalisation, with a Gaussian constraint. Sigma: HistoSys, the shape, between a down and an up histogram. Gamma: StatError, one factor for each bin. In the exercise we use the first three; StatError is the next step, on the next slides. \[PAUSE\] **The same name in two channels is the same parameter. This is a control region: the on/off problem of Lab 2, with histograms.**

**\[DO\] slide 11 — Templates: from the model, from a simulation**

**SAY:** Where do the templates come from? Today, from the model itself. A function of RooFit, generate binned, with the option expected data: it gives the expected content of each bin, without fluctuations. \[PAUSE\] We move the nuisance parameter alpha shape to plus one, and we generate again: this is the up template. Minus one: the down template. The control region is one bin, with the expected number. \[PAUSE\] **In a real analysis the templates come from a simulation: only histograms, no formula. The model is the same: only the origin of the templates changes.** The up and down histograms come from the same events, reweighted, in one loop. There is a course of the ROOT Team in the optional folder, that shows it.

*IT: template = generateBinned con ExpectedData; up/down spostando α_shape a ±1; CR un bin. Nella realtà i template vengono da simulazione; il modello è lo stesso.*

**\[DO\] slide 12 — Same likelihood? What can differ**

**SAY:** A warning before we start. The two models are the same likelihood, but small differences are possible. \[PAUSE\] First, events against counts. The analytic fit uses the position of each event. HistFactory uses only the bin. We expect a slightly larger error from HistFactory. \[PAUSE\] Second, the interpolation. HistoSys and OverallSys interpolate between templates. The exact exponential is not linear. For small variations, the difference is small. \[PAUSE\] Third, the absolute value of the negative log-likelihood has constants. We compare parameters and errors. \[PAUSE\] **At the end, an optional cell fits the analytic model to the binned data, with the pdf integrated in each bin. It should be as close to HistFactory as the interpolation allows.**

*IT: differenze attese: eventi vs conteggi, interpolazione, costanti nell'NLL; cella opzionale con IntegrateBins.*

**\[DO\] slide 13 — Finite MC statistics (next step)**

**SAY:** One last point: the next step in a real analysis. A template from a simulation is the sum of the weights of the events in a bin. Its uncertainty is the square root of the sum of the squared weights. \[PAUSE\] The factor gamma is a nuisance parameter with an auxiliary measurement. It is the on/off problem of Lab 2: the Monte Carlo is the control region. The method is from Barlow and Beeston. \[PAUSE\] **Our analytic model has no gamma: the shape is exact. StatError is a systematic of the template method.** A warning: ROOT freezes gamma if the relative error is below five percent, and the default constraint is Gaussian. So we set both explicitly. We do not do it today.

*IT: template da MC = somma pesi, errore = √Σw²; γ_b con misura ausiliaria Poisson (on/off del Lab 2, MC come CR; Barlow–Beeston). Il modello analitico non ha γ. Soglia 0.05 e vincolo gaussiano di default. Non si fa oggi.*

**\[DO\] slide 14 — Same likelihood, different file format**

**SAY:** One remark. In pyhf, the same model is written in JSON. The two implement the same likelihood, and the experiments cross-check them. **What you learn today is what ATLAS and CMS use to publish their models.**

---

## 0:35 — Live coding A1, part 1: the control region (5 min)

**\[DO\]** Open the notebook ex A1 v3. Run the setup cell and the cells 1.1 and 1.2 (parameters, signal and background), already written. Open cell 1.3 (the control region). We fill the TODO line on the screen, then the constraint of cell 1.4. Students may follow, but it is not required.

**SAY:** Look at what is written. The observable m. The signal strength mu: this is the parameter of interest. A free parameter k b, the scale of the background. And two nuisance parameters, alpha eff and alpha shape. \[PAUSE\] Now the signal region. The yield of the signal is a formula: mu times N, times one plus ten percent of alpha eff. The background yield: k b times N. The shape of the background: an exponential, whose slope is a formula of alpha shape. And the extended pdf, with the two yields: this is Lab 1. \[PAUSE\] Now the control region. A flat pdf, extended: it has no information, only the number of events. **The line that we write: the yield is tau, times k b, times N. The same k b as in the signal region. This is what links the two channels.** \[PAUSE\] The constraint of alpha eff is written: a Gaussian of the global observable around alpha, width one. **We write the other one: the same, for alpha shape.** \[PAUSE\] Now run the next cells. A simultaneous pdf, with the two channels, times the two constraints. Data generated from the model, one dataset, and the fit.

*IT: riempi dal vivo `ncr = RooFormulaVar("ncr", "@0*%g" % (TAU*N_BKG0), RooArgList(kb))` (stesso kb della SR = legame fra i canali) e il vincolo di alpha_shape (come quello di alpha_eff). Poi si lancia: simultanea × vincoli, dati, fit.*

**Expected (to verify on your machine):** the fit converges; mu and k b close to one; the checks of the cell say PASS. **If it fails:** the first line of the error tells which object is missing; check that the cells above have run.

---

## 0:40 — Hands-on A1, part 1 (slide 16, 45 min)

**\[DO\] slide 16 — Exercise A1, part 1**

**SAY:** Now it is your turn. Notebook A1, part one. \[PAUSE\] Read the model from the top, line by line: for each line, think of the HistFactory line that corresponds. Then the fit. Look at the table of the parameters, and the plot of the signal region. Then the workspace and the ModelConfig: remember Lab 3, the role of each variable. \[PAUSE\] Forty-five minutes. If a cell fails, tell me immediately. After the break we run the calculators.

*IT: parte 1: leggere il modello, fit, workspace e ModelConfig (ruoli come nel Lab 3).*

**While walking around:**

- Which line makes the control region measure k b? (The yield with k b.)
- Why is the pdf of the control region flat? (Only the count matters.)
- What are the global observables? Why constant?
- Does the fit converge? What are the errors on k b and on alpha shape?
- What is in the ModelConfig? (POI, nuisance, observables, global observables.)

**At the end (SAY):** Let's stop. \[PAUSE\] **The model has four kinds of ingredients: the parameter of interest, a free nuisance parameter, constrained nuisance parameters, and a control region. Remember them: HistFactory has a modifier for each.** *(Numbers: to verify on your machine.)*

---

## 1:30 — BREAK (10 min)

**SAY:** Let's take a short break. We restart at 10:40.

---

## 1:40 — Talk B: from the model to a result (lab4\_cls.md, slides 1–5, 10 min)

*Time-box: 10 minutes, plus the 5-minute live coding. Open the file `lab4_cls.md` before the break. The slide 21 of lab4\_v3.md only points to it.*

**\[DO\] slide 2 — One workspace, three questions**

**SAY:** Welcome back. As in Lab 3, three questions with one likelihood. How significant is the excess? How large is mu? Nothing is seen: how large can mu be? The first two you know. Today, the third.

**\[DO\] slide 3 — Why CLs**

**SAY:** We want an upper limit. We use a test statistic q mu, large for data that look like background. \[PAUSE\] The p-value p s plus b is the probability of a value as large or larger, for the signal hypothesis. If it is below five percent, we exclude mu. \[PAUSE\] **But if the experiment has no sensitivity, a downward fluctuation of the background excludes mu, even a signal that we could never see.** \[PAUSE\] The solution: CLs, equal to p s plus b divided by CL b, the same probability under the background-only hypothesis. After a downward fluctuation of the background, CL b is small too, the ratio is larger, and the limit is more conservative. **CLs is conservative where the sensitivity is poor.** We exclude mu if CLs is below five percent. The limit is the largest mu with CLs above five percent: we scan mu.

*IT: q_μ grande per dati da solo fondo; p_{s+b}; senza sensibilità una fluttuazione in basso esclude μ. CLs = p_{s+b}/CL_b, conservativo; limite = massimo μ con CLs ≥ 0.05, scan.*

**\[DO\] slide 4 — Expected limit and bands**

**SAY:** Two numbers. The observed limit uses the data. The expected limit is the median of the limits of many background-only experiments; the bands are the one and two sigma quantiles. \[PAUSE\] **If the observed limit is below the expected one, the data fluctuated below the background expectation.** In our toy the data contain a signal: we expect the observed limit above the expected one. We use the asymptotic formulae: fast, good for large counts. With few counts, toys.

---

## 1:50 — Live coding B: the calculators (5 min)

**\[DO\]** Open the notebook ex A1 v3, cells 1.8. Show slide 18 (three calculators). The first cell, the profile likelihood, is written. We fill the TODO lines of the asymptotic calculator and of the scan.

**SAY:** Three questions, three calculators. The first, the profile likelihood: you know it from Lab 3. It gives the interval, and the significance. \[PAUSE\] The second, the asymptotic calculator. It needs two ModelConfigs: signal plus background, with mu equal to one, and background only, with mu equal to zero. **Each has a snapshot: the value of mu that defines the hypothesis.** Look at the two lines. \[PAUSE\] **The line that we write: the calculator, with the data, the alternative, which is signal plus background, then the null, which is background only.** One-sided. And the significance. \[PAUSE\] The third: the limit. Now the null is signal plus background, and the alternative is background only. **The order of the arguments is inverted. This is a classical mistake.** The HypoTestInverter, ninety-five percent, use CLs. And the line that we write: set fixed scan, thirty points, from zero to three. Run it. We read the observed limit, the expected one, and we plot the scan.

*IT: riempi `AsymptoticCalculator(data_ws, mc, mc_b)` (alt = S+B, null = B) e `inv.SetFixedScan(30, 0.0, 3.0)`. Due ModelConfig con snapshot; ordine invertito fra Z0 e limite.*

**Expected (to verify on your machine):** Z from the profile likelihood and from the asymptotic calculator are close; the scan runs in about a minute; the observed limit is above the expected one. **If it fails:** check the snapshots and the order of the arguments. If the limit is at the edge of the scan, widen the range.

---

## 1:55 — Hands-on A1, part 2 (slide 17, 50 min)

**\[DO\] slide 17 — Exercise A1, part 2**

**SAY:** Part two. First, finish the three calculators. Then the templates: the cell is given. Read it: generate binned, with expected data, and the up and down templates. Check that the totals are the yields. \[PAUSE\] Then the main part: the HistFactory model. Six lines, one for each modifier. The NormFactor mu on the signal. The NormFactor k b on the background, in the signal region and in the control region, with the same name. The OverallSys and the HistoSys. Look at the table of the first slides: every line has a counterpart. \[PAUSE\] Then the fit: compare it with the analytic one. And the same calculators, with the function analyse. About a minute. Compare the tables. \[PAUSE\] Fifty minutes. If you are late, skip the asymptotic calculator.

*IT: calcolatori, template (dati), modello HistFactory (6 righe), fit, stessi calcolatori con `analyse`, confronto.*

**While walking around:**

- Do the checks of the templates say PASS?
- Which name did you give to the NormFactor in the control region? (The same: `kb`.)
- Is the HistoSys the same total as the nominal? Why? (Pure shape.)
- The table of the fit: how close are the two columns? Which difference is larger, the value or the error?
- The final table: which result differs the most? Why? (Events against counts, interpolation.)
- Is the observed limit above the expected one? Why?

**At the end (SAY):** Let's look at the results. \[PAUSE\] **HistFactory reproduces the analytic result: values, errors, significance and limit. It does nothing magic: it writes the likelihood that we wrote by hand.** The small differences have two sources: events against counts, and interpolation. *(Numbers: to verify on your machine.)* And in a real analysis, you start from step three: the histograms of the simulation.

---

**\[DO\] slide 19 — Key Takeaways from Hands-on A1 (2 min, at the end)**

**SAY:** Statistics. **The same likelihood can be written with formulas or with histograms. With the templates from the same model, HistFactory reproduces the analytic result: same values, same errors, same significance, same limit, up to the events against counts and the interpolation.** Every systematic is a nuisance parameter with a constraint. A control region measures a shared normalisation. And CLs is conservative where there is no sensitivity. \[PAUSE\] Tools. RooSimultaneous, global observables, the workspace and the ModelConfig. Generate binned with expected data, and create histogram. Measurement, Channel, Sample, and the modifiers. And the three calculators.

*IT: statistica: stessa verosimiglianza a formule o da istogrammi; HistFactory riproduce il risultato analitico; sistematiche = nuisance con vincolo; CR misura una normalizzazione condivisa; CLs conservativo. Strumenti: RooSimultaneous, osservabili globali, workspace/ModelConfig, generateBinned, HistFactory, tre calcolatori.*

---

## 2:45 — BREAK (10 min)

**SAY:** Let's take a short break. We restart at 11:55, with the open lab.

---

## 2:55 — Open lab (slides 22–23, 50 min)

**SAY:** Now fifty minutes of open lab. \[PAUSE\] **Finish A1: this is the notebook that you submit.** Run it from the top, and check that every check says PASS. Then the questions at the end: they are the most important part. If you want more: the optional binned fit, at the end of A1. Or A2, a signal whose shape and rate depend on the parameters, with plain RooFit. Or exercise B, with real data from CMS. They are optional. \[PAUSE\] I walk around. Please call me early.

*IT: 50 minuti di lab aperto. Finire A1 (da consegnare), poi le domande, poi cella opzionale, A2 o B.*

**If somebody starts the optional binned fit, SAY:** The analytic fit used the events, HistFactory the bins. Here we fit the analytic model to the binned data, and the pdf is integrated in each bin. **The result should be closer to HistFactory than the unbinned one.**

**If somebody starts A2, SAY (slide 22):** A different problem. A signal whose shape and rate both depend on delta m squared. HistFactory cannot write this. We use RooFit, with the template as a RooHistFunc. **Look at the second plot: the expected yield as a function of delta m squared. The parameters change the rate and the shape together.** If the fit does not converge, change the starting values.

**If somebody starts Exercise B, SAY (slide 23):** CMS Open Data, Higgs to four leptons. The signal region has thirty-seven bins, one hundred two events. The control region is one bin, one hundred seventy-six events. **The ZZ background has a free normalisation, with the same name in the two channels: it is one parameter, measured by the control region.** Step four: a five percent luminosity uncertainty. **Attention: five percent is an illustrative size, not the CMS value.**

*IT: Ex B opzionale. Attesi (da ricontrollare): μ≈0.98, kZZ≈0.90, Z≈3.5, [0.62, 1.43]; senza CR μ≈0.92, Z≈3.3.*

**Questions to ask each student (A1):**

- Which line of the analytic model corresponds to each modifier of HistFactory?
- Where is the control region in each model? Why is k b shared?
- Are the two significances equal? Why are they close?
- Why is the observed limit above the expected one? What about background-only data?
- Which differences between the analytic and the HistFactory results are expected?
- If the background had no analytic shape, which parts could you still do?

---

## 3:45 — Wrap-up and feedback (slide 24, 15 min)

**SAY:** Let's finish the course. \[PAUSE\] You can now do four things. You can write the complete model: the marked Poisson, the nuisance parameters, the constraints, the control regions. You can build the binned version from histograms, and check that it is the same likelihood. You can fit it and validate it with toys. And you can make statements with RooStats: a significance, an interval, a limit. \[PAUSE\] Before you leave. Please upload notebook A1 of Lab 4 on Virtuale. A2 and B are optional. In total you submit two notebooks out of three for each of the first three labs, and A1 of Lab 4. The solutions of Lab 4 are published after the lab. The optional material is in the optional folder: the ROOT Team toy with the systematic variations, the TMVA demo, the speed test, and the convolution. And please fill the short anonymous feedback form. It has five questions. **Your feedback decides what I change next year.** \[PAUSE\] Thank you very much. It was a pleasure.

*IT: 4 competenze; consegna A1 su Virtuale (A2 e B opzionali); regola 2/3 + A1; soluzioni dopo la consegna; materiale opzionale; modulo anonimo di feedback (5 domande).*

---

## Emergency notes

- **Running late?** Skip the optional binned fit and the asymptotic calculator (1.8b) in class. Talk B can be cut to slides 3 and 5 of lab4\_cls.md. Never skip the submission rule at the end.
- **The simultaneous fit or the dataset gives errors?** The dataset is built with `Index` and `Import` from the two generated datasets, on the same observable `m`. Say: Please read me the first error line. Check that the cell of the control region has been filled: `ncr` must exist.
- **`createHistogram` gives zero or a wrong number of bins?** Check `m.setBins(NB)` in cell 1.1. The template cell resets the nominal values of the parameters at the start.
- **The workspace import fails?** Import the pdf first, then the data. Names must be unique.
- **The calculators give strange numbers?** Check the snapshots, the order of the arguments (asymptotic Z: `(data, mc, mc_b)`; limit: `(data, mc_b, mc)`), and the range of the scan. If the limit is at the edge, widen it.
- **The HistFactory build fails?** Typical: a histogram not owned by HistFactory (the loop with `SetOwnership`), or a name used twice. If the parameters have other names than `mu`, `kb`, `alpha_eff`, `alpha_shape`, check the names of the modifiers: `OverallSys("eff")`, `HistoSys("shape")`.
- **The two columns differ more than the checks allow?** Look at which parameter: for `alpha_shape` it is the interpolation. Say: This is the convention of HistFactory. If the checks are too tight on your machine, widen them in the solution notebook too.
- **A student asks about RDataFrame, Vary or TMVA?** Say: Good question. There is a notebook in the optional folder. We have no time today; come to me after the lab.
- **A student asks about the exam?** Say: When the required notebooks are in, your lab work counts as done and you can take the written exam. Details are in the course page.
- **A student asks about RooUnfold or more?** Say: Good question. It goes beyond the four labs. Ask me after class.

---

## Setup reminders (laptops and Codespaces)

**SAY (at the start):** A practical point for today. The notebook builds a full model and runs several calculators: some cells take some seconds, the limit scans about a minute. Please be patient, and do not close the notebook while a cell is running. If ROOT does not work on your laptop, please use Codespaces in the browser. \[PAUSE\] When you finish, download your notebook, and upload it on Virtuale. Then stop your codespace.

*IT: modello completo e più calcolatori: qualche secondo per cella, scan CLs circa un minuto; piano B Codespaces; scaricare il notebook, caricarlo su Virtuale, fermare il codespace.*

**Notes for you:**

- The notebook writes files in `results/` (workspaces of HistFactory): the working folder must be writable.
- Remind them that A1 goes on Virtuale. Students in Codespaces download the notebook first.
- If a student sees a crash in HistFactory or RooStats on their own laptop, ask for the ROOT version, compare it with the Codespace, and suggest to continue there.

| Situation | Say | IT |
| --- | --- | --- |
| Prepare | Please run the notebook from the top. | Eseguite il notebook dall'inizio |
| Slow | This step takes a minute. Please be patient. | Ci vuole un minuto |
| Version | Which ROOT version do you have? | Che versione di ROOT? |
| Fallback | Please continue in Codespaces. | Continuate in Codespaces |
| Upload | Please upload notebook A1 on Virtuale. | Caricate il notebook A1 su Virtuale |
| Stop | Please stop your codespace. | Fermate il codespace |
