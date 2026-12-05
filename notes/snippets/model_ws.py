"""Workspace and ModelConfig of unit 9, shared by the snippets of units 10-11.

Usage: from model_ws import w, mc, mc_b
"""
import ROOT
from model_full import pdf, data

w = ROOT.RooWorkspace("w")
w.Import(pdf)
w.Import(data)

mc = ROOT.RooStats.ModelConfig("mc", w)
mc.SetPdf(w.pdf("pdf"))
mc.SetParametersOfInterest(ROOT.RooArgSet(w.var("mu")))
mc.SetNuisanceParameters(ROOT.RooArgSet(w.var("kb"), w.var("eps"), w.var("slope")))
mc.SetObservables(ROOT.RooArgSet(w.var("x"), w.cat("chan")))
mc.SetGlobalObservables(ROOT.RooArgSet(w.var("glob_eps"), w.var("glob_slope")))

mu_w = w.var("mu")
mu_w.setVal(1.0)
mc.SetSnapshot(ROOT.RooArgSet(mu_w))
mc_b = mc.Clone("mc_b")
mu_w.setVal(0.0)
mc_b.SetSnapshot(ROOT.RooArgSet(mu_w))
