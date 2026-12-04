# Likelihood and maximum-likelihood estimator

## From the pdf to the likelihood

The data are $n$ events, with values $x_1, \dots, x_n$ of the observable. The events are independent, and each one follows the pdf of unit 1. The probability density of the whole sample is the product

$$\prod_{i=1}^{n} f(x_i\,|\,\theta).$$

Before the measurement this is a function of the data. After the measurement the data are fixed numbers, and the same product, read as a function of the parameters, is the **likelihood**:

$$L(\theta) = \prod_{i=1}^{n} f(x_i\,|\,\theta).$$

The likelihood is not a pdf of $\theta$: its integral over $\theta$ has no meaning and is not 1. It tells how probable the observed data are for each value of the parameters.

For the running example $\theta = (\phi, \lambda)$:

$$L(\phi, \lambda) = \prod_{i=1}^{n} \left[ \phi\, f_s(x_i) + (1 - \phi)\, f_b(x_i\,|\,\lambda) \right].$$

## The maximum-likelihood estimator

The **maximum-likelihood (ML) estimator** $\hat\theta$ is the value of the parameters that maximises $L(\theta)$. In practice one minimises the negative log-likelihood (NLL)

$$-\ln L(\theta) = -\sum_{i=1}^{n} \ln f(x_i\,|\,\theta),$$

which has the same minimum, turns the product into a sum and is numerically stable. Minimisers (MINUIT, unit 4) look for minima, hence the minus sign.

Properties of the ML estimator, valid for large samples:

- it is **consistent**: $\hat\theta$ approaches the true value as $n$ grows;
- its bias goes to zero, and its variance reaches the smallest possible value (the Cramér–Rao bound);
- its distribution becomes Gaussian, with a width that decreases as $1/\sqrt{n}$;
- it is **invariant** under a change of parameters: if $\eta = g(\theta)$, then $\hat\eta = g(\hat\theta)$ (unit 12).

For small samples none of these is guaranteed. Unit 6 checks them with toy experiments.

### A case with a solution on paper

Background only, on the half-line $x \ge x_{\rm lo}$: $f(x\,|\,\lambda) = -\lambda\, e^{\lambda (x - x_{\rm lo})}$ with $\lambda < 0$. Then

$$-\ln L(\lambda) = -n \ln(-\lambda) - \lambda \sum_{i=1}^{n} (x_i - x_{\rm lo}), \qquad \frac{{\rm d}(-\ln L)}{{\rm d}\lambda} = 0 \ \Rightarrow\ \hat\lambda = -\frac{1}{\bar x - x_{\rm lo}},$$

where $\bar x$ is the sample mean. On the finite range $[x_{\rm lo}, x_{\rm hi}]$ the normalisation depends on $\lambda$ (unit 1), the equation has no closed solution, and the minimum is found numerically. The same holds for the mixture: in practice the minimum is always found by a minimiser.

::: {.roofit}
Generate a sample from the model, fit it, read the result.

```python
data = model.generate(ROOT.RooArgSet(x), 2100)
res = model.fitTo(data, Save=True, PrintLevel=-1)

res.status()                     # 0: the minimiser converged
phi.getVal(), phi.getError()     # phi-hat and its error
slope.getVal(), slope.getError()
res.Print()
```

`fitTo` builds $-\ln L$ from the pdf and the data, and minimises it. The parameters are updated in place: after the fit, `phi` and `slope` hold the estimates.

Plot the data and the fitted model:

```python
frame = x.frame(Title="unbinned ML fit", Bins=30)
data.plotOn(frame)
model.plotOn(frame)
model.plotOn(frame, Components="bkg",
             LineStyle=ROOT.kDashed, LineColor=ROOT.kRed)
```

The binning of the plot is only for the eye: the fit uses each event.
:::

## Binned likelihood

With many events, or when the data come as a histogram, the events are grouped in $B$ bins. Bin $j$ contains $n_j$ events; the probability that an event falls in bin $j$ is

$$p_j(\theta) = \int_{\text{bin } j} f(x\,|\,\theta)\, {\rm d}x .$$

