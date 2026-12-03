---
marp: true
theme: default
paginate: true
math: katex
header: "Statistical Data Analysis — Lab 4"
style: |
  section { font-size: 26px; }
  section.lead h1 { font-size: 46px; }
  code { font-size: 0.85em; }
  table { font-size: 0.8em; }
---

<!-- _class: lead -->
<!-- _paginate: false -->
# Lab 4 — HistFactory and limits
**Statistical Data Analysis for Nuclear and Subnuclear Physics — Module 3**
G. Sirri · Hands-on sessions, 9:00–13:00

---

# Recap (5 minutes)

1. Constraint term or auxiliary measurement: which one do you use, and when?
2. A source of systematic uncertainty moves three channels. How many nuisance parameters do you need?
3. Which tool for a discovery, which for an upper limit?

---

# Recap: answers

1. **Auxiliary measurement**: you have the control data, use it. **Constraint term**: you only have its result ($b_0\pm\sigma_b$)
2. **One** nuisance parameter if the source is fully correlated across the channels. In general, the number of nuisance parameters is the **rank** of the covariance matrix
3. **Discovery**: the $p$-value of the background-only hypothesis. **Upper limit**: $\text{CL}_s$, with `HypoTestInverter`

Today closes the chain: **one model**, written analytically, then from **histograms**, and the **upper limit**.

---

# Solutions of Lab 3 (15 minutes)

The solutions are in the `solutions` branch: [`solutions/lab3/`](../solutions/lab3), from today.

- **[A](../solutions/lab3/ex_A_solution.ipynb)**: on/off with a Gaussian constraint, and the significance (A1, A2)
- **[B](../solutions/lab3/ex_B_solution.ipynb)**: `ModelConfig`, intervals, and the significance of the background-only hypothesis (B1–B3)
- **[C](../solutions/lab3/ex_C_solution.ipynb)**: two channels with correlated background: covariance, diagonalisation, rank (C1–C3)

---

# Today's schedule

| Time | |
|---|---|
| 9:00 | Recap and Lab 3 questions |
| 9:20 | Talk A: why HistFactory, one model three ways |
| 9:40 | Hands-on A1 (1): the analytic model, data, fit, workspace |
| 10:30 | **Break (10 min)** |
| 10:40 | Talk B: from the model to a result ($\text{CL}_s$) |
| 10:55 | Hands-on A1 (2): RooStats calculators, templates, HistFactory |
| 11:45 | **Break (10 min)** |
| 11:55 | Open lab: finish A1; optional binned fit, A2, B |
| 12:45 | Wrap-up and feedback |

---

<!-- _class: lead -->
# Talk A
## Why HistFactory

---

# Why HistFactory

The full model of Lab 3:

$$L(\mu,\vec\theta)=\underbrace{\text{Pois}\big(n\,|\,\nu(\mu,\vec\theta)\big)\prod_{i=1}^{n} f(x_i\,|\,\mu,\vec\theta)}_{\text{extended marked Poisson}}\;\times\;\underbrace{\prod_j c_j(a_j\,|\,\theta_j)}_{\text{constraints}}$$

needs $\nu$ and $f$ **in closed form**. In a real analysis:

- $f$ comes from a complex Monte Carlo simulation: no analytic shape, only **histograms**
- shape **and** normalisation change with the parameters
- each systematic has its own constraint $c_j$, and one source moves several samples and channels
- the finite size of the MC sample is an uncertainty too

