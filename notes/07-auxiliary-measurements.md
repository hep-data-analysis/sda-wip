# Auxiliary measurements

## The problem

In the signal region (SR) the background normalisation $\kappa_b$ is measured by the same data that measure $\mu$: unit 5 showed the correlation, and the price in the error on $\mu$. A better measurement of the background comes from a region of the data where there is no signal: a **control region** (CR).

- A **channel** is a subset of the data defined by a selection: here SR and CR. Not an experiment, not a decay channel.
- The CR shares a parameter with the SR: the same $\kappa_b$ scales the background in both.
- This is the first of two ways in which an uncertainty enters the likelihood: an **auxiliary measurement**, with our own data. Unit 8 is the second.

## The on/off problem

The simplest version counts events, with no observable $x$. In the SR (on) signal and background, in the CR (off) background only:

$$n_{\rm on} \sim \text{Pois}(\nu_s + \nu_b), \qquad n_{\rm off} \sim \text{Pois}(\tau\, \nu_b) .$$

$\tau$ is the ratio of the expected background in the CR to that in the SR. It is known (from simulation, from the size of the regions, from the exposure times) and is a constant. The Greek letter follows the literature on this problem.

The likelihood is the product of the two Poisson terms:

$$L(\nu_s, \nu_b) = \text{Pois}(n_{\rm on}\,|\,\nu_s + \nu_b)\; \text{Pois}(n_{\rm off}\,|\,\tau\, \nu_b), \qquad \hat\nu_b = \frac{n_{\rm off}}{\tau}, \quad \hat\nu_s = n_{\rm on} - \frac{n_{\rm off}}{\tau} .$$

- A large $\tau$ (a large CR) measures $\nu_b$ well; $\tau \to \infty$ means $\nu_b$ known.
- A small $\tau$ leaves $\nu_b$ uncertain; the CR still helps, but less.

## The running example with a control region

The SR keeps its shape model; the CR is one count:

$$L(\mu, \kappa_b, \lambda) = \underbrace{\text{Pois}(n\,|\,\nu_s + \nu_b) \prod_{i=1}^{n} \frac{\nu_s\, f_s(x_i) + \nu_b\, f_b(x_i\,|\,\lambda)}{\nu_s + \nu_b}}_{\rm SR} \; \underbrace{\text{Pois}(n_{\rm CR}\,|\,\tau\, \kappa_b N_b)}_{\rm CR},$$

with $\nu_s = \mu N_s$, $\nu_b = \kappa_b N_b$ and $\tau = 0.25$.

- The CR term depends only on $\kappa_b$: it measures it with a relative error of about $1/\sqrt{\tau N_b}$.
- In the SR, $\kappa_b$ is no longer free to absorb signal events: the correlation with $\mu$ decreases, and so does the error on $\mu$.
- If the CR is modelled as a distribution in $x$ (a flat shape, here), the likelihood is the same: a flat pdf normalised to 1 multiplies each event by a constant, which does not change the fit.

::: {.roofit}
Counting on/off, as a product of two Poisson pdfs:

```python
n_on = ROOT.RooRealVar("n_on", "n_on", 0, 1000)
n_off = ROOT.RooRealVar("n_off", "n_off", 0, 1000)
nu_s = ROOT.RooRealVar("nu_s", "nu_s", 5, 0, 100)
nu_b = ROOT.RooRealVar("nu_b", "nu_b", 5, 0, 100)
TAU = 10.0
exp_on = ROOT.RooFormulaVar("exp_on", "@0+@1", ROOT.RooArgList(nu_s, nu_b))
exp_off = ROOT.RooFormulaVar("exp_off", f"{TAU}*@0", ROOT.RooArgList(nu_b))
p_on = ROOT.RooPoisson("p_on", "p_on", n_on, exp_on)
p_off = ROOT.RooPoisson("p_off", "p_off", n_off, exp_off)
onoff = ROOT.RooProdPdf("onoff", "onoff", ROOT.RooArgList(p_on, p_off))

d = ROOT.RooDataSet("d", "d", ROOT.RooArgSet(n_on, n_off))
n_on.setVal(17); n_off.setVal(40)
d.add(ROOT.RooArgSet(n_on, n_off))
onoff.fitTo(d, PrintLevel=-1)
```

Signal and control region as channels of one model, `RooSimultaneous`:

