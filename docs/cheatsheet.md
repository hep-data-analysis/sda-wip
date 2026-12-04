# RooFit, RooStats and HistFactory: the commands of the course

Python, ROOT 6.40. One task per section, with the minimal code and the usual mistakes. The code comes from the solutions of the labs.

C++: see [`python_cpp_roofit.md`](python_cpp_roofit.md). Available pdfs: see [`roofit_pdfs.md`](roofit_pdfs.md).

Command options can be written in two ways:

```python
pdf.fitTo(data, Save=True, PrintLevel=-1)                              # keyword arguments
pdf.fitTo(data, ROOT.RooFit.Save(), ROOT.RooFit.PrintLevel(-1))        # RooFit command arguments
```

Keywords work in `fitTo`, `frame` and `plotOn`. The second form works everywhere: it is used below for the other methods.

**Contents**

- [Setup](#setup)
- RooFit: [variables](#variables-observables-parameters-constants) · [pdfs and formulas](#pdfs-and-formulas) · [sum of components](#sum-of-components-roofaddpdf) · [product of pdfs](#product-of-pdfs-roofprodpdf) · [data](#data) · [fit](#fit) · [MINUIT step by step](#minuit-step-by-step) · [profile likelihood](#profile-likelihood) · [plots](#plots) · [toy study](#toy-study-roomcstudy) · [constraints](#constraints-and-global-observables) · [simultaneous fit](#simultaneous-fit-channels)
- RooStats: [workspace and `ModelConfig`](#workspace-and-modelconfig) · [interval and significance](#interval-and-significance-profile-likelihood) · [asymptotic significance](#significance-asymptotic-calculator) · [CL<sub>s</sub> upper limit](#cls-upper-limit) · [HS3 JSON](#save-the-workspace-in-hs3-json)
- HistFactory: [structure](#structure) · [modifiers](#modifiers) · [build and fit](#build-and-fit) · [names](#names-created-by-histfactory)
- [Common errors](#common-errors) · [Official tutorials](#official-tutorials)

---

## Setup

```python
import ROOT
ROOT.RooRandom.randomGenerator().SetSeed(MATRICOLA)                       # reproducible toys
ROOT.RooMsgService.instance().setGlobalKillBelow(ROOT.RooFit.WARNING)     # fewer messages
```

In a notebook, `%jsroot on` goes on a line of its own.

---

# RooFit

## Variables: observables, parameters, constants

All are `RooRealVar`. The number of arguments decides what it is.

```python
m     = ROOT.RooRealVar("m", "m [GeV]", 100, 160)             # observable: a range
mu    = ROOT.RooRealVar("mu", "signal strength", 1, 0, 5)     # parameter: start value, limits
width = ROOT.RooRealVar("width", "width", 3.0)                # constant: one value
```

- The **range** of an observable defines the model (the pdf is normalised on it).
- The **limits** of a parameter only guide the minimiser.

```python
mu.setVal(0.5)                    # new value
mu.setConstant(True)              # fixed in the fit (False: free again)
mu.setRange(0, 3)                 # new limits
m.setRange("fit", 110, 140)       # a named sub-range of the observable
m.setBins(30)                     # bins for binned data and plots
mu.getVal(), mu.getError()        # after a fit
mu.getErrorLo(), mu.getErrorHi()  # after MINOS
```

In C++ write `0.` for a zero value: an integer `0` as last argument is ambiguous.

## Pdfs and formulas

```python
sig  = ROOT.RooGaussian("sig", "sig", m, mean, width)
bkg  = ROOT.RooExponential("bkg", "bkg", m, slope)            # exp(slope * m)
flat = ROOT.RooUniform("flat", "flat", m)
pois = ROOT.RooPoisson("pois", "pois", n, nu)                 # Pois(n | nu)
```

A parameter that is a function of other parameters: `RooFormulaVar`. `@0, @1, ...` are the elements of the list; constants go in the string with an f-string.

```python
N_S = 100.0
nsig = ROOT.RooFormulaVar("nsig", f"{N_S}*@0*@1", ROOT.RooArgList(mu, eps))    # nu_s = mu * eps * N_s
```

## Sum of components: `RooAddPdf`

The number of coefficients decides the kind of fit.

```python
# extended (shape + rate): N pdfs, N yields
model = ROOT.RooAddPdf("model", "model", [sig, bkg], [nsig, nbkg])

# shape only: N pdfs, N-1 fractions
model_f = ROOT.RooAddPdf("model_f", "model_f", [sig, bkg], [fsig])
```

Python lists or `ROOT.RooArgList(...)` are both accepted. In C++: `{sig, bkg}`.

## Product of pdfs: `RooProdPdf`

Independent variables, or a pdf times its constraints.

```python
pdf = ROOT.RooProdPdf("pdf", "pdf", ROOT.RooArgList(p_on, p_off))     # Pois(n_on|s+b) * Pois(n_off|tau b)
```

## Data

```python
data  = model.generate(ROOT.RooArgSet(m), 1000)                       # 1000 events
data  = model.generate(ROOT.RooArgSet(m), ROOT.RooFit.Extended(True))  # Poisson number of events
dh    = model.generateBinned(ROOT.RooArgSet(m), 1000)                 # binned
dh    = model.generateBinned(ROOT.RooArgSet(m), 1000, ROOT.RooFit.ExpectedData(True))   # expected content, no fluctuation
```

From a file or a histogram:

```python
data = ROOT.RooDataSet.read("file.dat", ROOT.RooArgList(m))           # events outside the range are dropped
dh   = ROOT.RooDataHist("dh", "dh", ROOT.RooArgList(m), h)            # from a TH1
```

A dataset filled by hand (counting experiments):

```python
d = ROOT.RooDataSet("d", "d", ROOT.RooArgSet(n_on, n_off))
n_on.setVal(17); n_off.setVal(40)
d.add(ROOT.RooArgSet(n_on, n_off))
```

Conversions:

```python
dh = data.binnedClone()                          # RooDataSet -> RooDataHist
h  = data.createHistogram("h", m)                # RooDataSet / RooDataHist -> TH1
data.numEntries()
```

## Fit

```python
res = model.fitTo(data, Save=True, PrintLevel=-1)
res = model.fitTo(data, Extended=True, Save=True)             # force the extended term
res = model.fitTo(data, Range="fit", Save=True)               # named range of the observable
res = model.fitTo(dh, IntegrateBins=1e-3, Save=True)          # binned: integrate the pdf in each bin
```

Read the result:

```python
res.status()                      # 0 = converged
res.covQual()                     # 3 = full, accurate covariance matrix
res.edm()                         # estimated distance to minimum
p = res.floatParsFinal().find("mu"); p.getVal(), p.getError()
res.correlation(mu, kb)
res.Print()
```

## MINUIT step by step

What `fitTo` does, with control on each step.

```python
nll   = model.createNLL(data, ROOT.RooFit.Extended(True))
minim = ROOT.RooMinimizer(nll)
minim.setPrintLevel(-1)
minim.minimize("Minuit2", "Migrad")       # minimum
minim.hesse()                             # parabolic errors
minim.minos(ROOT.RooArgSet(nsig))         # asymmetric errors on nsig
res = minim.save()
cont = minim.contour(nsig, nbkg, 1, 2)    # 1 and 2 sigma contours (a RooPlot)
```

## Profile likelihood

```python
prof = nll.createProfile(ROOT.RooArgSet(s))       # minimised over all the other parameters
prof_min = prof.getVal()                          # at the best fit: the reference value
s.setVal(10); delta = prof.getVal() - prof_min    # -Delta lnL at s = 10
```

`prof.getVal()` is already relative to the global minimum: do not subtract `nll.getVal()`.

Plot:

```python
frame = s.frame(ROOT.RooFit.Range(0, 40))
nll.plotOn(frame, ROOT.RooFit.ShiftToZero())             # slice: the others fixed
prof.plotOn(frame, LineColor=ROOT.kRed)                  # profile: the others refitted
```

## Plots

```python
frame = m.frame(Title="signal region", Bins=30)
data.plotOn(frame, Name="data")
model.plotOn(frame, Name="total")
model.plotOn(frame, Components="bkg", LineStyle=ROOT.kDashed, LineColor=ROOT.kRed, Name="background")
c = ROOT.TCanvas("c", "c", 800, 500); frame.Draw(); c.Draw()

leg = ROOT.TLegend(0.6, 0.7, 0.9, 0.88)
leg.AddEntry(frame.findObject("data"), "data", "PE")
leg.AddEntry(frame.findObject("total"), "signal + background", "L"); leg.Draw()

pulls = frame.pullHist()                                 # pulls of the last two objects plotted
```

## Toy study: `RooMCStudy`

```python
mcs = ROOT.RooMCStudy(model, ROOT.RooArgSet(m), ROOT.RooFit.Silence(), ROOT.RooFit.Extended(True))
mcs.generateAndFit(1000)
frame = mcs.plotPull(nsig, ROOT.RooFit.FitGauss(True))
ds = mcs.fitParDataSet()                          # one row per converged fit
ds.get(i).getRealValue("nsigpull")                # columns: nsig, nsigerr, nsigpull
```

- Toys are generated with the **current** values of the parameters: set the truth first.
- Failed fits = number of toys − `ds.numEntries()`.
- No `pullDist`. Do not pass `Save` or `PrintLevel` in `FitOptions`.
- Quiet progress lines: `ROOT.RooMsgService.instance().getStream(0).minLevel = ROOT.RooFit.WARNING`.

## Constraints and global observables

An external result $a = 1.00 \pm 0.10$ on the parameter $\epsilon$: term $\text{Gauss}(a\,|\,\epsilon, 0.10)$.

```python
glob_eps  = ROOT.RooRealVar("glob_eps", "a_eps", 1.0, 0.0, 2.0); glob_eps.setConstant(True)   # global observable
sigma_eps = ROOT.RooRealVar("sigma_eps", "sigma_eps", 0.10)
constr_eps = ROOT.RooGaussian("constr_eps", "constr_eps", glob_eps, eps, sigma_eps)

model_c = ROOT.RooProdPdf("model_c", "model_c", ROOT.RooArgList(model, constr_eps))
res = model_c.fitTo(data, GlobalObservables=ROOT.RooArgSet(glob_eps), Save=True)
```

- The global observable has a range (it is regenerated in toys) and is constant in the fit.
- Pass the global observables to `fitTo` and to `createNLL` (`ROOT.RooFit.GlobalObservables(...)`).
- A constant width that is also a `RooRealVar` with a range must have a strictly positive range (e.g. `1e-6, 100`).

## Simultaneous fit (channels)

Signal region and control region with a shared parameter.

```python
cat = ROOT.RooCategory("chan", "chan")
cat.defineType("SR"); cat.defineType("CR")

pdf = ROOT.RooSimultaneous("pdf", "pdf", cat)
pdf.addPdf(model_sr_c, "SR")          # constraints already inside the SR channel
pdf.addPdf(model_cr, "CR")

data = ROOT.RooDataSet("data", "data", ROOT.RooArgSet(m), ROOT.RooFit.Index(cat),
                       ROOT.RooFit.Import("SR", data_sr), ROOT.RooFit.Import("CR", data_cr))
res = pdf.fitTo(data, GlobalObservables=glob, Save=True)
```

The same `RooRealVar` (e.g. `kb`) in both channels is the same parameter.

Plot one channel:

```python
frame = m.frame()
data.plotOn(frame, ROOT.RooFit.Cut("chan==chan::SR"))
pdf.plotOn(frame, ROOT.RooFit.Slice(cat, "SR"), ROOT.RooFit.ProjWData(ROOT.RooArgSet(cat), data))
```

`RooSimultaneous` stays at the top: do not multiply it by the constraints (`RooProdPdf(RooSimultaneous, ...)` fails in ROOT 6.40).

---

# RooStats

## Workspace and `ModelConfig`

```python
w = ROOT.RooWorkspace("w")
w.Import(pdf)
w.Import(data)

mc = ROOT.RooStats.ModelConfig("mc", w)
mc.SetPdf(w.pdf("pdf"))
mc.SetParametersOfInterest(ROOT.RooArgSet(w.var("mu")))
mc.SetNuisanceParameters(ROOT.RooArgSet(w.var("kb"), w.var("eps"), w.var("slope")))
mc.SetObservables(ROOT.RooArgSet(w.var("m"), w.cat("chan")))
mc.SetGlobalObservables(ROOT.RooArgSet(w.var("glob_eps"), w.var("glob_slope")))
mc.Print()
```

After `Import`, use the objects of the workspace (`w.var`, `w.pdf`, `w.data`), not the Python variables.

Two hypotheses, signal + background and background only:

```python
mu_w = w.var("mu")
mu_w.setVal(1.0); mc.SetSnapshot(ROOT.RooArgSet(mu_w))
mc_b = mc.Clone("mc_b")
mu_w.setVal(0.0); mc_b.SetSnapshot(ROOT.RooArgSet(mu_w))
```

## Interval and significance: profile likelihood

```python
plc = ROOT.RooStats.ProfileLikelihoodCalculator(w.data("data"), mc)
plc.SetConfidenceLevel(0.683)
iv = plc.GetInterval()
iv.LowerLimit(mu_w), iv.UpperLimit(mu_w)

plc.SetNullParameters(mc_b.GetSnapshot())        # null hypothesis: mu = 0
plc.GetHypoTest().Significance()                 # Z0
```

## Significance: asymptotic calculator

```python
ac = ROOT.RooStats.AsymptoticCalculator(data, mc, mc_b)      # (data, alternative S+B, null B)
ac.SetOneSidedDiscovery(True)                                # q0
ac.GetHypoTest().Significance()
```

`SetOneSided` instead of `SetOneSidedDiscovery` gives $Z_0 = 0$.

## CL<sub>s</sub> upper limit

```python
ac = ROOT.RooStats.AsymptoticCalculator(data, mc_b, mc)      # (data, alternative B, null S+B): reversed
ac.SetOneSided(True)                                         # q_mu
inv = ROOT.RooStats.HypoTestInverter(ac)
inv.SetConfidenceLevel(0.95)
inv.UseCLs(True)
inv.SetFixedScan(30, 0.0, 3.0)                               # points, range of mu
r = inv.GetInterval()
r.UpperLimit(), r.GetExpectedUpperLimit(0)                   # observed, expected (median)

plot = ROOT.RooStats.HypoTestInverterPlot("plot", "CLs scan", r)
c = ROOT.TCanvas(); plot.Draw("2CL"); c.Draw()
```

If the limit is at the edge of the scan, widen the range.

## Save the workspace in HS3 JSON

```python
tool = ROOT.RooJSONFactoryWSTool(w)
tool.exportJSON("workspace.json")
```

---

# HistFactory

## Structure

`Measurement` → `Channel` (one per region) → `Sample` (one per process, a histogram) → modifiers.

```python
ROOT.gInterpreter.Declare('#include "RooStats/HistFactory/MakeModelAndMeasurementsFast.h"')
HF = ROOT.RooStats.HistFactory

meas = HF.Measurement("meas", "meas")
meas.SetOutputFilePrefix("results/meas")      # the folder must exist
meas.SetPOI("mu")
meas.SetLumi(1.0); meas.SetLumiRelErr(0.01)
meas.AddConstantParam("Lumi")                 # no luminosity uncertainty

sr = HF.Channel("SR")
sr.SetData(h_data_sr)                         # TH1 with the observed counts

s_bkg = HF.Sample("background")
s_bkg.SetNormalizeByTheory(False)             # the histogram is already the expected yield
s_bkg.SetHisto(h_bkg)
# ... modifiers, see below ...
sr.AddSample(s_bkg)
meas.AddChannel(sr)
```

Histograms passed to HistFactory: detach them from files and from Python.

```python
h.SetDirectory(0)
ROOT.SetOwnership(h, False)
```

## Modifiers

| Effect | Modifier | Parameter created | Code |
|---|---|---|---|
| free normalisation | `NormFactor` | `mu` (as named) | `sample.AddNormFactor("mu", 1, 0, 5)` (nominal, low, high) |
| rate, constrained | `OverallSys` | `alpha_eff` | `sample.AddOverallSys("eff", 0.90, 1.10)` (factors at $\alpha=-1, +1$) |
| shape, constrained | `HistoSys` | `alpha_shape` | four lines, below |
| MC statistics | `StatError` | `gamma_stat_...` | `sample.ActivateStatError()` |

`HistoSys`: an object, a name, two histograms, then add it.

```python
hs = HF.HistoSys()
hs.SetName("shape")
hs.SetHistoLow(h_bkg_dn)       # template at alpha = -1
hs.SetHistoHigh(h_bkg_up)      # template at alpha = +1
s_bkg.AddHistoSys(hs)
```

- `HF.HistoSys("shape")` no longer exists in ROOT 6.40: use `SetName`.
- `SetHistoLow/High` before `AddHistoSys`.
- The same name in two channels is one parameter (e.g. `NormFactor` `kb` in SR and CR).

Threshold of the MC statistical uncertainty: `channel.SetStatErrorConfig(0.05, "Poisson")`.

## Build and fit

```python
ws_hf = HF.MakeModelAndMeasurementFast(meas)
mc_hf = ws_hf.obj("ModelConfig")
pdf_hf, data_hf = mc_hf.GetPdf(), ws_hf.data("obsData")

res = pdf_hf.fitTo(data_hf, GlobalObservables=mc_hf.GetGlobalObservables(), Save=True)

[p.GetName() for p in mc_hf.GetNuisanceParameters()]       # what was built
```

From here on, the RooStats commands are the same as for any `ModelConfig`.

## Names created by HistFactory

| Object | Name |
|---|---|
| constrained parameter of `eff` | `alpha_eff` |
| its global observable | `nom_alpha_eff` |
| category of the channels | `channelCat` |
| observable of channel `SR` | `obs_x_SR` |
| dataset | `obsData` |

Names can change between versions: `ws_hf.Print()` lists them.

---

## Common errors

| Symptom | Cause |
|---|---|
| a check fails with `None` | a TODO not filled, or a different object name |
| fit does not converge, `_SR_m` among the floating parameters | constraints outside the `RooSimultaneous` |
| $Z_0 = 0$ from the asymptotic calculator | `SetOneSided` instead of `SetOneSidedDiscovery` |
| $Z_0 = \infty$ from the profile likelihood | null hypothesis given as a new `RooRealVar` without range: use `mc_b.GetSnapshot()` |
| upper limit at the edge | scan range too small |
| HistFactory build fails | histogram owned by Python or by a file; name used twice; `HistoSys` added before its histograms |
| one nuisance parameter too many in HistFactory | the same parameter with two different names in two channels |
| fewer events than in the file | `RooDataSet.read` drops events outside the range of the observable |

## Official tutorials

ROOT reference: [RooFit](https://root.cern/doc/master/group__tutorial__roofit.html) · [RooStats](https://root.cern/doc/master/group__tutorial__roostats.html) · [HistFactory](https://root.cern/doc/master/group__tutorial__histfactory.html) · [RooFit manual](https://root.cern/manual/roofit/).

| Task | Tutorial |
|---|---|
| first model, generate, fit, plot | `rf101_basics` |
| sum of components, extended fit | `rf201_composite`, `rf202_extendedmlfit` |
| MINUIT step by step | `rf601_intminuit` |
| profile likelihood | `rf605_profilell` |
| toy study | `rf801_mcstudy` |
| simultaneous fit | `rf501_simultaneouspdf` |
| constraints | `rf604_constraints` |
| CL<sub>s</sub> limit | `StandardHypoTestInvDemo` |
| HistFactory in Python | `hf001_example` |

Course notebooks of the ROOT team: [`root-project/ROOTAdvancedCourse`](https://github.com/root-project/ROOTAdvancedCourse), `05-roofit.ipynb`.
