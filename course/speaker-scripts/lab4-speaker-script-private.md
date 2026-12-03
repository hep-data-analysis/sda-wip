# Lab 4 — Speaker Script (v3: one model, three ways)

*Companion of lab4_v3.md (24 slides) and lab4_cls.md (Talk B, 5 slides). Notebook: ex_A1_v3.*

## Notes for today

*How to use the scripts, survival phrases and pronunciation help: see `how-to-use-and-pronunciation-private.md`.*

- Today: one model written analytically in RooFit, templates extracted from it, the same model in HistFactory, the same RooStats calculators on both. A2 and B are optional.
- Submission: **A1** on Virtuale. In total: 2 of 3 notebooks in Labs 1–3, plus A1.
- The thread of the lab: **the full model of Lab 3 and the binned model are the same likelihood**. The notebook makes this visible with numbers: same fit, same interval, same significance, same limit.
- Before the lab: run `ex_A1_v3` from the top in the Codespace. Delicate points: `RooSimultaneous` with `Index/Import`, `fitTo` of the product with the constraints, `createHistogram`, the snapshots, the order of the arguments of the two calculators, the names of the HistFactory parameters. The tolerances of the checks (0.5σ, 15 %, 0.1, 0.3) are provisional: tune them on your numbers. In this script numbers are marked "to verify".
- Time: the notebook is long. If you are late, skip slide 13 (finite MC statistics) and the optional binned fit.
- Add to `how-to-use-and-pronunciation-private.md`, words of Lab 4: Barlow = BAR-low, Beeston = BEE-stun, Conway = CON-way, snapshot = SNAP-shot, simultaneous = sy-mul-TAY-nee-us.

## New phrases for today

| Situation | Say | IT |
| --- | --- | --- |
| Run | Please run the notebook from the top. | Eseguite il notebook dall'inizio |
| Compare | Compare the two columns of the table. | Confrontate le due colonne della tabella |
| Read | Please read the first error line. | Leggete la prima riga dell'errore |
| Same | Are the two numbers the same? How close? | I due numeri coincidono? Quanto? |
| Why | Why do you think this happens? | Perché secondo voi succede? |
| Upload | Please upload notebook A1 on Virtuale. | Caricate il notebook A1 su Virtuale |
| Feedback | Please fill the short form before you leave. | Compilate il modulo prima di uscire |

---

## 0:00 — Recap and solutions of Lab 3 (slides 1–5, 20 min)

**SAY (slide 1):** Good morning, and welcome to the last lab. This is Lab 4: HistFactory, and the upper limit. Today we write one model in three ways. First with formulas, in RooFit. Then we extract histograms from it. Then we build the same model from the histograms, with HistFactory. If the two agree, we understand what HistFactory does. \[PAUSE\] Today you submit notebook A1.

*IT: ultimo lab; un modello in tre modi (formule, template, HistFactory); si consegna A1.*

**\[DO\] slide 2 — Recap**

**SAY:** Three short questions. Please answer in pairs, for two minutes. One: constraint term, or auxiliary measurement. Which one do you use, and when? Two: one source of systematic uncertainty moves three channels. How many nuisance parameters do you need? Three: which tool for a discovery, which for an upper limit?

**Expected answers:**

1. Measurement if you have the control data; constraint if you only have its result.
2. One: a fully correlated source needs one nuisance parameter. In general, the rank of the covariance matrix.
3. Discovery: p-value of the background-only hypothesis. Upper limit: CLs, with the HypoTestInverter.

**\[DO\] slide 3 — Recap: answers (3 min)**

**SAY:** Here are the answers. \[PAUSE\] One: the auxiliary measurement when you have the control data, the constraint term when you only have its result. Two: one nuisance parameter if the source is fully correlated. In general, the rank of the covariance matrix. Three: a discovery is the p-value of the background-only hypothesis, an upper limit is CLs. **Today we write the model with formulas and with histograms, and we compute the limit.**

*IT: risposte sulla stessa slide; oggi stesso modello con formule e con istogrammi, poi il limite.*

