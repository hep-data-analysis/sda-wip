# Systematic uncertainties as constraints

## The second way: an external result

Unit 7 measured $\kappa_b$ with our own control region. Often the information on a nuisance parameter comes from elsewhere: a calibration published by another group, a paper, the PDG. The auxiliary measurement exists, but we do not have its data and cannot repeat it.

In the running example two such parameters enter the model:

- the **signal efficiency** $\epsilon$: $\nu_s = \mu\, \epsilon\, N_s$, with an external result $a_\epsilon = 1.00 \pm 0.10$;
- the **background slope** $\lambda$, with an external result $a_\lambda = -0.030 \pm 0.005$ GeV$^{-1}$.

## Constraint terms and global observables

The published value is treated as a **proxy** of the auxiliary measurement we do not have: an observation $a$, distributed around the true value of the parameter with the published error. The likelihood gets one **constraint term** per parameter:

$$L(\mu, \kappa_b, \epsilon, \lambda) = L_{\rm SR}\cdot L_{\rm CR} \cdot \text{Gauss}(a_\epsilon\,|\,\epsilon, \sigma_\epsilon)\; \text{Gauss}(a_\lambda\,|\,\lambda, \sigma_\lambda) .$$

- $a_\epsilon$, $a_\lambda$ are **global observables**: observables, because they play the role of data in the constraint; global, because they are one number per experiment, not one per event.
- In the fit they are constant: their value is the published one.
- In the toys they are **regenerated**, like the data: each pseudo-experiment has its own $a_\epsilon$, $a_\lambda$, drawn around the true values.
- The constraint gives a frequentist meaning to a number that we did not measure ourselves.

The constrained parameters are nuisance parameters like the others: they are free in the fit, and the constraint pulls them towards the global observables.

### Which pdf for the constraint

| Constraint | When |
|---|---|
| Gaussian | symmetric error, parameter far from any boundary |
| log-normal | positive parameter (efficiency, normalisation) with a relative error |
| Gamma | the auxiliary measurement was a count (Poisson) |

A Gaussian on $\epsilon$ with $\sigma_\epsilon = 0.10$ gives negative values with negligible probability; with $\sigma_\epsilon = 0.5$ it would not.

### Constraint or control region

The two ways are not equivalent. A control region (unit 7) brings its own likelihood, Poisson, into the fit. A Gaussian constraint replaces it with an approximation. With many events in the CR the two agree; with few events the Gaussian approximation is too optimistic and overestimates the significance of a signal. When the data of the auxiliary measurement are available, include them as a channel.

## After the fit

For each constrained parameter, compare the estimate with the constraint.

- $\hat\epsilon = 1.00 \pm 0.10$: the estimate and the error **are** the constraint. The SR measures only the product $\mu\epsilon$: the data have no information on $\epsilon$ alone.
- $\hat\lambda$ with an error smaller than $\sigma_\lambda$: the data measure the slope better than the external result.
- The **pull** of a constrained parameter, $(\hat\theta - a)/\sigma$, shows whether the data agree with the constraint. A pull of $\pm 2$ deserves a look.
- A parameter whose error is close to the constraint is not measured by the data; one whose error is much smaller is.

::: {.roofit}
Efficiency in the signal yield, and the two constraints:

```python
eps = ROOT.RooRealVar("eps", "epsilon", 1.0, 0.5, 1.5)
nsig = ROOT.RooFormulaVar("nsig", f"{N_S}*@0*@1", ROOT.RooArgList(mu, eps))

glob_eps = ROOT.RooRealVar("glob_eps", "a_eps", 1.0, 0.5, 1.5)
glob_slope = ROOT.RooRealVar("glob_slope", "a_lambda", -0.030, -0.1, 0.0)
glob_eps.setConstant(True); glob_slope.setConstant(True)

s_eps = ROOT.RooFit.RooConst(0.10)
s_slope = ROOT.RooFit.RooConst(0.005)
constr_eps = ROOT.RooGaussian("constr_eps", "c_eps", glob_eps, eps, s_eps)
constr_slope = ROOT.RooGaussian("constr_slope", "c_slope", glob_slope, slope, s_slope)
```

