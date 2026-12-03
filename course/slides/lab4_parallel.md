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

Today closes the chain: the **same model**, analytic and **binned**, and the **upper limit**.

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
| 9:20 | Talk A: why HistFactory, the same model twice |
| 9:40 | Hands-on A1 (1): analytic model, templates, HistFactory, S+B and control region |
| 10:30 | **Break (10 min)** |
| 10:40 | Talk B: from the model to a result ($\text{CL}_s$) |
| 10:55 | Hands-on A1 (2): systematics, MC statistics, MINOS, $Z_0$, limit |
| 11:45 | **Break (10 min)** |
| 11:55 | Open lab: finish A1; optional A2, B |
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
- each systematic has its own constraint $c_j$; one source moves several samples and channels
- the finite size of the MC sample is an uncertainty too

**HistFactory** writes this likelihood from histograms
([CERN-OPEN-2012-016](https://cds.cern.ch/record/1456844/files/CERN-OPEN-2012-016.pdf); same model in pure Python: [`pyhf`](https://pyhf.readthedocs.io/en/v0.7.6/intro.html)).

---

# Today: the same model, twice

We write a model **analytically** (RooFit), extract **templates** from it, and build the **same model** with HistFactory. The two must agree.

| | RooFit, analytic | HistFactory, templates |
|---|---|---|
| model | `RooSimultaneous` of extended pdfs × constraints | `Measurement`, `Channel`, `Sample` |
| signal yield | $\nu_s=\mu\,N_s\,(1+0.1\,\alpha_{\rm eff})$ | `NormFactor` `mu` × `OverallSys` `eff` |
| background shape | `RooExponential`, slope $c_0+\delta c\,\alpha_{\rm shape}$ | `HistoSys` `shape` |
| background rate | $\nu_b=k_bN_b$, $\nu_{\rm CR}=\tau k_bN_b$ | `NormFactor` `kb`, same name in SR and CR |
| constraints | `RooGaussian` + global observables | automatic: `alpha_eff`, `alpha_shape` |
| data | events | counts per bin |

Same parameter names on both sides: `mu`, `kb`, `alpha_eff`, `alpha_shape`.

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
| $\gamma_{cb}$ | `StatError` | one factor per bin, shared by the samples with `StatError`: finite MC statistics | Poisson |

- Same name in two channels = **same parameter**: a control region (the on/off problem of Lab 2, with histograms)
- Several channels are fitted together (`RooSimultaneous`): see *Generalizations* and *Use cases* in CERN-OPEN-2012-016

---

# Templates: the integral of the pdf in each bin

Today the "simulation" is the analytic model itself:

- template: $\nu^0_{sb}=N_s\displaystyle\int_{\rm bin\ b}f_s(x)\,dx$ (`createIntegral`, one named range per bin)
- `HistoSys`: the same integral at $\alpha_{\rm shape}=\pm1$ (down, up)
- `OverallSys`: the signal yield at $\alpha_{\rm eff}=\pm1$
- control region: a channel with **one bin**, $\tau N_b$

In a real analysis the templates come from simulation: no formula, only histograms. **The model is the same: only the origin of $\nu^0$ changes.**

The up/down templates come from reweighting the same events, in one loop (`RDataFrame.Vary`: [ROOT Team course](../../third_party/root-cpp-course-roofit/README.md), backup).

---

# Template histograms and MC statistics

**Template** from a simulation: $\nu^0_b=\sum_{i\in b}w_i$, with uncertainty $\delta_b=\sqrt{\sum_{i\in b}w_i^2}$.

$\gamma_b$ (nominal 1) is a nuisance parameter with an auxiliary measurement:

$$c(\gamma_b)=\text{Pois}\big(m_b\,|\,\gamma_b\tau_b\big),\qquad \tau_b=m_b=(\nu^0_b/\delta_b)^2$$

It is the on/off problem of Lab 2, with the MC as control region (Barlow–Beeston).

- The analytic model has an exact shape: **no $\gamma_b$**. `StatError` describes the finite sample, it is a systematic of the template method
- ROOT freezes $\gamma_b$ if $\delta_b/\nu^0_b<$ `RelErrorThreshold` (default 0.05), and its default constraint is Gaussian: set both, `SetStatErrorConfig(0.0, "Poisson")`

*Reference: R. Barlow, C. Beeston, Comput. Phys. Commun. 77 (1993) 219; J. Conway, [arXiv:1103.0354](https://arxiv.org/abs/1103.0354).*

---

# Same likelihood? What can differ

| Source | Effect | In the exercise |
|---|---|---|
| unbinned vs binned | information inside the bin is lost | fit 1 vs fit 2 |
| density at the bin centre vs bin average | the pdf must be **integrated** in the bin | `RooBinSamplingPdf` |
| interpolation | `HistoSys`, `OverallSys` interpolate between templates; the exact pdf is not linear | step 4, question 3 |
| constants in the NLL | compare parameters, errors, $\Delta\text{NLL}$: not the absolute NLL | `show` |

Three fits at every step: **analytic unbinned**, **analytic binned**, **HistFactory**. The last two are the same likelihood.

---

# Same likelihood, different file format

- ROOT: `hist2workspace` or the C++/Python API → RooFit workspace
- `pyhf`: the same model in JSON, pure Python
- Both implement the same likelihood, cross-checked by the LHC experiments

What you learn today is what ATLAS and CMS use to publish their statistical models.

---

<!-- _class: lead -->
# Hands-on A
## The same model, twice

---

# Exercise A1 (≈ 95 min, in two parts)

Notebook: [`course/lab4/ex_A1.ipynb`](../lab4/ex_A1.ipynb)

**Part 1**
1. Read the analytic model (given): every line has a counterpart in HistFactory
2. **Templates** from the model: the integral in each bin, up/down at $\alpha=\pm1$ (we write the first lines together, 5 min)
3. Build the `Measurement`: `NormFactor`, `OverallSys`, `HistoSys`
4. Step 1: S+B. Step 2: + control region

**Part 2**
5. Step 3: + efficiency. Step 4: + shape
6. Finite MC statistics: `StatError`
7. MINOS and $Z_0$ on both models. **Upper limit** with $\text{CL}_s$

---

# Reading the notebook: three fits at every step

| Step | Switches | New in the model |
|---|---|---|
| 1 | signal + background | `mu`, `kb` |
| 2 | + control region | `kb` in two channels |
| 3 | + efficiency | `alpha_eff`: `OverallSys` |
| 4 | + shape | `alpha_shape`: `HistoSys` |
| 5 | MC templates, `StatError` | $\gamma_b$ (HistFactory only) |

Every table prints `mu`, `kb`, `alpha_*` with their errors for the three fits, and every step ends with `PASS` checks: binned analytic = HistFactory.

---

### Key Takeaways from Hands-on A1

**Statistics**
- With templates = integrals of the pdf in the bins, the analytic **binned** model and the HistFactory model are the **same likelihood**: same $\hat\mu$, same errors
- Binning costs a little information; interpolation of the systematics is a **convention**, not a bug
- A systematic is a nuisance parameter with a constraint: the error on $\mu$ grows with each source. `StatError` describes the finite MC sample
- $\text{CL}_s$ is conservative where the experiment has no sensitivity

**Tools**
- `createIntegral` with named ranges; `RooBinSamplingPdf`; `RooSimultaneous`, global observables
- `Measurement`, `Channel`, `Sample`: `AddNormFactor`, `AddOverallSys`, `HistoSys`, `ActivateStatError`
- `HypoTestInverter` with `UseCLs(True)`, two `ModelConfig`s with a snapshot of $\mu$

---

<!-- _class: lead -->
# Talk B
## From the model to a result

---

# Talk B

Slides: [`lab4_cls.md`](./lab4_cls.md) ($Z$, interval, $\text{CL}_s$, `HypoTestInverter`).
Done in [Exercise A1](../lab4/ex_A1.ipynb), step A1.9.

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
- Optional material: [`course/optional/`](../optional/) (ROOT Team toy with `Vary`, TMVA demo, speed test, convolution, template toy from numpy)
- Short anonymous feedback form (5 questions)

Thank you!
