# Lab 4 — Speaker Script

*Companion of lab4.md (22 slides) and lab4_cls.md (Talk B, 5 slides).*

## Notes for today

*How to use the scripts, survival phrases and pronunciation help: see `how-to-use-and-pronunciation-private.md`.*

- Oggi: modello binnato da istogrammi (Talk A, hands-on A1 e A2), poi Talk B (CLs), poi **lab aperto**. L'Ex B (CMS, regione di controllo) è **opzionale**.
- Consegna: nel Lab 4 si consegna **A1** su Virtuale. A2 e B sono facoltativi. In totale: 2 su 3 nei Lab 1–3, più A1.
- Il ROOT Team course (`Vary`, `physics.h`) e TMVA sono in `course/optional/`: citali, non li fai.
- Prima del lab: esegui `ex_A1` e `ex_A2` dall'inizio nel Codespace. Punti delicati: `HistoSys` con istogrammi in memoria, nomi `alpha_*`, scan CLs (`SetFixedScan`), convergenza di A2 (`dm2` ha più minimi). Annota i numeri che vedi: nello script sono segnati "to verify".
- Aggiungi in `how-to-use-and-pronunciation-private.md`, parole del Lab 4: Barlow = BAR-low, Beeston = BEE-stun, Conway = CON-way, snapshot = SNAP-shot, oscillation = oss-i-LAY-shun.

## New phrases for today

| Situation | Say | IT |
| --- | --- | --- |
| Run | Please run the notebook from the top. | Eseguite il notebook dall'inizio |
| Compare | Compare your number with the check cell. | Confrontate col numero della cella check |
| Read | Please read the first error line. | Leggete la prima riga dell'errore |
| Change | Change one thing, and run it again. | Cambiate una cosa e rieseguite |
| Why | Why do you think this happens? | Perché secondo voi succede? |
| Upload | Please upload notebook A1 on Virtuale. | Caricate il notebook A1 su Virtuale |
| Feedback | Please fill the short form before you leave. | Compilate il modulo prima di uscire |

---

## 0:00 — Recap and solutions of Lab 3 (slides 1–5, 20 min)

**SAY (slide 1):** Good morning, and welcome to the last lab. This is Lab 4: binned models with HistFactory, and the upper limit. In Lab 3 we wrote systematic uncertainties as constraints, and we used RooStats. Today we ask: where do the shapes come from in a real analysis? \[PAUSE\] In the first part, we build a model from histograms. Then a short talk on the upper limit. At the end, an open lab to finish your notebooks. Today you submit notebook A1.

*IT: ultimo lab; modelli binnati da istogrammi, limite superiore, lab aperto; si consegna A1.*

**\[DO\] slide 2 — Recap**

**SAY:** Three short questions. Please answer in pairs, for two minutes. One: constraint term, or auxiliary measurement. Which one do you use, and when? Two: one source of systematic uncertainty moves three channels. How many nuisance parameters do you need? Three: which tool for a discovery, which for an upper limit?

**Expected answers:**

1. Measurement if you have the control data; constraint if you only have its result.
2. One: a fully correlated source needs one nuisance parameter. In general, the rank of the covariance matrix.
3. Discovery: p-value of the background-only hypothesis. Upper limit: CLs, with the HypoTestInverter.

**\[DO\] slide 3 — Recap: answers (3 min)**

**SAY:** Here are the answers. \[PAUSE\] One: the auxiliary measurement when you have the control data, the constraint term when you only have its result. Two: one nuisance parameter if the source is fully correlated across the channels. In general, the rank of the covariance matrix. Three: a discovery is the p-value of the background-only hypothesis, an upper limit is CLs. **Today we build the model for these statements from histograms, and we compute the limit.**

*IT: risposte sulla stessa slide: misura ausiliaria vs vincolo; un nuisance se la fonte è totalmente correlata (in generale il rango); scoperta = p-value, limite = CLs.*

**\[DO\] slide 4 — Solutions of Lab 3 (15 min)**

**SAY:** Now the solutions of Lab 3. I show the cells that were the hardest for you. \[PAUSE\] Open the solution notebooks, run them from the top, and go to the key cells. One minute of explanation and one question for each.

