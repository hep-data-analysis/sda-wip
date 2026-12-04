# Observables, parameters and pdfs

## Running example

- Search for a narrow resonance, Higgs-like.
- One observable per event: the invariant mass $x$, in $100 < x < 160$ GeV.
- Signal: narrow peak at 125 GeV. Background: smooth, falling.
- This unit: the **shapes** only. Number of events, control region, systematics: later units.

<!-- FIGURE: img/unit01_model.png -->

## Three kinds of quantities

| Kind | Role | Has | Symbol | Here |
|---|---|---|---|---|
| observable | measured | a range | Roman | $x$ |
| parameter | estimated by the fit | start value, limits | Greek | $\lambda$, $\phi$ |
| constant | known, fixed | one value | Roman | $x_0 = 125$ GeV, $w = 3$ GeV |

- The **range** of an observable defines the model.
- The **limits** of a parameter only guide the minimiser.
- The kind is a choice of the model: $x_0$ is a constant here, a parameter in a mass measurement.
- Notation: $f(x\,|\,\theta)$, observables before the bar, parameters after. Constants are not written.

## Pdf

Positive, and normalised **on the range of the observable** for every value of the parameters:

$$\int_{x_{\rm lo}}^{x_{\rm hi}} f(x\,|\,\theta)\, {\rm d}x = 1 .$$

- Same formula, different range: different pdf.
- If the normalisation depends on $\theta$, it changes at every step of the fit.

**Signal**, Gaussian:

$$f_s(x) = \frac{1}{\mathcal{N}_s}\, \exp\!\left[-\frac{(x - x_0)^2}{2 w^2}\right], \qquad \mathcal{N}_s \simeq \sqrt{2\pi}\, w .$$

Edges more than $8w$ from the peak: truncation negligible. No parameters.

**Background**, exponential, $\lambda < 0$:

$$f_b(x\,|\,\lambda) = \frac{\lambda\, e^{\lambda x}}{e^{\lambda x_{\rm hi}} - e^{\lambda x_{\rm lo}}} .$$

Nominal slope $\lambda = -0.030$ GeV$^{-1}$. The denominator depends on $\lambda$.

**Signal and background**, fraction $0 \le \phi \le 1$:

$$f(x\,|\,\phi, \lambda) = \phi\, f_s(x) + (1 - \phi)\, f_b(x\,|\,\lambda) .$$

- Normalised for every $\phi$, because each term is.
- Two parameters: $\phi$, $\lambda$.
- Shape only. The number of events enters in unit 3.

::: {.roofit}
```python
import ROOT

x = ROOT.RooRealVar("x", "mass [GeV]", 100, 160)                # range
slope = ROOT.RooRealVar("slope", "lambda", -0.030, -0.1, 0.0)   # start, limits
phi = ROOT.RooRealVar("phi", "phi", 0.05, 0.0, 1.0)
mean = ROOT.RooRealVar("mean", "x_0", 125.0)                    # one value
width = ROOT.RooRealVar("width", "w", 3.0)

sig = ROOT.RooGaussian("sig", "f_s", x, mean, width)
bkg = ROOT.RooExponential("bkg", "f_b", x, slope)               # exp(slope*x)
model = ROOT.RooAddPdf("model", "f", [sig, bkg], [phi])         # 1 fraction
```

| Formula | RooFit |
|---|---|
| $x$, $\lambda$, $\phi$, $x_0$, $w$ | `RooRealVar` |
| $f_s(x)$ | `RooGaussian(x, mean, width)` |
| $f_b(x\,\vert\,\lambda)$ | `RooExponential(x, slope)` |
| $\phi f_s + (1-\phi) f_b$ | `RooAddPdf([sig, bkg], [phi])` |

Function and pdf:

```python
x.setVal(125.0)
bkg.getVal()                    # exp(slope*x): not normalised
bkg.getVal(ROOT.RooArgSet(x))   # f_b(x | lambda): normalised on the range of x
```

Plot:

```python
frame = x.frame(Title="signal + background, shape only")
model.plotOn(frame)
model.plotOn(frame, Components="bkg",
             LineStyle=ROOT.kDashed, LineColor=ROOT.kRed)
frame.Draw()
```
:::

::: {.tips}
- **Do not normalise.** Write the function. RooFit normalises it on the range of the observable, at every value of the parameters: analytically when it knows the integral, numerically otherwise.
- **Everything is a `RooRealVar`.** Observable or parameter is decided by the context, not by the declaration: a variable is an observable when it is in the dataset (or in the normalisation set of `getVal`), a parameter otherwise.
- **Constant or fixed.** One value: constant. `setConstant(True)` fixes a parameter for one fit; `setConstant(False)` frees it.
- **No limits at unphysical points.** A Gaussian width with lower limit 0 lets the minimiser reach a singular pdf: use a small positive value (e.g. 0.1). A parameter that ends at a limit has unreliable errors: widen the limits.
- **One name.** The first argument is the name that RooFit, the workspace and the checks see. Use the name of the Python variable.
- **`RooArgSet` or `RooArgList`.** Set: no order (observables, normalisation sets). List: ordered (`@0, @1` of a formula, coefficients of a sum). Python lists are accepted where a list is expected.
:::

## Exercises

::: {.exercise}
1. $f_b(125\,|\,\lambda = -0.030)$ by hand. Compare with `bkg.getVal(ROOT.RooArgSet(x))` and `bkg.getVal()`. Which one is the pdf?
2. Range $[110, 140]$ GeV. Repeat 1. Explain.
3. $N_s = 100$, $N_b = 2000$: which $\phi$?
4. $f_b$ for $\lambda = -0.020, -0.030, -0.040$ GeV$^{-1}$ on one frame. Why must the curves cross?
5. $x_0$ as a parameter: what changes in the code? How many parameters?
:::

## In short

- Observable: range. Parameter: start value, limits. Constant: one value.
- A pdf is normalised on the range of the observable. RooFit does it.
- A sum of pdfs with a fraction describes the shape of the data.

## References

- G. Cowan, *Statistical Data Analysis*, Oxford University Press (1998), chapters 1–2.
- PDG, *Review of Particle Physics*, chapter 40, *Statistics* (2026 edition).
- W. Verkerke, D. Kirkby, *The RooFit toolkit for data modeling*, arXiv:physics/0306116.
- [`docs/cheatsheet.md`](../docs/cheatsheet.md): variables, pdfs, sum of components. [`docs/roofit_pdfs.md`](../docs/roofit_pdfs.md): available pdfs.

<!-- SLIDES: table observable / parameter / constant; f(x|phi,lambda) = phi f_s + (1-phi) f_b; figure img/unit01_model.png; getVal() vs getVal(normset); tips -->
