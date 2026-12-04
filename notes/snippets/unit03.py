"""Unit 3: extended likelihood. All the code of the unit, in order."""
import ROOT

# --- shapes of unit 1
x = ROOT.RooRealVar("x", "mass [GeV]", 100, 160)
slope = ROOT.RooRealVar("slope", "lambda [1/GeV]", -0.030, -0.1, 0.0)
mean = ROOT.RooRealVar("mean", "x_0", 125.0)
width = ROOT.RooRealVar("width", "w", 3.0)
sig = ROOT.RooGaussian("sig", "f_s", x, mean, width)
bkg = ROOT.RooExponential("bkg", "f_b", x, slope)

# --- yields
N_S, N_B = 100.0, 2000.0

mu = ROOT.RooRealVar("mu", "signal strength", 1.0, 0.0, 5.0)
kb = ROOT.RooRealVar("kb", "background normalisation", 1.0, 0.1, 3.0)

nsig = ROOT.RooFormulaVar("nsig", f"{N_S}*@0", ROOT.RooArgList(mu))
nbkg = ROOT.RooFormulaVar("nbkg", f"{N_B}*@0", ROOT.RooArgList(kb))

# 2 pdfs, 2 yields: extended
model_ext = ROOT.RooAddPdf("model_ext", "nu f", [sig, bkg], [nsig, nbkg])

# --- generate and fit
data = model_ext.generate(ROOT.RooArgSet(x), ROOT.RooFit.Extended(True))
res = model_ext.fitTo(data, Save=True, PrintLevel=-1, Extended=True)

print("expected events", model_ext.expectedEvents(ROOT.RooArgSet(x)), " n =", data.numEntries())
print(f"mu = {mu.getVal():.3f} +- {mu.getError():.3f}   kb = {kb.getVal():.4f} +- {kb.getError():.4f}")
print("nu_s + nu_b at the minimum:", nsig.getVal() + nbkg.getVal())
