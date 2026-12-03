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

G. Sirri · Hands-on session · 9:00–13:00

---

# Today

**From a likelihood written with formulas to a model built from histograms.**

1. Recap: constraints, nuisance parameters, control regions
2. Analytic model in RooFit
3. RooStats: interval, discovery significance, upper limit
4. Template extraction: nominal and systematic variations
5. Template-based model in HistFactory
6. Compare the two representations

---

# Recap: auxiliary measurement or constraint?

If the control data are available, include them in the likelihood as an **additional channel**.

If only the result of an auxiliary measurement is available, represent it with a **constraint term**.

For a nuisance parameter $\epsilon$, with measurement $\epsilon_0\pm\delta_\epsilon$:

$$
C(\epsilon)=\mathcal N(\epsilon_0\mid\epsilon,\delta_\epsilon).
$$

A control region is data. A constraint is a likelihood term summarising an auxiliary measurement.

---

# Recap: correlated systematic uncertainties

A source of uncertainty can affect several samples or channels.

- Fully correlated effect: one shared nuisance parameter.
- Independent effects: separate nuisance parameters.
- General correlations: covariance matrix.

In Lab 3 we diagonalized the covariance matrix and expressed the model in independent coordinates.

Today we will meet a closely related change of coordinates: **standardized nuisance parameters**.

---

<!-- _class: lead -->
# Talk A
## Why HistFactory?

---

# Why HistFactory?

The extended likelihood used in the previous labs can be written schematically as

$$
L(\mu,\theta)=
\underbrace{e^{-\nu(\mu,\theta)}
\prod_i \nu(\mu,\theta)f(x_i\mid\mu,\theta)}_
{\text{extended event-level likelihood}}
\prod_j C_j(a_j\mid\theta_j).
$$

This requires the expected rate $\nu$ and the shape $f$.

In a realistic analysis:
- the shape often comes from a Monte Carlo simulation;
- there may be no useful closed analytic expression;
- systematic variations change both rates and shapes;
- the finite size of the simulated samples also matters.

**HistFactory builds a likelihood from binned templates and their systematic variations.**

---

# One model, two representations

<pre>
   Analytic model (RooFit)
   PDFs + yields + constraints + channels
                 |
                 | generate expected histograms
                 | and systematic variations
                 v
        Template extraction
      nominal / up / down / data
                 |
                 | build samples and modifiers
                 v
   Template-based model (HistFactory)
   channels + samples + modifiers + constraints
                 |
                 v
       Fit and compare results
</pre>

Template extraction is an **intermediate step**, not a third way of writing the likelihood.

In a real analysis, the templates usually come directly from simulated events.

---

# From a counting experiment to a multi-channel model

The on/off model from Lab 2:

$$
L=\operatorname{Pois}(n_{\rm SR}\mid\mu s+k_bb)
\operatorname{Pois}(n_{\rm CR}\mid\tau k_bb).
$$

The control region is not an extra Gaussian constraint: it is a second data channel.

For a mass distribution in SR:

$$
L=L_{\rm SR}(\mu,k_b,\theta)\,
  L_{\rm CR}(k_b)\,
  C(\theta).
$$

- SR: event distribution in $m$
- CR: counting measurement
- $k_b$: same parameter in both channels

In RooFit: `RooSimultaneous`.  
In HistFactory: two `Channel`s with a shared `NormFactor`.

---

# One physical nuisance parameter

In the previous lab, the uncertain physical quantity was $\epsilon$:

$$
C(\epsilon)=\mathcal N(\epsilon_0\mid\epsilon,\delta_\epsilon).
$$

The nuisance parameter is the physical quantity itself. Its nominal value is $\epsilon_0$, and its uncertainty is $\delta_\epsilon$.

For example:

$$
\epsilon_0=1,\qquad \delta_\epsilon=0.10.
$$

---

# Standardized nuisance parameters

Instead of fitting $\epsilon$, define a standardized parameter:

$$
\alpha_\epsilon=
\frac{\epsilon/\epsilon_0-1}{\delta_\epsilon},
\qquad
\epsilon=\epsilon_0(1+\delta_\epsilon\alpha_\epsilon).
$$

The constraint becomes

$$
C(\alpha_\epsilon)=\mathcal N(0\mid\alpha_\epsilon,1).
$$

Now the nominal point is always $\alpha=0$, and one unit corresponds to one standard deviation.

For an additive uncertainty:

$$
\epsilon=\epsilon_0+\delta_\epsilon\alpha_\epsilon.
$$

**This is a change of parameterization, not a change of physics.**

---

# Why use standardized parameters?

- All nuisance parameters have nominal value zero.
- Their Gaussian constraints have unit width.
- The up/down systematic templates correspond naturally to $\alpha=\pm1$.
- Correlated sources can be represented by shared nuisance parameters.
- The convention is convenient for template-based models.

This is conceptually related to the standardization and diagonalization of correlated nuisance parameters in Lab 3.

---

# From a continuous shape variation to templates

Suppose the background is exponential:

$$
f_b(m;c)\propto e^{cm},
\qquad c=c_0+\delta_c\alpha_c.
$$

The three reference shapes are:

- nominal: $\alpha_c=0$;
- up: $\alpha_c=+1$;
- down: $\alpha_c=-1$.

In RooFit, the slope changes continuously.

In HistFactory, the three histograms are supplied and the interpolation between them is handled by the modifier.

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

