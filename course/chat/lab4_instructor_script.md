# Lab 4 — Instructor script and teaching notes

## Teaching objective

The central message is not "one model, three ways". It is:

> Build the model analytically in RooFit, extract templates as an intermediate step, then build the corresponding binned model in HistFactory.

The template-extraction stage is not a third statistical representation. In real analyses the templates generally come from MC simulation.

## Four-hour plan

| Time | Activity | Teaching emphasis |
|---|---|---|
| 09:00–09:15 | Lab 3 recap | auxiliary data vs constraints; shared nuisances; covariance diagonalization |
| 09:15–09:45 | Talk A | why templates; physical vs standardized nuisances; SR/CR as channels |
| 09:45–10:35 | A1 Part 1 | construct the analytic model and fit |
| 10:35–10:45 | Break | |
| 10:45–11:00 | Talk B | interval, discovery, CLs |
| 11:00–11:50 | A1 Part 2 | RooStats calculators; explain hypothesis order |
| 11:50–12:00 | Break | |
| 12:00–12:45 | A1 Part 3 | templates, plots, HistFactory, comparison |
| 12:45–13:00 | Wrap-up | questions, submission, optional extension |

If students are slow, prioritize the RooFit model, the nuisance reparameterization, and the SR/CR structure. The HistFactory fit comparison can be demonstrated by the instructor.

---

## Suggested spoken narrative

### 1. Recap: auxiliary measurement or constraint

Start with the familiar physical nuisance parameter:

$$
C(\epsilon)=\mathcal N(\epsilon_0\mid\epsilon,\delta_\epsilon).
$$

Say:

"Last time, we treated epsilon as the unknown physical quantity. We had an auxiliary measurement of epsilon, with a central value epsilon-zero and an uncertainty delta-epsilon. The Gaussian term is the likelihood of that auxiliary measurement."

Reinforce:
- if the control data are available, include them as a channel;
- if only a summary measurement is available, use a constraint;
- a shared systematic source should use a shared nuisance parameter.

### 2. Why HistFactory?

Say:

"In many analyses, the distribution does not have a useful analytic expression. It comes from detector simulation. We may have a histogram, not a formula. HistFactory lets us build a likelihood directly from these histograms."

Avoid saying that HistFactory is merely an alternative syntax for RooFit. It is a template-based model-building framework.

### 3. The change of nuisance parameter

This is a key teaching point. Do not skip the derivation.

Begin with:

$$
C(\epsilon)=\mathcal N(\epsilon_0\mid\epsilon,\delta_\epsilon).
$$

Then define the standardized coordinate:

$$
\alpha_\epsilon=\frac{\epsilon/\epsilon_0-1}{\delta_\epsilon},
\quad
\epsilon=\epsilon_0(1+\delta_\epsilon\alpha_\epsilon).
$$

Explain:
- alpha is dimensionless;
- alpha = 0 is nominal;
- alpha = +1/-1 is a one-standard-deviation up/down variation;
- the constraint is now a unit Gaussian;
- this is a coordinate transformation, not a different physical uncertainty.

For additive uncertainties, use:

$$
\epsilon=\epsilon_0+\delta_\epsilon\alpha_\epsilon.
$$

Connect this to Lab 3: diagonalization of the covariance matrix also changes the nuisance coordinates to independent standardized variables. The two procedures are related in spirit, but not identical: diagonalization addresses correlations, while standardization sets the scale and nominal point.

### 4. Why show physical parameters first in RooFit?

Keep the analytic part close to the previous lab. Students should see the same physical nuisance parameter and the same Gaussian auxiliary measurement they already know.

Only when generating templates introduce alpha:
- set the physical slope to $c_0+\delta_c$ for the up template;
- set it to $c_0-\delta_c$ for the down template;
- explain that HistFactory represents these variations with a standardized nuisance parameter.

For efficiency:
- nominal factor 1.0;
- up factor 1.10;
- down factor 0.90;
- HistFactory `OverallSys` generates the standardized nuisance parameter.

### 5. Control region

Write the counting model first:

$$
\nu_{\rm CR}=\tau k_bN_b.
$$

