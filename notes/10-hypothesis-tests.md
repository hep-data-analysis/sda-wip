# Hypothesis tests

## Is there a signal?

The fit gives $\hat\mu$ and an interval. A search asks a different question: are the data compatible with **background only**? This is a hypothesis test.

- **Null hypothesis** $H_0$: the hypothesis we try to reject. For a discovery, background only: $\mu = 0$.
- **Alternative** $H_1$: signal plus background, $\mu > 0$.
- **Test statistic** $q$: a number computed from the data, larger when the data look less like $H_0$.
- **p-value**: the probability, if $H_0$ is true, to find $q$ at least as large as observed:

$$p = \int_{q_{\rm obs}}^{\infty} f(q\,|\,H_0)\, {\rm d}q .$$

- **Significance** $Z$: the p-value expressed as a number of Gaussian standard deviations, one-sided:

$$Z = \Phi^{-1}(1 - p) .$$

| $Z$ | $p$ | in particle physics |
|---|---|---|
| 1.64 | 0.05 | |
| 3 | $1.3 \times 10^{-3}$ | evidence |
| 5 | $2.9 \times 10^{-7}$ | discovery |

A small p-value says that the data are unlikely under $H_0$. It is not the probability that $H_0$ is true.

## Test statistics from the profile likelihood

All the test statistics of this course come from $t_\mu$ of unit 5:

$$t_\mu = -2 \ln \frac{L\big(\mu, \hat{\hat\theta}(\mu)\big)}{L(\hat\mu, \hat\theta)} .$$

**Discovery**, $H_0$: $\mu = 0$. Only an excess counts against background only:

$$q_0 = \begin{cases} t_0 & \hat\mu \ge 0 \\ 0 & \hat\mu < 0 \end{cases}$$

A deficit of events ($\hat\mu < 0$) is not evidence for a signal: $q_0 = 0$, $p = 0.5$.

**Upper limit**, $H_0$: signal strength $\mu$. Only a deficit with respect to $\mu$ counts against it:

$$q_\mu = \begin{cases} t_\mu & \hat\mu \le \mu \\ 0 & \hat\mu > \mu \end{cases}$$

An excess above $\mu$ is not a reason to exclude $\mu$. Unit 11 uses $q_\mu$.

## Asymptotic distributions

To compute $p$ one needs the distribution $f(q\,|\,H_0)$. Toys give it (unit 6), but for $Z = 5$ one needs far more than $10^7$ toys. For large samples the distribution is known:

- **Wilks' theorem**: if $H_0$ is true, $t_\mu$ follows a $\chi^2$ distribution with one degree of freedom, whatever the number of nuisance parameters.
- For $q_0$: half of the time $q_0 = 0$, the other half a $\chi^2_1$. Hence the simple formula

$$Z_0 = \sqrt{q_0} .$$

The formulas hold when the profile likelihood is close to a parabola, and the true value is not at a boundary of the parameter space. With few events they must be checked with toys.

### Expected significance: the Asimov dataset

Before looking at the data, or to judge a result, one wants the **expected** significance: the median $Z_0$ over many experiments with a signal. The **Asimov dataset** gives it with one fit: a dataset in which every observable takes its expected value, with no fluctuation. Fitting it returns the true parameters, and

$$Z_A = \sqrt{q_{0,A}}$$

is the median expected significance. For a simple counting experiment with $\nu_s$ signal events over a known background $\nu_b$:

$$Z_A = \sqrt{2\left[(\nu_s + \nu_b)\ln\!\left(1 + \frac{\nu_s}{\nu_b}\right) - \nu_s\right]} \ \simeq\ \frac{\nu_s}{\sqrt{\nu_b}} \quad (\nu_s \ll \nu_b) .$$

::: {.roofit}
The calculators of RooStats take a `ModelConfig` (unit 9).

Profile likelihood: interval and significance.

