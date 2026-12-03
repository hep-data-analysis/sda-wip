# Lab 4 — Speaker Script

*Companion of `lab4.md` (34 slides, 4 of them marked "optional: can be skipped"). Notebook: `course/lab4/exercise.ipynb`, Parts A, B, C.*

## Notes for today

*How to use the scripts, survival phrases and pronunciation help: see `how-to-use-and-pronunciation-private.md`.*

- Today: **one model, written twice**. Part A: the analytic model in RooFit, with a signal region, a control region as a second channel, and constraints on two physical nuisance parameters, the efficiency $\epsilon$ and the slope $\lambda$. Part B: the RooStats calculators, in a cell already written. Part C: templates from the model, the same model in HistFactory, comparison.
- The templates are an **intermediate step**, not a third model. In a real analysis they come from the simulation.
- Message to repeat (slides 14, 19, 28, 31): **RooFit, RooStats and HistFactory are the engines under the statistical frameworks of the LHC experiments**; for this reason they are developed and tested continuously.
- Submission: **`exercise.ipynb`, Parts A, B and C**, on Virtuale. Everything marked *optional* is not required: the optional notebooks (`optional_oscillations`, `optional_cms_h4l`), the binned fit, the questions on `StatError`.
- 12:50–13:00: **feedback questionnaire**. The teaching activities end at 12:50.
- Before the lab: run `exercise_solution.ipynb` from the top in the Codespace, and `slides/img/make_lab4_figures.py` from its folder; then uncomment the three `<!-- FIGURE: ... -->` lines in `lab4.md`. Delicate points: `RooSimultaneous` with `Index`/`Import`; the order of the arguments of the calculators; the HistFactory names `channelCat`, `obs_x_SR` (comparison plot, C.4). The tolerances of the checks (0.5σ, 15 %, 0.5 on $\alpha$, 0.1, 0.3) are provisional. The numbers in this script are marked "to verify".
- Notation: the slope is $\lambda$ (code: `slope`); the global observables are $a_\epsilon$, $a_\lambda$ (code: `glob_eps`, `glob_slope`). In HistFactory: `alpha_eff`, `alpha_shape`.
- Words to add to the pronunciation file: snapshot = SNAP-shot, asymptotic = ass-im-TOT-ik, standardised = STAN-dar-dized, Barlow = BAR-low, Beeston = BEE-stun.

## New phrases for today

| Situation | Say | IT |
| --- | --- | --- |
| Run | Please run the notebook from the top. | Eseguite il notebook dall'inizio |
| Compare | Compare the two columns of the table. | Confrontate le due colonne della tabella |
| Read | Please read the first error line. | Leggete la prima riga dell'errore |
| Same | Are the two numbers the same? How close? | I due numeri coincidono? Quanto? |
| Why | Why do you think they differ? | Perché secondo voi differiscono? |
| Skip | We skip this slide: it is in your copy. | Saltiamo questa slide: è nella vostra copia |
| Upload | Please upload the exercise notebook on Virtuale. | Caricate il notebook dell'esercizio su Virtuale |
| Feedback | Please fill the questionnaire now. | Compilate ora il questionario |

---

## 9:15 — Recap and solutions of Lab 3 (slides 1–5, 20 min)

**SAY (slide 1):** Good morning, and welcome to the last lab. Today: shape models, HistFactory, and limits. \[PAUSE\] We write one model twice. First with formulas, in RooFit. Then from histograms, with HistFactory. In the middle, we ask the model three questions with RooStats. \[PAUSE\] Today you submit one notebook: the exercise, Parts A, B and C. At ten to one, ten minutes for the questionnaire.

*IT: ultimo lab; un modello scritto due volte (formule, istogrammi); in mezzo RooStats; si consegna un notebook; alle 12:50 questionario.*

**\[DO\] slide 2 — Recap**

**SAY:** Three short questions. Please answer in pairs, for two minutes. One: constraint term, or auxiliary measurement. Which one do you use, and when? Two: one source of systematic uncertainty moves three channels. How many nuisance parameters do you need? Three: which tool for a discovery, which for an upper limit?

