"""Unit 11: upper limits and CLs. All the code of the unit, in order."""
import ROOT
from model_ws import w, mc, mc_b

ac = ROOT.RooStats.AsymptoticCalculator(w.data("data"), mc_b, mc)
ac.SetOneSided(True)

inv = ROOT.RooStats.HypoTestInverter(ac)
inv.SetConfidenceLevel(0.95)
inv.UseCLs(True)
inv.SetFixedScan(30, 0.0, 3.0)
r = inv.GetInterval()

print("observed:", r.UpperLimit())
print("expected:", r.GetExpectedUpperLimit(0))
print("68% band:", r.GetExpectedUpperLimit(-1), r.GetExpectedUpperLimit(1))
print("95% band:", r.GetExpectedUpperLimit(-2), r.GetExpectedUpperLimit(2))

plot = ROOT.RooStats.HypoTestInverterPlot("plot", "CLs scan", r)
c = ROOT.TCanvas()
plot.Draw("2CL")
c.SaveAs("unit11_cls.png")
