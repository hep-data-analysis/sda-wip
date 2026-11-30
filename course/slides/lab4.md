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

Today closes the chain: **binned models** built from histograms, and the **upper limit**.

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
| 9:20 | Talk A: why HistFactory, from the full model to the binned model |
| 9:40 | Hands-on A1 (1): signal + background, `NormFactor`, `StatError`, MINOS |
| 10:30 | **Break (10 min)** |
| 10:40 | Talk B: from the model to a result ($Z$, interval, $\text{CL}_s$) |
| 10:55 | Hands-on A1 (2): `OverallSys`, `HistoSys`, upper limit. Then A2 |
| 11:45 | **Break (10 min)** |
| 11:55 | Open lab: finish A1, A2, optional B |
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
| $\phi_s$ | `NormFactor` | free scale factor ($\mu$, `kZZ`) | none |
| $\eta_s(\alpha)$ | `OverallSys` | normalisation, interpolated between $1\pm\epsilon$ | Gaussian |
| $\sigma_{scb}(\alpha)$ | `HistoSys` | shape, interpolated between down/up templates | Gaussian |
| $\gamma_{cb}$ | `StatError` | one factor per bin, shared by the samples with `StatError`: finite MC statistics | Poisson |

- Same name in two channels = **same parameter**: a control region (the on/off problem of Lab 2, with histograms)
- Several channels are fitted together (`RooSimultaneous`): see *Generalizations* and *Use cases* in CERN-OPEN-2012-016
- Where the up/down templates come from: reweighting the same events in one loop, `RDataFrame.Vary` ([ROOT Team course](../../third_party/root-cpp-course-roofit/README.md), backup)

---

# Template histograms and MC statistics

**Template**: $\nu^0_b=\sum_{i\in b}w_i$, with uncertainty $\delta_b=\sqrt{\sum_{i\in b}w_i^2}$.

$\gamma_b$ (nominal 1) is a nuisance parameter with an auxiliary measurement:

$$c(\gamma_b)=\text{Pois}\big(m_b\,|\,\gamma_b\tau_b\big),\qquad \tau_b=m_b=(\nu^0_b/\delta_b)^2$$

It is the on/off problem of Lab 2, with the MC as control region (Barlow–Beeston).

ROOT freezes $\gamma_b$ if $\delta_b/\nu^0_b<$ `RelErrorThreshold` (default 0.05), and its default constraint is Gaussian: set both, `SetStatErrorConfig(0.0, "Poisson")`.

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
## Signal and background from histograms

---

# Exercise A1 (≈ 75 min, in two parts)

Toy templates from a weighted simulation, one channel, signal + background.

1. Build the `Measurement`: `NormFactor` $\mu$ on the signal, `StatError` (we write the first lines together, 5 min)
2. Fit: HESSE and **MINOS**. Significance of $\mu=0$
3. Add `OverallSys` (signal efficiency), then `HistoSys` (background shape). What changes in the profile of $\mu$, and in the error?
4. **Upper limit** with $\text{CL}_s$ on background-only data

Notebook: [`course/lab4/ex_A1.ipynb`](../lab4/ex_A1.ipynb)

---

# Exercise A2 (≈ 25 min)

A signal whose **shape and rate** depend on the parameters: $\nu_s(\Delta m^2,\sin^22\theta)$, with the template $\phi(E)$ and $\sin^2(1.27\,\Delta m^2L/E)$.

1. Template as `RooHistFunc`, shape as `RooWrapperPdf`, yield as `RooFormulaVar`
2. Fit, HESSE and MINOS on $(\Delta m^2,\sin^22\theta)$
3. Profile and contour: the degeneracy between rate and shape

HistFactory scales a template or interpolates between templates: it cannot express this. Plain RooFit can.

Notebook: [`course/lab4/ex_A2.ipynb`](../lab4/ex_A2.ipynb)

---

### Key Takeaways from Hands-on A

**Statistics**
- The binned likelihood is a product of **Poisson terms**, one per bin, times the constraints. The templates are known only up to their **MC statistics** ($\gamma_b$): the error on $\mu$ grows
- A systematic is a **nuisance parameter** with a constraint: it widens the profile of $\mu$. MINOS follows the real curve
- $\text{CL}_s$ is conservative where the experiment has no sensitivity: the observed limit stays above what the sensitivity allows

**Tools**
- `Measurement`, `Channel`, `Sample`: `AddNormFactor`, `ActivateStatError`, `AddOverallSys`, `HistoSys`
- `HypoTestInverter` with `UseCLs(True)`; two `ModelConfig`s with a snapshot of $\mu$
- Parameter-dependent shape and rate: `RooHistFunc`, `RooFormulaVar`, `RooWrapperPdf`

---

<!-- _class: lead -->
# Talk B
## From the model to a result

---

# Talk B

Slides: [`lab4_cls.md`](./lab4_cls.md) ($Z$, interval, $\text{CL}_s$, `HypoTestInverter`).

---

<!-- _class: lead -->
# Hands-on B (optional)
## HistFactory on CMS $H\to4\ell$

---

# The case

CMS Open Data, $H\to ZZ^*\to4\ell$ ([arXiv:1207.7235](https://arxiv.org/abs/1207.7235)). Real data and simulated templates.

| | Signal region | Control region |
|---|---|---|
| range | $70$–$181$ GeV, 37 bins | $m_{4\ell}>181$ GeV, **1 bin** |
| data | 102 events | 176 events |
| samples | $H\to4\ell$, $ZZ$, DY, $t\bar t$ | the same |

- Signal: $\mu$ (`NormFactor`)
- $ZZ$: `kZZ` (`NormFactor`) **shared** by both channels: the control region measures it
- Other backgrounds: from simulation

---

# Exercise B (optional, for willing students)

1. Build the `Measurement`: two channels, four samples, shared `kZZ`
2. Fit: $\hat\mu$, $\hat k_{ZZ}$. Compare with the fit **without** control region ($k_{ZZ}=1$)
3. 68 % interval on $\mu$, significance of $\mu=0$ (RooStats, as in Lab 3)
4. Add a 5 % luminosity uncertainty (`OverallSys`; **illustrative size**). What changes?
5. Slice vs profile of $\mu$: how correlated are $\mu$ and $k_{ZZ}$?

Notebook: [`course/lab4/ex_B.ipynb`](../lab4/ex_B.ipynb)

---

### Key Takeaways from Hands-on B

**Statistics**
- A **control region** constrains a background normalisation that the signal region shares. A **shared `NormFactor`** (same name in two channels) is **one** parameter
- A **luminosity uncertainty** is a global nuisance parameter that scales all the samples

**HistFactory**
- Two channels in one `Measurement`; `AddNormFactor("kZZ", 1, 0.1, 3)` on ZZ in both
- The workspace goes straight into RooStats

---

# Wrap-up and feedback

**You can now**
- write the full model: marked Poisson, nuisance parameters, constraints, control regions
- build the binned version from histograms, fit it, and validate it with toys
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
