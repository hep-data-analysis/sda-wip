"""Unit 9: the model as an object. All the code of the unit, in order."""
import ROOT
from model_ws import w, mc, mc_b

w.Print()
mc.Print()
mc_b.Print()

w.Import(mc)
w.writeToFile("model.root")

tool = ROOT.RooJSONFactoryWSTool(w)
tool.exportJSON("model.json")

# --- read back and fit
f = ROOT.TFile.Open("model.root")
w2 = f.Get("w")
res = w2.pdf("pdf").fitTo(w2.data("data"), Save=True, PrintLevel=-1,
                          GlobalObservables=w2.obj("mc").GetGlobalObservables())
res.Print()