```python
TAU = 0.25
flat = ROOT.RooUniform("flat", "flat", x)
ncr = ROOT.RooFormulaVar("ncr", f"{TAU}*{N_B}*@0", ROOT.RooArgList(kb))
model_cr = ROOT.RooAddPdf("model_cr", "CR", [flat], [ncr])    # same kb

chan = ROOT.RooCategory("chan", "chan")
chan.defineType("SR"); chan.defineType("CR")
pdf = ROOT.RooSimultaneous("pdf", "pdf", chan)
pdf.addPdf(model_ext, "SR")
pdf.addPdf(model_cr, "CR")
```

One dataset with the two channels:

```python
data = ROOT.RooDataSet("data", "data", ROOT.RooArgSet(x),
                       ROOT.RooFit.Index(chan),
                       ROOT.RooFit.Import("SR", data_sr),
                       ROOT.RooFit.Import("CR", data_cr))
res = pdf.fitTo(data, Save=True, PrintLevel=-1)
```

Plot one channel:

```python
frame = x.frame()
data.plotOn(frame, ROOT.RooFit.Cut("chan==chan::SR"))
pdf.plotOn(frame, ROOT.RooFit.Slice(chan, "SR"),
           ROOT.RooFit.ProjWData(ROOT.RooArgSet(chan), data))
```

| Formula | RooFit |
|---|---|
| channel SR, CR | `RooCategory` with two types |
| $L_{\rm SR} \cdot L_{\rm CR}$ | `RooSimultaneous` |
| shared $\kappa_b$ | the same `RooRealVar` in both channels |
| $\nu_{\rm CR} = \tau \kappa_b N_b$ | `RooFormulaVar` with `f"{TAU}*{N_B}*@0"` |
:::

::: {.tips}
- **Shared means the same object.** A parameter is shared between channels when the same `RooRealVar` appears in both. Two variables with the same name are a mistake waiting to happen.
- **`RooSimultaneous` at the top.** It is the outermost pdf. Terms that belong to one channel go inside that channel (unit 8).
- **One observable for all channels.** The CR can use the same `x` with a flat pdf; the dataset is built with `Index` and one `Import` per channel.
- **Plot per channel.** `Cut` on the data and `Slice` with `ProjWData` on the pdf; without them the plot mixes the channels.
- **Check the CR alone.** Fit the CR model alone: $\hat\kappa_b$ and its error should match $n_{\rm CR}/(\tau N_b)$ and $\sqrt{n_{\rm CR}}/(\tau N_b)$.
:::

## Exercises

::: {.exercise}
1. On/off with $n_{\rm on} = 17$, $n_{\rm off} = 40$, $\tau = 10$: derive $\hat\nu_s$, $\hat\nu_b$ by hand and compare with the fit. Profile $\nu_s$ and read the 68 % interval.
2. On/off: repeat with $\tau = 1$ and $\tau = 100$, scaling $n_{\rm off}$ to keep $\hat\nu_b$ fixed. How does the interval on $\nu_s$ change?
3. Running example: fit the SR alone and SR + CR. Compare $\sigma_{\hat\mu}$ and the correlation between $\hat\mu$ and $\hat\kappa_b$.
4. Repeat 3 with $\tau = 0.025$ and $\tau = 2.5$. When does the CR stop helping?
5. Generate the CR with $\kappa_b = 1.1$ and the SR with $\kappa_b = 1$. What does the fit do?
:::

## In short

- A control region measures a nuisance parameter with our own data: a channel with a shared parameter.
- On/off: $\text{Pois}(n_{\rm on}\,|\,\nu_s + \nu_b)\, \text{Pois}(n_{\rm off}\,|\,\tau \nu_b)$.
- In RooFit: `RooCategory` + `RooSimultaneous`, the same `RooRealVar` in both channels.

## References

- R. D. Cousins, J. T. Linnemann, J. Tucker, NIM A 595 (2008) 480.
- T.-P. Li, Y.-Q. Ma, ApJ 272 (1983) 317.
- K. Cranmer, *Practical Statistics for the LHC*, arXiv:1503.07622.
- Course material: [`docs/cheatsheet.md`](../docs/cheatsheet.md) (simultaneous fit).

<!-- SLIDES: channel = subset of data; on/off likelihood and estimates; running example SR x CR with shared kappa_b; figure: error on mu vs tau; RooSimultaneous diagram -->
