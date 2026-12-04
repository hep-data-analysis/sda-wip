# Nuisance parameters and profile likelihood

## Parameters of interest and nuisance parameters

The extended model of unit 3 has three parameters, but the search is about one of them.

- **Parameter of interest** (POI): what the measurement is for. Here the signal strength $\mu$.
- **Nuisance parameters**: needed to describe the data, not interesting in themselves. Here $\kappa_b$ and $\lambda$. We write them together as $\theta = (\kappa_b, \lambda)$.

The nuisance parameters are unknown, and their uncertainty must enter the result on $\mu$. The question of this unit: how to remove them from the likelihood, so that it depends on $\mu$ only.

## Profile likelihood

For each value of $\mu$, take the nuisance parameters that maximise the likelihood **at that value of $\mu$**:

$$\hat{\hat\theta}(\mu) = \arg\max_\theta L(\mu, \theta), \qquad L_{\rm p}(\mu) = L\big(\mu, \hat{\hat\theta}(\mu)\big) .$$

- $\hat{\hat\theta}(\mu)$ is the **conditional** estimate: a fit with $\mu$ fixed.
- $(\hat\mu, \hat\theta)$ is the **unconditional** estimate: the usual fit, all parameters free.
- $L_{\rm p}$ is the **profile likelihood**: a function of $\mu$ only. Its maximum is at $\hat\mu$.

The ratio to the global maximum is the **profile likelihood ratio**. We use it through

$$t_\mu = -2 \ln \frac{L\big(\mu, \hat{\hat\theta}(\mu)\big)}{L(\hat\mu, \hat\theta)} = 2\,\Delta(-\ln L_{\rm p}) \ \ge 0 .$$

In the literature the ratio is often called $\lambda(\mu)$; here $\lambda$ is the background slope, so we use $t_\mu$ only.

### Interval

The rule of unit 4 applies to the profile: the 68.3 % interval on $\mu$ is where

$$\Delta(-\ln L_{\rm p}) \le \tfrac{1}{2} \quad\Longleftrightarrow\quad t_\mu \le 1 .$$