**Expected answers:**

1. Measurement if you have the control data; constraint if you only have its result.
2. One: a fully correlated source needs one nuisance parameter. In general, the rank of the covariance matrix.
3. Discovery: p-value of the background-only hypothesis. Upper limit: CLs, with the HypoTestInverter.

**\[DO\] slide 3 — Recap: answers (3 min)**

**SAY:** Here are the answers. \[PAUSE\] One: the auxiliary measurement when you have the control data, the constraint term when you only have its result. Two: one nuisance parameter if the source is fully correlated; in general, the rank of the covariance matrix. Three: a discovery is the p-value of the background-only hypothesis, an upper limit is CLs. **Today: the same ideas, first with distributions, then with histograms.**

**\[DO\] slide 4 — Solutions of Lab 3 (15 min)**

**SAY:** Now the solutions of Lab 3. I show the cells that were the hardest for you. One minute of explanation and one question for each.

- **Exercise A (4 min).** A1: the two model builders. A2: the significance. **Ask:** with a poor control region, what happens to the significance? **Expected:** it decreases, because the uncertainty on the background grows.
- **Exercise B (5 min).** B1: the workspace and the ModelConfig. B3: the significance of the background-only hypothesis. **Ask:** what is in a ModelConfig? **Expected:** the parameters of interest, the nuisance parameters, the observables, and the global observables.
- **Exercise C (6 min).** Two channels: C1 covariance and diagonalisation, C3 the scan of the correlation. **Ask:** how many nuisance parameters for rho equal to one? **Expected:** one, the rank of the covariance matrix.
- If a student asks for another cell, show it. The solutions are in the solutions branch, from today.

**\[DO\] slide 5 — Schedule**

**SAY:** This is our plan. Talk A, and Part A of the notebook: the analytic model. Break. Talk B, and Part B: you run the calculators and read the results. Talk C, and Part C: templates and HistFactory, in two halves with a break in the middle. **Before Part A and Part C, we write the first lines together, live, for five minutes.** At twenty to one, what to do next. At ten to one, the questionnaire.

---

## 9:35 — Talk A: a shape model with a signal and a control region (slides 6–10, 20 min)

*Time-box: 20 minutes, plus the 5-minute live coding. If you are late, say the bold line of each slide.*

**\[DO\] slide 7 — From counts to distributions**

**SAY:** In Lab 3 we had counts and constraints. Today each event has a mass. \[PAUSE\] The likelihood is the extended likelihood of Lab 1: a Poisson for the number of events, times the density of each event. Times the constraints of Lab 3. \[PAUSE\] **There is nothing new in the statistics. The new part is how to write this model when there are several regions.**

*IT: verosimiglianza estesa (Lab 1) × vincoli (Lab 3); nulla di nuovo nella statistica, il nuovo è scrivere il modello con più regioni.*

**\[DO\] slide 8 — The signal region**

**SAY:** The signal region. A Gaussian peak at 125 GeV, on an exponential background. \[PAUSE\] The yields are formulas. The signal: one hundred, times mu, times the efficiency epsilon. The background: two thousand, times k b. The shape of the background depends on its slope, lambda. \[PAUSE\] Mu is the parameter of interest. Epsilon and lambda are nuisance parameters, known from other measurements. **In RooFit: a RooAddPdf with one yield for each component. This is Lab 1.**

*IT: picco gaussiano su fondo esponenziale; ν_s = 100 μ ε, ν_b = 2000 k_b; pendenza λ; RooAddPdf con due yield come nel Lab 1.*

*(If the figure is in: point at the background, red dashed, and at the peak.)*

**\[DO\] slide 9 — The control region is a second channel**

