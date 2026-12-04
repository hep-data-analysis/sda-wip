# Observables, parameters and pdfs

## The running example

The notes follow one statistical model from the first unit to the last. The model is a toy example of a search for a narrow resonance, similar to a Higgs boson search: for each selected event we measure an invariant mass $m$, in the window $100 < m < 160$ GeV. Signal events give a narrow peak at 125 GeV; background events give a smooth, falling distribution.

In this unit the model has two ingredients, the **shape** of the signal and the shape of the background, and one way to combine them. The number of events, the control region, the systematic uncertainties and HistFactory come in later units.

<!-- FIGURE: img/unit01_model.png -->

## Observables, parameters and constants

A statistical model contains three kinds of quantities.

- **Observables** are measured, event by event or as counts. Here: the mass $m$. Each observable has a **range**: the model is defined only inside it.
- **Parameters** are what we want to learn from the data, or what we need to describe the data without being interested in it. They are estimated by the fit. Each parameter has a start value and, if needed, **limits** that guide the minimiser.
- **Constants** have a fixed, known value in the current problem.

| Kind | Symbol | Examples in this unit |
|---|---|---|
| observable | Roman letter | $m$ |
| parameter | Greek letter | $\lambda$ (background slope), $\phi$ (signal fraction) |
| constant | Roman letter | $m_0 = 125$ GeV, $w = 3$ GeV, the range $[m_{\rm lo}, m_{\rm hi}] = [100, 160]$ GeV |

The same quantity can change kind from one problem to another. In this unit the position $m_0$ and the width $w$ of the peak are constants; in a measurement of the mass, $m_0$ would be a parameter. The choice is part of the model, not of the physics.

In a pdf, a vertical bar separates the observables from the parameters: $f(m\,|\,\lambda)$ is a function of $m$, for a given value of $\lambda$. Constants are not written.

## Probability density functions

A probability density function (pdf) $f(m\,|\,\theta)$ gives the probability to find an event in $[m, m + {\rm d}m]$. It is positive and normalised **on the range of the observable**:

$$\int_{m_{\rm lo}}^{m_{\rm hi}} f(m\,|\,\theta)\, {\rm d}m = 1 \quad \text{for every value of } \theta.$$

The normalisation depends on the range. The same functional form, on two different ranges, gives two different pdfs.

### Signal: a Gaussian peak

$$f_s(m) = \frac{1}{\mathcal{N}_s}\, \exp\!\left[-\frac{(m - m_0)^2}{2 w^2}\right], \qquad \mathcal{N}_s = \int_{m_{\rm lo}}^{m_{\rm hi}} \exp\!\left[-\frac{(m - m_0)^2}{2 w^2}\right] {\rm d}m .$$

With $m_0 = 125$ GeV and $w = 3$ GeV both edges of the range are more than eight widths away from the peak: $\mathcal{N}_s$ is $\sqrt{2\pi}\, w$ to an excellent approximation. In this unit $f_s$ has no parameters.

### Background: a falling exponential

$$f_b(m\,|\,\lambda) = \frac{\lambda\, e^{\lambda m}}{e^{\lambda m_{\rm hi}} - e^{\lambda m_{\rm lo}}}, \qquad \lambda < 0 .$$

The slope $\lambda$, in GeV$^{-1}$, is a parameter; its nominal value is $\lambda = -0.030$ GeV$^{-1}$. The denominator is the integral of $e^{\lambda m}$ on the range, times $\lambda$: it changes with $\lambda$, so the normalisation must be recomputed at every value of the parameter.

### Signal and background together

The two shapes are combined with a **fraction** $\phi$, the probability that an event is signal:

$$f(m\,|\,\phi, \lambda) = \phi\, f_s(m) + (1 - \phi)\, f_b(m\,|\,\lambda), \qquad 0 \le \phi \le 1 .$$

The sum is normalised for every $\phi$, because each term is. The model has two parameters: $\phi$ and $\lambda$.

This model describes the **shape** of the data, not the number of events. Unit 3 replaces the fraction with the expected numbers of signal and background events.

::: {.roofit}
Every quantity is a `RooRealVar`; the number of arguments decides its kind.