This is exactly what MINOS computes: at each trial value of $\mu$ it re-minimises the other parameters. For large samples $t_\mu$ follows a $\chi^2$ distribution with one degree of freedom (Wilks' theorem, unit 10), whatever the number of nuisance parameters.

## Profile and slice

Two curves of $-\ln L$ as a function of $\mu$:

| Curve | Nuisance parameters | Width |
|---|---|---|
| **slice** | fixed at $\hat\theta$ | too narrow if $\mu$ and $\theta$ are correlated |
| **profile** | re-minimised at each $\mu$: $\hat{\hat\theta}(\mu)$ | includes their uncertainty |

In the plane $(\mu, \kappa_b)$, $-\ln L$ is a valley, tilted by the correlation. The slice cuts the valley along a straight line at $\kappa_b = \hat\kappa_b$; the profile follows the floor of the valley. For a Gaussian likelihood with one nuisance parameter the slice width is $\sigma_{\hat\mu}\sqrt{1 - \rho^2}$, with $\rho$ the correlation between $\hat\mu$ and $\hat\kappa_b$.

The `nll` plot of unit 4 is a slice: this is why it was narrower than MINOS.

### Statistical and systematic part

Fixing the nuisance parameters at $\hat\theta$ gives the error that the data alone would give if $\theta$ were known: the **statistical** error. The profile gives the **total** error. A common decomposition is

$$\sigma_{\rm syst} = \sqrt{\sigma_{\rm tot}^2 - \sigma_{\rm stat}^2} .$$

It is a convention, valid when the errors are close to Gaussian, not a property of the likelihood.

::: {.roofit}
Profile of $-\ln L$ in $\mu$:

```python
nll = model_ext.createNLL(data, ROOT.RooFit.Extended(True))
prof = nll.createProfile(ROOT.RooArgSet(mu))   # over kb, slope

mu.setVal(1.2)
prof.getVal()        # Delta(-ln L_p) at mu = 1.2
```

Profile and slice on the same frame:

```python
frame = mu.frame(ROOT.RooFit.Range(0.0, 2.5))
nll.plotOn(frame, ROOT.RooFit.ShiftToZero(),
           ROOT.RooFit.LineStyle(ROOT.kDashed),
           ROOT.RooFit.LineColor(ROOT.kRed))
prof.plotOn(frame)
```

Conditional fit, $\mu$ fixed:

```python
mu.setVal(0.0); mu.setConstant(True)
model_ext.fitTo(data, Save=True, PrintLevel=-1)   # kb, slope conditional
mu.setConstant(False)
```

Statistical error only: fix the nuisance parameters at their estimates and refit.

```python
kb.setConstant(True); slope.setConstant(True)
res_stat = model_ext.fitTo(data, Save=True, PrintLevel=-1)
kb.setConstant(False); slope.setConstant(False)
```
:::

| Formula | RooFit |
|---|---|
| $-\ln L(\mu, \theta)$ | `model.createNLL(data, ...)` |
| $\Delta(-\ln L_{\rm p}(\mu))$ | `nll.createProfile(RooArgSet(mu))` |
| $\hat{\hat\theta}(\mu)$ | `mu.setConstant(True)`, then `fitTo` |
| interval $t_\mu \le 1$ | MINOS on `mu` |

::: {.tips}
- **MINOS is the profile.** For the interval on one parameter, MINOS and the profile give the same numbers. The profile curve is for the picture, and for thresholds other than 1/2.
- **The profile is slow.** Each point is a fit. Plot it on a range a few errors wide, not on the whole range of the parameter.
- **Already relative.** `prof.getVal()` is $\Delta(-\ln L_{\rm p})$: zero at $\hat\mu$. Do not subtract the minimum of `nll`.
- **The profile moves the parameters.** After evaluating it, `kb` and `slope` hold the values of the last point. Save them with `snapshot()` before, restore them with `assign()` after (see `snippets/unit05.py`).
- **Free again.** After a conditional or a statistical-only fit, `setConstant(False)` on the parameters fixed. A parameter left constant changes every later fit without warning.
- **Boundary.** With the limit $\mu \ge 0$ the profile stops at 0: an interval that reaches the limit is cut, not computed.
:::

## Exercises

::: {.exercise}
1. Plot profile and slice in $\mu$. Measure the two widths at $\Delta = 1/2$ and check $\sigma_{\rm slice} \simeq \sigma_{\hat\mu}\sqrt{1 - \rho^2}$ with $\rho$ from `res.correlation(mu, kb)`.
2. Read the interval from the profile at $\Delta = 1/2$ and compare it with MINOS.
3. Compute the statistical error on $\mu$ (nuisance parameters fixed) and the systematic part. Which nuisance parameter contributes more? Fix them one at a time.
4. Conditional fit at $\mu = 0$: compare $\hat{\hat\kappa}_b(0)$ with $\hat\kappa_b$. Where did the signal events go?
5. Compute $\hat{\hat\kappa}_b(\mu)$ for $\mu$ from 0 to 2 and draw it on the contour of unit 4. Which path does it follow?
:::

## In short

- POI: what we measure. Nuisance parameters: what we need, and must account for.
- Profile likelihood: for each value of the POI, the nuisance parameters at their conditional best values.
- The profile is wider than the slice; the difference is the uncertainty of the nuisance parameters. MINOS computes the profile interval.

## References

- K. Cranmer, *Practical Statistics for the LHC*, arXiv:1503.07622.
- G. Cowan, K. Cranmer, E. Gross, O. Vitells, *Asymptotic formulae for likelihood-based tests of new physics*, arXiv:1007.1727, section 2.
- PDG, *Review of Particle Physics*, chapter 40, *Statistics* (2026 edition).
- Course material: [`docs/cheatsheet.md`](../docs/cheatsheet.md) (profile likelihood).

<!-- SLIDES: POI vs nuisance; L_p(mu) = L(mu, theta-hat-hat(mu)); t_mu and the interval t_mu <= 1; figure: profile vs slice, valley in (mu, kappa_b) with the path theta-hat-hat(mu); stat vs total error -->
