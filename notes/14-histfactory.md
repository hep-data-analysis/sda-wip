# HistFactory

## The same model, once more

Units 1–13 built one model, piece by piece:

- a signal region with a signal and a background component, binned in $x$;
- a free signal strength $\mu$ and a free background normalisation $\kappa_b$;
- a control region that shares $\kappa_b$;
- two constrained nuisance parameters, standardised: $\alpha_{\rm eff}$ (a rate) and $\alpha_{\rm shape}$ (a shape);
- templates at $\alpha = 0, \pm 1$, interpolated.

Written in RooFit, it takes formulas, constraints, global observables, a `RooSimultaneous`, a `ModelConfig`. **HistFactory** writes the same likelihood from a short description: which channels, which samples in each channel, which **modifiers** act on each sample. No formula is written by hand.

## The structure

`Measurement` → `Channel` → `Sample` → modifiers.

| HistFactory | Meaning | Running example |
|---|---|---|
| `Measurement` | the whole model, with the POI | `mu` |
| `Channel` | a region of the data, with its histogram of data | SR, CR |
| `Sample` | a component, with its nominal template | signal, background |
| modifier | a parameter acting on a sample | see below |

The likelihood is always the binned extended likelihood of unit 13, times one constraint per constrained modifier:

$$L = \prod_{c\,\in\,\text{channels}}\ \prod_{j\,\in\,\text{bins}} \text{Pois}\big(n_{cj}\,|\,\nu_{cj}(\mu, \kappa_b, \alpha)\big) \prod_{k} \text{Gauss}(0\,|\,\alpha_k, 1) .$$

### Modifiers

| Modifier | Effect | Constraint | Parameter |
|---|---|---|---|
| `NormFactor` | free factor on the rate | none | as named: `mu`, `kb` |
| `OverallSys` | rate, factors at $\alpha = \pm 1$ | $\text{Gauss}(0\,\vert\,\alpha, 1)$ | `alpha_<name>` |
| `HistoSys` | shape, templates at $\alpha = \pm 1$ | $\text{Gauss}(0\,\vert\,\alpha, 1)$ | `alpha_<name>` |
| `StatError` | statistics of the templates, one per bin | Gaussian or Poisson | `gamma_stat_<channel>_bin_<j>` |

A modifier with the same name in two samples or two channels is **one** parameter: `kb` in SR and CR is the shared $\kappa_b$ of unit 7.

::: {.histfactory}
The templates of unit 13 and the data histograms are the input. In the control region, one bin.

```python
header = "RooStats/HistFactory/MakeModelAndMeasurementsFast.h"
ROOT.gInterpreter.Declare(f'#include "{header}"')
HF = ROOT.RooStats.HistFactory

meas = HF.Measurement("meas", "meas")
meas.SetOutputFilePrefix("results/meas")
meas.SetPOI("mu")
meas.SetLumi(1.0); meas.SetLumiRelErr(0.01)
meas.AddConstantParam("Lumi")
```

Signal region:

```python
sr = HF.Channel("SR")
sr.SetData(h_data)

s_sig = HF.Sample("signal")
s_sig.SetNormalizeByTheory(False)
s_sig.SetHisto(h_sig)
s_sig.AddNormFactor("mu", 1.0, -5.0, 5.0)
s_sig.AddOverallSys("eff", 0.90, 1.10)
sr.AddSample(s_sig)

s_bkg = HF.Sample("background")
s_bkg.SetNormalizeByTheory(False)
s_bkg.SetHisto(h_bkg)
s_bkg.AddNormFactor("kb", 1.0, 0.1, 3.0)
hs = HF.HistoSys()
hs.SetName("shape")
hs.SetHistoLow(h_bkg_dn)
hs.SetHistoHigh(h_bkg_up)
s_bkg.AddHistoSys(hs)
sr.AddSample(s_bkg)
meas.AddChannel(sr)
```

Control region, the same `kb`:

```python
cr = HF.Channel("CR")
cr.SetData(h_data_cr)
s_cr = HF.Sample("background")
s_cr.SetNormalizeByTheory(False)
s_cr.SetHisto(h_bkg_cr)
s_cr.AddNormFactor("kb", 1.0, 0.1, 3.0)
cr.AddSample(s_cr)
meas.AddChannel(cr)
```

Build, fit:

```python
ws_hf = HF.MakeModelAndMeasurementFast(meas)
mc_hf = ws_hf.obj("ModelConfig")
pdf_hf, data_hf = mc_hf.GetPdf(), ws_hf.data("obsData")

glob_hf = mc_hf.GetGlobalObservables()
res_hf = pdf_hf.fitTo(data_hf, Save=True, PrintLevel=-1,
                      GlobalObservables=glob_hf)
```

From here on, the RooStats code of units 10–11 is unchanged: `mc_hf` is a `ModelConfig` like `mc`.
:::

## Three lanes, one likelihood

The same term of the likelihood, in the three languages of these notes:

