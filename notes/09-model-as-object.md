# The model as an object

## What a statistical tool needs to know

Units 1–8 built the model piece by piece: a pdf, a dataset, constraints, global observables. A fit needs only the pdf and the data. A tool that computes an interval, a significance or a limit needs more: it must know **the role** of each variable.

| Role | Symbol | Running example | Used for |
|---|---|---|---|
| parameter of interest | $\mu$ | `mu` | the quantity tested or measured |
| nuisance parameters | $\kappa_b, \epsilon, \lambda$ | `kb`, `eps`, `slope` | profiled |
| observables | $x$, channel | `x`, `chan` | generated in the toys, fixed in the fit |
| global observables | $a_\epsilon, a_\lambda$ | `glob_eps`, `glob_slope` | generated in the toys, constant in the fit |
| constants | $N_s, N_b, \tau, x_0, w$ | in the formulas | never change |

The roles are not in the pdf: the same pdf can be used with $\mu$ as parameter of interest, or with $\kappa_b$. They are a choice of the analysis, written once, next to the pdf.

## Workspace and ModelConfig

Two objects complete the model.

- The **workspace** (`RooWorkspace`) is a container: the pdf with all its components, the data, the variables. It can be written to a file and read back, so the model travels as one object.
- The **`ModelConfig`** records the roles: which pdf, which parameter of interest, which nuisance parameters, which observables and global observables. It also stores **snapshots**: sets of parameter values that define a hypothesis.

For a search two hypotheses are needed: signal plus background ($\mu = 1$) and background only ($\mu = 0$). They are two `ModelConfig` objects with the same pdf and different snapshots.

## The model as a published result

A likelihood written in this form can be saved, shared and combined.

- The workspace can be serialised to **HS3**, a JSON standard for statistical models (HEP Statistics Serialization Standard), readable by other tools.
- The large LHC collaborations publish likelihoods (for example on HEPData) so that others can reuse them; combinations of experiments are made at the level of likelihoods.
- The statistical frameworks of the LHC experiments (CMS Combine, HistFitter, TRExFitter) build their models on RooFit, RooStats and HistFactory, or produce models that these tools read.

::: {.roofit}
Put the model in a workspace. After `Import`, work with the objects of the workspace.

```python
w = ROOT.RooWorkspace("w")
w.Import(pdf)
w.Import(data)
w.Print()
```

The roles:

```python
mc = ROOT.RooStats.ModelConfig("mc", w)
mc.SetPdf(w.pdf("pdf"))
mc.SetParametersOfInterest(ROOT.RooArgSet(w.var("mu")))
nuis = ROOT.RooArgSet(w.var("kb"), w.var("eps"), w.var("slope"))
mc.SetNuisanceParameters(nuis)
mc.SetObservables(ROOT.RooArgSet(w.var("x"), w.cat("chan")))
glob = ROOT.RooArgSet(w.var("glob_eps"), w.var("glob_slope"))
mc.SetGlobalObservables(glob)
mc.Print()
```

Two hypotheses, two snapshots:

```python
mu_w = w.var("mu")
mu_w.setVal(1.0)
mc.SetSnapshot(ROOT.RooArgSet(mu_w))      # signal + background

mc_b = mc.Clone("mc_b")
mu_w.setVal(0.0)
mc_b.SetSnapshot(ROOT.RooArgSet(mu_w))    # background only
```

Save and export:

```python
w.Import(mc)
w.writeToFile("model.root")

tool = ROOT.RooJSONFactoryWSTool(w)
tool.exportJSON("model.json")              # HS3
```

| Role | `ModelConfig` |
|---|---|
| pdf | `SetPdf` |
| parameter of interest | `SetParametersOfInterest` |
| nuisance parameters | `SetNuisanceParameters` |
| observables | `SetObservables` |
| global observables | `SetGlobalObservables` |
| hypothesis | `SetSnapshot` |
:::

::: {.tips}
- **Copies, not originals.** `w.Import(pdf)` stores a copy. After it, `w.var("mu")` and the Python variable `mu` are different objects: change the one in the workspace.
- **Names matter.** The workspace finds objects by their RooFit name: `w.var("mu")` works only if the name is `"mu"`. Two objects with the same name cannot coexist.
- **Every parameter has a role.** A free parameter that is neither parameter of interest nor nuisance parameter is ignored by some tools and profiled by others. `mc.Print()` and check the lists.
- **The category is an observable.** In a model with channels, the `RooCategory` goes into `SetObservables` together with `x`.
- **Snapshot at the right moment.** `SetSnapshot` copies the current values. Set the value first, then take the snapshot.
:::

## Exercises

::: {.exercise}
1. Build the workspace and the two `ModelConfig` objects. Print them and check that every free parameter of the pdf is in one list.
2. Write the workspace to a file, close the session, read it back and fit `w.pdf("pdf")` to `w.data("data")`. Same result?
3. Make $\kappa_b$ the parameter of interest and $\mu$ a nuisance parameter. Which other changes are needed?
4. Export the workspace to JSON and open the file. Find $\tau$, the constraint on $\epsilon$ and the dataset.
:::

## In short

- A statistical tool needs the roles of the variables, not only the pdf.
- `RooWorkspace`: the container. `ModelConfig`: the roles and the hypotheses (snapshots).
- A model in a workspace can be saved, exported (HS3), shared and combined.

## References

- L. Moneta et al., *The RooStats project*, arXiv:1009.1003.
- K. Cranmer, *Practical Statistics for the LHC*, arXiv:1503.07622.
- Course material: [`docs/cheatsheet.md`](../docs/cheatsheet.md) (workspace and `ModelConfig`, HS3 JSON).

<!-- SLIDES: table of roles; workspace = container, ModelConfig = roles + snapshots; two hypotheses mu=1, mu=0; model as published result (HS3, HEPData, LHC frameworks) -->