*IT: 15 minuti: soluzioni del Lab 3, solo le celle più difficili. Una domanda per ciascuno.*

- **Exercise A (4 min).** A1: the two model builders, constraint and auxiliary measurement. A2: the significance. **Ask:** with a poor control region, what happens to the significance? **Expected:** it decreases, because the uncertainty on the background grows.
- **Exercise B (5 min).** B1: the workspace and the ModelConfig. B3: the significance of the background-only hypothesis. **Ask:** what is in a ModelConfig? **Expected:** the parameters of interest, the nuisance parameters, the observables, and the global observables.
- **Exercise C (6 min).** Two channels: C1 covariance and diagonalisation, C3 the scan of the correlation. **Ask:** how many nuisance parameters for rho equal to one? **Expected:** one, the rank of the covariance matrix.
- If a student asks for another cell, show it. The solutions are in the solutions branch, from today.

**\[DO\] slide 5 — Schedule**

**SAY:** This is our plan. Talk A, then hands-on A1 in two parts, with a short talk on the upper limit in the middle. **Before hands-on A1, we write the first lines together, live, for five minutes.** Then A2, and an open lab. Exercise B, with the CMS data, is for those who want more. At a quarter to one, the wrap-up and the feedback form.

---

## 0:20 — Talk A: Why HistFactory (slides 6–11, 15 min)

*Time-box: 15 minutes, plus the 5-minute live coding. No slide is removed: if you are late, say the bold line of each slide and come back to the rest at the end of the hands-on.*

**\[DO\] slide 7 — Why HistFactory**

**SAY:** This is the full model of Lab 3. A Poisson for the number of events. The product, over the events, of the density of the marks. And the constraints. \[PAUSE\] **To write it, we need the density f, and the expected number nu, in closed form.** In a real analysis, we do not have them. The shape comes from a complex Monte Carlo simulation. We have no formula: only histograms. \[PAUSE\] Shape and normalisation change with the parameters. Every systematic has its own constraint. And one source moves several samples and several channels together. And one more thing: the simulation has a finite number of events, so the histogram itself is uncertain. \[PAUSE\] **HistFactory is the standard recipe that writes this likelihood from histograms.** The reference is the note CERN-OPEN-2012-016, on the slide. The same model exists in Python, in the package pyhf.

*IT: modello completo del Lab 3 richiede f e ν in forma chiusa; nella realtà solo istogrammi da MC, forma e normalizzazione dipendono dai parametri, sistematiche correlate, statistica finita del MC. HistFactory = ricetta standard (CERN-OPEN-2012-016); pyhf = stesso modello in Python.*

**Ask the class:** Where can you have an analytic shape, and where not? **Possible answer:** a mass peak with a Gaussian, yes. A kinematic distribution after many selections, no.

**\[DO\] slide 8 — From the full model to the binned model**

**SAY:** Look at the table. Left, the full model. Right, the binned model. \[PAUSE\] Events and marks become bins of a histogram. The Poisson for n, times the product of the densities, becomes a product of Poisson terms, one for each bin and each channel. The components of Lab 1 become samples: the expected number in a bin is the sum over samples. The analytic shape f k becomes a template histogram. \[PAUSE\] The parameters split in three kinds. Free parameters, called phi. Constrained parameters, called alpha, with a Gaussian. And the gamma, for the finite statistics of the simulation, with a Poisson. \[PAUSE\] **Look at the formula: each sample in each bin is the template, times a product of factors. One factor for each kind of parameter.** Same structure as before, new names.

*IT: tabella di corrispondenza: eventi → bin; Poisson×prodotto → prodotto di Poisson per bin e canale; componenti → sample; f_k analitica → template; θ → φ liberi, α vincolati (Gauss), γ (Poisson). ν_scb = γ φ η σ(α): un fattore per ogni tipo di parametro.*

**\[DO\] slide 9 — Reading nu: the modifiers**

