---
marp: true
theme: default
paginate: true
math: katex
header: "Statistical Data Analysis — Lab 4"
style: |
  section { font-size: 25px; }
  section.lead h1 { font-size: 46px; }
  code { font-size: 0.85em; }
  table { font-size: 0.78em; }
---

<!-- _class: lead -->
<!-- _paginate: false -->
# Lab 4 — HistFactory and upper limits
**Statistical Data Analysis for Nuclear and Subnuclear Physics — Module 3**

G. Sirri · Hands-on session · 9:15–13:15

---

# Recap (5 minutes)

Discuss in pairs, then we compare:

1. What is the difference between an auxiliary measurement and a constraint term?
2. In the on/off model, why is the control region a data channel rather than a Gaussian constraint?
3. What does diagonalising a covariance matrix achieve? How many nuisance parameters are needed?
4. What is the role of a global observable in a constrained likelihood?

---

# Recap: answers

1. An auxiliary measurement is data included in the likelihood; a constraint is a likelihood term summarising an external measurement.
2. The control region contains observed events/counts, so its Poisson likelihood belongs in the data model.
3. Diagonalisation expresses correlated uncertainties in independent nuisance coordinates; the number of independent parameters is the rank of the covariance matrix.
4. A global observable represents the measured auxiliary quantity and is held fixed in the fit (and treated appropriately in toy generation).

Today we use these ideas in models with event distributions and binned templates.

---

# Solutions of Lab 3 (15 minutes)

We will review the three Lab 3 exercises, focusing on modelling choices and interpretation.

- **A — On/off with a Gaussian constraint:** compare the auxiliary Poisson measurement with its Gaussian approximation, especially for a low-count control region.
- **B — ModelConfig and hypothesis test:** identify POI, nuisance parameters, observables and global observables; interpret the interval and background-only test.
- **C — Correlated systematics:** connect the covariance matrix, its rank and the independent nuisance parameters used in the model.

The aim is to resolve conceptual and implementation questions before moving from counting models to shape models.

---

# Today's schedule

| Time | Activity |
|---|---|
| 9:15 | Recap |
| 9:20 | Solutions of Lab 3 |
| 9:35 | **Talk A:** from counting likelihoods to analytic shape models |
| 10:00 | **Hands-on A:** build the analytic RooFit model |
| 10:40 | **Break (15 min)** |
| 10:55 | **Talk B:** RooStats, intervals and upper limits |
| 11:10 | **Hands-on B:** inference with the analytic model |
| 11:50 | **Break (10 min)** |
| 12:00 | **Talk C:** templates and HistFactory |
| 12:20 | **Hands-on C:** template extraction and HistFactory comparison |
| 13:05 | Wrap-up |

---

<!-- _class: lead -->
# Talk A
## From counting models to analytic shape models

---

# From a counting likelihood to an extended shape likelihood

In Lab 3, a channel was described by a Poisson count and constraint terms. With an event-level observable $m$, the extended likelihood also uses the distribution of the events:

$$
L(\mu,\theta)=e^{-\nu(\mu,\theta)}\prod_{i=1}^{n}\nu(\mu,\theta)f(m_i\mid\mu,\theta)\;\prod_j C_j(a_j\mid\theta_j).
$$

Here $\nu$ is the expected event yield, $f$ is a normalized shape PDF, and $a_j$ are global observables associated with auxiliary measurements.

**New ingredient:** the model describes both how many events are expected and where they lie in the observable distribution.

---

# Signal region: signal plus background

Consider an invariant-mass distribution in the signal region (SR):

- signal: Gaussian peak near $125$ GeV;
- background: exponential mass distribution;
- signal yield: $\nu_s=100\mu\epsilon$;
- background yield: $\nu_b=2000k_b$.

The SR intensity is

$$
\lambda_{\rm SR}(m)=\nu_s f_s(m)+\nu_b f_b(m;c),
$$

and the total expected yield is $\nu_{\rm SR}=\nu_s+\nu_b$.

In RooFit, `RooAddPdf` combines the component PDFs and their expected yields. This is an extended model.