**\[DO\] slide 4 — Solutions of Lab 3 (15 min)**

**SAY:** Now the solutions of Lab 3. I show the cells that were the hardest for you. \[PAUSE\] Open the solution notebooks, run them from the top, and go to the key cells. One minute of explanation and one question for each.

- **Exercise A (4 min).** A1: the two model builders. A2: the significance. **Ask:** with a poor control region, what happens to the significance? **Expected:** it decreases, because the uncertainty on the background grows.
- **Exercise B (5 min).** B1: the workspace and the ModelConfig. B3: the significance of the background-only hypothesis. **Ask:** what is in a ModelConfig? **Expected:** the parameters of interest, the nuisance parameters, the observables, and the global observables.
- **Exercise C (6 min).** Two channels: C1 covariance and diagonalisation, C3 the scan of the correlation. **Ask:** how many nuisance parameters for rho equal to one? **Expected:** one, the rank of the covariance matrix.
- If a student asks for another cell, show it. The solutions are in the solutions branch, from today.

**\[DO\] slide 5 — Schedule**

**SAY:** This is our plan. Talk A. Then hands-on A1, in two parts, with a short talk on the upper limit in the middle. **Before hands-on A1, we write the first lines together, live, for five minutes.** Then the open lab: you finish A1. The binned fit, A2 and the CMS exercise B are for those who want more. At a quarter to one, the wrap-up and the feedback form.

---

## 0:20 — Talk A: Why HistFactory (slides 6–14, 15 min)

*Time-box: 15 minutes, plus the 5-minute live coding. If you are late, skip slide 13 and say the bold line of each slide.*

**\[DO\] slide 7 — Why HistFactory**

**SAY:** This is the full model of Lab 3. A Poisson for the number of events, the product of the densities of the marks, and the constraints. \[PAUSE\] **To write it, we need the density f and the expected number nu in closed form.** In a real analysis we do not have them. The shape comes from a complex Monte Carlo simulation: only histograms. \[PAUSE\] Shape and normalisation change with the parameters. Every systematic has its own constraint. One source moves several samples and channels together. And the simulation has a finite number of events: the histogram itself is uncertain. \[PAUSE\] **HistFactory is the standard recipe that writes this likelihood from histograms.** The reference is the note CERN-OPEN-2012-016. The same model exists in Python, in pyhf.

*IT: il modello completo richiede f e ν in forma chiusa; nella realtà solo istogrammi da MC; forma e normalizzazione dipendono dai parametri; sistematiche correlate; statistica finita. HistFactory = ricetta standard.*

**\[DO\] slide 8 — One model, three ways**

**SAY:** Today we do an experiment, in three steps. One: we write a model with formulas, in RooFit. A signal, a background, a control region, the signal strength mu, and two nuisance parameters with constraints. We fit it, we put it in a workspace, and we run three RooStats calculators. \[PAUSE\] Two: from this model we extract histograms, the templates. Three: with the templates, we build the same model with HistFactory, and we run the same calculators. **If we did it right, the results agree.** \[PAUSE\] Look at the table. The signal yield: mu times N, times one plus ten percent of alpha. In HistFactory: a NormFactor and an OverallSys. The shape of the background: an exponential whose slope depends on alpha. In HistFactory: a HistoSys. The rate of the background: a scale factor k b, in the signal region and in the control region. In HistFactory: the same NormFactor, with the same name, in two channels. **And the names of the parameters are the same: mu, k b, alpha eff, alpha shape.** \[PAUSE\] In a real analysis, the analytic model almost never exists. The simulation of the experiment gives the templates. Step three is what you do then.

*IT: tre passi: modello analitico (con CR, μ, nuisance con vincoli; fit, workspace, 3 calcolatori), template estratti dal modello, stesso modello in HistFactory con gli stessi calcolatori. Tabella di corrispondenza; stessi nomi dei parametri. Nella realtà il modello analitico quasi non esiste.*

**Ask the class:** Why do we do this, if in a real analysis we have only the histograms? **Expected:** to be sure that we understand what HistFactory computes: here we know the answer.

