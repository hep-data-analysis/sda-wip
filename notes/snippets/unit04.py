"""Unit 4: uncertainties. All the code of the unit, in order."""
import ROOT

# --- extended model of unit 3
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

data = model_ext.generate(ROOT.RooArgSet(x), ROOT.RooFit.Extended(True))

# --- fitTo: MIGRAD + HESSE, MINOS on mu
res = model_ext.fitTo(data, ROOT.RooFit.Save(), ROOT.RooFit.PrintLevel(-1),
                      ROOT.RooFit.Minos(ROOT.RooArgSet(mu)))
print("status", res.status(), " covQual", res.covQual(), " edm", res.edm())
print(f"mu = {mu.getVal():.3f}  HESSE +- {mu.getError():.3f}  MINOS {mu.getErrorLo():+.3f} {mu.getErrorHi():+.3f}")
print("correlation(mu, kb) =", res.correlation(mu, kb))
res.covarianceMatrix().Print()
res.correlationMatrix().Print()
print("sigma(nu_s) from propagation:", N_S * mu.getError())

# --- the same, step by step
nll = model_ext.createNLL(data, ROOT.RooFit.Extended(True))
minim = ROOT.RooMinimizer(nll)
minim.setPrintLevel(-1)
minim.minimize("Minuit2", "Migrad")
minim.hesse()
minim.minos(ROOT.RooArgSet(mu))
res2 = minim.save()

# --- -ln L vs mu, others fixed
frame = mu.frame(ROOT.RooFit.Range(0.0, 2.5))
nll.plotOn(frame, ROOT.RooFit.ShiftToZero())
c1 = ROOT.TCanvas("c1", "c1", 800, 500)
frame.Draw()
c1.SaveAs("unit04_nll.png")

# --- contours
cont = minim.contour(mu, kb, 1, 2)
c2 = ROOT.TCanvas("c2", "c2", 600, 500)
cont.Draw()
c2.SaveAs("unit04_contour.png")