---

# Add the control region as a second channel

The control region (CR) contains background events only, with expected count

$$
\nu_{\rm CR}=\tau k_bN_b,\qquad \tau=0.25.
$$

The same $k_b$ appears in SR and CR. The CR is therefore an additional data channel, not a Gaussian constraint on $k_b$.

$$
L_{\rm data}=L_{\rm SR}(m\mid\mu,k_b,\epsilon,c)\;L_{\rm CR}(m\mid k_b).
$$

- SR: signal plus background mass distribution.
- CR: background-only measurement.
- Shared $k_b$: the CR data constrain the background normalization in SR.

---

# One simultaneous model in RooFit

`RooSimultaneous` selects the appropriate PDF according to a channel category:

<pre>
          RooSimultaneous
             /      \\
           SR        CR
       signal+bkg  bkg only
             \\      /
          shared kb
</pre>

The constraint PDFs are multiplied into the simultaneous data model:

$$
L=L_{\rm SR}\,L_{\rm CR}\,C_\epsilon(\epsilon)\,C_c(c).
$$

This is the same likelihood-level idea as combining channels in Lab 3, now represented explicitly in RooFit.

---

# Keep the physical nuisance parameters first

For the analytic RooFit model, use the physical quantities:

$$
C_\epsilon=\mathcal N(\epsilon_0\mid\epsilon,\Delta\epsilon),\qquad
C_c=\mathcal N(c_0\mid c,\Delta c).
$$

The auxiliary measurements $\epsilon_0$ and $c_0$ are global observables; $\epsilon$ and $c$ are fitted nuisance parameters.

This is deliberately close to Lab 3: the constraint is the likelihood for an external auxiliary measurement.

---

<!-- _class: lead -->
# Hands-on A
## Build and fit the analytic RooFit model

---

# Exercise A · Analytic model (40 minutes)

In the student notebook, build the model in the following order:

1. Define the observable, POI, background scale and physical nuisance parameters.
2. Build the SR signal and background PDFs and combine them with `RooAddPdf` and expected yields.
3. Build the CR background-only model, using the same $k_b$.
4. Define the Gaussian constraints and global observables.
5. Combine SR and CR with `RooSimultaneous`; include the constraints in the full likelihood.
6. Generate toy data, fit, and inspect the supplied SR plot.

**Check:** explain why the CR is a second channel and why the model is extended.

`RooExtendPdf` is an alternative for a single extended component; here we use `RooAddPdf`, which students already know.

---

# What to inspect after the fit

- Does the fit recover the nominal signal strength and background scale within statistical fluctuations?
- Does the CR constrain the shared background scale $k_b$?
- Are the Gaussian constraints centred on the auxiliary measurements?
- Does the fitted SR curve describe both the peak and the background?

Do not expect every toy fit to return the generating values exactly.

---

<!-- _class: lead -->
# Talk B
## RooStats: intervals, discovery and upper limits

---

# One model, three statistical questions

| Question | Statistical statement | RooStats tool |
|---|---|---|
| Which values of $\mu$ are compatible with the data? | confidence interval | `ProfileLikelihoodCalculator` |
| Is the background-only hypothesis compatible with the data? | p-value and discovery significance $Z_0$ | `AsymptoticCalculator` or profile likelihood |
| How large can $\mu$ be? | upper limit | `HypoTestInverter` with `CLs` |

RooFit builds the likelihood. RooStats uses the model roles and data to answer the statistical question.

---

# ModelConfig: tell RooStats the roles

| Model ingredient | `ModelConfig` role |
|---|---|
| full PDF | `SetPdf` |
| signal strength $\mu$ | parameter of interest |
| $k_b,\epsilon,c$ | nuisance parameters |
| mass and channel category | observables |
| $\epsilon_0,c_0$ | global observables |

The model is unchanged: `ModelConfig` describes what each component means to RooStats.

---

# Discovery: test the background-only hypothesis

- Null hypothesis: B, $\mu=0$.
- Alternative hypothesis: S+B, typically $\mu=1$.