**\[DO\] slide 9 — From the full model to the binned model**

**SAY:** The dictionary. Events and marks become bins of a histogram. The Poisson for n, times the product of the densities, becomes a product of Poisson terms, one for each bin and each channel. The components of Lab 1 become samples. The analytic shape becomes a template histogram. \[PAUSE\] The parameters split in three kinds. Free parameters, phi. Constrained parameters, alpha, with a Gaussian. And gamma, for the finite statistics of the simulation, with a Poisson. \[PAUSE\] **Each sample, in each bin, is the template times a product of factors. One factor for each kind of parameter.**

*IT: dizionario: eventi → bin; prodotto di densità → prodotto di Poisson per bin e canale; componenti → sample; f analitica → template; φ liberi, α vincolati, γ statistica MC.*

**\[DO\] slide 10 — Reading nu: the modifiers**

**SAY:** The four factors. Phi: NormFactor, a free scale factor, with no constraint. Eta: OverallSys, the normalisation, with a Gaussian constraint. Sigma: HistoSys, the shape, between a down and an up histogram. Gamma: StatError, one factor for each bin, for the finite statistics. \[PAUSE\] **The same name in two channels is the same parameter. This is a control region: the on/off problem of Lab 2, with histograms.** In the exercise we use the first three. The fourth is the next step, on slide 13.

**\[DO\] slide 11 — Templates: from the model, from a simulation**

**SAY:** Where do the templates come from? Today, from the model itself. We generate binned data, with the option expected data: the content of each bin, without fluctuations. \[PAUSE\] For the up and down templates of the HistoSys, we move the nuisance parameter to plus one, and minus one, and we generate again. The control region is one bin. \[PAUSE\] **In a real analysis the templates come from a simulation: no formula, only histograms. The model is the same: only the origin of the templates changes.** The up and down histograms come from the same events, reweighted, in one loop. There is a course of the ROOT Team, in the optional folder, that shows it with RDataFrame.

*IT: template = bin content attesi (`generateBinned` con `ExpectedData`); up/down = muovere α_shape a ±1 e rigenerare; CR = un bin. Nella realtà i template vengono da simulazione; il modello è lo stesso.*

**\[DO\] slide 12 — Same likelihood? What can differ**

**SAY:** A warning before we start. The two models are the same likelihood, but small differences are expected. \[PAUSE\] First: events and counts. The analytic fit uses the position of each event. HistFactory uses only the bin. So the error of the unbinned fit is slightly smaller. \[PAUSE\] Second: interpolation. HistoSys and OverallSys interpolate between templates. The exact exponential is not linear. For small variations the difference is small. \[PAUSE\] Third: the absolute value of the negative log-likelihood has constants, so we compare parameters and errors, not the NLL. \[PAUSE\] **At the end, an optional cell fits the analytic model to the binned data, integrating the pdf in each bin: it should be as close to HistFactory as the interpolation allows.**

*IT: differenze attese: eventi vs conteggi (errore leggermente minore), interpolazione, costanti nell'NLL. Cella opzionale: fit binnato con IntegrateBins.*

**\[DO\] slide 13 — Finite MC statistics (next step; skip if late)**

**SAY:** A template from a simulation is the sum of the weights of the events in a bin. Its uncertainty is the square root of the sum of the squared weights. \[PAUSE\] We treat the factor gamma, with nominal value one, as a nuisance parameter, with an auxiliary measurement. It is the on/off problem of Lab 2: the Monte Carlo is the control region. The method is from Barlow and Beeston. \[PAUSE\] **Our analytic model has no gamma: its shape is exact. StatError describes the finite sample: it is a systematic of the template method.** A warning: ROOT freezes gamma if the relative error is below five percent, and the default constraint is Gaussian: we set both explicitly. It is not in the exercise today.

*IT: template da MC: errore √Σw²; γ_b con misura ausiliaria Poisson (on/off, MC come CR; Barlow–Beeston). Il modello analitico non ha γ. Soglia 0.05 e vincolo gaussiano di default: impostare soglia 0 e Poisson. Non è nell'esercizio.*

