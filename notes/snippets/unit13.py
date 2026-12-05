"""Unit 13: templates. All the code of the unit, in order."""
import ROOT
from model_full import x, mu, eps, kb, slope, sig, bkg, nsig, nbkg, data_sr, data_cr, N_B, TAU

model_s = ROOT.RooAddPdf("model_s", "signal", [sig], [nsig])
model_b = ROOT.RooAddPdf("model_b", "background", [bkg], [nbkg])

x.setBins(30)
obs = ROOT.RooArgSet(x)
expected = ROOT.RooFit.ExpectedData(True)
mu.setVal(1.0)
eps.setVal(1.0)
kb.setVal(1.0)

h_sig = model_s.generateBinned(obs, expected).createHistogram("h_sig", x)
slope.setVal(-0.030)
h_bkg = model_b.generateBinned(obs, expected).createHistogram("h_bkg", x)
slope.setVal(-0.030 + 0.005)
h_bkg_up = model_b.generateBinned(obs, expected).createHistogram("h_bkg_up", x)
slope.setVal(-0.030 - 0.005)
h_bkg_dn = model_b.generateBinned(obs, expected).createHistogram("h_bkg_dn", x)
slope.setVal(-0.030)

h_data = data_sr.createHistogram("h_data", x)

# control region: one bin
h_bkg_cr = ROOT.TH1D("h_bkg_cr", "CR background", 1, 0.0, 1.0)
h_bkg_cr.SetBinContent(1, TAU * N_B)
h_data_cr = ROOT.TH1D("h_data_cr", "CR data", 1, 0.0, 1.0)
h_data_cr.SetBinContent(1, data_cr.numEntries())

for h in (h_sig, h_bkg, h_bkg_up, h_bkg_dn, h_data, h_bkg_cr, h_data_cr):
    h.SetDirectory(0)
    ROOT.SetOwnership(h, False)

c = ROOT.TCanvas("c", "c", 800, 500)
h_bkg.Draw("hist")
h_bkg_up.SetLineColor(ROOT.kRed)
h_bkg_up.Draw("hist same")
h_bkg_dn.SetLineColor(ROOT.kBlue)
h_bkg_dn.Draw("hist same")
c.SaveAs("unit13_templates.png")
