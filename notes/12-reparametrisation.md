# Reparametrisation

## Same likelihood, new coordinates

A change of parameters $\theta = h(\eta)$ does not change the model: it describes the same likelihood in other coordinates,

$$L'(\eta) = L\big(h(\eta)\big) .$$

What does not change:

- the maximum: $\hat\theta = h(\hat\eta)$;
- the value of $-\ln L$ at each point, hence every likelihood ratio, every test statistic of units 10–11 and every interval from $\Delta(-\ln L)$;
- the profile likelihood of the parameter of interest, if the change concerns only the nuisance parameters.

What can change: the parabolic errors. They transform exactly only for a **linear** change of parameters; for a non-linear one the curvature in the new coordinates is a different approximation.

Why change parameters, then? Because some coordinates are easier to read, to constrain, to fit and to share. This unit presents three changes, each with its own reason. All three are linear.

## Signal strength: notable values

Unit 3 already made one: instead of the signal yield $\nu_s$, the signal strength

$$\nu_s = \mu\, \epsilon\, N_s .$$

The reason is **notable values**: $\mu = 0$ is background only, $\mu = 1$ is the nominal signal. The hypotheses of units 10–11 are written in terms of these values, and results of different channels or experiments are compared on the same scale.

## Diagonalisation: correlated parameters

Suppose the external results on $\epsilon$ and $\lambda$ (unit 8) come from the same calibration and are **correlated**, with correlation $\rho$. The constraint is a two-dimensional Gaussian with covariance matrix $C$:

$$C = \begin{pmatrix} \sigma_\epsilon^2 & \rho\, \sigma_\epsilon \sigma_\lambda \\ \rho\, \sigma_\epsilon \sigma_\lambda & \sigma_\lambda^2 \end{pmatrix}, \qquad \text{Gauss}(a\,|\,\theta, C) \propto \exp\!\left[-\tfrac12 (a - \theta)^{\rm T} C^{-1} (a - \theta)\right],$$

with $\theta = (\epsilon, \lambda)$ and $a = (a_\epsilon, a_\lambda)$. It is not a product of two independent terms.

The covariance matrix is symmetric: it has orthogonal eigenvectors $U$ and positive eigenvalues $d_1, d_2$,

$$C = U\, D\, U^{\rm T}, \qquad D = \text{diag}(d_1, d_2) .$$

The new parameters $\eta = U^{\rm T}(\theta - a)$ are **uncorrelated**, with variances $d_1, d_2$, and the constraint becomes a product:

$$\text{Gauss}(a\,|\,\theta, C) \propto \text{Gauss}(0\,|\,\eta_1, \sqrt{d_1})\; \text{Gauss}(0\,|\,\eta_2, \sqrt{d_2}) .$$

Diagonalisation is needed **whenever the parameters are correlated**: it turns one correlated constraint into independent constraints, one per parameter.

## Standardisation: Gaussian constraints

The last step divides each parameter by its standard deviation:

$$\alpha_k = \frac{\eta_k}{\sqrt{d_k}}, \qquad \text{Gauss}(0\,|\,\alpha_k, 1) .$$

The constraint is now the same for every nuisance parameter: a standard Gaussian. Standardisation is useful **when the parameter enters a Gaussian constraint**:

- $\alpha = 0$ is the nominal value, $\alpha = \pm 1$ one standard deviation;
- after the fit, $\hat\alpha$ is the pull of unit 8, and $\sigma_{\hat\alpha}$ compared with 1 says how much the data constrain the parameter;
- all nuisance parameters are on the same scale, and can be compared and plotted together.

Without correlation (unit 8) diagonalisation is not needed, and standardisation alone gives

$$\epsilon = 1 + 0.10\, \alpha_{\rm eff}, \qquad \lambda = -0.030 + 0.005\, \alpha_{\rm shape} .$$

### One change of parameters

Diagonalisation first, standardisation second. Together they are one linear change, computed once:

$$\theta = a + M \alpha, \qquad M = U D^{1/2}, \qquad M M^{\rm T} = C .$$

Standardising correlated parameters without diagonalising gives unit variances but keeps the correlation: the constraint is still not a product of standard Gaussians.

::: {.roofit}
The matrix $M$ with numpy:

```python
import numpy as np

s_eps, s_slope, rho = 0.10, 0.005, 0.5
C = np.array([[s_eps**2, rho * s_eps * s_slope],
              [rho * s_eps * s_slope, s_slope**2]])
d, U = np.linalg.eigh(C)                  # C = U diag(d) U^T
M = U @ np.diag(np.sqrt(d))               # theta = a + M alpha
```

