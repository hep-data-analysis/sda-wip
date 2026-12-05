# Upper limits and CL$_s$

## From a test to a limit

Without a significant excess, a search reports which signals are **excluded**. The limit comes from the test of unit 10, repeated for every value of $\mu$:

1. for a value $\mu$, test the hypothesis "signal strength $\mu$" with $q_\mu$;
2. if its p-value $p_\mu$ is below $\alpha = 0.05$, $\mu$ is excluded at 95 % confidence level;
3. the **upper limit** $\mu_{\rm up}$ is the smallest $\mu$ that is excluded.

Building an interval from a family of tests is called **inverting the test**. The interval covers the true value in 95 % of the experiments by construction.

## The problem of the p-value alone

Suppose the experiment has almost no sensitivity: signal events are few compared with the fluctuations of the background. A downward fluctuation of the background makes the data incompatible with $\mu$, and with $\mu = 0$ too. The test then excludes signals to which the experiment is not sensitive, possibly every $\mu > 0$. This happens, by construction, in 5 % of the experiments, and nobody wants to publish such a result.

## CL$_s$

The CL$_s$ method divides the p-value of the signal hypothesis by a measure of how compatible the data are with background only. Using the same test statistic $q_\mu$:

$$\text{CL}_{s+b} = p_\mu = P(q_\mu \ge q_\mu^{\rm obs}\,|\,\mu), \qquad \text{CL}_b = 1 - p_b = P(q_\mu \ge q_\mu^{\rm obs}\,|\,0),$$

$$\text{CL}_s = \frac{\text{CL}_{s+b}}{\text{CL}_b}, \qquad \mu \text{ excluded if } \text{CL}_s < 0.05 .$$

- With good sensitivity the two distributions are well separated, $\text{CL}_b \simeq 1$ and $\text{CL}_s \simeq \text{CL}_{s+b}$.
- With poor sensitivity $\text{CL}_b$ is small too, $\text{CL}_s$ stays large: the signal is not excluded.
- CL$_s$ is conservative: it **overcovers**. The exclusions are fewer than the 95 % of a pure frequentist test. It is the standard at the LHC.

## Expected limits

The observed limit depends on the fluctuation of the data. The **expected** limit is the median limit over background-only experiments; the bands contain 68 % and 95 % of them.

- Observed below expected: the data fluctuated downwards (fewer events than the background prediction).
- Observed above expected: an excess, possibly a signal.
- The plot of observed and expected limits with the two bands as a function of a parameter (mass, coupling) is the "Brazil plot".

::: {.roofit}
`HypoTestInverter` scans $\mu$ and inverts the test. For limits the asymptotic calculator takes the hypotheses in reverse order: the null is now signal plus background.

```python
# (data, H1 = B, H0 = S+B)
ac = ROOT.RooStats.AsymptoticCalculator(w.data("data"), mc_b, mc)
ac.SetOneSided(True)                     # q_mu

inv = ROOT.RooStats.HypoTestInverter(ac)
inv.SetConfidenceLevel(0.95)
inv.UseCLs(True)
inv.SetFixedScan(30, 0.0, 3.0)          # 30 points in [0, 3]
r = inv.GetInterval()
```

Observed and expected limits:

```python
r.UpperLimit()                            # observed
r.GetExpectedUpperLimit(0)                # median expected
r.GetExpectedUpperLimit(-1), r.GetExpectedUpperLimit(1)    # 68 % band
r.GetExpectedUpperLimit(-2), r.GetExpectedUpperLimit(2)    # 95 % band
```

The scan, with the bands:

```python
plot = ROOT.RooStats.HypoTestInverterPlot("plot", "CLs scan", r)
c = ROOT.TCanvas()
plot.Draw("2CL")
c.Draw()
```
:::

| Formula | RooStats |
|---|---|
| $q_\mu$ | `AsymptoticCalculator(data, mc_b, mc)`, `SetOneSided(True)` |
| $\text{CL}_s < 0.05$ | `UseCLs(True)`, `SetConfidenceLevel(0.95)` |
| scan in $\mu$ | `SetFixedScan(n, min, max)` |
| $\mu_{\rm up}$ | `UpperLimit()` |
| expected and bands | `GetExpectedUpperLimit(0, ±1, ±2)` |

::: {.tips}
- **Reversed order.** Discovery: `(data, mc, mc_b)`. Limits: `(data, mc_b, mc)`. Swapping them gives a meaningless number, not an error.
- **The scan range.** If the limit is at the edge of the scan, the range is too small: widen it. Start from a few times the expected limit.
- **Enough points.** The limit is interpolated between scan points: 20–30 points over the range are usually enough.
- **Confidence and credibility.** A Bayesian upper limit (`BayesianCalculator`, MCMC) answers a different question: a credible interval for $\mu$ given a prior. For a Poisson count with a flat prior it can agree numerically with CL$_s$, but it is not the same statement.
- **Toys for few events.** As for discovery, `FrequentistCalculator` instead of the asymptotic one when the counts are small.
:::

## Exercises

::: {.exercise}
1. Compute the CL$_s$ upper limit on $\mu$ at 95 % CL, observed and expected. Is the observed limit inside the 68 % band?
2. Repeat without CL$_s$ (`UseCLs(False)`). Which limit is smaller, and why?
3. Generate a dataset with $\mu = 0$ and one with $\mu = 1$. Compare their observed limits with the expected one.
4. Reduce $N_s$ to 20. How do the expected limit and the bands change?
5. Convert the limit on $\mu$ into a limit on $\mu N_s$. Why is the conversion exact? Why would a limit on $\nu_s = \mu\epsilon N_s$ need a new scan?
:::

## In short

- An upper limit is the inversion of a test: the smallest $\mu$ that the data exclude.
- CL$_s = \text{CL}_{s+b}/\text{CL}_b$ avoids excluding signals to which the experiment is not sensitive.
- Observed limit, expected limit and the 68 %, 95 % bands: the standard way to report a search without a discovery.

## References

- T. Junk, NIM A 434 (1999) 435.
- A. L. Read, J. Phys. G 28 (2002) 2693.
- G. Cowan, K. Cranmer, E. Gross, O. Vitells, *Asymptotic formulae for likelihood-based tests of new physics*, arXiv:1007.1727.
- PDG, *Review of Particle Physics*, chapter 40, *Statistics* (2026 edition).
- Course material: [`docs/cheatsheet.md`](../docs/cheatsheet.md) (CL$_s$ upper limit).

<!-- SLIDES: inversion of the test; problem of the p-value alone (no sensitivity); CLs = CLs+b / CLb with the two distributions of q_mu; expected limits and Brazil plot; figure: CLs scan with bands -->