```python
import ROOT

m     = ROOT.RooRealVar("m", "m [GeV]", 100, 160)                        # observable: a range
slope = ROOT.RooRealVar("slope", "lambda [1/GeV]", -0.030, -0.1, 0.0)    # parameter: start value, limits
phi   = ROOT.RooRealVar("phi", "signal fraction", 0.05, 0.0, 1.0)        # parameter
mean  = ROOT.RooRealVar("mean", "m_0", 125.0)                            # constant
width = ROOT.RooRealVar("width", "w", 3.0)                               # constant

sig   = ROOT.RooGaussian("sig", "f_s", m, mean, width)
bkg   = ROOT.RooExponential("bkg", "f_b", m, slope)                      # exp(slope * m)
model = ROOT.RooAddPdf("model", "f", [sig, bkg], [phi])                  # 2 pdfs, 1 fraction
```

`RooExponential` and `RooGaussian` are written without normalisation: RooFit computes the integral on the range of `m`, analytically when it can.

| Formula | RooFit |
|---|---|
| $m \in [100, 160]$ | `RooRealVar("m", ..., 100, 160)` |
| $\lambda$, $\phi$ | `RooRealVar` with start value and limits |
| $m_0$, $w$ | `RooRealVar` with one value |
| $f_s(m)$ | `RooGaussian(m, mean, width)` |
| $f_b(m\,\vert\,\lambda)$ | `RooExponential(m, slope)` |
| $\phi f_s + (1-\phi) f_b$ | `RooAddPdf([sig, bkg], [phi])` |
:::

## What the normalisation means in practice

A pdf in RooFit has two values: the function as written, and the normalised pdf.

::: {.roofit}
```python
m.setVal(125.0)
bkg.getVal()                       # exp(slope * m): not normalised
bkg.getVal(ROOT.RooArgSet(m))      # f_b(m | lambda): normalised on the range of m
```

Plot the model and its background component:

```python
frame = m.frame(Title="signal + background, shape only")
model.plotOn(frame)
model.plotOn(frame, Components="bkg", LineStyle=ROOT.kDashed, LineColor=ROOT.kRed)
c = ROOT.TCanvas("c", "c", 800, 500)
frame.Draw()
c.Draw()
```
:::

Two consequences of the normalisation are worth remembering.

- Changing the **range** of the observable changes the pdf, even with the same parameters. A narrower window around the peak gives a larger signal density, because the same probability is spread over a smaller interval.
- The **limits** of a parameter do not change the pdf. They only restrict the values that the minimiser will try.

::: {.note}
Range and limits are both set in a `RooRealVar`, but they have different roles: the range of an observable defines the model; the limits of a parameter guide the fit. A limit that excludes the true value gives a wrong fit, without any error message.
:::

## Exercises

::: {.exercise}
1. Compute $f_b(125\,|\,\lambda = -0.030)$ with the formula above and compare it with `bkg.getVal(ROOT.RooArgSet(m))`. Compare also with `bkg.getVal()`: which one is the pdf?
2. Change the range of $m$ to $[110, 140]$ GeV and repeat question 1. Explain the difference.
3. The nominal numbers of events are $N_s = 100$ and $N_b = 2000$. Which value of $\phi$ do they correspond to?
4. Plot the background for $\lambda = -0.020$, $-0.030$, $-0.040$ GeV$^{-1}$ on the same frame. Where do the curves cross, and why must they cross?
5. In this unit $m_0$ is a constant. What would change in the code, and in the number of parameters, if it were a parameter?
:::

## In short

- Observables have a range; parameters have start values and limits; constants have one value.
- A pdf is normalised on the range of the observable, for every value of the parameters.
- A sum of normalised pdfs with a fraction is a normalised pdf: it describes the shape of the data.

## References

- G. Cowan, *Statistical Data Analysis*, Oxford University Press (1998), chapters 1 and 2.
- PDG, *Review of Particle Physics*, chapter 40, *Statistics* (2026 edition).
- W. Verkerke, D. Kirkby, *The RooFit toolkit for data modeling*, arXiv:physics/0306116.
- Course material: [`docs/cheatsheet.md`](../docs/cheatsheet.md) (variables, pdfs, sum of components), [`docs/roofit_pdfs.md`](../docs/roofit_pdfs.md) (available pdfs).

<!-- SLIDES: table observable / parameter / constant; f(m|phi,lambda) = phi f_s + (1-phi) f_b; figure img/unit01_model.png; getVal() vs getVal(normset) -->
