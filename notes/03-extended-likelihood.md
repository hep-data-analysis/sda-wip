# Extended likelihood

## The number of events is a measurement

In unit 2 the number of events $n$ was fixed, and only the shape of the data entered the likelihood. In a counting experiment $n$ is itself random: repeating the experiment gives a different number of events. For independent events it follows a Poisson distribution, with mean $\nu$, the **expected number of events** (the *yield*):

$$\text{Pois}(n\,|\,\nu) = \frac{\nu^n\, e^{-\nu}}{n!}.$$

The **extended likelihood** multiplies the Poisson term by the shape:

$$L(\nu, \theta) = \text{Pois}(n\,|\,\nu) \prod_{i=1}^{n} f(x_i\,|\,\theta) = \frac{e^{-\nu}}{n!} \prod_{i=1}^{n} \nu\, f(x_i\,|\,\theta).$$

This is the **marked Poisson model**: a Poisson number of events, each carrying a mark, the value $x_i$ of the observable. The same model describes the data of almost every search in particle physics.

## Signal and background yields

With two components, each has its own yield. The product $\nu f$ is the sum of the two densities:

$$\nu\, f(x\,|\,\theta) = \nu_s\, f_s(x) + \nu_b\, f_b(x\,|\,\lambda), \qquad \nu = \nu_s + \nu_b ,$$

and the extended likelihood of the running example is

$$L(\nu_s, \nu_b, \lambda) = \frac{e^{-(\nu_s + \nu_b)}}{n!} \prod_{i=1}^{n} \left[ \nu_s\, f_s(x_i) + \nu_b\, f_b(x_i\,|\,\lambda) \right].$$

The yields are written in terms of nominal values, which are constants, and of factors, which are parameters:

$$\nu_s = \mu\, N_s, \qquad \nu_b = \kappa_b\, N_b, \qquad N_s = 100,\ N_b = 2000 .$$

- $\mu$ is the **signal strength**: $\mu = 0$ means no signal, $\mu = 1$ the nominal signal. It is the parameter of interest of the search.
- $\kappa_b$ is the **background normalisation**: $\kappa_b = 1$ is the nominal background.

The model has three parameters: $\mu$, $\kappa_b$, $\lambda$.

### Fractions or yields

The shape-only model of unit 1 and the extended model are related by $\phi = \nu_s / (\nu_s + \nu_b)$. The extended model has one parameter more, the total yield, and one measurement more, $n$. At the minimum of the extended $-\ln L$ the total yield equals the number of events:

$$\hat\nu_s + \hat\nu_b = n .$$

The difference is in the errors. From a shape-only fit, $\hat\phi\, n$ is an estimate of the signal yield, but its error does not include the Poisson fluctuation of $n$. The extended fit includes it.

::: {.roofit}
Yields as functions of the parameters: `RooFormulaVar`, with the constants in the formula string.

```python
N_S, N_B = 100.0, 2000.0

mu = ROOT.RooRealVar("mu", "signal strength", 1.0, 0.0, 5.0)
kb = ROOT.RooRealVar("kb", "background normalisation", 1.0, 0.1, 3.0)

nsig = ROOT.RooFormulaVar("nsig", f"{N_S}*@0", ROOT.RooArgList(mu))
nbkg = ROOT.RooFormulaVar("nbkg", f"{N_B}*@0", ROOT.RooArgList(kb))

# 2 pdfs, 2 yields: extended
model_ext = ROOT.RooAddPdf("model_ext", "nu f", [sig, bkg], [nsig, nbkg])
```

| Formula | RooFit |
|---|---|
| $\mu$, $\kappa_b$ | `RooRealVar` `mu`, `kb` |
| $\nu_s = \mu N_s$ | `RooFormulaVar("nsig", f"{N_S}*@0", RooArgList(mu))` |
| $\nu_s f_s + \nu_b f_b$ | `RooAddPdf([sig, bkg], [nsig, nbkg])` |
| $\text{Pois}(n\,\vert\,\nu_s + \nu_b)$ | added by `fitTo` for an extended pdf |