**SAY:** How do we know k b? From a control region: a region with only background. Its expected count is a quarter of the background of the signal region. This is the on/off problem of Lab 2. \[PAUSE\] Look at the likelihood. The signal region: events with their mass. The control region: one count. **The same k b in both. This is what links them.** \[PAUSE\] **The control region contains data. It is a channel, not a constraint added by hand.** \[PAUSE\] In RooFit, each event gets a label: SR or CR. This label is a RooCategory. RooSimultaneous takes one model for each label, and uses for each event the model of its channel.

*IT: CR = on/off del Lab 2; contiene dati: è un canale, non un vincolo aggiunto a mano; stesso k_b; RooCategory + RooSimultaneous.*

**Ask the class:** Why not a Gaussian constraint on k b? **Expected:** because we have the data of the control region: we use the measurement, not its summary.

**\[DO\] slide 10 — Constraints: as in Lab 3**

**SAY:** The efficiency and the slope come from auxiliary measurements. As in Lab 3: a Gaussian of the global observable, around the parameter. The efficiency is one, plus or minus ten percent. The slope is minus zero point zero three, plus or minus zero point zero zero five. \[PAUSE\] Look at the table. Mu: free, the parameter of interest. K b: free, measured by the control region. Epsilon: constrained, it changes the rate of the signal. **Lambda: constrained, and it changes the shape of the background. This is the new point: a nuisance parameter that changes a shape. It is constrained in the same way.**

*IT: vincoli gaussiani come nel Lab 3, sui parametri fisici ε e λ; novità: λ cambia una forma; il vincolo è identico.*

---

## 9:55 — Live coding, Part A: the control region (5 min)

**\[DO\]** Open `exercise.ipynb`. Run the setup cell, A.1, and the solution of A.2 from your copy, or skip A.2 on the screen. Open A.3. Write the two lines on the screen. Students may follow, but it is not required.

**SAY:** Look at A.1: the observable m, mu, k b, epsilon, the slope. The ranges are for the minimiser. \[PAUSE\] A.2 is your work: the signal region, as in Lab 1. \[PAUSE\] Now the control region, A.3. A flat pdf: no shape information, only the count matters. **The yield: zero point twenty-five, times two thousand, times k b. The same k b as in the signal region.** \[PAUSE\] Then a RooAddPdf with one pdf and one yield. It is extended. There is also RooExtendPdf, which does the same for one component; we do not need it.

*IT: scrivi dal vivo `ncr = RooFormulaVar("ncr", "@0*500.0", RooArgList(kb))` e `model_cr = RooAddPdf("model_cr", "model_cr", RooArgList(flat), RooArgList(ncr))`. Stesso kb = legame fra i canali.*

**Expected:** the checks of A.3 say PASS (CR yield 500, depends on `kb`).

---

## 10:00 — Hands-on A (slide 11, 35 min)

**\[DO\] slide 11 — Hands-on A**

**SAY:** Now it is your turn. Part A of the notebook. \[PAUSE\] The TODO comments tell you which class and which arguments, not the line. After each TODO there is a check: if it says PASS, go on. \[PAUSE\] Signal region, control region, constraints, the simultaneous model. Then generation, fit and plot are given. Then the ModelConfig: remember, the observables are two, the mass and the channel. Thirty-five minutes.

*IT: i TODO dicono classe e argomenti, non la riga; dopo ogni TODO un check; generazione, fit e plot dati; ModelConfig con due osservabili.*

**While walking around:**

- A.2: the names of the RooFit objects must be `nsig`, `sig`, `bkg`... later cells use them (`Components("bkg")`).
- A.4: `RooGaussian(name, title, x, mean, sigma)`: x is the global observable, the mean is the parameter. (The Gaussian is symmetric: swapped arguments give the same number, but not the same meaning.)
- A.5: `model.addPdf(model_sr, "SR")`: the label must be the one of the category.
- A.6: does the fit converge? Is the error on k b small? Why? (The CR has 500 events.)
- A.7: why is the category an observable? (Each event carries its channel; RooStats needs it to generate toys.)

**If they are late (after 25 min):** give the solution of A.2 on the screen. It is Lab 1.

