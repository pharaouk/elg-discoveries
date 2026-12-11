#!/usr/bin/env python3
"""Offline verification for ELG-19 (Gaia DR4 5678992473885604096)."""
import json, math
from pathlib import Path

d = json.loads((Path(__file__).parent / "data/summary.json").read_text())
poe = d["plx_dr4_mas"] / d["plx_dr4_err"]
pm = math.hypot(d["pmra"], d["pmdec"])
v_tan = 4.74047 * pm / d["plx_dr4_mas"]
assert poe >= 13.5 and abs(pm - d["pm_masyr"]) < 0.05 and v_tan >= 540.0
assert d["v_gal_min_kms"] > d["v_esc_kms"] + 60.0
assert d["ruwe"] <= 1.02 and d["gaia_neighbors_10as"] == 0 and d["ztf_r_std"] < 0.025
assert all(v == 0 for v in d["catalog_shield"].values())
print(f"PASS ELG-19: plx={d['plx_dr4_mas']:.4f} mas ({poe:.1f}sigma), v_gal_min={d['v_gal_min_kms']} > v_esc={d['v_esc_kms']} km/s, 0/5 catalog hits.")