**SAY:** Now the four factors, one by one. \[PAUSE\] Phi: a free scale factor, with no constraint. We call it NormFactor. We use it for the signal strength mu, and for a background normalised by a control region. Eta: the normalisation, between one minus epsilon and one plus epsilon, with a Gaussian constraint. It is OverallSys. Sigma: the shape. We give the down and the up histograms, and the shape moves between them. It is HistoSys. Gamma: one factor for each bin, for the finite statistics of the simulation. It is StatError. \[PAUSE\] **The same name in two channels is the same parameter. This is a control region: the on/off problem of Lab 2, with histograms.** There are more details in the note: several channels fitted together, and the use cases. \[PAUSE\] Where do the up and down histograms come from? From the simulation, by reweighting the same events: the simulation is not run again. In the optional folder there is a course of the ROOT Team that shows it, with RDataFrame.

*IT: φ=NormFactor, η=OverallSys, σ=HistoSys, γ=StatError. Stesso nome in due canali = stesso parametro = regione di controllo. Up/down si ottengono riscalando gli stessi eventi (ROOT Team course, optional).*

**\[DO\] slide 10 — Template histograms and MC statistics**

**SAY:** A last point, and an important one. A template is the sum of the weights of the simulated events in a bin. Its uncertainty is the square root of the sum of the squared weights. \[PAUSE\] We treat the factor gamma, with nominal value one, as a nuisance parameter, with an auxiliary measurement. A Poisson of m b, with expected value gamma times tau b. And tau b equals m b, equal to nu zero over delta, squared. \[PAUSE\] **It is exactly the on/off problem of Lab 2. The Monte Carlo is the control region.** The method is from Barlow and Beeston, in the nineteen-nineties. \[PAUSE\] One warning. ROOT freezes gamma if the relative error of the bin is below five percent, by default. And the default constraint is Gaussian. So we set both explicitly. You will see it in the notebook.

*IT: template = somma dei pesi, errore = radice della somma dei pesi²; γ_b con misura ausiliaria Poisson (on/off del Lab 2, MC come regione di controllo; Barlow–Beeston). Attenzione: soglia 0.05 di default congela γ e il vincolo di default è gaussiano: impostare soglia 0 e Poisson.*

**\[DO\] slide 11 — Same likelihood, different file format**

**SAY:** One remark. In ROOT we build the model with the C++ or Python API. In pyhf, the same model is written in JSON. The two implement the same likelihood, and the experiments cross-check them. **What you learn today is what ATLAS and CMS use to publish their models.**

---

## 0:35 — Live coding A1: the first lines (5 min)

**\[DO\]** Open the notebook ex A1. Run the setup cell and the cell A1.1 (templates), already written. Open cell A1.2, with the `build` function. The helper `th1` is given. We fill the TODO line on the screen. Students may follow, but it is not required.

**SAY:** First look at the templates. Signal and background histograms, with a weight for each event, and an error for each bin. \[PAUSE\] Now the function build. A Measurement is the whole analysis. We say: the parameter of interest is mu. One channel, called SR, with the data. Two samples, with their histograms. \[PAUSE\] **For the signal, the line: add norm factor, mu, start value one, range from zero to five.** This is the factor phi of the slide. Nothing else changes. \[PAUSE\] Look at the option for the statistical error: threshold zero, and a Poisson constraint. With the defaults, ROOT would freeze all the gamma parameters of this toy, and the constraint would be Gaussian. \[PAUSE\] Run it. Two fits, with and without the StatError. Compare the two errors on mu.

*IT: riempi dal vivo la riga `sig.AddNormFactor("mu", 1, 0, 5)` (circa 5 min). Spiega Measurement/Channel/Sample, `SetStatErrorConfig(0.0, "Poisson")`. Si lanciano i due fit: con e senza StatError.*

**Expected (to verify on your machine):** both fits converge, covQual 3. The error on mu is larger with StatError. **If it fails:** the first line of the error tells which object is missing; check that the first cells have run.

---

## 0:40 — Hands-on A1, part 1 (slide 13, 50 min)

**\[DO\] slide 13 — Exercise A1**

**SAY:** Now it is your turn. Notebook A1. \[PAUSE\] Step one, which we did together: the measurement with the NormFactor, and the StatError. Step two: MINOS on mu. Keep the HESSE error before MINOS, as in Lab 2. Are the errors symmetric? Step three: the significance of mu equal to zero, with the profile likelihood calculator. \[PAUSE\] In the second part we add the systematics, and the upper limit. Fifty minutes for the first part. If a cell fails, tell me immediately.

