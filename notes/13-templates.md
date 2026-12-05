# Templates

## When there is no formula

The running example has an analytic shape for each component: a Gaussian, an exponential. In a real analysis this is the exception. The shapes come from **simulation**: millions of simulated events, selected like the data, filled into histograms. There is no formula, only the histogram.

A **template** is the histogram of the expected number of events of one component, in the bins of the observable, for given values of the parameters.

## The binned model

Unit 3 wrote the binned extended likelihood: one Poisson term per bin,

$$L = \prod_{j=1}^{B} \text{Pois}\big(n_j\,|\,\nu_j\big), \qquad \nu_j = \nu_{s,j} + \nu_{b,j} ,$$

where $\nu_{s,j}$, $\nu_{b,j}$ are the expected signal and background counts in bin $j$: the content of the templates. The parameters enter in two ways.

- **Rate**: a factor that multiplies the whole template. $\mu$, $\epsilon$, $\kappa_b$ act this way: $\nu_{s,j} = \mu\,\epsilon\, N_s\, p_{s,j}$.
- **Shape**: a change of the content of each bin relative to the others. $\lambda$ acts this way: it moves background events from low to high $x$, at fixed total.

The free normalisations $\mu$ and $\kappa_b$ are simple factors. The constrained parameters, $\alpha_{\rm eff}$ and $\alpha_{\rm shape}$ of unit 12, need templates at more than one value.

## Up and down templates

For each standardised nuisance parameter three templates are produced:

| Template | Parameter value | Name |
|---|---|---|
| nominal | $\alpha = 0$ | $\nu_j^0$ |
| up | $\alpha = +1$ | $\nu_j^+$ |
| down | $\alpha = -1$ | $\nu_j^-$ |

In a real analysis, the up and down templates come from simulations with the parameter moved by one standard deviation (a different energy scale, a different efficiency map). In the running example they come from the analytic model, evaluated at $\alpha = 0, \pm 1$.

- For a **rate** effect only two numbers are needed: the factors at $\alpha = \pm 1$. For $\epsilon = 1 + 0.10\,\alpha_{\rm eff}$: 1.10 and 0.90.
- For a **shape** effect the full histograms are needed.

## Interpolation

Between and beyond the three templates the model must be defined for every $\alpha$: the templates are **interpolated**, bin by bin. Two common choices:

**Piecewise linear**, for shapes:

$$\nu_j(\alpha) = \begin{cases} \nu_j^0 + \alpha\,(\nu_j^+ - \nu_j^0) & \alpha \ge 0 \\ \nu_j^0 + \alpha\,(\nu_j^0 - \nu_j^-) & \alpha < 0 \end{cases}$$

**Exponential**, for rates, with factors $f^\pm$ at $\alpha = \pm 1$:

$$f(\alpha) = \begin{cases} (f^+)^{\alpha} & \alpha \ge 0 \\ (f^-)^{-\alpha} & \alpha < 0 \end{cases}$$

which stays positive for any $\alpha$.

- The interpolation is a model choice. It agrees with the true dependence at $\alpha = 0, \pm 1$ and approximates it elsewhere.
- The piecewise linear form has a kink at $\alpha = 0$, which can disturb the minimiser; in practice a smooth polynomial is used for $|\alpha| < 1$.
- A linear extrapolation can give negative counts for large $|\alpha|$.

### Statistical uncertainty of the templates

A template from simulation has a statistical uncertainty in each bin, from the finite number of simulated events. When it is not negligible compared with the data, it enters the likelihood with one more nuisance parameter per bin (the Barlow–Beeston method, unit 14).

::: {.roofit}
Templates from the analytic model: the expected content of each bin, without fluctuations.

```python
x.setBins(30)
obs = ROOT.RooArgSet(x)
expected = ROOT.RooFit.ExpectedData(True)
mu.setVal(1.0); eps.setVal(1.0); kb.setVal(1.0)

h_sig = model_s.generateBinned(obs, expected).createHistogram("h_sig", x)

slope.setVal(-0.030)
h_bkg = model_b.generateBinned(obs, expected).createHistogram("h_bkg", x)

slope.setVal(-0.030 + 0.005)       # alpha_shape = +1
t_up = model_b.generateBinned(obs, expected)
h_bkg_up = t_up.createHistogram("h_bkg_up", x)

slope.setVal(-0.030 - 0.005)       # alpha_shape = -1
t_dn = model_b.generateBinned(obs, expected)
h_bkg_dn = t_dn.createHistogram("h_bkg_dn", x)

slope.setVal(-0.030)
```

`model_s` and `model_b` are the signal and background components alone, each with its yield: `RooAddPdf([sig], [nsig])`, `RooAddPdf([bkg], [nbkg])`.

The data in the same bins:

```python
h_data = data_sr.createHistogram("h_data", x)
```
:::

::: {.tips}
- **Expected, not generated.** `ExpectedData(True)` fills each bin with its expected content. Without it the template fluctuates like a dataset.
- **Same binning everywhere.** Data and templates with the same bins: set `x.setBins(...)` once, before all the histograms.
- **Rate or shape.** If the up and down templates differ from the nominal by the same factor in every bin, the effect is a pure rate: use two numbers, not two histograms.
- **Look at the templates.** Plot nominal, up and down on one canvas, and their ratio to the nominal. Unexpected spikes are statistical fluctuations of the simulation, not physics.
- **Reset the parameters.** After making the up and down templates, put the parameters back to the nominal values.
:::

## Exercises

::: {.exercise}
1. Make the nominal, up and down background templates. Plot them and their ratio to the nominal. Is the effect of $\lambda$ a rate, a shape, or both?
2. Make the signal templates for $\epsilon = 0.90, 1.00, 1.10$. Show that they differ only by a factor.
3. Make a template at $\alpha_{\rm shape} = 0.5$ from the analytic model and compare it with the linear interpolation of the three templates. Where is the difference largest?
4. Repeat 3 at $\alpha_{\rm shape} = +3$ and $-3$. Can the linear interpolation give negative counts? In which bins?
5. Generate the nominal background template from a "simulation" of 5000 events instead of `ExpectedData`. How large are the bin-to-bin fluctuations compared with the data?
:::

## In short

- Without a formula, a component is a template: a histogram of expected counts.
- Each constrained nuisance parameter needs templates at $\alpha = 0, \pm 1$; the model interpolates between them.
- Rate effects need two numbers, shape effects two histograms. The interpolation is a model choice.

## References

- J. S. Conway, *Incorporating nuisance parameters in likelihoods for multisource spectra*, arXiv:1103.0354.
- K. Cranmer, *Practical Statistics for the LHC*, arXiv:1503.07622.
- R. Barlow, C. Beeston, Comput. Phys. Commun. 77 (1993) 219.

<!-- SLIDES: template = histogram of expected counts; rate vs shape; table nominal/up/down; piecewise linear and exponential interpolation; figure: nominal/up/down background templates and ratio -->
