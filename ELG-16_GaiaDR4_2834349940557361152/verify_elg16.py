#!/usr/bin/env python3
"""Offline verification for ELG-16 (Gaia DR4 2834349940557361152)."""
import json, math
from pathlib import Path

d = json.loads((Path(__file__).parent / "data/summary.json").read_text())
poe = d["plx_dr4_mas"] / d["plx_dr4_err"]
dr34_pct = abs(d["plx_dr4_mas"] - d["plx_dr3_mas"]) / d["plx_dr4_mas"] * 100.0
v_tan = 4.74047 * d["pm_masyr"] / d["plx_dr4_mas"]
assert poe >= 26.5 and dr34_pct < 0.25 and abs(v_tan - d["v_tan_kms"]) < 2.0
assert d["v_gc_nom_rv0"] >= 575.0 and d["v_gc_zp025_rv0"] >= 550.0
assert d["ztf_photometry"]["r_std"] < 0.015 and d["ztf_photometry"]["g_std"] < 0.015
assert all(v == 0 for v in d["catalog_shield"].values())
print(f"PASS ELG-16: plx={d['plx_dr4_mas']:.4f} mas ({poe:.1f}sigma, DR3-DR4 diff={dr34_pct:.2f}%), v_GC(RV=0)={d['v_gc_nom_rv0']}/{d['v_gc_zp025_rv0']} km/s, ZTF std={d['ztf_photometry']['g_std']:.4f}m, 0/10 hits.")