*IT: 4 passi in due parti. Parte 1: modello, MINOS, significatività. Parte 2: OverallSys, HistoSys, limite.*

**While walking around:**

- Did the fit converge? What does the status say?
- Where is the histogram of the data? How is it generated? (Poisson, seed = your student ID.)
- Why does the error on mu grow with StatError?
- Are the MINOS errors the same as HESSE?

**At the end (SAY):** Let's stop. \[PAUSE\] **The finite statistics of the templates is a systematic, and it enters like any nuisance parameter: the error on mu grows.** MINOS and HESSE are close if the model is simple. We will see what happens with more parameters. *(Numbers: to verify on your machine.)*

---

## 1:30 — BREAK (10 min)

**SAY:** Let's take a short break. We restart at 10:40.

---

## 1:40 — Talk B: from the model to a result (lab4\_cls.md, slides 1–5, 10 min)

*Time-box: 10 minutes, plus the 5-minute live coding. Open the file `lab4_cls.md` (slides of Talk B) before the break. The slide 17 of lab4.md only points to it.*

**\[DO\] slide 2 — One workspace, three questions**

**SAY:** Welcome back. The model is built. Now, as in Lab 3, three questions with one likelihood. How significant is the excess? How large is mu? Nothing is seen: how large can mu be? \[PAUSE\] The first two you know already. Today, the third.

**\[DO\] slide 3 — Why CLs**

**SAY:** We want an upper limit. We use a test statistic q mu. It is large for data that look like background. Take the observed value. \[PAUSE\] The p-value p s plus b is the probability of a value as large or larger, for the signal hypothesis. If it is below five percent, we exclude mu. \[PAUSE\] But there is a problem. **If the experiment has no sensitivity, a downward fluctuation of the background excludes mu, even a signal that we could never see.** \[PAUSE\] The solution is CLs. We divide p s plus b by CL b: the same probability, under the background-only hypothesis. After a downward fluctuation of the background, CL b is small too, the ratio is larger, and the limit is more conservative. **CLs is conservative where the sensitivity is poor.** We exclude mu if CLs is below five percent, and the limit is the largest mu with CLs above five percent. We find it by a scan of mu.

*IT: q_μ grande per dati da solo fondo; p_{s+b}; problema: senza sensibilità una fluttuazione in basso del fondo esclude μ. CLs = p_{s+b}/CL_b, conservativo; limite = massimo μ con CLs ≥ 0.05, scan.*

**\[DO\] slide 4 — Expected limit and bands**

**SAY:** Two numbers. The observed limit uses the data. The expected limit is the median of the limits of many background-only experiments. The bands are the one and two sigma quantiles. \[PAUSE\] **If the observed limit is below the expected one, the data fluctuated below the background expectation.** We use asymptotic formulae: fast, good for large counts. With few counts, toys. The reference is the paper of Cowan and others, the same of Lab 2.

*IT: osservato vs atteso (mediana dei fondi), bande ±1σ, ±2σ; asintotico vs toy.*

---

## 1:50 — Live coding B1: the upper limit (5 min)

**\[DO\]** Open the notebook ex A1, cell A1.6 (slide 5 of Talk B on the screen). The snapshots and the calculator are written. We fill the TODO line and read the cell.

**SAY:** The tool is the HypoTestInverter. It needs two ModelConfigs. One for signal plus background, with mu equal to one. One for background only, with mu equal to zero. \[PAUSE\] **Each has a snapshot: the value of mu that defines the hypothesis.** Look at the two lines: we set mu, we set the snapshot. \[PAUSE\] The calculator is asymptotic. The order of the arguments: the data, the alternative hypothesis, which is background only, then the null hypothesis, which is signal plus background. **This order is a classical mistake.** We say one-sided. Then the inverter: confidence level ninety-five percent, use CLs. \[PAUSE\] And now the line that we write: set fixed scan. Thirty points, from zero to three. Run it. We read the observed limit, the expected one, and the bands. And we plot the scan.