**\[DO\] slide 14 — Same likelihood, different file format**

**SAY:** One remark. In pyhf, the same model is written in JSON. The two implement the same likelihood, and the experiments cross-check them. **What you learn today is what ATLAS and CMS use to publish their models.**

---

## 0:35 — Live coding A1: the control region (5 min)

**\[DO\]** Open the notebook ex A1 v3. Run the setup cell and the cells 1.1 and 1.2, already written. Read them quickly: every line of the model is there. Then open the cell 1.3, the control region. We fill the TODO line on the screen. Students may follow, but it is not required.

**SAY:** First, look at what we have. The observable m. The signal strength mu. The scale factor k b. Two nuisance parameters. And the signal region: the yields are formulas of the parameters. The signal yield depends on mu and on alpha eff. The background yield on k b, and its shape on alpha shape. \[PAUSE\] Now the control region. It is a second channel. It has only the background, and only its number of events matters: so a flat pdf, extended. \[PAUSE\] **The line that we write: the expected number of events in the control region is tau times N b, times k b. The same k b of the signal region.** This is the only link between the two channels. If k b goes up, both go up. This is how the control region measures the background. \[PAUSE\] Run it. Then the constraint: it is the same as for alpha eff, with alpha shape. You write it yourself.

*IT: riempi dal vivo `ncr = RooFormulaVar("ncr", "@0*%g" % (TAU*N_BKG0), RooArgList(kb))`. Messaggio: kb in comune = unico legame tra i due canali. Il vincolo di α_shape lo scrivono loro.*

**If it fails:** the first line of the error tells which object is missing; check that the first cells have run.

---

## 0:40 — Hands-on A1, part 1 (slide 16, 50 min)

**\[DO\] slide 16 — Exercise A1, part 1**

**SAY:** Now it is your turn. Notebook A1 version three, part one. \[PAUSE\] We wrote the control region together. Now: the constraint of alpha shape, the same as the one of alpha eff. Then the full model: the two channels in a simultaneous pdf, times the constraints. Then toy data: events generated from the model, with the truth. Then the fit. Look at the table of the parameters. Then the workspace, and the model config: you know it from Lab 3. \[PAUSE\] Fifty minutes. If a cell fails, tell me immediately.

*IT: parte 1: vincolo di α_shape, modello completo (RooSimultaneous × vincoli), dati toy, fit, workspace e ModelConfig.*

**While walking around:**

- Is the fit converged? What is the status?
- What are the errors on mu, k b, alpha eff, alpha shape? Which one is constrained by the data, and which one only by its constraint?
- Where is the control region in the model? And in the data?
- What are the global observables? Are they in the dataset?
- What does the model config contain?

**At the end (SAY):** Let's stop. \[PAUSE\] **The model is the full model of Lab 3: two channels, a control region, a signal strength, constraints on the nuisance parameters. Every line is a choice, and in a moment we will find each one in HistFactory.** *(Numbers: to verify on your machine.)*

---

## 1:30 — BREAK (10 min)

**SAY:** Let's take a short break. We restart at 10:40.

---

## 1:40 — Talk B: from the model to a result (lab4\_cls.md, slides 1–5, 10 min)

*Time-box: 10 minutes, plus the 5-minute live coding. Open the file `lab4_cls.md` before the break. The slide 21 of lab4\_v3.md only points to it.*

**\[DO\] slide 2 — One workspace, three questions**

**SAY:** Welcome back. The model is in a workspace, with its model config. As in Lab 3, three questions with one likelihood. How significant is the excess? How large is mu? Nothing is seen: how large can mu be? The first two you know already. Today, the third.

**\[DO\] slide 3 — Why CLs**