| Likelihood | RooFit (units 1–12) | HistFactory |
|---|---|---|
| observable $x$ | `RooRealVar x` | the bins of the histograms; `obs_x_SR` |
| channels SR, CR | `RooCategory`, `RooSimultaneous` | `Channel("SR")`, `Channel("CR")`; `channelCat` |
| components | `RooAddPdf` with yields | `Sample` |
| shapes $f_s$, $f_b$ | `RooGaussian`, `RooExponential` | templates, `SetHisto` |
| $\mu$ | `RooRealVar mu` | `NormFactor("mu")` |
| $\kappa_b$, shared | the same `kb` in both channels | `NormFactor("kb")` in both channels |
| $\epsilon$, $\text{Gauss}(a_\epsilon\,\vert\,\epsilon, \sigma_\epsilon)$ | `eps`, `RooGaussian`, `glob_eps` | `OverallSys("eff")`: `alpha_eff`, `nom_alpha_eff` |
| $\lambda$, $\text{Gauss}(a_\lambda\,\vert\,\lambda, \sigma_\lambda)$ | `slope`, `RooGaussian`, `glob_slope` | `HistoSys("shape")`: `alpha_shape`, `nom_alpha_shape` |
| roles | `ModelConfig`, by hand | `ModelConfig`, built |
| data | `RooDataSet` with `Index` | `obsData` |

Every row was a unit of these notes. HistFactory does not add a concept: it gives a name to each one.

## The price of simplicity

The two models are the same likelihood up to three approximations, all visible in a comparison of the fits.

- **Bins.** HistFactory is binned: the position of the events inside a bin is lost. With bins narrower than the structures of the model the loss is small (unit 2).
- **Standardised parameters.** HistFactory fits $\alpha_{\rm eff}$, $\alpha_{\rm shape}$; the analytic model fits $\epsilon$, $\lambda$. To compare, convert with unit 12: $\hat\alpha = (\hat\theta - a)/\sigma$.
- **Interpolation.** Between and beyond the templates HistFactory uses its own interpolation (unit 13), not the exponential of $\lambda$ or the linear $\epsilon$ of the analytic model. Near $\alpha = 0$ the difference is small.

For one generated dataset of the running example, the two fits gave $\hat\mu = 0.629 \pm 0.231$ (analytic) and $0.634 \pm 0.232$ (HistFactory): the same result, within a small fraction of the error.

::: {.tips}
- **Histograms owned by nobody else.** `h.SetDirectory(0)` and `ROOT.SetOwnership(h, False)` before passing them: a histogram deleted by Python or by a file breaks the build.
- **`HistoSys` step by step.** `HF.HistoSys()`, `SetName`, `SetHistoLow`, `SetHistoHigh`, then `AddHistoSys`. `HF.HistoSys("shape")` does not exist in ROOT 6.40.
- **Already the expected yield.** `SetNormalizeByTheory(False)`: the histogram is the expected number of events, not a cross section to scale by the luminosity.
- **One name, one parameter.** A typo in `kb` in one channel gives two parameters, and one nuisance parameter too many. Print `mc_hf.GetNuisanceParameters()` after the build.
- **Names change.** `alpha_eff`, `nom_alpha_eff`, `channelCat`, `obs_x_SR` can change between versions. `ws_hf.Print()` lists them.
- **The output folder.** `SetOutputFilePrefix("results/meas")` needs the folder `results` to exist.
- **MC statistics.** `sample.ActivateStatError()` adds one parameter per bin for the statistical uncertainty of the template; `channel.SetStatErrorConfig(0.05, "Poisson")` sets the threshold below which it is ignored.
:::

## Exercises

::: {.exercise}
1. Build the HistFactory model and print what it built: POI, nuisance parameters, global observables, observables. Match each name with a row of the table "Three lanes, one likelihood".
2. Fit and compare $\hat\mu$, $\hat\kappa_b$ and their errors with the analytic model. Convert $\hat\epsilon$, $\hat\lambda$ into $\hat\alpha_{\rm eff}$, $\hat\alpha_{\rm shape}$ and compare.
3. Compute $Z_0$ and the CL$_s$ upper limit with the code of units 10–11 on `mc_hf`. Same numbers as the analytic model?
4. Rebin to 6 bins. Which results change, and why?
5. Write the same model in a JSON file for pyhf (or export the workspace to HS3) and find each modifier in it.
:::

## In short

- HistFactory writes a binned likelihood from channels, samples and modifiers; no formula by hand.
- `NormFactor` for free rates, `OverallSys` for constrained rates, `HistoSys` for constrained shapes, `StatError` for the statistics of the templates.
- It is the likelihood built in units 1–13: binned, standardised, interpolated.

## Beyond these notes

Topics that build on the same likelihood and are not covered here: the look-elsewhere effect, Feldman–Cousins intervals, unfolding, combinations of channels and experiments, multivariate classifiers as observables, goodness of fit, sPlot, ABCD background estimates, weighted events.

## References

- K. Cranmer, G. Lewis, L. Moneta, A. Shibata, W. Verkerke, *HistFactory: a tool for creating statistical models for use with RooFit and RooStats*, CERN-OPEN-2012-016.
- R. Barlow, C. Beeston, Comput. Phys. Commun. 77 (1993) 219.
- J. S. Conway, arXiv:1103.0354.
- pyhf, a Python implementation of HistFactory: <https://pyhf.readthedocs.io>.
- Course material: [`docs/cheatsheet.md`](../docs/cheatsheet.md) (HistFactory: structure, modifiers, names).

<!-- SLIDES: Measurement > Channel > Sample > modifiers; likelihood formula; table of modifiers; the three-lane table; price of simplicity; the RooFit model (80 lines) next to the HistFactory model (25 lines) -->