*IT: riempi `inv.SetFixedScan(30, 0.0, 3.0)`. Spiega i due ModelConfig con snapshot, ordine degli argomenti (data, alt = B, null = S+B), OneSided, UseCLs.*

**Expected (to verify on your machine):** the scan runs in a few seconds. The expected limit is between the minus one and the plus one sigma bands. **If it fails:** check the snapshots, and the order of the arguments. If the limit is at the edge of the scan, widen the range.

---

## 1:55 — Hands-on A1, part 2, then A2 (slides 13–14, 50 min)

**\[DO\] slide 13 — Exercise A1, steps 3 and 4 · slide 14 — Exercise A2**

**SAY:** Part two. Step three of A1: add the systematics, one at a time. First the OverallSys on the signal: a ten percent uncertainty on the efficiency. The size is illustrative. Then the HistoSys, on the shape of the background. Look at the error on mu, with HESSE and with MINOS, and at the profile and the slice. \[PAUSE\] Step four: the upper limit, on background-only data. \[PAUSE\] Then, if you have time, A2. A different problem. A signal whose shape and rate depend on the parameters: an oscillation probability, delta m squared and sine squared two theta. HistFactory cannot do this. We use plain RooFit, with the template as a RooHistFunc. \[PAUSE\] Fifty minutes. If A2 does not converge, change the starting values.

*IT: A1 passo 3 (OverallSys, HistoSys; slice vs profile), passo 4 (limite). Poi A2 (RooFit puro): forma e rate dipendono dai parametri, HistFactory non può.*

**While walking around:**

- Is the HistoSys the same total as the nominal? (We keep the shape only: same integral.)
- Which parameters float? (Print the names; no gamma.)
- What is the correlation between mu and the systematics?
- A2: where does the yield depend on delta m squared? (The ratio of the two integrals.)
- A2: did MINOS give the asymmetric errors?

**At the end (SAY):** Let's look at the results. \[PAUSE\] **The systematics widen the profile of mu: the error grows with each source.** The HistoSys is correlated with mu through the shape; the OverallSys only rescales the signal. The limit: the observed value should be close to the expected one, because the data are background only. \[PAUSE\] For A2: the contour of the two parameters is not an ellipse. **The amplitude and the frequency of the oscillation are correlated: the rate and the shape carry the information together.** *(Numbers: to verify on your machine.)*

---

**\[DO\] slide 15 — Key Takeaways from Hands-on A (2 min, at the end)**

**SAY:** Statistics. **The binned likelihood is a product of Poisson terms, one per bin, times the constraints.** The templates are known only up to their Monte Carlo statistics: the error on mu grows. A systematic is a nuisance parameter with a constraint: the profile gets wider. And CLs is conservative where the experiment has no sensitivity. \[PAUSE\] Tools. Measurement, Channel, Sample. Add norm factor, activate stat error, add overall sys, the HistoSys. The HypoTestInverter, with two ModelConfigs and their snapshots. And when the shape depends on the parameters: RooHistFunc, RooFormulaVar and RooWrapperPdf.

*IT: statistica: Poisson per bin × vincoli; stat MC dei template = sistematica; sistematiche allargano il profilo; CLs conservativo. Strumenti: Measurement/Channel/Sample, AddNormFactor, ActivateStatError, AddOverallSys, HistoSys, HypoTestInverter; A2: RooHistFunc, RooFormulaVar, RooWrapperPdf.*

---

## 2:45 — BREAK (10 min)

**SAY:** Let's take a short break. We restart at 11:55, with the open lab.

---

## 2:55 — Open lab (slides 18–21, 50 min)

**SAY:** Now fifty minutes of open lab. \[PAUSE\] **Finish A1: this is the notebook that you submit.** Run it from the top, and check that every check says PASS. If you have finished, try A2. If you want more, there is Exercise B, with real data from CMS, and a control region that measures the ZZ background. It is optional. \[PAUSE\] I walk around. Please call me early.

*IT: 50 minuti di lab aperto. Finire A1 (da consegnare), poi A2 o B. Gira tra i banchi.*

