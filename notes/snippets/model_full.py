"""Full model of units 8-11: SR with efficiency and constraints, CR, RooSimultaneous, one generated dataset.

Usage: from model_full import ...
"""
import ROOT

ROOT.RooRandom.randomGenerator().SetSeed(12345)

N_S, N_B, TAU = 100.0, 2000.0, 0.25

x = ROOT.RooRealVar("x", "mass [GeV]", 100, 160)
mean = ROOT.RooRealVar("mean", "x_0", 125.0)
width = ROOT.RooRealVar("width", "w", 3.0)
slope = ROOT.RooRealVar("slope", "lambda [1/GeV]", -0.030, -0.1, 0.0)
sig = ROOT.RooGaussian("sig", "f_s", x, mean, width)
bkg = ROOT.RooExponential("bkg", "f_b", x, slope)

mu = ROOT.RooRealVar("mu", "signal strength", 1.0, -5.0, 5.0)
kb = ROOT.RooRealVar("kb", "background normalisation", 1.0, 0.1, 3.0)
eps = ROOT.RooRealVar("eps", "epsilon", 1.0, 0.5, 1.5)
nsig = ROOT.RooFormulaVar("nsig", f"{N_S}*@0*@1", ROOT.RooArgList(mu, eps))
nbkg = ROOT.RooFormulaVar("nbkg", f"{N_B}*@0", ROOT.RooArgList(kb))
model_sr = ROOT.RooAddPdf("model_sr", "SR", [sig, bkg], [nsig, nbkg])

glob_eps = ROOT.RooRealVar("glob_eps", "a_eps", 1.0, 0.5, 1.5)
glob_slope = ROOT.RooRealVar("glob_slope", "a_lambda", -0.030, -0.1, 0.0)
glob_eps.setConstant(True)
glob_slope.setConstant(True)
constr_eps = ROOT.RooGaussian("constr_eps", "constr_eps", glob_eps, eps, ROOT.RooFit.RooConst(0.10))
constr_slope = ROOT.RooGaussian("constr_slope", "constr_slope", glob_slope, slope, ROOT.RooFit.RooConst(0.005))
model_sr_c = ROOT.RooProdPdf("model_sr_c", "SR with constraints",
                             ROOT.RooArgList(model_sr, constr_eps, constr_slope))

flat = ROOT.RooUniform("flat", "flat", x)
ncr = ROOT.RooFormulaVar("ncr", f"{TAU}*{N_B}*@0", ROOT.RooArgList(kb))
model_cr = ROOT.RooAddPdf("model_cr", "CR", [flat], [ncr])

chan = ROOT.RooCategory("chan", "chan")
chan.defineType("SR")
chan.defineType("CR")
pdf = ROOT.RooSimultaneous("pdf", "pdf", chan)
pdf.addPdf(model_sr_c, "SR")
pdf.addPdf(model_cr, "CR")
glob = ROOT.RooArgSet(glob_eps, glob_slope)

data_sr = model_sr.generate(ROOT.RooArgSet(x), ROOT.RooFit.Extended(True))
data_cr = model_cr.generate(ROOT.RooArgSet(x), ROOT.RooFit.Extended(True))
data = ROOT.RooDataSet("data", "data", ROOT.RooArgSet(x), ROOT.RooFit.Index(chan),
                       ROOT.RooFit.Import("SR", data_sr),
                       ROOT.RooFit.Import("CR", data_cr))
