# Lecture notes: outline

Status: draft for the next edition. Not aligned with the current slides and notebooks.

## Narrative

One statistical model, built from simple pieces and enriched unit by unit, until it reaches its full complexity. HistFactory then rebuilds the same model in a few lines.

Three lanes:

- **M** (modelling): the likelihood, written as formulas.
- **R** (RooFit): each term of the likelihood as a RooFit object.
- **H** (HistFactory): absent until the last unit.

Lanes M and R run in parallel through the whole course, on simple problems, so that each RooFit object is read as a term of the likelihood. Inference (tests, limits) is learnt on simple models before the model reaches its maximum complexity.

Each unit opens with the current model, the new term highlighted. Each unit ends with a comment `<!-- SLIDES: ... -->` (key formula, key figure) for the slides.

## Running example

Toy Higgs-like search. Observable $m$. Signal: Gaussian, mean 125, width 3. Background: exponential with slope $\lambda$. Nominal yields $N_s = 100$, $N_b = 2000$; CR/SR ratio $\tau = 0.25$.

## Units

| # | Unit | M | R |
|---|---|---|---|
| 1 | Observables, parameters, pdf | $f_s(m)$, $f_b(m;\lambda)$ | `RooRealVar`, `RooGaussian`, `RooExponential` |
| 2 | Likelihood and ML estimator | unbinned and binned likelihood | `fitTo`, `RooDataSet`, `RooDataHist` |
| 3 | Mixtures and extended likelihood | $\nu_s = \mu N_s$, $\nu_b = k_b N_b$, Poisson term | `RooAddPdf` with yields |
| 4 | Uncertainties | Hessian, likelihood intervals | MINUIT, HESSE, MINOS |
| 5 | Nuisance parameters | profile likelihood | `createNLL`, `createProfile` |
| 6 | Validation with toys | bias, coverage, pulls | `RooMCStudy` |
| 7 | Auxiliary measurements | on/off, control region, $\nu_{\rm CR} = \tau k_b N_b$ | `RooSimultaneous`, `RooCategory` |
| 8 | Systematics as constraints | external constraint, global observable as proxy; compared with the auxiliary measurement of unit 7 | `RooProdPdf` with constraint terms |
| 9 | The model as an object | POI, nuisance parameters, observables, global observables | `RooWorkspace`, `ModelConfig` |
| 10 | Hypothesis tests | $q_0$, $q_\mu$, Wilks, asymptotics, Asimov dataset | RooStats calculators |
| 11 | Upper limits | CL$_s$ | `HypoTestInverter` |
| 12 | Correlated parameters | covariance, diagonalisation | reparametrisation |
| 13 | Standardisation and templates | $\alpha$ with $\text{Gauss}(0\,|\,\alpha,1)$ constraint, up/down interpolation, from continuous pdf to templates | the model rewritten in $\alpha$ |
| 14 | HistFactory | — | **H**: the same model; dictionary M ↔ R ↔ H; interpolation conventions |

## Running model by stage

Unit 1–2 (shape only):

$$f(m;\lambda) = \phi\, f_s(m) + (1-\phi)\, f_b(m;\lambda)$$

Unit 3 (extended):

$$\mathcal{L}(\mu, k_b, \lambda) = \text{Pois}(n\,|\,\nu_s+\nu_b)\prod_{i=1}^{n}\frac{\nu_s f_s(m_i) + \nu_b f_b(m_i;\lambda)}{\nu_s+\nu_b}, \qquad \nu_s = \mu N_s,\ \nu_b = k_b N_b$$

Unit 7 (control region):

$$\mathcal{L} \to \mathcal{L}_{\rm SR}\cdot \text{Pois}(n_{\rm CR}\,|\,\tau k_b N_b)$$

Unit 8 (constraints):

$$\nu_s = \mu\,\epsilon\,N_s, \qquad \mathcal{L} \to \mathcal{L}\cdot \text{Gauss}(a_\epsilon\,|\,\epsilon,\sigma_\epsilon)\,\text{Gauss}(a_\lambda\,|\,\lambda,\sigma_\lambda)$$

with $a_\epsilon = 1 \pm 0.10$, $a_\lambda = -0.030 \pm 0.005$.

Unit 12–13 (decorrelated, standardised):

$$\epsilon = 1 + 0.10\,\alpha_{\rm eff}, \qquad \lambda = -0.030 + 0.005\,\alpha_{\rm shape}, \qquad \text{Gauss}(0\,|\,\alpha,1)$$

Standardisation is not diagonalisation: if $\epsilon$ and $\lambda$ are correlated, diagonalisation of their covariance comes first.

Unit 14: the same likelihood from `Channel` (SR, CR), `NormFactor` ($\mu$, $k_b$), `OverallSys` ($\alpha_{\rm eff}$), `HistoSys` ($\alpha_{\rm shape}$). The interpolation conventions of `OverallSys` and `HistoSys` differ from the analytic model: the price of the simplification, stated explicitly.

## Decisions

- Units by concept, not by lab day. Mapping to talks and hands-on, and the 4×4 h against 5×3 h layout: later.
- Notes first, slides later. Figures generated once by a script, shared by notes and slides.
- Source: Markdown, `$...$` and `$$...$$` as in Marp. PDF via Pandoc (LaTeX template), built by a GitHub Action.
- Code snippets also collected in `notes/snippets/*.py`, checked by the instructor in the Codespace.

## Open points

- Unit 12: diagonalisation as the bridge to standardisation (currently part of the covariance discussion of Lab 3).
- Unit 1: whether the signal mean and width are parameters or fixed constants at the start.
- $k_b$: a parameter written with a Roman letter, against the notation rule; keep (as in the current course) or rename.
