"""Unit 7: auxiliary measurements. All the code of the unit, in order."""
import ROOT
from model_sr import x, mu, kb, model_ext, N_B

# --- counting on/off
n_on = ROOT.RooRealVar("n_on", "n_on", 0, 1000)
n_off = ROOT.RooRealVar("n_off", "n_off", 0, 1000)
nu_s = ROOT.RooRealVar("nu_s", "nu_s", 5, 0, 100)
nu_b = ROOT.RooRealVar("nu_b", "nu_b", 5, 0, 100)
TAU_ONOFF = 10.0
exp_on = ROOT.RooFormulaVar("exp_on", "@0+@1", ROOT.RooArgList(nu_s, nu_b))
exp_off = ROOT.RooFormulaVar("exp_off", f"{TAU_ONOFF}*@0", ROOT.RooArgList(nu_b))
p_on = ROOT.RooPoisson("p_on", "p_on", n_on, exp_on)
p_off = ROOT.RooPoisson("p_off", "p_off", n_off, exp_off)
onoff = ROOT.RooProdPdf("onoff", "onoff", ROOT.RooArgList(p_on, p_off))

d = ROOT.RooDataSet("d", "d", ROOT.RooArgSet(n_on, n_off))
n_on.setVal(17)
n_off.setVal(40)
d.add(ROOT.RooArgSet(n_on, n_off))
onoff.fitTo(d, PrintLevel=-1)
print(f"nu_s = {nu_s.getVal():.2f}  nu_b = {nu_b.getVal():.2f}  (by hand: {17 - 40 / TAU_ONOFF:.2f}, {40 / TAU_ONOFF:.2f})")

# --- running example: SR + CR
TAU = 0.25
flat = ROOT.RooUniform("flat", "flat", x)
ncr = ROOT.RooFormulaVar("ncr", f"{TAU}*{N_B}*@0", ROOT.RooArgList(kb))
model_cr = ROOT.RooAddPdf("model_cr", "CR", [flat], [ncr])

chan = ROOT.RooCategory("chan", "chan")
chan.defineType("SR")
chan.defineType("CR")
pdf = ROOT.RooSimultaneous("pdf", "pdf", chan)
pdf.addPdf(model_ext, "SR")
pdf.addPdf(model_cr, "CR")

data_sr = model_ext.generate(ROOT.RooArgSet(x), ROOT.RooFit.Extended(True))
data_cr = model_cr.generate(ROOT.RooArgSet(x), ROOT.RooFit.Extended(True))
data = ROOT.RooDataSet("data", "data", ROOT.RooArgSet(x), ROOT.RooFit.Index(chan),
                       ROOT.RooFit.Import("SR", data_sr),
                       ROOT.RooFit.Import("CR", data_cr))

res_sr = model_ext.fitTo(data_sr, Save=True, PrintLevel=-1)
res = pdf.fitTo(data, Save=True, PrintLevel=-1)
print("SR only:  sigma(mu) =", res_sr.floatParsFinal().find("mu").getError(), " rho =", res_sr.correlation("mu", "kb"))
print("SR + CR:  sigma(mu) =", res.floatParsFinal().find("mu").getError(), " rho =", res.correlation("mu", "kb"))

frame = x.frame()
data.plotOn(frame, ROOT.RooFit.Cut("chan==chan::SR"))
pdf.plotOn(frame, ROOT.RooFit.Slice(chan, "SR"),
           ROOT.RooFit.ProjWData(ROOT.RooArgSet(chan), data))
c = ROOT.TCanvas("c", "c", 800, 500)
frame.Draw()
c.SaveAs("unit07_sr.png")