```python
plc = ROOT.RooStats.ProfileLikelihoodCalculator(w.data("data"), mc)
plc.SetConfidenceLevel(0.683)
iv = plc.GetInterval()
iv.LowerLimit(w.var("mu")), iv.UpperLimit(w.var("mu"))

plc.SetNullParameters(mc_b.GetSnapshot())     # H0: mu = 0
plc.GetHypoTest().Significance()              # Z0 from t_0
```

Asymptotic calculator, one-sided discovery test $q_0$:

```python
# (data, H1, H0)
ac = ROOT.RooStats.AsymptoticCalculator(w.data("data"), mc, mc_b)
ac.SetOneSidedDiscovery(True)
r = ac.GetHypoTest()
r.Significance(), r.NullPValue()
```

An Asimov dataset for a binned model: the expected content of each bin.

```python
x.setBins(60)
asimov = model.generateBinned(ROOT.RooArgSet(x),
                              ROOT.RooFit.ExpectedData(True))
```
:::

| Formula | RooStats |
|---|---|
| $H_0$: $\mu = 0$ | `mc_b` with snapshot $\mu = 0$ |
| $t_\mu$, interval $t_\mu \le 1$ | `ProfileLikelihoodCalculator`, `GetInterval` |
| $Z_0$ | `GetHypoTest().Significance()` |
| $q_0$, asymptotic | `AsymptoticCalculator(data, mc, mc_b)`, `SetOneSidedDiscovery(True)` |

::: {.tips}
- **One-sided discovery.** `SetOneSidedDiscovery(True)` for $q_0$. `SetOneSided(True)` is the test for limits, $q_\mu$: on a discovery problem it gives $Z_0 = 0$.
- **The null as a snapshot.** `SetNullParameters(mc_b.GetSnapshot())`. A new `RooRealVar` without range as null parameter gives $Z_0 = \infty$.
- **Order of the arguments.** For discovery the asymptotic calculator takes `(data, mc, mc_b)`: alternative first, null second.
- **Allow negative $\mu$.** For $q_0$ the fit must be able to return $\hat\mu < 0$: a limit $\mu \ge 0$ distorts the test statistic near zero.
- **Check with toys.** `FrequentistCalculator` replaces the asymptotic formulas with toys: slow, but needed with few events.
:::

## Exercises

::: {.exercise}
1. Compute $Z_0$ with the profile likelihood calculator and with the asymptotic calculator. Compare with $\sqrt{q_0}$ from two fits by hand ($\mu$ free, $\mu = 0$).
2. Expected significance: build the Asimov dataset at $\mu = 1$, compute $Z_A$, and compare with the observed $Z_0$. Is the observed excess larger or smaller than expected?
3. Counting approximation: compute $\nu_s$ and $\nu_b$ in a window of $\pm 2w$ around the peak and evaluate $Z_A$ with the formula. Why is it smaller than the $Z_A$ of the shape fit?
4. Remove the constraint on $\epsilon$ (fix it at 1). How much does $Z_0$ change?
5. With $N_s = 20$, generate 1000 toys with $\mu = 0$ and plot $q_0$. Compare with the asymptotic distribution: half at 0, half $\chi^2_1$.
:::

## In short

- A p-value measures how unlikely the data are under the null hypothesis; $Z$ is the same number in Gaussian standard deviations.
- $q_0$ for discovery, $q_\mu$ for limits, both from the profile likelihood ratio.
- Asymptotically $Z_0 = \sqrt{q_0}$; the Asimov dataset gives the expected significance with one fit.

## References

- G. Cowan, K. Cranmer, E. Gross, O. Vitells, *Asymptotic formulae for likelihood-based tests of new physics*, arXiv:1007.1727.
- PDG, *Review of Particle Physics*, chapter 40, *Statistics* (2026 edition).
- L. Moneta et al., *The RooStats project*, arXiv:1009.1003.
- Course material: [`docs/cheatsheet.md`](../docs/cheatsheet.md) (interval and significance, asymptotic calculator).

<!-- SLIDES: H0, H1, p-value, Z table; q0 and q_mu from t_mu; Wilks and Z0 = sqrt(q0); Asimov and Z_A formula; figure: q0 distribution, toys vs half-chi2 -->