**HistFactory** writes this likelihood from histograms
([CERN-OPEN-2012-016](https://cds.cern.ch/record/1456844/files/CERN-OPEN-2012-016.pdf); same model in Python: [`pyhf`](https://pyhf.readthedocs.io/en/v0.7.6/intro.html)).

---

# One model, three ways

1. **Analytic model** in RooFit, line by line: signal and background, a control region, the signal strength $\mu$, two nuisance parameters with constraints. Fit, workspace, three RooStats calculators
2. **Templates** extracted from the model (given)
3. **The same model in HistFactory**, built from the templates, with the same calculators. The results must agree

In a real analysis the analytic model rarely exists: the **simulation of the experiment** produces the templates. Step 3 is what you do then.

| | RooFit, analytic | HistFactory, templates |
|---|---|---|
| signal yield | $\nu_s=\mu\,N_s\,(1+0.1\,\alpha_{\rm eff})$ | `NormFactor` `mu` × `OverallSys` `eff` |
| background shape | `RooExponential`, slope $c_0+\delta c\,\alpha_{\rm shape}$ | `HistoSys` `shape` |
| background rate | $\nu_b=k_bN_b$, $\nu_{\rm CR}=\tau k_bN_b$ | `NormFactor` `kb`, same name in SR and CR |
| constraints | `RooGaussian` + global observables | automatic: `alpha_eff`, `alpha_shape` |
| data | events | counts per bin |

---

# From the full model to the binned model

| Full model | Binned model |
|---|---|
| events $i$, marks $x_i$ | bins $b$, one histogram per **channel** $c$ |
| $\text{Pois}(n\,\vert\,\nu)\prod_i f(x_i)$ | $\prod_{c,b}\text{Pois}(n_{cb}\,\vert\,\nu_{cb})$ |
| $\nu f=\sum_k \nu_k f_k$ (components) | $\nu_{cb}=\sum_{s}\nu_{scb}$ (**samples**) |
| $f_k(x)$ analytic | $\nu^0_{scb}$: **template histogram** |
| parameters $\theta$ | free $\vec\phi$, constrained $\vec\alpha$, $\vec\gamma$ |
| constraint $c_j(a_j\vert\theta_j)$ | Gaussian ($\alpha$), Poisson ($\gamma$) |

$$L=\prod_{c,b}\text{Pois}(n_{cb}\,|\,\nu_{cb})\prod_p c_p(a_p\,|\,\alpha_p),\qquad
\nu_{scb}=\gamma_{cb}\,\phi_s\,\eta_s(\vec\alpha)\,\sigma_{scb}(\vec\alpha),\quad \sigma_{scb}(0)=\nu^0_{scb}$$

---

# Reading $\nu_{scb}$: the modifiers

| Symbol | HistFactory | Effect | Constraint |
|---|---|---|---|
| $\phi_s$ | `NormFactor` | free scale factor ($\mu$, `kb`) | none |
| $\eta_s(\alpha)$ | `OverallSys` | normalisation, interpolated between $1\pm\epsilon$ | Gaussian |
| $\sigma_{scb}(\alpha)$ | `HistoSys` | shape, interpolated between down/up templates | Gaussian |
| $\gamma_{cb}$ | `StatError` | one factor per bin: finite MC statistics | Poisson |

- Same name in two channels = **same parameter**: a control region (the on/off problem of Lab 2, with histograms)
- In the exercise: `NormFactor`, `OverallSys`, `HistoSys`. `StatError` is the next step in a real analysis (next slide)
- Several channels are fitted together (`RooSimultaneous`): see *Generalizations* and *Use cases* in CERN-OPEN-2012-016

---

# Templates: from the model, from a simulation

Today the "simulation" is the analytic model itself:

- `generateBinned` with `ExpectedData(True)`: the expected content of each bin, without fluctuations
- moving a nuisance parameter and generating again gives the **up/down templates**: $\alpha_{\rm shape}=\pm1$
- the control region is a channel with **one bin**: $\tau N_b$
- `OverallSys`: the signal yield at $\alpha_{\rm eff}=\pm1$, $1\pm0.1$

In a real analysis the templates come from simulation: no formula, only histograms. **The model is the same: only the origin of the templates changes.**

The up/down templates come from reweighting the same events, in one loop: `RDataFrame.Vary` ([ROOT Team course](../../third_party/root-cpp-course-roofit/README.md), backup).

---

# Same likelihood? What can differ

| Source | Effect |
|---|---|
| events vs counts | the unbinned fit uses the position of each event: slightly smaller error |
| interpolation | `HistoSys`, `OverallSys` interpolate between templates; the exact pdf is not linear |
| constants in the NLL | compare parameters, errors, $\Delta\text{NLL}$: not the absolute NLL |

Optional: fit the analytic model to the **binned** data, integrating the pdf in each bin (`IntegrateBins`). It should be as close to HistFactory as the interpolation allows.

---

# Finite MC statistics (next step)

**Template** from a simulation: $\nu^0_b=\sum_{i\in b}w_i$, with uncertainty $\delta_b=\sqrt{\sum_{i\in b}w_i^2}$.

$\gamma_b$ (nominal 1) is a nuisance parameter with an auxiliary measurement:

$$c(\gamma_b)=\text{Pois}\big(m_b\,|\,\gamma_b\tau_b\big),\qquad \tau_b=m_b=(\nu^0_b/\delta_b)^2$$

It is the on/off problem of Lab 2, with the MC as control region (Barlow–Beeston).

- The analytic model has an exact shape: no $\gamma_b$. `StatError` is a systematic of the template method
- ROOT freezes $\gamma_b$ if $\delta_b/\nu^0_b<$ `RelErrorThreshold` (default 0.05), and its default constraint is Gaussian: set both, `SetStatErrorConfig(0.0, "Poisson")`

*Reference: R. Barlow, C. Beeston, Comput. Phys. Commun. 77 (1993) 219; J. Conway, [arXiv:1103.0354](https://arxiv.org/abs/1103.0354).*

---

# Same likelihood, different file format

- ROOT: `hist2workspace` or the C++/Python API → RooFit workspace
- `pyhf`: the same model in JSON, pure Python
- Both implement the same likelihood, cross-checked by the LHC experiments

What you learn today is what ATLAS and CMS use to publish their statistical models.

---

<!-- _class: lead -->
# Hands-on A
## One model, three ways

---

# Exercise A1, part 1: the analytic model

Notebook: [`course/lab4/ex_A1_v3.ipynb`](../lab4/ex_A1_v3.ipynb)

1. Observables and parameters: $m$, $\mu$ (parameter of interest), $k_b$, $\alpha_{\rm eff}$, $\alpha_{\rm shape}$
2. Signal and background in the SR: yields that **depend on the parameters**
3. **Control region**: a counting channel with $\tau k_bN_b$ (we write this line together, 5 min)
4. Constraints on the nuisance parameters; `RooSimultaneous` times the constraints
5. Toy data, fit, workspace and `ModelConfig`

Every line of the model has a counterpart in HistFactory: keep the table of the previous slides in mind.

---

# Exercise A1, part 2: calculators, templates, HistFactory

1. **Three RooStats calculators**: interval and $Z_0$ (profile likelihood), $Z_0$ (asymptotic), upper limit ($\text{CL}_s$)
2. **Templates** from the model (given): `generateBinned`, up/down at $\alpha_{\rm shape}=\pm1$
3. **HistFactory model** from the templates: `NormFactor`, `OverallSys`, `HistoSys`, with the same parameter names
4. Fit, and the **same calculators**: do the results agree?
5. Optional: binned fit of the analytic model

Every step ends with `PASS` checks.

---

# Three calculators, three questions

| Question | Calculator | Notes |
|---|---|---|
| what is $\mu$? is there a signal? | `ProfileLikelihoodCalculator(data, mc)` | interval at 68 %; null $\mu=0$ gives $Z_0$ |
| is there a signal? | `AsymptoticCalculator(data, alternative = S+B, null = B)` | one-sided; snapshots $\mu=1$, $\mu=0$ |
| how large can $\mu$ be? | `HypoTestInverter(AsymptoticCalculator(data, alternative = B, null = S+B))` | `UseCLs(True)`, scan of $\mu$ |

**The order of the arguments is inverted** between the second and the third.

---

### Key Takeaways from Hands-on A1

**Statistics**
- The same likelihood can be written **with formulas or with histograms**: with templates from the same model, HistFactory reproduces the analytic result (same $\hat\mu$, same errors, same $Z_0$, same limit) up to events-vs-counts and interpolation
- Each systematic is a nuisance parameter with a constraint; a control region measures a shared normalisation
- $\text{CL}_s$ is conservative where the experiment has no sensitivity: the limit stays above what the sensitivity allows

**Tools**
- `RooSimultaneous`, global observables, `RooWorkspace`, `ModelConfig`
- `generateBinned` with `ExpectedData`, `createHistogram`
- `Measurement`, `Channel`, `Sample`: `AddNormFactor`, `AddOverallSys`, `HistoSys`
- `ProfileLikelihoodCalculator`, `AsymptoticCalculator`, `HypoTestInverter`

---

<!-- _class: lead -->
# Talk B
## From the model to a result

---

# Talk B

Slides: [`lab4_cls.md`](./lab4_cls.md) ($Z$, interval, $\text{CL}_s$, `HypoTestInverter`).
Done in [Exercise A1](../lab4/ex_A1_v3.ipynb), step 1.8.

---

# Exercise A2 (optional)

A signal whose **shape and rate** depend on the parameters: $\nu_s(\Delta m^2,\sin^22\theta)$, with the template $\phi(E)$ and $\sin^2(1.27\,\Delta m^2L/E)$.

1. Template as `RooHistFunc`, shape as `RooWrapperPdf`, yield as `RooFormulaVar`
2. Fit, HESSE and MINOS on $(\Delta m^2,\sin^22\theta)$
3. Profile and contour: the degeneracy between rate and shape

HistFactory scales a template or interpolates between templates: it cannot express this. Plain RooFit can.

Notebook: [`course/lab4/ex_A2.ipynb`](../lab4/ex_A2.ipynb)

---

# Exercise B (optional, for willing students)

CMS Open Data, $H\to ZZ^*\to4\ell$ ([arXiv:1207.7235](https://arxiv.org/abs/1207.7235)): real data and simulated templates.

| | Signal region | Control region |
|---|---|---|
| range | $70$–$181$ GeV, 37 bins | $m_{4\ell}>181$ GeV, **1 bin** |
| data | 102 events | 176 events |

- $\mu$ on the signal; `kZZ` on $ZZ$, **shared** by the two channels: the control region measures it
- Fit with and without the control region; interval and significance; a 5 % luminosity uncertainty (**illustrative size**); slice vs profile

Notebook: [`course/lab4/ex_B.ipynb`](../lab4/ex_B.ipynb)

---

# Wrap-up and feedback

**You can now**
- write the full model: marked Poisson, nuisance parameters, constraints, control regions
- build the binned version from histograms and check it against the analytic one
- make statements with RooStats: significance, interval, upper limit
- read a HistFactory workspace and a published statistical model

**Submission**
- Lab 4: **A1**, on **Virtuale**. A2 and B are optional
- In total: 2 of 3 notebooks in each of Labs 1–3, plus A1 of Lab 4
- The solutions of Lab 4 are published after the lab

**Before you leave**
- Optional material: [`course/optional/`](../optional/) (ROOT Team toy with `Vary`, TMVA demo, speed test, convolution)
- Short anonymous feedback form (5 questions)

Thank you!
