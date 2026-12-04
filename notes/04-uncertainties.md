# Uncertainties

## How wide is the minimum

The estimate $\hat\theta$ of unit 2 is a random variable: another experiment gives other data and another estimate. Its spread is the **uncertainty** of the measurement. The likelihood of the observed data already contains it: a narrow minimum of $-\ln L$ means that the data exclude values of $\theta$ close to $\hat\theta$; a wide minimum means that they do not.

The model of this unit is the extended model of unit 3, with parameters $\mu$, $\kappa_b$, $\lambda$.

## Parabolic errors: the curvature

For large samples $-\ln L$ is close to a parabola around its minimum. With one parameter:

$$-\ln L(\theta) \simeq -\ln L(\hat\theta) + \frac{(\theta - \hat\theta)^2}{2\,\sigma_{\hat\theta}^2}, \qquad \frac{1}{\sigma_{\hat\theta}^2} = \left.\frac{{\rm d}^2(-\ln L)}{{\rm d}\theta^2}\right|_{\hat\theta} .$$

A large curvature gives a small error. With several parameters the second derivatives form the **Hessian** matrix $H$, and the **covariance matrix** of the estimates is its inverse:

$$H_{ij} = \left.\frac{\partial^2(-\ln L)}{\partial\theta_i\, \partial\theta_j}\right|_{\hat\theta}, \qquad V = H^{-1}, \qquad \sigma_i = \sqrt{V_{ii}}, \qquad \rho_{ij} = \frac{V_{ij}}{\sigma_i\, \sigma_j} .$$

- $\sigma_i$ is the error on $\hat\theta_i$, with the other parameters free.
- $\rho_{ij}$ is the correlation between two estimates. In the running example $\hat\mu$ and $\hat\kappa_b$ are anti-correlated: background events under the peak can be counted as signal, and the other way round.

### Error on a function of the parameters

For $\eta = g(\theta)$, at first order:

$$\sigma_{\hat\eta}^2 = \sum_{i,j} \frac{\partial g}{\partial\theta_i}\, \frac{\partial g}{\partial\theta_j}\, V_{ij} .$$

For a linear function the formula is exact. Example: $\nu_s = \mu N_s$ gives $\sigma_{\hat\nu_s} = N_s\, \sigma_{\hat\mu}$.

## Likelihood intervals

The parabola is an approximation. The likelihood itself gives an interval without it: the values of $\theta$ for which $-\ln L$ rises by less than $1/2$ above the minimum,

$$-\ln L(\theta) - (-\ln L(\hat\theta)) \le \tfrac{1}{2} .$$

- For a parabola the interval is $\hat\theta \pm \sigma_{\hat\theta}$: the two methods agree.
- If $-\ln L$ is not a parabola, the interval is **asymmetric**: $\hat\theta^{+\sigma_+}_{-\sigma_-}$.
- The interval does not change under a change of parameters (unit 12): the interval for $\nu_s$ is the interval for $\mu$ times $N_s$, also when it is asymmetric.

| $\Delta(-\ln L)$ | one parameter | coverage (Gaussian limit) |
|---|---|---|
| 0.5 | $\pm 1\sigma$ | 68.3 % |
| 2.0 | $\pm 2\sigma$ | 95.4 % |
| 4.5 | $\pm 3\sigma$ | 99.7 % |

In general $\Delta(-\ln L) = Z^2/2$ for $\pm Z\sigma$. With several parameters, the interval on one parameter is computed with the others **re-minimised** at each value: this is the profile likelihood of unit 5.

### Two parameters: contours

The region $\Delta(-\ln L) \le 0.5$ in the plane of two parameters is an ellipse (a parabola in two dimensions). Its projections on the axes are the one-parameter intervals; its tilt is the correlation. The ellipse contains the true pair of values only in 39 % of the experiments: for a 68 % region in two dimensions the threshold is $\Delta(-\ln L) = 1.15$.

## MINUIT

The minimiser of RooFit is MINUIT (Minuit2 in ROOT 6). Three algorithms, used in this order:

| Algorithm | Does | Gives |
|---|---|---|
| MIGRAD | finds the minimum, building an estimate of $V$ along the way | $\hat\theta$, approximate $V$, EDM |
| HESSE | computes the second derivatives at the minimum | $V$, parabolic errors |
| MINOS | for each requested parameter, finds where $\Delta(-\ln L) = 1/2$, re-minimising the others | asymmetric errors |

- **EDM** (estimated distance to minimum): the expected decrease of $-\ln L$ if the minimiser went on. Small at convergence.
- **Status** and **covariance quality** say whether the result can be used: status 0 (converged), quality 3 (full, accurate covariance matrix).
- Parameters with limits are transformed internally into unbounded ones. Close to a limit the transformation distorts the errors.