The p-value under the background-only hypothesis is converted to a significance $Z_0$.

For the asymptotic calculator, provide the alternative and null `ModelConfig`s in that order. The test statistic is based on the profile likelihood ratio.

---

# Exclusion: set an upper limit with CLs

For a tested signal strength $\mu$:

- Null hypothesis: S+B at that $\mu$.
- Alternative hypothesis: B.

The argument order is therefore reversed relative to the discovery test.

`HypoTestInverter` scans $\mu$, and `UseCLs(True)` requests the CLs construction. CLs avoids excluding signal hypotheses in regions where the experiment has little sensitivity.

---

<!-- _class: lead -->
# Hands-on B
## Inference with the analytic model

---

# Exercise B · RooStats (40 minutes)

Using the fitted analytic model from Hands-on A:

1. Import the model and data into a `RooWorkspace`.
2. Define and inspect the `ModelConfig`: POI, nuisance parameters, observables and global observables.
3. Calculate the 68.3% profile-likelihood interval on $\mu$.
4. Test the background-only hypothesis and record $Z_0$ and the p-value.
5. Calculate the 95% CLs upper limit; plot the CLs scan.
6. Explain why the discovery and exclusion tests use opposite null/alternative assignments.

The calculator code is written sequentially in the notebook: run and adapt each step rather than wrapping it in a helper function.

---

# Interpret the three results

- **Interval:** which signal strengths are compatible with the observed data?
- **Discovery:** how incompatible are the data with $\mu=0$?
- **Upper limit:** what signal strength is still allowed by the CLs criterion?

These are different questions, even though they use the same likelihood.

---

<!-- _class: lead -->
# Talk C
## From analytic PDFs to templates and HistFactory

---

# Why use templates?

In realistic analyses, a distribution often comes from detector simulation and has no convenient analytic expression.

Instead of specifying a continuous PDF, we can use histograms:

- nominal signal and background templates;
- systematic up/down templates;
- observed data histograms.

HistFactory builds a binned likelihood from channels, samples and modifiers. Template extraction in today's exercise is an intermediate step, not a third model representation.

---

# From a physical nuisance to a standardized nuisance

In RooFit we used the physical parameter $\epsilon$ with an auxiliary Gaussian measurement:

$$
C(\epsilon)=\mathcal N(\epsilon_0\mid\epsilon,\Delta\epsilon).
$$

Define its relative uncertainty $\delta_\epsilon=\Delta\epsilon/\epsilon_0$ and the standardized coordinate

$$
\alpha_\epsilon=\frac{\epsilon/\epsilon_0-1}{\delta_\epsilon},\qquad
\epsilon=\epsilon_0(1+\delta_\epsilon\alpha_\epsilon).
$$

Then $\alpha_\epsilon\sim\mathcal N(0,1)$.

This is a change of parameterization, not a new uncertainty model.

---

# Standardization is not diagonalization

| Operation | Purpose |
|---|---|
| Standardization | Set the nominal nuisance value to 0 and its Gaussian width to 1. |
| Diagonalization | Replace correlated nuisance coordinates with independent combinations. |

In Lab 3, diagonalization used $\Sigma=AA^T$ and independent standard-normal parameters. Here we standardize individual physical nuisance parameters so that $\alpha=\pm1$ represents a one-standard-deviation variation.

---

# From a continuous shape variation to templates

For the exponential background,

$$
f_b(m;c)\propto e^{cm},\qquad c=c_0+\Delta c\,\alpha_c,
\qquad \alpha_c\sim\mathcal N(0,1).
$$

Create three reference shapes:

- nominal: $\alpha_c=0$;
- up: $\alpha_c=+1$;
- down: $\alpha_c=-1$.

RooFit varies the slope continuously. HistFactory receives the three histograms and interpolates between them.

---

# Rate uncertainty or shape uncertainty?

<pre>
 OverallSys                         HistoSys

 nominal yield = 100                nominal histogram
 up yield      = 110                up histogram
 down yield    =  90                down histogram

 same shape                         bin contents change
 total rate changes                  shape changes