**SAY:** We want an upper limit. We use a test statistic q mu, large for data that look like background. \[PAUSE\] The p-value p s plus b is the probability of a value as large or larger, for the signal hypothesis. If it is below five percent, we exclude mu. \[PAUSE\] **But if the experiment has no sensitivity, a downward fluctuation of the background excludes mu, even a signal that we could never see.** \[PAUSE\] The solution: CLs, equal to p s plus b divided by CL b, the same probability under the background-only hypothesis. After a downward fluctuation of the background, CL b is small too, the ratio is larger, and the limit is more conservative. **CLs is conservative where the sensitivity is poor.** We exclude mu if CLs is below five percent. The limit is the largest mu with CLs above five percent: we scan mu.

*IT: q_μ grande per dati da solo fondo; p_{s+b}; senza sensibilità una fluttuazione in basso esclude μ. CLs = p_{s+b}/CL_b, conservativo; limite = massimo μ con CLs ≥ 0.05, scan.*

**\[DO\] slide 4 — Expected limit and bands**

**SAY:** Two numbers. The observed limit uses the data. The expected limit is the median of the limits of many background-only experiments; the bands are the one and two sigma quantiles. \[PAUSE\] **If the observed limit is below the expected one, the data fluctuated below the background expectation. Here the data contain a signal, so we expect the opposite: the observed limit above the expected one.** We use the asymptotic formulae: fast, good for large counts. With few counts, toys.

---

## 1:50 — Live coding B: the calculators (5 min)

**\[DO\]** Open the notebook ex A1 v3, cells 1.8b and 1.8c (slide 18 of lab4\_v3.md on the screen). The first calculator, the profile likelihood, is written. We fill two TODO lines and read the cells.

**SAY:** Three calculators. The first you know from Lab 3: the interval, and the significance, with the null parameter at zero. \[PAUSE\] The second is the asymptotic calculator: the same significance, with the asymptotic formulae. It needs two model configs, with a **snapshot**: the value of mu that defines the hypothesis. One for signal plus background, mu equal to one. One for background only, mu equal to zero. \[PAUSE\] **The line that we write: the calculator, with the data, the alternative hypothesis, which is signal plus background, and the null hypothesis, which is background only.** For a significance, the null is the background. \[PAUSE\] The third calculator is the hypo test inverter, for the limit. Now the **order is inverted**: the null is signal plus background, the alternative is background only. Because we test a value of mu, and we scan it. **This is a classical mistake.** One-sided. Confidence level ninety-five percent, use CLs. \[PAUSE\] The second line that we write: set fixed scan, thirty points, from zero to three. Run it. We read the observed limit, the expected one, and the plot.

*IT: riempi `ac = AsymptoticCalculator(data_ws, mc, mc_b)` (alt = S+B, null = B) e `inv.SetFixedScan(30, 0.0, 3.0)`. Nell'inverter l'ordine si inverte: (data, alt = B, null = S+B). Snapshot di μ per i due ModelConfig.*

**Expected (to verify on your machine):** the two significances are close; the observed limit is above the expected one. **If it fails:** check the snapshots, and the order of the arguments. If the limit is at the edge of the scan, widen the range.

---

## 1:55 — Hands-on A1, part 2 (slides 17–18, 50 min)

**\[DO\] slide 17 — Exercise A1, part 2**

**SAY:** Part two. Step one: finish the three calculators. Profile likelihood, asymptotic, the inverter. Compare the two significances. \[PAUSE\] Step two: the templates. This part is given: we generate the expected content of each bin, and the up and down templates, moving alpha shape. Look at the checks: the totals are the yields, and the data are compatible with the templates. \[PAUSE\] Step three: the HistFactory model. The six lines of the modifiers. A NormFactor for mu. A NormFactor for k b, in the two channels, with the same name. An OverallSys for the efficiency. A HistoSys for the shape. Look at the table at the top of the notebook: each line is a line of part one. \[PAUSE\] Step four: fit, and the same calculators. Look at the table: do the numbers agree? \[PAUSE\] Fifty minutes. The last calculator takes a minute. If you are late, the optional binned fit goes to the open lab.

*IT: parte 2: tre calcolatori; template (dato); modello HistFactory (6 righe); fit e stessi calcolatori; tabella di confronto.*

**\[DO\] slide 18 — Three calculators, three questions** (show for 1 minute)

