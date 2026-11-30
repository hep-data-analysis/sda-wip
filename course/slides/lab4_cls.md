---
marp: true
theme: default
paginate: true
math: katex
header: "Lab 4 — Talk B: from the model to a result"
style: |
  section { font-size: 26px; }
  section.lead h1 { font-size: 46px; }
  code { font-size: 0.85em; }
  table { font-size: 0.8em; }
---

<!-- _class: lead -->
<!-- _paginate: false -->
# From the model to a result
**Lab 4 · Talk B (10 min)** · interval, significance, upper limit

---

# One workspace, three questions

The workspace and its `ModelConfig` (Lab 3) feed the same tools:

| Question | Statement | Tool |
|---|---|---|
| how significant is the excess? | $Z=\sqrt{q_0}$ | `ProfileLikelihoodCalculator` |
| what is $\mu$? | profile interval, MINOS | `RooMinimizer`, `ProfileLikelihoodCalculator` |
| nothing seen: how large can $\mu$ be? | upper limit | $\text{CL}_s$, `HypoTestInverter` |

---

# Why $\text{CL}_s$

Test statistic $q_\mu$ (one-sided: 0 if $\hat\mu>\mu$), large for background-like data.
For the observed value $q_{\rm obs}$:

$$p_{s+b}=P(q_\mu\ge q_{\rm obs}\,|\,\mu),\qquad \text{CL}_b=P(q_\mu\ge q_{\rm obs}\,|\,0),\qquad \text{CL}_s=\frac{p_{s+b}}{\text{CL}_b}$$

$\mu$ is excluded at 95 % if $\text{CL}_s<0.05$.

- $p_{s+b}<0.05$ alone can exclude $\mu$ when the experiment has **no sensitivity**, after a downward fluctuation of the background
- dividing by $\text{CL}_b<1$ makes the limit **conservative** in that case
- the upper limit is the largest $\mu$ with $\text{CL}_s\ge0.05$: **scan** $\mu$

---

# Expected limit and bands

- The **observed** limit uses the data
- The **expected** limit: median of the limits of background-only pseudo-experiments; bands at $\pm1\sigma$, $\pm2\sigma$ from their quantiles
- Asymptotic formulae: fast, good for large counts. Few counts: toys (`FrequentistCalculator`)

*Reference: A. L. Read, J. Phys. G 28 (2002) 2693; Cowan, Cranmer, Gross, Vitells, [arXiv:1007.1727](https://arxiv.org/abs/1007.1727).*

---

# $\text{CL}_s$ in RooStats

```python
mu.setVal(1); mc.SetSnapshot(ROOT.RooArgSet(mu))          # S+B
mc_b = mc.Clone("mc_b")
mu.setVal(0); mc_b.SetSnapshot(ROOT.RooArgSet(mu))        # B only

ac  = ROOT.RooStats.AsymptoticCalculator(data, mc_b, mc) # (data, alt = B, null = S+B)
ac.SetOneSided(True)
inv = ROOT.RooStats.HypoTestInverter(ac)
inv.SetConfidenceLevel(0.95); inv.UseCLs(True)
inv.SetFixedScan(30, 0.0, 3.0)
r = inv.GetInterval()
r.UpperLimit(), r.GetExpectedUpperLimit(0)
```

- Both `ModelConfig`s need a **snapshot** of $\mu$
- Plot: `HypoTestInverterPlot(...).Draw("2CL")`
- Done in [Exercise A1](../lab4/ex_A1.ipynb), step A1.6
