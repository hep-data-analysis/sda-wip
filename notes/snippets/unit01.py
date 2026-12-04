"""Unit 1: observables, parameters and pdfs. All the code of the unit, in order."""
import math

import ROOT

# --- variables and pdfs
x     = ROOT.RooRealVar("x", "mass [GeV]", 100, 160)                        # observable: a range
slope = ROOT.RooRealVar("slope", "lambda [1/GeV]", -0.030, -0.1, 0.0)    # parameter: start value, limits
phi   = ROOT.RooRealVar("phi", "signal fraction", 0.05, 0.0, 1.0)        # parameter
mean  = ROOT.RooRealVar("mean", "x_0", 125.0)                            # constant
width = ROOT.RooRealVar("width", "w", 3.0)                               # constant

sig   = ROOT.RooGaussian("sig", "f_s", x, mean, width)
bkg   = ROOT.RooExponential("bkg", "f_b", x, slope)                      # exp(slope * x)
model = ROOT.RooAddPdf("model", "f", [sig, bkg], [phi])                  # 2 pdfs, 1 fraction

# --- normalised and not normalised values
x.setVal(125.0)
raw  = bkg.getVal()                     # exp(slope * x)
norm = bkg.getVal(ROOT.RooArgSet(x))    # f_b(x | lambda)

lam, lo, hi = slope.getVal(), x.getMin(), x.getMax()
by_hand = lam * math.exp(lam * 125.0) / (math.exp(lam * hi) - math.exp(lam * lo))
print(f"exp(lambda x) = {raw:.6f}   RooFit pdf = {norm:.6f}   formula = {by_hand:.6f}")

# --- plot
frame = x.frame(Title="signal + background, shape only")
model.plotOn(frame)
model.plotOn(frame, Components="bkg", LineStyle=ROOT.kDashed, LineColor=ROOT.kRed)
c = ROOT.TCanvas("c", "c", 800, 500)
frame.Draw()
c.SaveAs("unit01_model.png")