**SAY:** The table to keep in mind. Profile likelihood for the interval and the significance. Asymptotic calculator for the significance. Inverter for the limit. **Remember the order of the arguments: alternative first, null second. For the significance the null is the background. For the limit the null is signal plus background.**

**While walking around:**

- Are the two significances close? Why?
- Is the observed limit above the expected one? Why?
- Did the checks of the templates say PASS? Is the up template different from the nominal one?
- Which name did you give to the NormFactor of the control region? (The same: `kb`.)
- HistFactory table: how close are mu, k b, alpha eff and alpha shape to part one?
- The intervals, the significances, the limits: do they agree? Which is the biggest difference?

**At the end (SAY):** Let's look at the results. \[PAUSE\] **The HistFactory model and the analytic model give the same numbers, within what we expected: events against counts, and the interpolation.** HistFactory does nothing magic: it writes the likelihood that we wrote by hand. In a real analysis you start from the templates, and you never have the left column. *(Numbers: to verify on your machine.)*

---

**\[DO\] slide 19 — Key Takeaways from Hands-on A1 (2 min, at the end)**

**SAY:** Statistics. **The same likelihood can be written with formulas or with histograms. With templates from the same model, HistFactory reproduces the analytic result: same values, same errors, same significance, same limit.** Each systematic is a nuisance parameter with a constraint. A control region measures a shared normalisation. And CLs is conservative where there is no sensitivity. \[PAUSE\] Tools. RooSimultaneous, global observables, the workspace and the model config. Generate binned with expected data, and create histogram. The measurement, the channels, the samples, and the modifiers. And the three calculators: profile likelihood, asymptotic, hypo test inverter.

*IT: statistica: stessa verosimiglianza con formule o istogrammi; HistFactory riproduce il risultato analitico; sistematica = nuisance con vincolo; CR misura una normalizzazione condivisa; CLs conservativo. Strumenti: RooSimultaneous, workspace/ModelConfig, generateBinned, HistFactory, tre calcolatori.*

---

## 2:45 — BREAK (10 min)

**SAY:** Let's take a short break. We restart at 11:55, with the open lab.

---

## 2:55 — Open lab (slides 22–23, 50 min)

**SAY:** Now fifty minutes of open lab. \[PAUSE\] **Finish A1: this is the notebook that you submit.** Run it from the top, and check that every check says PASS. Then, the questions at the end: they are the most important part. If you have finished: the optional binned fit at the end of A1. Then A2, a signal whose shape and rate depend on the parameters. Or exercise B, with real data from CMS. They are optional. \[PAUSE\] I walk around. Please call me early.

*IT: 50 minuti di lab aperto. Finire A1 (da consegnare), poi le domande, poi il fit binnato, A2 o B.*

**If somebody does the binned fit, SAY:** The analytic fit used events; HistFactory used counts. Here we fit the analytic model to the binned data, and we integrate the pdf in each bin. **Compare the errors of the three fits: unbinned, binned, and HistFactory. The binned one should be the closest to HistFactory.** The nuisance parameters are fixed here: so the comparison is only about binning.

**If somebody starts A2, SAY (slide 22):** A different problem. A signal whose shape and rate both depend on delta m squared. HistFactory scales a template or interpolates between templates: it cannot write this. We use RooFit, with the template as a RooHistFunc. **Look at the second plot: the expected yield as a function of delta m squared. This is why the parameters change the rate and the shape together.** If the fit does not converge, change the starting values.

**If somebody starts Exercise B, SAY (slide 23):** CMS Open Data, Higgs to four leptons. The signal region has thirty-seven bins, one hundred two events. The control region is one bin, one hundred seventy-six events. **The ZZ background has a free normalisation, with the same name in the two channels: it is one parameter, measured by the control region.** Step four: a five percent luminosity uncertainty. **Attention: five percent is an illustrative size, not the CMS value.**

*IT: Ex B opzionale. Attesi (da ricontrollare): μ≈0.98, kZZ≈0.90, Z≈3.5, [0.62, 1.43]; senza CR μ≈0.92, Z≈3.3.*

