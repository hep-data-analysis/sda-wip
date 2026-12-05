"""Unit 8: systematic uncertainties as constraints. All the code of the unit, in order."""
from model_full import pdf, data, glob, mu, eps, slope, glob_eps, glob_slope

res = pdf.fitTo(data, Save=True, PrintLevel=-1, GlobalObservables=glob)
res.Print()

# --- pulls of the constrained parameters
for par, a, sigma in [(eps, glob_eps, 0.10), (slope, glob_slope, 0.005)]:
    print(f"{par.GetName():6s} = {par.getVal():+.4f} +- {par.getError():.4f}   "
          f"constraint {a.getVal():+.4f} +- {sigma}   pull {(par.getVal() - a.getVal()) / sigma:+.2f}")
print(f"mu = {mu.getVal():.3f} +- {mu.getError():.3f}")

# --- eps fixed at 1: the error on mu without the efficiency uncertainty
eps.setVal(1.0)
eps.setConstant(True)
res_fixed = pdf.fitTo(data, Save=True, PrintLevel=-1, GlobalObservables=glob)
print("eps fixed: sigma(mu) =", mu.getError())
eps.setConstant(False)