**At the end (SAY):** Let's stop. \[PAUSE\] **The model has four kinds of ingredients: the parameter of interest, a free nuisance parameter with a control region, a rate systematic, a shape systematic. Remember them: in Part C, HistFactory has a modifier for each.**

**\[DO\] slide 12 — Key Takeaways A (1 min)**

**SAY:** Three points. A shape model says how many events and where. A control region is a channel with data. A nuisance parameter can change a shape. And for RooFit: the category, RooSimultaneous, and the constraints in a RooProdPdf.

---

## 10:35 — BREAK (10 min)

**SAY:** Let's take a short break. We restart at quarter to eleven.

---

## 10:45 — Talk B: from the model to a result (slides 13–15, 10 min)

*Time-box: 10 minutes. Slide 15 can be skipped: say it in one sentence.*

**\[DO\] slide 14 — Three questions, three calculators**

**SAY:** We have a model and data. Now we ask three questions. \[PAUSE\] What is mu? An interval: the ProfileLikelihoodCalculator. Is there a signal? The significance of mu equal to zero: the profile likelihood again, or the AsymptoticCalculator. How large can mu be? An upper limit with CLs: the HypoTestInverter. \[PAUSE\] The asymptotic calculator needs two ModelConfigs, with a snapshot of mu: mu equal to one, signal plus background; mu equal to zero, background only. **And the order of the arguments is inverted between discovery and limit. For the limit, the null hypothesis is signal plus background.** \[PAUSE\] These are the same tools that the LHC experiments run on their models.

*IT: tre domande, tre calcolatori; snapshot di μ; ordine invertito: per il limite l'ipotesi nulla è S+B; stessi strumenti degli esperimenti LHC.*

**\[DO\] slide 15 — Why CLs (optional: can be skipped)**

**SAY (short version):** CLs divides the p-value of signal plus background by the p-value of background only. **Where the experiment has no sensitivity, it does not exclude a signal it cannot see.** The expected limit is the median over background-only experiments, with bands at one and two sigma.

**SAY (long version, if on time):** read the three formulas: p s plus b, CL b, their ratio. A signal is excluded if CLs is below five percent. The limit is the largest mu not excluded: we scan mu. Then the expected limit and the bands.

*IT: CLs = p_{s+b}/CL_b, non esclude segnali a cui l'esperimento non è sensibile; limite atteso = mediana su esperimenti solo fondo, bande ±1, ±2σ.*

---

## 10:55 — Hands-on B (slides 16–17, 15 min)

**\[DO\] slide 16 — Hands-on B**

**SAY:** Part B. The cell is written: run it. It takes about a minute. \[PAUSE\] Then read the output and answer the four questions. \[PAUSE\] **The cell is in sequence, line by line, no functions: in Part C you will copy it and change only the names.**

**Expected (to verify on your machine):** interval around $\hat\mu\approx1$; $Z_0$ of several sigma, the two values within a few tenths; observed limit above the expected one.

**While walking around:**

- Question 3: why is the observed limit above the expected one? (The data contain a signal.)
- Question 4: `inv.SetConfidenceLevel(0.90)`.
- If the scan is slow: wait. If it fails, check that A.7 has run without FAIL.

**\[DO\] slide 17 — Key Takeaways B (1 min)**

**SAY:** One likelihood, three questions: interval, discovery, limit. Discovery and limit swap the hypotheses. CLs protects against excluding signals that the experiment cannot see. And for RooStats: the ModelConfig with snapshots is the input of every calculator.

---

## 11:10 — Talk C: from formulas to histograms, HistFactory (slides 18–26, 20 min)

*Time-box: 20 minutes, plus the 5-minute live coding. Slide 22 can be skipped. If you are late, say slide 24 in one sentence.*

**\[DO\] slide 19 — Under the hood of the LHC analyses (2 min, a break for the eyes)**