A `HistoSys` variation need not preserve the integral in general. In today's toy, we keep the background integral fixed to isolate a pure shape effect.

---

# From the full model to the binned model

| Event-level model | Template model |
|---|---|
| events $i$, observable $x_i$ | bins $b$, channels $c$ |
| extended marked Poisson | product of bin-wise Poisson terms |
| component PDFs $f_s(x)$ | sample templates $\nu^0_{scb}$ |
| yields $\nu_s(\theta)$ | modifiers on sample/bin yields |
| constraint terms | Gaussian nuisance constraints |

$$
L_{\rm binned}=
\prod_{c,b}\operatorname{Pois}(n_{cb}\mid\nu_{cb})
\prod_p C_p(0\mid\alpha_p).
$$

---

# Reading the HistFactory modifiers

| Model ingredient | HistFactory | Meaning |
|---|---|---|
| $\mu$ | `NormFactor` | signal strength |
| $k_b$ | `NormFactor` | background scale |
| efficiency uncertainty | `OverallSys` | signal normalization variation |
| background shape | `HistoSys` | up/down shape templates |
| finite MC statistics | `StatError` | per-bin statistical uncertainty |

Same modifier name in two channels means the same parameter is shared.

The CR is a second channel, not a constraint inserted by hand.

---

# The control region in both implementations

<pre>
             RooFit                         HistFactory

     RooSimultaneous                    Measurement
       /       \                         /       \
     SR         CR                     SR         CR
  signal+bkg  bkg only              samples    bkg sample
       \       /                         \       /
       shared kb                         shared kb
</pre>

The shared parameter links the channels.

The CR constrains the background normalization through its own observed count.

---

# Templates: where do they come from?

**In this tutorial:** the analytic model itself generates expected histograms.

- nominal signal and background templates;
- background up/down templates at $\alpha_c=\pm1$;
- observed SR and CR histograms.

**In a real analysis:** templates are generally produced from simulated events, often with event weights or systematic reweighting.

The likelihood does not require the analytic formula that generated the histogram.

---

# What can differ between the fits?

The two models represent the same underlying physics, but exact numerical equality is not guaranteed.

| Difference | Consequence |
|---|---|
| events vs bin counts | event positions carry information within a bin |
| template interpolation | HistFactory interpolates between nominal/up/down histograms |
| binning | finite bin width loses information |
| nuisance coordinates | compare transformed physical parameters, not raw parameter names |

Compare fitted physical quantities, uncertainties, and test results. Do not compare absolute NLL values without accounting for conventions and constants.

---

<!-- _class: lead -->
# Talk B
## From the model to a result

---

# Three statistical questions

| Question | Method | Result |
|---|---|---|
| What values of $\mu$ are compatible with data? | `ProfileLikelihoodCalculator` | confidence interval |
| Is background-only compatible with data? | profile likelihood / `AsymptoticCalculator` | discovery significance $Z_0$ |
| How large can $\mu$ be? | `HypoTestInverter` + `CLs` | upper limit |

An interval, a discovery test, and an exclusion limit are different statistical questions.

---

# Discovery: test the background-only hypothesis

- Null hypothesis: B, $\mu=0$.
- Alternative hypothesis: S+B, typically $\mu=1$.

The p-value under the background-only hypothesis is converted to a significance $Z_0$.

For the asymptotic calculator, provide the alternative and null `ModelConfig`s in that order.

---

# Exclusion: set an upper limit with CLs

For a tested signal strength $\mu$:

- Null hypothesis: S+B at that $\mu$.
- Alternative hypothesis: B.

The argument order is therefore reversed relative to the discovery test.

`HypoTestInverter` scans $\mu$, and `UseCLs(True)` requests the CLs construction.

CLs is designed to avoid excluding signal hypotheses in regions where the experiment has little sensitivity.

---

# Hands-on A1

1. Build the analytic RooFit model: SR, CR and Gaussian constraints.
2. Generate toy data, fit and inspect the SR plot.
3. Build the workspace and `ModelConfig`.
4. Calculate an interval, $Z_0$, and a CLs upper limit.
5. Extract nominal and up/down templates; draw them.
6. Build the HistFactory model with `NormFactor`, `OverallSys`, and `HistoSys`.
7. Fit and compare the results and calculator outputs.

---

# What you should be able to explain

- A control region is an additional channel containing data.
- A constraint summarizes an auxiliary measurement.
- A physical nuisance parameter can be re-expressed as a standardized parameter.
- `OverallSys` and `HistoSys` encode different kinds of systematic variation.
- HistFactory builds a binned likelihood from channels, samples and modifiers.
- RooFit and HistFactory can represent the same model with different numerical details.

---

# Optional extension · Finite MC statistics

A simulated template has finite statistical precision.

The per-bin uncertainty can be represented by nuisance parameters $\gamma_b$, with auxiliary constraints (Barlow–Beeston / `StatError`).

This is distinct from a correlated shape uncertainty:
- `HistoSys`: systematic variation of the sample shape;
- `StatError`: finite statistical precision of the simulated template.

Willing students: explain the role of $\gamma_b$ and its auxiliary measurement.

---

# Wrap-up

**Lab 4 submission:** Exercise A1.

**Optional:** finite-MC-statistics extension for willing students.

You can now:
- write an extended likelihood with nuisance parameters and multiple channels;
- translate a model into nominal and systematic templates;
- build and inspect a HistFactory model;
- use RooStats for intervals, discovery significance and upper limits.

Thank you!
