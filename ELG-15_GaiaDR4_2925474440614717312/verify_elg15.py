#!/usr/bin/env python3
"""Offline verification for ELG-15 (Gaia DR4 2925474440614717312)."""
import json, math
from pathlib import Path

d = json.loads((Path(__file__).parent / "data/summary.json").read_text())
poe = d["plx_dr4_mas"] / d["plx_dr4_err"]
v_tan = 4.74047 * d["pm_masyr"] / d["plx_dr4_mas"]
M_G = d["G"] - 5.0 * math.log10(1000.0 / d["plx_dr4_mas"]) + 5.0
assert poe >= 17.5 and abs(v_tan - d["v_tan_kms"]) < 2.0 and abs(M_G - d["M_G"]) < 0.03
assert d["v_gc_nom_rv0"] >= 600.0 and d["v_gc_zp025_rv0"] >= 570.0
assert d["ruwe"] <= 1.05 and d["gaia_neighbors_15as"] == 0
assert all(v == 0 for v in d["catalog_shield"].values())
print(f"PASS ELG-15: plx={d['plx_dr4_mas']:.4f} mas ({poe:.1f}sigma), v_tan={v_tan:.1f}, v_GC(RV=0)={d['v_gc_nom_rv0']}/{d['v_gc_zp025_rv0']} km/s, 0/11 catalog hits.")