**Questions to ask each student (A1):**

- Where is each modifier of HistFactory in your analytic model?
- Why do we use the same name `kb` in the two channels?
- Do the two significances of part one agree? Why?
- Why is the observed limit above the expected one?
- Are the analytic and the HistFactory results identical? Which differences do you expect, and why?
- If the background had no analytic shape, what could you still do?

---

## 3:45 — Wrap-up and feedback (slide 24, 15 min)

**SAY:** Let's finish the course. \[PAUSE\] You can now do four things. You can write the complete model: the marked Poisson, the nuisance parameters, the constraints, the control regions. You can build the binned version from histograms, and check that it is the same likelihood. You can fit it and validate it with toys. And you can make statements with RooStats: a significance, an interval, a limit. \[PAUSE\] Before you leave. Please upload notebook A1 of Lab 4 on Virtuale. A2 and B are optional. In total you submit two notebooks out of three for each of the first three labs, and A1 of Lab 4. The solutions of Lab 4 are published after the lab. The optional material is in the optional folder: the ROOT Team toy with the systematic variations, the TMVA demo, the speed test, and the convolution. And please fill the short anonymous feedback form. It has five questions. **Your feedback decides what I change next year.** \[PAUSE\] Thank you very much. It was a pleasure.

*IT: 4 competenze; consegna A1 su Virtuale (A2 e B opzionali); regola 2/3 + A1; soluzioni dopo la consegna; materiale opzionale; modulo anonimo di feedback (5 domande).*

---

## Emergency notes

- **Running late?** Skip slide 13 (finite MC statistics) and the optional binned fit. If very late, the HistFactory part (step three) goes home. Talk B can be cut to slides 3 and 5. Never skip the submission rule at the end.
- **The dataset gives errors (`Index`, `Import`)?** The two datasets are generated on the same observable `m` and imported with the category `chan`. Check that the category has the types `SR` and `CR`, and that `data_sr` and `data_cr` exist.
- **The fit of the simultaneous model does not converge, or the errors are huge?** Say: Please read me the status and the errors. Check that the constraint of alpha shape is in the product, and that the global observables are passed to the fit.
- **`createHistogram` gives the wrong number of bins?** The observable needs `m.setBins(NB)` before the templates. Check that the cell 1.1 has run.
- **The calculators give errors or strange numbers?** Check the snapshots (`mu` at one and at zero), and the order of the arguments: significance `(data, S+B, B)`, limit `(data, B, S+B)`. If the limit is at the edge of the scan, widen the range. `analyse` takes about a minute.
- **HistFactory build fails?** Typical: a histogram not owned by HistFactory (the loop with `SetOwnership` must run), or a name used twice. If the names of the parameters differ from the analytic ones, print `res_hf.floatParsFinal()`.
- **The two models differ more than the checks allow?** Look at which one: for `alpha_shape` it is the interpolation. Say: This is the convention of HistFactory. If it is `mu`, check that the NormFactors have the same names in the two channels.
- **A student asks about RDataFrame, Vary or TMVA?** Say: Good question. There is a notebook in the optional folder. We have no time today; come to me after the lab.
- **A student asks about the exam?** Say: When the required notebooks are in, your lab work counts as done and you can take the written exam. Details are in the course page.
- **A student asks about RooUnfold or more?** Say: Good question. It goes beyond the four labs. Ask me after class.

---

## Setup reminders (laptops and Codespaces)

**SAY (at the start):** A practical point for today. The notebook builds a model, runs fits, and the limit scans: some cells take some seconds, the limit about a minute. Please be patient, and do not close the notebook while a cell is running. If ROOT does not work on your laptop, please use Codespaces in the browser. \[PAUSE\] When you finish, download your notebook, and upload it on Virtuale. Then stop your codespace.

*IT: modello, fit e scan CLs: qualche secondo per cella, scan circa un minuto; piano B Codespaces; scaricare il notebook, caricarlo su Virtuale, fermare il codespace.*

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