Then show that the same $k_b$ appears in SR and CR. Say:

"The control region is not an extra Gaussian constraint on kb. It is an additional channel with its own observed data. The common parameter links the two channels."

Translate:
- RooFit: `RooSimultaneous`;
- HistFactory: SR and CR `Channel`s with the same `NormFactor` name.

### 6. RooStats calculators

Keep the three questions separate:
1. interval on mu;
2. discovery: null B, alternative S+B;
3. upper limit: null S+B, alternative B.

Explicitly point out the reversed order for the exclusion test. The notebook repeats the calculator calls for HistFactory in sequence; do not hide the calls in a helper function.

### 7. Templates and plots

Before HistFactory, inspect the nominal/up/down background histograms. Ask:
- what changed?
- did the integral change?
- which uncertainty is this?
- what is different for the efficiency `OverallSys`?

Make sure students understand that a `HistoSys` can in general alter both shape and normalization. In this toy, the slope variation is constructed with fixed total yield to isolate a pure shape effect.

### 8. Comparing RooFit and HistFactory

Do not promise exact equality:
- RooFit fit uses event positions;
- HistFactory fit uses bin counts;
- HistFactory interpolates between up/down templates;
- raw nuisance parameter coordinates differ.

For a fair comparison, transform:
$$
\alpha_\epsilon=(\epsilon/\epsilon_0-1)/\delta_\epsilon,
\quad
\alpha_c=(c-c_0)/\delta_c.
$$

Compare physical interpretations, fitted mu/kb, uncertainties and test results. Do not compare absolute NLL values without considering constants and conventions.

---

## Instructor interventions during the notebook

### Part 1: analytic model

Do the `RooSimultaneous` structure on the board before students type it:
- SR PDF;
- CR PDF;
- channel category;
- constraints multiplied into the simultaneous model.

The CR is a one-component extended `RooAddPdf`. Mention that `RooExtendPdf` is another valid option, but do not teach both APIs in this lab.

### Part 2: calculators

The calculator code is intentionally explicit and sequential. Students should compare the two calls rather than abstracting them into a Python function.

If time is short, have students run the supplied calculator cells and focus on interpreting the outputs.

### Part 3: HistFactory

The modifier mapping:
- `mu`: signal `NormFactor`;
- `eff`: signal `OverallSys`;
- `kb`: background `NormFactor` in both SR and CR;
- `shape`: background `HistoSys` in SR.

Ask students to inspect `ModelConfig` after construction. They should identify the POI, nuisance parameters, observables and global observables.

---

## Common pitfalls / checks

1. **Parameterization:** the analytic RooFit fit uses physical `eps` and `c`; HistFactory uses standardized nuisance coordinates. Transform before comparing.
2. **Gaussian constraint orientation:** in RooFit the auxiliary measurement is the observable (first argument); the fitted nuisance parameter is the Gaussian mean.
3. **Control region:** use the same `kb` object in RooFit and exactly the same `NormFactor` name in both HistFactory channels.
4. **Extended CR model:** a one-component `RooAddPdf` with one coefficient is intentional. `RooExtendPdf` would also be valid.
5. **Shape templates:** reset the slope to nominal after making up/down histograms.
6. **Histogram ownership:** detach histograms from ROOT directories before passing them to HistFactory.
7. **Fit comparison:** small differences are expected because event-level and binned likelihoods are not identical.
8. **CLs hypotheses:** discovery uses alternative S+B / null B; exclusion uses alternative B / null S+B.

## Optional willing-students task

Keep only one optional extension: finite MC statistics / `StatError` / Barlow–Beeston. It follows naturally from the existing lecture and connects to the on/off model from Lab 2. A2 and B are removed from the Lab 4 material.

## Release checklist

- [ ] Student notebook has no filled TODO solutions.
- [ ] Solution notebook is kept by the instructor.
- [ ] ROOT version / HistFactory Python bindings tested in the teaching environment.
- [ ] Run the notebook from a fresh kernel with a non-zero student ID.
- [ ] Check that all fit, template and CLs plots render in the notebook frontend.
