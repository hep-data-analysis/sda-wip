"""Unit 12: reparametrisation. All the code of the unit, in order."""
import numpy as np
import ROOT

# --- M from the covariance of the external results on eps and slope
s_eps, s_slope, rho = 0.10, 0.005, 0.5
C = np.array([[s_eps**2, rho * s_eps * s_slope],
              [rho * s_eps * s_slope, s_slope**2]])
d, U = np.linalg.eigh(C)
M = U @ np.diag(np.sqrt(d))
print("M M^T - C =\n", M @ M.T - C)

# --- physical parameters as functions of the standardised ones
a1 = ROOT.RooRealVar("alpha_1", "alpha_1", 0.0, -5.0, 5.0)
a2 = ROOT.RooRealVar("alpha_2", "alpha_2", 0.0, -5.0, 5.0)
alphas = ROOT.RooArgList(a1, a2)
eps = ROOT.RooFormulaVar("eps", f"1.0 + {M[0,0]}*@0 + {M[0,1]}*@1", alphas)
slope = ROOT.RooFormulaVar("slope", f"-0.030 + {M[1,0]}*@0 + {M[1,1]}*@1", alphas)

g1 = ROOT.RooRealVar("glob_alpha_1", "glob_alpha_1", 0.0, -5.0, 5.0)
g2 = ROOT.RooRealVar("glob_alpha_2", "glob_alpha_2", 0.0, -5.0, 5.0)
g1.setConstant(True)
g2.setConstant(True)
one = ROOT.RooFit.RooConst(1.0)
constr_1 = ROOT.RooGaussian("constr_1", "constr_1", g1, a1, one)
constr_2 = ROOT.RooGaussian("constr_2", "constr_2", g2, a2, one)

# --- the model of unit 8 with eps and slope as formulas
N_S, N_B, TAU = 100.0, 2000.0, 0.25
x = ROOT.RooRealVar("x", "mass [GeV]", 100, 160)
sig = ROOT.RooGaussian("sig", "f_s", x, ROOT.RooFit.RooConst(125.0), ROOT.RooFit.RooConst(3.0))
bkg = ROOT.RooExponential("bkg", "f_b", x, slope)
mu = ROOT.RooRealVar("mu", "signal strength", 1.0, -5.0, 5.0)
kb = ROOT.RooRealVar("kb", "background normalisation", 1.0, 0.1, 3.0)
nsig = ROOT.RooFormulaVar("nsig", f"{N_S}*@0*@1", ROOT.RooArgList(mu, eps))
nbkg = ROOT.RooFormulaVar("nbkg", f"{N_B}*@0", ROOT.RooArgList(kb))
model_sr = ROOT.RooAddPdf("model_sr", "SR", [sig, bkg], [nsig, nbkg])
model_sr_c = ROOT.RooProdPdf("model_sr_c", "SR with constraints",
                             ROOT.RooArgList(model_sr, constr_1, constr_2))

flat = ROOT.RooUniform("flat", "flat", x)
ncr = ROOT.RooFormulaVar("ncr", f"{TAU}*{N_B}*@0", ROOT.RooArgList(kb))
model_cr = ROOT.RooAddPdf("model_cr", "CR", [flat], [ncr])
chan = ROOT.RooCategory("chan", "chan")
chan.defineType("SR")
chan.defineType("CR")
pdf = ROOT.RooSimultaneous("pdf", "pdf", chan)
pdf.addPdf(model_sr_c, "SR")
pdf.addPdf(model_cr, "CR")

data_sr = model_sr.generate(ROOT.RooArgSet(x), ROOT.RooFit.Extended(True))
data_cr = model_cr.generate(ROOT.RooArgSet(x), ROOT.RooFit.Extended(True))
data = ROOT.RooDataSet("data", "data", ROOT.RooArgSet(x), ROOT.RooFit.Index(chan),
                       ROOT.RooFit.Import("SR", data_sr), ROOT.RooFit.Import("CR", data_cr))

res = pdf.fitTo(data, Save=True, PrintLevel=-1, GlobalObservables=ROOT.RooArgSet(g1, g2))
res.Print()
print(f"eps = {eps.getVal():.4f}   slope = {slope.getVal():.5f}")