The physical parameters as functions of the standardised ones:

```python
a1 = ROOT.RooRealVar("alpha_1", "alpha_1", 0.0, -5.0, 5.0)
a2 = ROOT.RooRealVar("alpha_2", "alpha_2", 0.0, -5.0, 5.0)
alphas = ROOT.RooArgList(a1, a2)
f_eps = f"1.0 + {M[0,0]}*@0 + {M[0,1]}*@1"
f_slope = f"-0.030 + {M[1,0]}*@0 + {M[1,1]}*@1"
eps = ROOT.RooFormulaVar("eps", f_eps, alphas)
slope = ROOT.RooFormulaVar("slope", f_slope, alphas)
```

One standard Gaussian per parameter; the global observables are 0:

```python
g1 = ROOT.RooRealVar("glob_alpha_1", "glob_alpha_1", 0.0, -5.0, 5.0)
g2 = ROOT.RooRealVar("glob_alpha_2", "glob_alpha_2", 0.0, -5.0, 5.0)
g1.setConstant(True); g2.setConstant(True)
one = ROOT.RooFit.RooConst(1.0)
constr_1 = ROOT.RooGaussian("constr_1", "constr_1", g1, a1, one)
constr_2 = ROOT.RooGaussian("constr_2", "constr_2", g2, a2, one)
```

`eps` and `slope` enter the model exactly as before (`nsig`, `RooExponential`): only the parameters and the constraints change.
:::

| Formula | RooFit |
|---|---|
| $C = U D U^{\rm T}$ | `numpy.linalg.eigh(C)` |
| $\theta = a + M\alpha$ | `RooFormulaVar` for each physical parameter |
| $\text{Gauss}(0\,\vert\,\alpha_k, 1)$ | `RooGaussian(glob_alpha_k, alpha_k, 1)` |

::: {.tips}
- **Check $M$.** `M @ M.T` must give back `C`. A transposed `U` is the most common mistake.
- **Few constants, with names.** The numbers of `M` go into the formula once, with an f-string, as all the constants of the course.
- **Correlated constraint without diagonalising.** `RooMultiVarGaussian` keeps the two-dimensional Gaussian as it is. The fit is the same; the parameters stay correlated and are not on a common scale.
- **Positive parameters.** $\epsilon = \exp(0.10\, \alpha)$ with a Gaussian on $\alpha$ is a log-normal constraint on $\epsilon$ (unit 8): a non-linear change of parameters that keeps $\epsilon > 0$.
- **Read the pulls.** After the fit, $\hat\alpha_k$ and $\sigma_{\hat\alpha_k}$ for all nuisance parameters in one table. Errors close to 1: not constrained by the data; much smaller than 1: measured by the data.
:::

## Exercises

::: {.exercise}
1. Compute $M$ for $\rho = 0.5$ and check $M M^{\rm T} = C$. Which physical parameter dominates each eigenvector? Why?
2. Fit with the standardised parameters, $\rho = 0$. Compare $\hat\mu$, its error and $Z_0$ with the fit of unit 8. What is the same, what is different?
3. Repeat with $\rho = 0.5$ and $\rho = 0.99$. How does the width of the interval on $\mu$ change?
4. Convert $\hat\alpha_{\rm eff}$, $\hat\alpha_{\rm shape}$ back to $\hat\epsilon$, $\hat\lambda$ and their errors, and compare with unit 8.
5. Replace $\epsilon = 1 + 0.10\, \alpha_{\rm eff}$ with $\epsilon = \exp(0.10\, \alpha_{\rm eff})$. Does the result change? When would it matter?
:::

## In short

- A change of parameters does not change the likelihood: estimates, likelihood ratios and intervals follow.
- Signal strength: notable values. Diagonalisation: needed whenever there is a correlation. Standardisation: useful when the parameter enters a Gaussian constraint.
- $\theta = a + M\alpha$ with $M M^{\rm T} = C$: one linear change, done once.

## References

- G. Cowan, *Statistical Data Analysis*, Oxford University Press (1998), chapter 1 (covariance, linear transformations).
- PDG, *Review of Particle Physics*, chapter 40, *Statistics* (2026 edition).
- K. Cranmer, *Practical Statistics for the LHC*, arXiv:1503.07622.

<!-- SLIDES: same likelihood, new coordinates (what is invariant); three reasons: notable values, correlation, Gaussian constraint; C = U D U^T, theta = a + M alpha; figure: correlated ellipse -> rotated -> unit circle -->