**SAY:** Before HistFactory, a look around. \[PAUSE\] At the top, the analyses of ATLAS, CMS and LHCb. Below, their statistical frameworks: CMS Combine, the ATLAS tools HistFitter and TRExFitter, and others. Below them: HistFactory, RooStats, RooFit. What you use today. And at the bottom, MINUIT, our minimiser of Lab 2. \[PAUSE\] **These tools are the engines of the LHC analyses. This is why they are developed and tested all the time.** New back-ends for speed, automatic differentiation, and a JSON format to publish the workspaces. \[PAUSE\] The same likelihood exists in pure Python, pyhf. ATLAS publishes its full likelihoods in this format on HEPData: you can download them and fit them.

*IT: pausa visiva; schema esperimenti → framework (Combine, HistFitter, TRExFitter) → HistFactory/RooStats/RooFit → MINUIT; sono i motori delle analisi LHC, per questo sviluppati e testati continuamente; pyhf, likelihood pubblicate su HEPData.*

**Ask the class:** Has anyone already seen one of these frameworks, in a thesis or an internship? *(Short: 30 seconds.)*

**\[DO\] slide 20 — Why HistFactory**

**SAY:** Our model in Part A needs the formulas. In a real analysis, there are no formulas. The shape comes from a complex simulation: only histograms. Shape and normalisation change with the parameters. Each systematic has its own constraint, and one source moves several samples and channels. And the simulation has a finite number of events. \[PAUSE\] **HistFactory writes the likelihood from histograms.** \[PAUSE\] Today we take the histograms out of our model: these are the templates. **The templates are not a third model. They are the input of HistFactory. In a real analysis, they come from the simulation.**

*IT: senza formule, solo istogrammi; HistFactory scrive la verosimiglianza dagli istogrammi; i template non sono un terzo modello, sono l'input.*

**\[DO\] slide 21 — From physical to standardised nuisance parameters**

**SAY:** In Part A we used the physical parameters: epsilon, with its Gaussian of width zero point one. \[PAUSE\] Now we change the coordinate. Epsilon equals one, times one plus ten percent of alpha. The slope: lambda zero plus sigma lambda times alpha. Multiplicative for a rate, additive for a slope. \[PAUSE\] Then the Gaussian of each alpha has mean zero and width one. **Same physics, same likelihood: only the coordinate changes.** \[PAUSE\] Why? Every nuisance parameter looks the same: nominal zero, width one. Alpha equal to plus or minus one is one sigma. **And this is where HistFactory wants the up and down templates: at alpha plus and minus one.** You saw standard normal thetas in Lab 3, Exercise C.

*IT: cambio di coordinata ε → α_eff (moltiplicativo), λ → α_shape (additivo); vincolo Gauss(0|α,1); stessa fisica; i template up/down si fanno ad α = ±1; θ standard già visti nel Lab 3 (C).*

**\[DO\] slide 22 — Standardisation is not diagonalisation (optional: can be skipped)**

**SAY (one sentence if skipped):** Standardising is one parameter at a time; diagonalising, Lab 3, makes correlated parameters independent. **HistFactory expects independent parameters: if two sources are correlated, you diagonalise before.**

**\[DO\] slide 23 — Rate or shape: two modifiers**

**SAY:** Two kinds of systematics. \[PAUSE\] Left: OverallSys, the efficiency on the signal. The shape does not change, only the normalisation: plus or minus ten percent. Two numbers are enough. \[PAUSE\] Right: HistoSys, the slope of the background. The total is the same, but the events move: fewer at low mass, more at high mass, for the up template. Look at the ratio below. **A shape variation needs two histograms: down and up.** \[PAUSE\] Today the templates come from the model, with generate binned and expected data. From a simulation, you reweight the same events, in one loop, with RDataFrame Vary.

*IT: OverallSys = normalisation (due numeri); HistoSys = forma (due istogrammi), totale invariato, eventi spostati; template con generateBinned/ExpectedData; da simulazione con RDataFrame.Vary.*

**\[DO\] slide 24 — From the full model to the binned model**