The number of coefficients decides the kind of model: $N$ pdfs with $N$ yields is extended; with $N - 1$ fractions it is shape only.

Generate with a Poisson number of events, and fit:

```python
data = model_ext.generate(ROOT.RooArgSet(x), ROOT.RooFit.Extended(True))
res = model_ext.fitTo(data, Save=True, PrintLevel=-1, Extended=True)

model_ext.expectedEvents(ROOT.RooArgSet(x))   # nu_s + nu_b
data.numEntries()                             # n
```
:::

## Binned extended likelihood

In bins, each count $n_j$ is a Poisson variable with mean $\nu_j(\theta)$, and the bins are independent:

$$L(\theta) = \prod_{j=1}^{B} \text{Pois}\big(n_j\,|\,\nu_j(\theta)\big), \qquad \nu_j = \nu_s\, p_{s,j} + \nu_b\, p_{b,j}(\lambda),$$

where $p_{s,j}$ and $p_{b,j}$ are the fractions of signal and background in bin $j$ (unit 2). The product of Poisson terms contains the Poisson term of the total and the multinomial of unit 2. This form of the likelihood is the starting point of the last unit.

::: {.note}
A yield can be negative in the formula, not in the data: $\nu_s + \nu_b$ and each $\nu_j$ must stay positive. A limit $\mu \ge 0$ avoids the problem, but puts a boundary at the place where a search without signal has its estimate. Units 6 and 10 come back to this.
:::

::: {.tips}
- **Extended without asking.** A `RooAddPdf` with as many yields as pdfs is extended: `fitTo` adds the Poisson term. `Extended=True` makes it explicit.
- **Yields as formulas.** Constants in the formula string with an f-string, parameters as `@0, @1`: `f"{N_S}*@0*@1"`. Few named constants (`N_S`, `N_B`), not numbers spread in the code.
- **Expected and observed.** `model.expectedEvents(ROOT.RooArgSet(x))` is $\nu_s + \nu_b$; `data.numEntries()` is $n$.
- **Generate as nature does.** `generate(..., Extended(True))` draws $n$ from a Poisson distribution. A fixed number of events removes the fluctuation of $n$ from the toys.
:::

## Exercises

::: {.exercise}
1. Show that at the minimum of the extended $-\ln L$ the total yield equals $n$. Hint: scale both yields by the same factor.
2. Fit the same sample with the shape-only model of unit 1 and with the extended model. Compare $\hat\phi\, n \pm \sigma_{\hat\phi}\, n$ with $\hat\nu_s \pm \sigma_{\hat\nu_s}$. Which error is larger, and why?
3. Generate ten samples with `Extended(True)` and ten with a fixed number of events. Compare the numbers of events.
4. Generate a sample with $\mu = 0$ and fit it, first with the limit $\mu \ge 0$, then with $\mu \ge -1$. Repeat a few times. What happens to $\hat\mu$ in the two cases?
:::

## In short

- The extended likelihood adds a Poisson term for the number of events: the marked Poisson model.
- Yields are written as nominal constants times parameters: $\nu_s = \mu N_s$, $\nu_b = \kappa_b N_b$.
- In bins, the extended likelihood is a product of Poisson terms, one per bin.

## References

- R. Barlow, *Extended maximum likelihood*, NIM A 297 (1990) 496.
- K. Cranmer, *Practical Statistics for the LHC*, arXiv:1503.07622.
- G. Cowan, *Statistical Data Analysis*, Oxford University Press (1998), chapter 6.
- Course material: [`docs/cheatsheet.md`](../docs/cheatsheet.md) (sum of components, fit).

<!-- SLIDES: L = Pois(n|nu) prod f(x_i): marked Poisson; nu_s = mu N_s, nu_b = kappa_b N_b; fractions vs yields (one parameter, one measurement more); binned: prod Pois(n_j|nu_j) -->
