"""Unit 2: likelihood and maximum-likelihood estimator. All the code of the unit, in order."""
import ROOT

# --- the model of unit 1
x = ROOT.RooRealVar("x", "mass [GeV]", 100, 160)
slope = ROOT.RooRealVar("slope", "lambda [1/GeV]", -0.030, -0.1, 0.0)
phi = ROOT.RooRealVar("phi", "signal fraction", 0.05, 0.0, 1.0)
mean = ROOT.RooRealVar("mean", "x_0", 125.0)
width = ROOT.RooRealVar("width", "w", 3.0)
sig = ROOT.RooGaussian("sig", "f_s", x, mean, width)
bkg = ROOT.RooExponential("bkg", "f_b", x, slope)
model = ROOT.RooAddPdf("model", "f", [sig, bkg], [phi])

# --- unbinned fit
data = model.generate(ROOT.RooArgSet(x), 2100)
res = model.fitTo(data, Save=True, PrintLevel=-1)
print("status", res.status())
print(f"phi   = {phi.getVal():.4f} +- {phi.getError():.4f}")
print(f"slope = {slope.getVal():.4f} +- {slope.getError():.4f}")

frame = x.frame(Title="unbinned ML fit", Bins=30)
data.plotOn(frame)
model.plotOn(frame)
model.plotOn(frame, Components="bkg",
             LineStyle=ROOT.kDashed, LineColor=ROOT.kRed)
c = ROOT.TCanvas("c", "c", 800, 500)
frame.Draw()
c.SaveAs("unit02_fit.png")

# --- binned fit
x.setBins(30)
hist = model.generateBinned(ROOT.RooArgSet(x), 2100)
res_b = model.fitTo(hist, Save=True, PrintLevel=-1)
res_bi = model.fitTo(hist, Save=True, PrintLevel=-1, IntegrateBins=1e-3)
hist_from_data = data.binnedClone()
