"""Unit 14: HistFactory. All the code of the unit, in order."""
import os

import ROOT
from unit13 import h_sig, h_bkg, h_bkg_up, h_bkg_dn, h_data, h_bkg_cr, h_data_cr

ROOT.gInterpreter.Declare('#include "RooStats/HistFactory/MakeModelAndMeasurementsFast.h"')
HF = ROOT.RooStats.HistFactory
os.makedirs("results", exist_ok=True)

meas = HF.Measurement("meas", "meas")
meas.SetOutputFilePrefix("results/meas")
meas.SetPOI("mu")
meas.SetLumi(1.0)
meas.SetLumiRelErr(0.01)
meas.AddConstantParam("Lumi")

sr = HF.Channel("SR")
sr.SetData(h_data)

s_sig = HF.Sample("signal")
s_sig.SetNormalizeByTheory(False)
s_sig.SetHisto(h_sig)
s_sig.AddNormFactor("mu", 1.0, -5.0, 5.0)
s_sig.AddOverallSys("eff", 0.90, 1.10)
sr.AddSample(s_sig)

s_bkg = HF.Sample("background")
s_bkg.SetNormalizeByTheory(False)
s_bkg.SetHisto(h_bkg)
s_bkg.AddNormFactor("kb", 1.0, 0.1, 3.0)
hs = HF.HistoSys()
hs.SetName("shape")
hs.SetHistoLow(h_bkg_dn)
hs.SetHistoHigh(h_bkg_up)
s_bkg.AddHistoSys(hs)
sr.AddSample(s_bkg)
meas.AddChannel(sr)

cr = HF.Channel("CR")
cr.SetData(h_data_cr)
s_cr = HF.Sample("background")
s_cr.SetNormalizeByTheory(False)
s_cr.SetHisto(h_bkg_cr)
s_cr.AddNormFactor("kb", 1.0, 0.1, 3.0)
cr.AddSample(s_cr)
meas.AddChannel(cr)

ws_hf = HF.MakeModelAndMeasurementFast(meas)
mc_hf = ws_hf.obj("ModelConfig")
pdf_hf, data_hf = mc_hf.GetPdf(), ws_hf.data("obsData")

print("POI:       ", [p.GetName() for p in mc_hf.GetParametersOfInterest()])
print("nuisance:  ", [p.GetName() for p in mc_hf.GetNuisanceParameters()])
print("global obs:", [p.GetName() for p in mc_hf.GetGlobalObservables()])

glob_hf = mc_hf.GetGlobalObservables()
res_hf = pdf_hf.fitTo(data_hf, Save=True, PrintLevel=-1, GlobalObservables=glob_hf)
res_hf.Print()