::: {.roofit}
`fitTo` runs MIGRAD and HESSE. MINOS on request:

```python
res = model_ext.fitTo(data, ROOT.RooFit.Save(), ROOT.RooFit.PrintLevel(-1),
                      ROOT.RooFit.Minos(ROOT.RooArgSet(mu)))

res.status(), res.covQual(), res.edm()
mu.getVal(), mu.getError()          # HESSE (parabolic)
mu.getErrorLo(), mu.getErrorHi()    # MINOS (asymmetric; ErrorLo < 0)
res.correlation(mu, kb)
res.covarianceMatrix().Print()
res.correlationMatrix().Print()
```

The same steps, one by one, with `RooMinimizer`:

```python
nll = model_ext.createNLL(data, ROOT.RooFit.Extended(True))
minim = ROOT.RooMinimizer(nll)
minim.setPrintLevel(-1)
minim.minimize("Minuit2", "Migrad")
minim.hesse()
minim.minos(ROOT.RooArgSet(mu))
res = minim.save()
```

$-\ln L$ as a function of one parameter, the others fixed at their current values:

```python
frame = mu.frame(ROOT.RooFit.Range(0.0, 2.5))
nll.plotOn(frame, ROOT.RooFit.ShiftToZero())
```

Contours in the plane of two parameters:

```python
cont = minim.contour(mu, kb, 1, 2)      # 1 and 2 sigma
cont.Draw()
```
:::

::: {.tips}
- **Read the status first.** Status 0 and covariance quality 3, then the numbers. With quality 1 or 2 the errors are approximate or forced.
- **HESSE is already there.** `fitTo` runs it after MIGRAD: the errors of `getError()` are HESSE errors.
- **MINOS only where needed.** One minimisation per side per parameter: ask it for the parameter of interest, not for all.
- **`getErrorLo()` is negative.** It is the lower error with its sign; the interval is `[val + lo, val + hi]`.
- **The `nll` plot is not the profile.** `nll.plotOn` keeps the other parameters fixed: the curve is narrower than the one that MINOS uses. Unit 5 builds the profile.
- **A correlation close to $\pm 1$** means that the data constrain only a combination of the two parameters. Change parameters (unit 12) or fix one of them.
- **Difficult fits.** `Strategy=2` in `fitTo` makes MINUIT more careful (and slower). A different start value tests whether the minimum is the same.
:::

## Exercises

::: {.exercise}
1. Background only on the half-line (unit 2): compute ${\rm d}^2(-\ln L)/{\rm d}\lambda^2$ and show that $\sigma_{\hat\lambda} = |\hat\lambda|/\sqrt{n}$. Compare with the HESSE error of a fit on $[100, 160]$ GeV.
2. Fit samples generated with $\mu = 1$ and with $N_s, N_b$ scaled down by 10 and by 100. Compare HESSE and MINOS errors on $\mu$. When do they differ?
3. Plot `nll` as a function of $\mu$ with `ShiftToZero`. Read the points where it crosses 0.5 and compare with HESSE and MINOS. Why is the `nll` curve narrower?
4. Draw the contours of $\mu$ and $\kappa_b$. Read the correlation from the tilt and compare with `res.correlation(mu, kb)`.
5. Compute $\sigma_{\hat\nu_s}$ from $\sigma_{\hat\mu}$. Then fit a model with `nsig` as a free `RooRealVar` instead of a formula. Compare.
:::

## In short

- Parabolic errors come from the curvature of $-\ln L$: $V = H^{-1}$.
- Likelihood intervals come from $\Delta(-\ln L) = 1/2$; they can be asymmetric and do not depend on the choice of parameters.
- MIGRAD finds the minimum, HESSE the covariance matrix, MINOS the asymmetric errors.

## References

- F. James, M. Roos, *MINUIT*, Comput. Phys. Commun. 10 (1975) 343.
- F. James, *Statistical Methods in Experimental Physics*, 2nd ed., World Scientific (2006).
- G. Cowan, *Statistical Data Analysis*, Oxford University Press (1998), chapters 6 and 9.
- PDG, *Review of Particle Physics*, chapter 40, *Statistics* (2026 edition).
- Course material: [`docs/cheatsheet.md`](../docs/cheatsheet.md) (fit, MINUIT step by step).

<!-- SLIDES: parabola and curvature, V = H^-1; Delta(-ln L) = 1/2 and table of thresholds; MIGRAD / HESSE / MINOS table; figure: nll vs mu with the 0.5 line, contour mu-kappa_b -->
