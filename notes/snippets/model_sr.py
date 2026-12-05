"""Extended model of the signal region (unit 3), shared by the snippets of units 4-6.

Usage: from model_sr import x, slope, mu, kb, model_ext, N_S, N_B
"""
import ROOT

x = ROOT.RooRealVar("x", "mass [GeV]", 100, 160)
slope = ROOT.RooRealVar("slope", "lambda [1/GeV]", -0.030, -0.1, 0.0)
mean = ROOT.RooRealVar("mean", "x_0", 125.0)
width = ROOT.RooRealVar("width", "w", 3.0)
sig = ROOT.RooGaussian("sig", "f_s", x, mean, width)
bkg = ROOT.RooExponential("bkg", "f_b", x, slope)

N_S, N_B = 100.0, 2000.0
mu = ROOT.RooRealVar("mu", "signal strength", 1.0, 0.0, 5.0)
kb = ROOT.RooRealVar("kb", "background normalisation", 1.0, 0.1, 3.0)
nsig = ROOT.RooFormulaVar("nsig", f"{N_S}*@0", ROOT.RooArgList(mu))
nbkg = ROOT.RooFormulaVar("nbkg", f"{N_B}*@0", ROOT.RooArgList(kb))
model_ext = ROOT.RooAddPdf("model_ext", "nu f", [sig, bkg], [nsig, nbkg])
