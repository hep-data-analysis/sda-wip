"""Unit 5: nuisance parameters and profile likelihood. All the code of the unit, in order."""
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
res = model_ext.fitTo(data, ROOT.RooFit.Save(), ROOT.RooFit.PrintLevel(-1),
                      ROOT.RooFit.Minos(ROOT.RooArgSet(mu)))
print(f"mu = {mu.getVal():.3f}  MINOS {mu.getErrorLo():+.3f} {mu.getErrorHi():+.3f}")
snap = model_ext.getParameters(data).snapshot()

# --- profile
nll = model_ext.createNLL(data, ROOT.RooFit.Extended(True))
prof = nll.createProfile(ROOT.RooArgSet(mu))
mu.setVal(1.2)
print("Delta(-ln Lp) at mu = 1.2:", prof.getVal())

frame = mu.frame(ROOT.RooFit.Range(0.0, 2.5))
nll.plotOn(frame, ROOT.RooFit.ShiftToZero(),
           ROOT.RooFit.LineStyle(ROOT.kDashed), ROOT.RooFit.LineColor(ROOT.kRed))
prof.plotOn(frame)
c = ROOT.TCanvas("c", "c", 800, 500)
frame.Draw()
c.SaveAs("unit05_profile.png")
model_ext.getParameters(data).assign(snap)

# --- conditional fit at mu = 0
kb_hat = kb.getVal()
mu.setVal(0.0)
mu.setConstant(True)
model_ext.fitTo(data, Save=True, PrintLevel=-1)
print(f"kb-hat = {kb_hat:.4f}   kb-hat-hat(0) = {kb.getVal():.4f}")
mu.setConstant(False)
model_ext.getParameters(data).assign(snap)

# --- statistical error only
kb.setConstant(True)
slope.setConstant(True)
res_stat = model_ext.fitTo(data, Save=True, PrintLevel=-1)
sigma_stat = mu.getError()
kb.setConstant(False)
slope.setConstant(False)
model_ext.getParameters(data).assign(snap)
sigma_tot = res.floatParsFinal().find("mu").getError()
print(f"sigma_tot = {sigma_tot:.3f}  sigma_stat = {sigma_stat:.3f}  sigma_syst = {(sigma_tot**2 - sigma_stat**2) ** 0.5:.3f}")
