# Lab 4 — Instructor script and teaching notes

## Teaching objective

The narrative is **build the model analytically in RooFit → perform inference with RooStats → move to templates and HistFactory**. Template extraction is an intermediate step, not a third statistical representation. In real analyses, templates generally come from simulated events.

## Four-hour plan

| Time | Activity | Teaching emphasis |
|---|---|---|
| 09:15–09:20 | Lab 3 recap | auxiliary data vs constraints; global observables; covariance diagonalization |
| 09:20–09:35 | Solutions of Lab 3 | review A, B and C; resolve conceptual questions |
| 09:35–10:00 | Talk A | extended shape likelihood; SR/CR as channels; RooSimultaneous |
| 10:00–10:40 | Hands-on A | construct and fit the analytic RooFit model |
| 10:40–10:55 | Break | |
| 10:55–11:10 | Talk B | RooStats: intervals, discovery and CLs upper limits |
| 11:10–11:50 | Hands-on B | ModelConfig and the three inference questions |
| 11:50–12:00 | Break | |
| 12:00–12:20 | Talk C | nuisance standardization, templates, shape systematics and HistFactory |
| 12:20–13:05 | Hands-on C | template extraction, HistFactory fit and comparison |
| 13:05–13:15 | Wrap-up | questions, submission, optional extension |

If students are slow, prioritize the RooFit model and SR/CR structure in A, the distinction between discovery and exclusion in B, and the mapping of `OverallSys`/`HistoSys` in C. The final HistFactory calculator comparison can be demonstrated by the instructor.

---

## Opening and recap (9:15–9:20)

Use the four recap questions on the slides. Keep answers brief; the goal is to activate the Lab 3 vocabulary, not reteach it. Emphasize that the control region is data and therefore contributes a data likelihood, whereas a constraint summarizes an auxiliary measurement.

## Solutions of Lab 3 (9:20–9:35)

Review A, B and C in that order. For A, compare the exact Poisson auxiliary measurement with its Gaussian approximation at low counts. For B, check the `ModelConfig` roles and the meaning of the background-only p-value. For C, revisit the relation between covariance rank and the number of independent nuisance coordinates.

---

## Talk A — From counting models to analytic shape models (9:35–10:00)

### 1. Extended shape likelihood

Start from the familiar counting likelihood and add the event-level observable. Write the extended likelihood:

$$
L(\mu,\theta)=e^{-\nu(\mu,\theta)}\prod_i\nu(\mu,\theta)f(m_i\mid\mu,\theta)\prod_j C_j(a_j\mid\theta_j).
$$

Explain the roles of expected yield, normalized shape PDF and constraint terms. The novelty is the simultaneous description of event count and event positions.

### 2. SR and CR

Show the SR yields $\nu_s=100\mu\epsilon$ and $\nu_b=2000k_b$. Then write the CR expectation $\nu_{\rm CR}=\tau k_bN_b$. Stress that the same $k_b$ is shared. The CR is not a Gaussian constraint: it is a second data channel with its own observed count/distribution.

### 3. RooSimultaneous

Draw the SR and CR branches of a `RooSimultaneous` on the board. The category selects the channel PDF. The constraints are multiplied into the full likelihood. Use `RooAddPdf` with expected yields for the extended SR and CR models. Mention `RooExtendPdf` only as an alternative for a single extended component; do not teach both APIs.

### 4. Keep physical nuisances in the analytic model

Use $\epsilon$ and $c$ as physical nuisance parameters with Gaussian auxiliary measurements. This matches the Lab 3 treatment and makes the global-observable interpretation familiar. Do not introduce the standardized HistFactory coordinates yet.

---

## Hands-on A — Analytic RooFit model (10:00–10:40)

Before students code, sketch the model structure:
- SR: Gaussian signal + exponential background;
- CR: background-only model;
- common parameter: $k_b$;
- constraints: physical $\epsilon$ and $c$;
- channel category: SR/CR;
- full model: simultaneous data model multiplied by constraints.

Ask students to verify that the same `kb` object enters both channels. After fitting, inspect the SR plot and fitted parameter values. Ask what information the CR contributes and why the model is extended.

If time is short, provide the category/dataset-combination cell and focus on the likelihood structure and fit interpretation.

---

## Talk B — RooStats (10:55–11:10)

Keep the three statistical questions distinct:

1. **Interval:** which values of $\mu$ are compatible with the data?
2. **Discovery:** is the background-only hypothesis compatible with the data? Null B ($\mu=0$), alternative S+B.
3. **Exclusion:** what signal strengths can be excluded? For each tested $\mu$, null S+B and alternative B.

Explain that `ModelConfig` assigns roles to the existing model: PDF, POI, nuisance parameters, observables and global observables. It does not change the likelihood.

Be explicit that the hypothesis ordering is reversed between discovery and exclusion. `HypoTestInverter` scans the tested signal strength and `UseCLs(True)` requests CLs.