**If somebody starts Exercise B, SAY (slide 19, 20):** The case: CMS Open Data, Higgs to four leptons. The signal region has thirty-seven bins, one hundred two events. The control region is one bin, one hundred seventy-six events. The signal is mu. **The ZZ background has a free normalisation, with the same name in the two channels: it is one parameter, measured by the control region.** Step one: build the measurement. Step two: fit with and without the control region. Step three: interval and significance. Step four: add a five percent luminosity uncertainty. **Attention: five percent is an illustrative size, not the CMS value.** Step five: slice and profile, and the correlation between mu and k ZZ.

*IT: Ex B opzionale. Attesi (da ricontrollare): μ≈0.98, kZZ≈0.90, Z≈3.5, [0.62, 1.43]; senza CR μ≈0.92, Z≈3.3. Con CR kZZ≈0.9: la simulazione sovrastima ZZ di circa il 10%; 3.5σ = evidenza, non scoperta.*

**Questions to ask each student:**

- Does your A1 run to the end? Which step was the hardest?
- What does StatError add to the error on mu? Why?
- Which systematic widens the profile of mu more? How do you see it?
- Why is CLs larger than p s plus b? When does it matter?
- In A2: why can't HistFactory write this model?

---

## 3:45 — Wrap-up and feedback (slide 22, 15 min)

**SAY:** Let's finish the course. \[PAUSE\] You can now do four things. You can write the complete model: the marked Poisson, the nuisance parameters, the constraints, the control regions. You can build the binned version, from histograms. You can fit it and validate it with toys. And you can make statements with RooStats: a significance, an interval, a limit. \[PAUSE\] Before you leave. Please upload notebook A1 of Lab 4 on Virtuale. A2 and B are optional. In total you submit two notebooks out of three for each of the first three labs, and A1 of Lab 4. The solutions of Lab 4 are published after the lab. The optional material is in the optional folder: the ROOT Team toy with the systematic variations, the TMVA demo, the speed test, the convolution, and the upper limit on the on/off model. And please fill the short anonymous feedback form. It has five questions. **Your feedback decides what I change next year.** \[PAUSE\] Thank you very much. It was a pleasure.

*IT: 4 competenze; consegna A1 su Virtuale (A2 e B opzionali); riepilogo regola 2/3 + A1; soluzioni dopo la consegna; materiale opzionale; modulo anonimo di feedback (5 domande).*

---

## Emergency notes

- **Running late?** Skip A2 (move it to the open lab, or to home). Never skip the submission rule at the end. Talk B can be cut to slides 3 and 5.
- **HistFactory build fails?** Typical: a histogram not owned by HistFactory, or a name used twice. Say: Please read me the first error line. The cell `th1` and the unique names in `build` must not change.
- **gamma parameters not in the fit?** The threshold is not zero. Check `SetStatErrorConfig(0.0, "Poisson")` and `ActivateStatError()`.
- **CLs scan does not run or gives strange numbers?** Check the snapshots, the order of the arguments `(data, mc_b, mc)`, and the range of the scan. If the limit is at the edge, widen the range.
- **A2 does not converge?** The delta m squared has several minima. Say: Please change the starting values, or restrict the range of dm2. Use the solution for the cell only.
- **A student asks about RDataFrame, Vary or TMVA?** Say: Good question. There is a notebook in the optional folder. We have no time today; come to me after the lab.
- **A student asks about the exam?** Say: When the required notebooks are in, your lab work counts as done and you can take the written exam. Details are in the course page.
- **A student asks about RooUnfold or more?** Say: Good question. It goes beyond the four labs. Ask me after class.

---

## Setup reminders (laptops and Codespaces)

**SAY (at the start):** A practical point for today. The notebooks use the HistFactory and RooStats libraries: some cells take some seconds, the limit scan about a minute. Please be patient, and do not close the notebook while a cell is running. If ROOT does not work on your laptop, please use Codespaces in the browser. \[PAUSE\] When you finish, download your notebook, and upload it on Virtuale. Then stop your codespace.

*IT: HistFactory e RooStats richiedono qualche secondo, lo scan CLs circa un minuto; piano B Codespaces; scaricare il notebook, caricarlo su Virtuale, fermare il codespace.*

**Notes for you:**

- The notebooks write files in `results/` (workspaces of HistFactory): the working folder must be writable.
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