**SAY:** Now the dictionary. Events become bins of a histogram. The Poisson for n, times the densities, becomes a product of Poissons, one for each bin and each channel. The components become samples. The analytic shape becomes a template. \[PAUSE\] **Each sample, in each bin, is the template times a product of factors. One factor for each kind of parameter.**

**\[DO\] slide 25 — Reading nu: the modifiers of our model**

**SAY:** The factors of our model. Phi, NormFactor: mu on the signal, k b on the background. Eta, OverallSys: the efficiency, called eff. Sigma, HistoSys: the slope, called shape. Gamma, StatError: not today, it is optional. \[PAUSE\] **The same name in two channels is the same parameter: k b in the signal region and in the control region. This is the control region in HistFactory.** The control region is one bin. And the constraints are built by HistFactory: alpha eff and alpha shape.

*IT: φ = NormFactor (mu, kb), η = OverallSys (eff), σ = HistoSys (shape), γ = StatError (opzionale); stesso nome = stesso parametro = CR; CR a un bin; vincoli costruiti da HistFactory.*

**\[DO\] slide 26 — Same likelihood? What can differ**

**SAY:** At the end you compare the two models. Expect small differences. \[PAUSE\] Events against counts: the analytic fit knows the position of each event, HistFactory only the bin. Slightly larger errors in HistFactory. Interpolation: HistFactory interpolates between the templates. **Coordinates: Part A fits epsilon and lambda, HistFactory fits the alphas. Convert before comparing: this is a TODO.** And never compare the absolute value of the NLL.

*IT: differenze attese: eventi vs conteggi, interpolazione, coordinate (convertire ε, λ in α: è un TODO), costanti nell'NLL.*

---

## 11:30 — Live coding, Part C: one modifier (5 min)

**\[DO\]** In your copy, run Parts A and B (or load the solution up to C.1). Run C.1 and the template plot. Open C.3. Write the `NormFactor` of the signal and the `OverallSys`.

**SAY:** Here are the templates: blue the nominal, red the up and the down. Look at the ratio below: the up template has fewer events at low mass and more at high mass. \[PAUSE\] Now HistFactory, C.3. A Measurement, a Channel for the signal region, a Sample for the signal with its histogram. **First line: a NormFactor called mu, nominal one, from zero to five. Second line: an OverallSys called eff, zero point nine and one point one: the factors at alpha minus one and plus one.** \[PAUSE\] The other three lines are yours: k b on the background, in both channels, and the HistoSys.

*IT: scrivi dal vivo `s_sig.AddNormFactor("mu", 1, 0, 5)` e `s_sig.AddOverallSys("eff", 0.90, 1.10)`; gli altri tre modifier li fanno loro.*

---

## 11:35 — Hands-on C, first half (slide 27, 30 min)

**\[DO\] slide 27 — Hands-on C**

**SAY:** Part C. First C.2: a few numbers on the templates. Rate or shape? Then C.3: the other modifiers. Then read what HistFactory has built: how many nuisance parameters? \[PAUSE\] Thirty minutes, then a break, then the comparison.

**While walking around:**

- C.2: are the integrals of up and down the same as the nominal? Why? (Pure shape variation.)
- C.3: `kb` in the CR with **the same name and range** as in the SR.
- C.3: `HistoSys`: low = down template, high = up template.
- After C.3: three nuisance parameters. With four, `kb` is not shared: a different name in the CR.
- What did HistFactory create that you did not write? (`alpha_eff`, `alpha_shape`, their global observables `nom_alpha_*` and the constraints.)

---

## 12:05 — BREAK (10 min)

**SAY:** Short break. We restart at quarter past twelve with the comparison.

---

## 12:15 — Hands-on C, second half (25 min)

**SAY:** Now the comparison. C.4: the fit of HistFactory, and your conversion: epsilon and lambda of Part A into alpha eff and alpha shape, with their errors. Then the table and the plot. C.5: the cell of Part B, copied, with the names of HistFactory. Then the questions. \[PAUSE\] **The question is: is it the same likelihood? How close are the numbers, and why are they not identical?**

