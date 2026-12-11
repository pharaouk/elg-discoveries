#!/usr/bin/env python3
"""Offline verification for ELG-17 (Gaia DR4 6739963161094198528)."""
import json, math
from pathlib import Path

d = json.loads((Path(__file__).parent / "data/summary.json").read_text())
poe = d["plx_dr4_mas"] / d["plx_dr4_err"]
dr34_sig = abs(d["plx_dr4_mas"] - d["plx_dr3_mas"]) / math.hypot(d["plx_dr4_err"], d["plx_dr3_err"])
v_tan = 4.74047 * d["pm_masyr"] / d["plx_dr4_mas"]
assert poe >= 11.4 and dr34_sig < 0.15 and abs(v_tan - d["v_tan_kms"]) < 2.0
assert d["v_gc_nom_rv0"] >= 710.0 and d["v_gc_zp025_rv0"] >= 635.0
assert d["ruwe"] <= 1.0 and d["gaia_neighbors_15as"] == 0 and d["r_disk_cross_kpc"] is None
assert all(v == 0 for v in d["catalog_shield"].values())
print(f"PASS ELG-17: plx={d['plx_dr4_mas']:.4f} mas ({poe:.1f}sigma, DR3-DR4={dr34_sig:.2f}sigma), v_tan={v_tan:.1f}, v_GC(RV=0)={d['v_gc_nom_rv0']}/{d['v_gc_zp025_rv0']} km/s, 0/13 hits.")