---

## Hands-on B — Inference with the analytic model (11:10–11:50)

The calculator code is intentionally explicit and sequential. Students should run the cells in order and compare the argument changes between interval, discovery and exclusion calculations rather than hiding calls in a helper function.

Ask them to record:
- the 68.3% profile-likelihood interval;
- the background-only p-value and $Z_0$;
- observed and median expected 95% CLs upper limits.

Check that they can explain the null and alternative hypotheses for both discovery and exclusion. If needed, demonstrate the CLs scan rather than waiting for every student to debug the full inverter setup.

---

## Talk C — Templates and HistFactory (12:00–12:20)

### 1. Standardize the nuisance coordinates

Start from the physical efficiency constraint:

$$
C(\epsilon)=\mathcal N(\epsilon_0\mid\epsilon,\Delta\epsilon).
$$

Define $\delta_\epsilon=\Delta\epsilon/\epsilon_0$ and

$$
\epsilon=\epsilon_0(1+\delta_\epsilon\alpha_\epsilon),\qquad \alpha_\epsilon\sim\mathcal N(0,1).
$$

For the slope use the additive form $c=c_0+\Delta c\,\alpha_c$. Explain that $\alpha=0$ is nominal and $\alpha=\pm1$ is a one-standard-deviation variation.

Make the distinction explicit: standardization sets the nominal point and scale; diagonalization, as in Lab 3, removes correlations by rotating to independent coordinates. They are related ideas, not the same operation.

### 2. Rate and shape systematics

Use the nominal/up/down plots. Ask what changes in the integral and what changes bin by bin. Map:
- `OverallSys`: relative normalization variation (signal efficiency);
- `HistoSys`: up/down templates for the background shape; in general it can also change the integral;
- `NormFactor`: freely fitted normalization such as `mu` or `kb`.

### 3. HistFactory channels

Explain the mapping from RooFit SR/CR to HistFactory `Channel`s. Use exactly the same `NormFactor` name `kb` in both channels to share the background scale. The CR remains a channel with observed data, not a hand-written constraint.

### 4. Comparison

Do not promise exact equality. RooFit uses event positions; HistFactory uses bin counts and interpolated templates. Compare physical interpretations, fitted $\mu$ and $k_b$, nuisance pulls and inference outputs. Transform the RooFit physical nuisance estimates to standardized coordinates before comparing. Avoid comparing absolute NLL values without accounting for constants and conventions.

---

## Hands-on C — Templates and HistFactory (12:20–13:05)

Before running HistFactory, inspect the nominal/up/down background templates. In this toy, the slope variation is constructed with fixed integral to isolate shape; remind students that a general `HistoSys` may change both shape and normalization.

Modifier mapping:
- `mu`: signal `NormFactor`;
- `eff`: signal `OverallSys`;
- `kb`: background `NormFactor` in both SR and CR;
- `shape`: background `HistoSys` in SR.

Ask students to inspect the generated `ModelConfig`, fit the binned model, and compare it with the analytic fit. They should transform $\hat\epsilon$ and $\hat c$ to standardized coordinates before comparing nuisance values. Then repeat the interval, discovery and CLs calculations for HistFactory.

If time runs short, prioritize the template plots, modifier mapping and HistFactory fit. The repeated RooStats calculations can be run by the instructor.

---

## Common pitfalls / checks

1. **Parameterization:** RooFit uses physical $\epsilon$ and $c$; HistFactory uses standardized nuisance coordinates. Transform before comparing.
2. **Gaussian constraint orientation:** in RooFit the auxiliary measurement is the observable (first argument); the fitted nuisance parameter is the Gaussian mean.
3. **Control region:** use the same `kb` object in RooFit and exactly the same `NormFactor` name in both HistFactory channels.
4. **Extended CR model:** a one-component `RooAddPdf` with one coefficient is intentional. `RooExtendPdf` would also be valid.
5. **Shape templates:** reset the slope to nominal after making up/down histograms.
6. **Histogram ownership:** detach histograms from ROOT directories before passing them to HistFactory.
7. **Fit comparison:** small differences are expected because event-level and binned likelihoods are not identical.
8. **CLs hypotheses:** discovery uses alternative S+B / null B; exclusion uses alternative B / null S+B.

## Optional willing-students task

Keep only one optional extension: finite MC statistics / `StatError` / Barlow–Beeston. It follows naturally from the existing lecture and connects to the on/off model from Lab 2. No A2 or Exercise B material is included.

## Release checklist

- [ ] Student notebook has no filled TODO solutions.
- [ ] Solution notebook is kept by the instructor.
- [ ] ROOT version / HistFactory Python bindings tested in the teaching environment.
- [ ] Run the notebook from a fresh kernel with a non-zero student ID.
- [ ] Check that all fit, template and CLs plots render in the notebook frontend.