*IT: conversione ε, λ → α (con errori); tabella e plot; calcolatori sul modello HistFactory; stessa verosimiglianza? perché non identici?*

**Expected (to verify on your machine):** $\hat\mu$, $\hat k_b$ within half a sigma; errors within 15 %, slightly larger in HistFactory; $\hat\alpha$ within 0.5; interval, $Z_0$ and limits close.

**While walking around:**

- Conversion: $\hat\alpha_{\rm eff}=(\hat\epsilon-1)/0.10$, error $\sigma_{\hat\epsilon}/0.10$; $\hat\alpha_{\rm shape}=(\hat\lambda+0.030)/0.005$, error $\sigma_{\hat\lambda}/0.005$.
- Why are the HistFactory errors slightly larger? (Counts, not events.)
- Which difference is the interpolation? (`alpha_eff` with `OverallSys`: exponential interpolation, not linear in $\epsilon$.)
- If the background had no formula, which parts could you still do? (All of Part C.)
- Fast students: the optional binned fit; the `StatError` questions; the optional notebooks.

**\[DO\] slide 28 — Key Takeaways C (2 min)**

**SAY:** The same likelihood, with formulas or with histograms: the results agree, up to events against counts and the interpolation. A systematic is a nuisance parameter; standardised, plus or minus one gives the templates. Rate and shape are different variations. And for the tools: Measurement, Channel, Sample, the modifiers, and a workspace ready for the calculators. **The same engines run under the LHC frameworks.**

---

## 12:40 — What next (slides 29–33, 10 min)

*Slides 29 and 30 are optional: say one sentence each, or skip to slide 31.*

**\[DO\] slide 29 — Finite MC statistics (optional: can be skipped)**

**SAY (one sentence):** A template from a simulation has a finite number of events: HistFactory adds one parameter per bin, gamma, with a Poisson constraint. It is the on/off problem of Lab 2, with the Monte Carlo as control region. The questions are at the end of the notebook, optional.

**\[DO\] slide 30 — Optional material (optional: can be skipped)**

**SAY:** Two optional notebooks, not required. One: a signal whose shape and rate depend on the parameters, a neutrino oscillation. HistFactory cannot write it; RooFit can. Two: HistFactory on real CMS data, the Higgs to four leptons. **They are not required for the submission.**

**\[DO\] slide 31 — You have the model: now explore it**

**SAY:** Today you built a workspace and a ModelConfig. With them you can use all the tools of RooStats. Toys instead of asymptotic formulae: the FrequentistCalculator. Feldman–Cousins intervals. Bayesian intervals: the BayesianCalculator, or Markov chains with MCMC. \[PAUSE\] **The model is the same; the question changes.** But the tools are not interchangeable: a Bayesian credible interval is not a confidence interval, and you must choose the prior. \[PAUSE\] These are the tools of the LHC analyses: now you have them.

*IT: con workspace e ModelConfig si usano tutti i calcolatori; il modello è lo stesso, cambia la domanda; non intercambiabili: intervallo credibile ≠ intervallo di confidenza, prior da scegliere.*

**\[DO\] slide 32 — Beyond this course**

**SAY:** We did not have time for many topics. The look-elsewhere effect, when you search in many places. Unfolding, to correct for the detector. Multivariate analysis and machine learning. Feldman–Cousins and coverage. Combinations of measurements. Goodness of fit. Data-driven backgrounds, sPlot. \[PAUSE\] I will put this list on the course page, with references.

**\[DO\] slide 33 — Further reading**

**SAY:** **One reference for all of this: the statistics review of the Particle Data Group.** Chapter forty, updated at every edition. Short, dense, and written for our community.

---

## 12:45 — Wrap-up and questionnaire (slide 34, 15 min)

