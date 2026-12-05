"""Unit 10: hypothesis tests. All the code of the unit, in order."""
import ROOT
from model_ws import w, mc, mc_b

data = w.data("data")
mu = w.var("mu")

# --- profile likelihood: interval and Z0
plc = ROOT.RooStats.ProfileLikelihoodCalculator(data, mc)
plc.SetConfidenceLevel(0.683)
iv = plc.GetInterval()
print("68% interval:", iv.LowerLimit(mu), iv.UpperLimit(mu))
plc.SetNullParameters(mc_b.GetSnapshot())
print("Z0 (profile likelihood):", plc.GetHypoTest().Significance())

# --- asymptotic calculator, q0
ac = ROOT.RooStats.AsymptoticCalculator(data, mc, mc_b)
ac.SetOneSidedDiscovery(True)
r = ac.GetHypoTest()
print("Z0 (asymptotic):", r.Significance(), " p0 =", r.NullPValue())

# --- Asimov dataset of the SR model at mu = 1 (one channel, binned)
x = w.var("x")
x.setBins(60)
mu.setVal(1.0)
asimov = w.pdf("model_sr").generateBinned(ROOT.RooArgSet(x), ROOT.RooFit.ExpectedData(True))
print("Asimov entries:", asimov.sumEntries())
