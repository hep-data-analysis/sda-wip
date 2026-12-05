# Validation with toys

## Why toys

Units 2–5 rely on properties of the ML estimator that hold **for large samples**: no bias, Gaussian distribution, errors from the curvature or from $\Delta(-\ln L) = 1/2$. With few events, close to a boundary or with a model that does not describe the data, they may fail. The check is direct: repeat the experiment many times on simulated data, the **toy experiments** (pseudo-experiments), and look at the distribution of the results.

For each toy:

1. generate a dataset from the model, with known **true** values of the parameters;
2. fit it, exactly as the real data;
3. store the estimates and their errors.

## What to look at

**Bias.** The mean of $\hat\theta$ over the toys minus the true value. Expected: zero within the statistical precision of the toy study.

**Pull.** For each toy

$$g = \frac{\hat\theta - \theta_{\rm true}}{\sigma_{\hat\theta}} .$$

If the estimator is unbiased and the error is right, $g$ follows a standard Gaussian: mean 0, width 1.

| Pull distribution | Meaning |
|---|---|
| mean $\neq 0$ | bias |
| width $> 1$ | errors underestimated |
| width $< 1$ | errors overestimated |
| not Gaussian | asymptotic regime not reached, or a boundary |

**Coverage.** The fraction of toys whose interval contains the true value. For a $\pm 1\sigma$ interval it should be 68.3 %; it is the fraction of toys with $|g| \le 1$. An interval that covers less than stated **undercovers**: the result claims more precision than it has.

### How many toys

The precision of a toy study is itself statistical. With $N$ toys:

- mean of the pulls: $\pm 1/\sqrt{N}$;
- width of the pulls: $\pm 1/\sqrt{2N}$;
- coverage $p$: $\pm\sqrt{p(1-p)/N}$, i.e. $\pm 1.5$ % for $p = 0.683$ and $N = 1000$.

## Small samples and boundaries

With the nominal yields of the running example ($N_s = 100$ over $N_b = 2000$) the pulls of $\mu$ are close to Gaussian. Scaling the signal down shows the limits of the asymptotic regime:

- with a few signal events the pull distribution of $\hat\mu$ becomes asymmetric and its width differs from 1;
- with the limit $\mu \ge 0$, toys with a downward fluctuation pile up at $\hat\mu = 0$: the pull distribution has a spike. Allowing negative $\mu$ in the fit (a limit such as $\mu \ge -5$, with $\nu_s + \nu_b > 0$) removes the spike and restores the Gaussian behaviour;
- some fits fail to converge. They must be counted, not silently dropped: a selection on convergence can bias the result.

::: {.roofit}
`RooMCStudy` generates and fits the toys:

```python
mu.setVal(1.0); kb.setVal(1.0); slope.setVal(-0.030)   # the truth

mcs = ROOT.RooMCStudy(model_ext, ROOT.RooArgSet(x),
                      ROOT.RooFit.Silence(), ROOT.RooFit.Extended(True))
mcs.generateAndFit(1000)
```

Pull distribution with a Gaussian fit:

```python
frame = mcs.plotPull(mu, ROOT.RooFit.FitGauss(True))
frame.Draw()
```

The results, one row per converged fit:

```python
ds = mcs.fitParDataSet()          # columns: mu, muerr, mupull, kb, ...
n_ok = ds.numEntries()            # failed fits: 1000 - n_ok
covered = sum(abs(ds.get(i).getRealValue("mupull")) <= 1 for i in range(n_ok))
print("coverage", covered / n_ok)
```
:::

::: {.tips}
- **Set the truth first.** `RooMCStudy` generates with the **current** values of the parameters. After a fit they are the estimates, not the values you meant.
- **Seed.** `ROOT.RooRandom.randomGenerator().SetSeed(...)` before the toys: same seed, same toys. `SetSeed(0)`: different toys at every run.
- **No `pullDist`.** The pulls are in the column `<name>pull` of `fitParDataSet()`; `Print("v")` lists the columns.
- **Quiet toys.** `Silence()` in the constructor. For the progress lines, set the level of the message stream to `WARNING` (see `snippets/unit06.py`). Do not pass `Save` or `PrintLevel` in `FitOptions`.
- **Toys like data.** Fit the toys with the same options as the data (same limits, same range, same constraints). A toy study of a different fit validates a different fit.
- **Count the failures.** Report the number of failed fits with the result.
:::

## Exercises

::: {.exercise}
1. 1000 toys at the nominal values. Mean and width of the pulls of $\mu$ and $\kappa_b$: compatible with 0 and 1 within the precision of the study?
2. Coverage of the HESSE interval on $\mu$ from the fraction $|g| \le 1$. Compare with 68.3 % $\pm$ its error.
3. Repeat with $N_s = 10$ and $N_s = 5$. What happens to the mean and width of the pulls? How many fits fail?
4. With $N_s = 5$ and $\mu_{\rm true} = 0$, compare the pull distributions with the limit $\mu \ge 0$ and $\mu \ge -5$.
5. Generate toys with $\lambda_{\rm true} = -0.040$ GeV$^{-1}$ and fit them with $\lambda$ fixed to $-0.030$. What does a wrong model do to the pulls of $\mu$?
:::

## In short

- Toys test the large-sample properties on the problem at hand.
- Pull mean: bias. Pull width: quality of the errors. Fraction with $|g| \le 1$: coverage.
- Small signals and boundaries break the asymptotic behaviour; toys show how much.

## References

- L. Demortier, L. Lyons, *Everything you always wanted to know about pulls*, CDF note 5776 (2002).
- G. Cowan, *Statistical Data Analysis*, Oxford University Press (1998), chapter 9.
- PDG, *Review of Particle Physics*, chapter 40, *Statistics* (2026 edition).
- Course material: [`docs/cheatsheet.md`](../docs/cheatsheet.md) (toy study).

<!-- SLIDES: toy loop (generate, fit, store); pull definition and table of meanings; coverage = fraction |g|<=1; figure: pull distribution nominal vs few events, spike at the boundary -->