**SAY:** Let's finish the course. \[PAUSE\] You can now write a shape model with a signal region, a control region and nuisance parameters. You can build the binned version from histograms and check it. You can make statements with RooStats: an interval, a significance, a limit. And you can read a HistFactory workspace, as the experiments publish them. \[PAUSE\] Submission: the exercise notebook, Parts A, B and C, on Virtuale. Everything marked optional is not required. In total: two notebooks out of three for each of the first three labs, plus the exercise of Lab 4. The solutions of Lab 4 are published after the lab. \[PAUSE\] **Now, please, the questionnaire: ten minutes. Your answers decide what I change next year.** Thank you very much. It was a pleasure.

*IT: competenze; consegna exercise.ipynb (A, B, C) su Virtuale; opzionali non richiesti; regola 2/3 + esercizio Lab 4; soluzioni dopo il lab; questionario 10 min.*

---

## Emergency notes

- **Running late?** In the talks, skip the slides marked "optional" (15, 22, 29, 30). In Part A, give the solution of A.2 on the screen (it is Lab 1). In Part C, the optional binned fit and the `StatError` questions are not required. Never skip the comparison (C.4–C.5) and the questionnaire.
- **Early?** Open the optional binned fit on the screen, or read one question of `StatError` with the class.
- **The simultaneous fit or the dataset gives errors?** The dataset is built with `Index` and `Import` from the two generated datasets, on the same observable `m`. Check that `model.addPdf(..., "SR")` uses the labels of the category. Say: Please read me the first error line.
- **A check of A.2 fails with "None"?** A TODO is still `None`, or the name of the RooFit object differs from the Python variable.
- **The calculators give strange numbers?** Check the snapshots, the order of the arguments (asymptotic Z: `(data, mc, mc_b)`; limit: `(data, mc_b, mc)`), and the range of the scan. If the limit is at the edge, widen it.
- **The HistFactory build fails?** Typical: a histogram not owned by HistFactory (the loop with `SetOwnership`), a name used twice, or a `HistoSys` added before `SetHistoLow/High`.
- **Four nuisance parameters in HistFactory?** `kb` has a different name (or a typo) in the CR.
- **The comparison plot (C.4) fails?** The names of the HistFactory objects (`channelCat`, `obs_x_SR`) depend on the version: print `ws_hf.Print()` and use the names shown. The comparison table is enough.
- **The two columns differ more than the checks allow?** Look at which parameter: for `alpha_eff` it is the interpolation of `OverallSys`. Say: This is the convention of HistFactory. If the checks are too tight on your machine, widen them in both notebooks.
- **A student asks about RDataFrame, Vary or TMVA?** Say: Good question. There is a notebook in the optional folder. Come to me after the lab.
- **A student asks about the exam?** Say: When the required notebooks are in, your lab work counts as done and you can take the written exam. Details are in the course page.

---

## Setup reminders (laptops and Codespaces)

**SAY (at the start):** A practical point for today. The notebook builds a full model and runs several calculators: some cells take some seconds, the limit scans about a minute each. Please be patient, and do not close the notebook while a cell is running. If ROOT does not work on your laptop, please use Codespaces in the browser. \[PAUSE\] When you finish, download your notebook, and upload it on Virtuale. Then stop your codespace.

*IT: qualche secondo per cella, scan CLs circa un minuto ciascuno; piano B Codespaces; scaricare il notebook, caricarlo su Virtuale, fermare il codespace.*

**Notes for you:**

- The notebook writes files in `results/` (workspaces of HistFactory): the working folder must be writable.
- Students in Codespaces download the notebook before uploading it on Virtuale.
- If a student sees a crash in HistFactory or RooStats on their own laptop, ask for the ROOT version, compare it with the Codespace, and suggest to continue there.

| Situation | Say | IT |
| --- | --- | --- |
| Prepare | Please run the notebook from the top. | Eseguite il notebook dall'inizio |
| Slow | This step takes a minute. Please be patient. | Ci vuole un minuto |
| Version | Which ROOT version do you have? | Che versione di ROOT? |
| Fallback | Please continue in Codespaces. | Continuate in Codespaces |
| Upload | Please upload the exercise notebook on Virtuale. | Caricate il notebook dell'esercizio su Virtuale |
| Stop | Please stop your codespace. | Fermate il codespace |