The constraints multiply the SR channel, inside the `RooSimultaneous`:

```python
constraints = ROOT.RooArgList(model_sr, constr_eps, constr_slope)
model_sr_c = ROOT.RooProdPdf("model_sr_c", "SR with constraints", constraints)
pdf = ROOT.RooSimultaneous("pdf", "pdf", chan)
pdf.addPdf(model_sr_c, "SR")
pdf.addPdf(model_cr, "CR")

glob = ROOT.RooArgSet(glob_eps, glob_slope)
res = pdf.fitTo(data, Save=True, PrintLevel=-1, GlobalObservables=glob)
```

| Formula | RooFit |
|---|---|
| $\nu_s = \mu \epsilon N_s$ | `RooFormulaVar` with `f"{N_S}*@0*@1"` |
| $a_\epsilon$ | `RooRealVar`, constant, with a range |
| $\text{Gauss}(a_\epsilon\,\vert\,\epsilon, \sigma_\epsilon)$ | `RooGaussian(glob_eps, eps, 0.10)` |
| $L_{\rm SR} \cdot$ constraints | `RooProdPdf` inside the SR channel |
:::

::: {.tips}
- **The order of the arguments.** `RooGaussian(glob_eps, eps, sigma)`: the global observable in the place of the observable, the parameter in the place of the mean. The value is the same either way; the roles are not, and toys and RooStats depend on them.
- **Global observables have a range.** Constant in the fit, but generated in the toys: they need a range wide enough for the generation.
- **Tell the fit.** `GlobalObservables=...` in `fitTo` and in `createNLL`. RooFit then treats them as constants, not as parameters.
- **Constraints inside a channel.** `RooProdPdf(RooSimultaneous, constraints)` fails in ROOT 6.40 (an internal observable such as `_SR_x` appears among the floating parameters). Multiply the constraints into one channel, once.
- **A constant width.** `RooFit.RooConst(0.10)` or a `RooRealVar` with one value. A width that is a `RooRealVar` with a range must have a strictly positive range.
- **Pulls of the nuisance parameters.** After every fit with constraints, print $(\hat\theta - a)/\sigma$ for each constrained parameter. It is the quickest check of the model.
:::

## Exercises

::: {.exercise}
1. Fit with and without the constraint on $\epsilon$. What happens to $\hat\epsilon$ and to $\sigma_{\hat\mu}$ without it? Why?
2. Compare $\sigma_{\hat\lambda}$ with $\sigma_\lambda = 0.005$. Does the constraint matter for $\lambda$?
3. Compute the pulls of $\epsilon$ and $\lambda$. Then set $a_\lambda = -0.040$ and repeat. What does the fit do?
4. Replace the control region of unit 7 with a Gaussian constraint on $\kappa_b$ with the same error. Compare $\hat\mu$ and its error. Repeat with $\tau = 0.005$ (few CR events).
5. Statistical and total error on $\mu$ (unit 5): how much of the total comes from $\epsilon$?
:::

## In short

- An external result enters as a constraint term; the published value is a global observable, a proxy of a measurement we do not have.
- Global observables: constant in the fit, regenerated in the toys.
- A control region with its own data is better than a constraint that approximates it.

## References

- K. Cranmer, *Practical Statistics for the LHC*, arXiv:1503.07622.
- R. D. Cousins, J. T. Linnemann, J. Tucker, NIM A 595 (2008) 480.
- L. Moneta et al., *The RooStats project*, arXiv:1009.1003.
- Course material: [`docs/cheatsheet.md`](../docs/cheatsheet.md) (constraints and global observables).

<!-- SLIDES: two ways (CR channel vs external constraint); Gauss(a|theta,sigma) with a as global observable; table of constraint pdfs; after the fit: eps-hat = constraint, lambda measured by data, pulls -->