For a fixed total $n$, the counts follow a multinomial distribution and

$$-\ln L(\theta) = -\sum_{j=1}^{B} n_j \ln p_j(\theta) + \text{const}.$$

- Bins much narrower than the structures of the pdf lose almost no information: the binned fit approaches the unbinned one.
- Wide bins lose the position of the events inside each bin.
- The integral $p_j$ is often approximated by the value of the pdf at the bin centre times the bin width. The approximation is poor where the pdf changes fast inside a bin.

Unit 3 replaces the multinomial with one Poisson term per bin. That form of the binned likelihood comes back in the last unit.

::: {.roofit}
Binned data are a `RooDataHist`. The fit command is the same.

```python
x.setBins(30)                                         # 2 GeV bins
hist = model.generateBinned(ROOT.RooArgSet(x), 2100)  # a RooDataHist
res_b = model.fitTo(hist, Save=True, PrintLevel=-1)
```

From an existing histogram, or from an unbinned dataset:

```python
hist = ROOT.RooDataHist("hist", "hist", ROOT.RooArgList(x), h)   # h: a TH1
hist = data.binnedClone()
```

By default the pdf is evaluated at the bin centre. `IntegrateBins` integrates it over each bin:

```python
res_b = model.fitTo(hist, Save=True, PrintLevel=-1, IntegrateBins=1e-3)
```
:::

::: {.note}
The value of $-\ln L$ at the minimum has no absolute meaning: it changes with the units of $x$ and with the number of events. Only differences of $-\ln L$ between two values of the parameters carry information (units 4, 5 and 10).
:::

::: {.tips}
- **Two kinds of data.** `RooDataSet`: a table of events (from a `TTree`, a text file, numpy), unbinned. `RooDataHist`: a histogram (from a `TH1`), binned. The same `fitTo` works with both.
- **Weighted data.** Both can carry weights (bin contents of a histogram, event weights of a simulation). With event weights, the default errors are wrong: use `SumW2Error=True` or `AsymptoticError=True` in `fitTo`.
- **Check the fit.** `Save=True`, then `res.status() == 0` and `res.covQual() == 3`. A converged fit is not a good fit, but a fit that did not converge is never good.
- **Start values.** Close to the expected result. A start value far away can end in a different minimum.
- **Binning of the plot.** `Bins=` in `frame` changes only the picture, not an unbinned fit.
:::

## Exercises

::: {.exercise}
1. Derive $\hat\lambda$ for the exponential on the half-line. Generate 2000 background events on $[100, 160]$ GeV with $\lambda = -0.030$ GeV$^{-1}$, compute $-1/(\bar x - x_{\rm lo})$ and compare it with the fit. Which one is right, and why?
2. Fit samples of 210, 2100 and 21000 events. How do the errors on $\phi$ and $\lambda$ scale?
3. Fit the same sample binned with 30 bins and with 6 bins, with and without `IntegrateBins`. Compare $\hat\phi$, $\hat\lambda$ and their errors with the unbinned fit.
4. Plot $-\ln L$ as a function of $\phi$, with $\lambda$ fixed at its estimate. Where is the minimum? How wide is the curve at 0.5 above the minimum? (Unit 4 explains why 0.5.)
:::

## In short

- The likelihood is the probability of the observed data, read as a function of the parameters.
- The ML estimator maximises it; in practice a minimiser minimises $-\ln L$.
- Binned and unbinned likelihoods agree when the bins are narrow compared with the pdf.

## References

- G. Cowan, *Statistical Data Analysis*, Oxford University Press (1998), chapter 6.
- F. James, *Statistical Methods in Experimental Physics*, 2nd ed., World Scientific (2006).
- PDG, *Review of Particle Physics*, chapter 40, *Statistics* (2026 edition).
- Course material: [`docs/cheatsheet.md`](../docs/cheatsheet.md) (data, fit, plots).

<!-- SLIDES: L(theta) = prod f(x_i|theta), -ln L as a sum; properties of the ML estimator; binned likelihood with p_j; figure: data + fit, unbinned vs binned -->