</pre>

| Modifier | Main effect | Inputs |
|---|---|---|
| `OverallSys` | normalization | relative up/down factors |
| `HistoSys` | shape (and possibly rate) | up/down histograms |
| `NormFactor` | free normalization | parameter and range |

A `HistoSys` variation need not preserve the integral. In today's toy, the background integral is kept fixed to isolate a pure shape effect.

---

# The binned likelihood

For each channel $c$ and bin $b$, HistFactory predicts an expected count $\nu_{cb}$:

$$
L_{\rm binned}=\prod_{c,b}\operatorname{Pois}(n_{cb}\mid\nu_{cb})\;\prod_p C_p(0\mid\alpha_p).
$$

The expected bin yields are built from sample templates and modifiers:

| Model ingredient | HistFactory modifier |
|---|---|
| signal strength $\mu$ | `NormFactor` |
| background scale $k_b$ | `NormFactor` |
| efficiency uncertainty | `OverallSys` |
| background shape | `HistoSys` |

The same modifier name in two channels means the same nuisance/normalization parameter is shared.

---

# SR and CR in HistFactory

The channel structure mirrors the RooFit model:

<pre>
              Measurement
              /         \\
             SR          CR
       signal + bkg    bkg only
             \\          /
          shared NormFactor: kb
</pre>

The CR is a second channel with observed data. The same `NormFactor` name `kb` in SR and CR links the background normalization.

---

# What can differ between the fits?

The two models represent the same underlying physics, but exact numerical equality is not guaranteed.

| Difference | Consequence |
|---|---|
| event positions vs bin counts | event positions carry information within a bin |
| template interpolation | HistFactory interpolates between nominal/up/down histograms |
| binning | finite bin width can lose information |
| nuisance coordinates | compare transformed physical parameters, not raw names |

Compare fitted physical quantities, uncertainties and test results. Do not compare absolute NLL values without accounting for constants and conventions.

---

<!-- _class: lead -->
# Hands-on C
## Template extraction and HistFactory comparison

---

# Exercise C · Templates and HistFactory (45 minutes)

1. Generate nominal signal/background templates and background up/down templates at $\alpha_c=\pm1$.
2. Run the supplied plotting cell. Explain which variations change the rate and which change the shape.
3. Build the HistFactory SR and CR channels.
4. Add `NormFactor`, `OverallSys` and `HistoSys` modifiers; verify that `kb` is shared across channels.
5. Build the workspace, inspect the `ModelConfig`, fit and plot the binned model.
6. Repeat the RooStats interval, discovery and CLs calculations.
7. Compare fitted $\mu$, $k_b$, nuisance pulls and inference results with the analytic model. Transform physical RooFit nuisances to standardized coordinates before comparing.

---

# What you should be able to explain

- A control region is an additional channel containing data.
- A constraint summarizes an auxiliary measurement.
- Physical nuisance parameters can be re-expressed as standardized parameters.
- Standardization and diagonalization are different operations.
- `OverallSys` and `HistoSys` encode different systematic variations.
- HistFactory builds a binned likelihood from channels, samples and modifiers.
- RooFit and HistFactory can differ numerically because of binning and interpolation.

---

# Optional extension · Finite MC statistics

A simulated template has finite statistical precision. The per-bin uncertainty can be represented by nuisance parameters and auxiliary constraints (Barlow–Beeston / HistFactory `StatError`).

This differs from a correlated shape uncertainty:
- `HistoSys`: systematic variation of the sample shape;
- `StatError`: finite statistical precision of the simulated template.

Willing students: explain the role of the per-bin nuisance parameter and its auxiliary measurement. No implementation is required.

---

# Wrap-up

**Lab 4 submission:** completed A1 notebook, including plots and printed fit/calculator results.

You can now:
- write an extended likelihood with nuisance parameters and multiple channels;
- use RooStats for intervals, discovery significance and upper limits;
- translate an analytic model into nominal and systematic templates;
- build and inspect a HistFactory model and compare it with RooFit.

Thank you!
