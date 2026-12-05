"""Unit 6: validation with toys. All the code of the unit, in order."""
import ROOT
from model_sr import x, slope, mu, kb, model_ext

ROOT.RooRandom.randomGenerator().SetSeed(12345)
ROOT.RooMsgService.instance().getStream(0).minLevel = ROOT.RooFit.WARNING

# --- the truth
mu.setVal(1.0)
kb.setVal(1.0)
slope.setVal(-0.030)

mcs = ROOT.RooMCStudy(model_ext, ROOT.RooArgSet(x),
                      ROOT.RooFit.Silence(), ROOT.RooFit.Extended(True))
mcs.generateAndFit(1000)

frame = mcs.plotPull(mu, ROOT.RooFit.FitGauss(True))
c = ROOT.TCanvas("c", "c", 800, 500)
frame.Draw()
c.SaveAs("unit06_pull.png")

ds = mcs.fitParDataSet()
ds.Print("v")
n_ok = ds.numEntries()
covered = sum(abs(ds.get(i).getRealValue("mupull")) <= 1 for i in range(n_ok))
print("failed fits", 1000 - n_ok, " coverage", covered / n_ok)
