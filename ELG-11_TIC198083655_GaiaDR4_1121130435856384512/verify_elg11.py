#!/usr/bin/env python3
"""Offline verification for ELG-11 (TIC 198083655 / Gaia DR4 1121130435856384512)."""
import json, math
from pathlib import Path

d = json.loads((Path(__file__).parent / "data/summary.json").read_text())
o = d["orbit"]
M_G_check = d["G"] - 5.0 * math.log10(d["d_pc"]) + 5.0
assert abs(M_G_check - d["M_G"]) < 0.02
assert 0.95 <= d["gaia_3band_dip"]["dBP_dRP"] <= 1.08
assert o["D_sec_hr"] / o["D_pri_hr"] > 3.0
assert 0.65 <= o["e"] <= 0.72
assert max(abs(x) for x in o["sec_residuals_min"]) < 5.0
assert all(v == 0 for v in d["catalog_shield"].values())
print(f"PASS ELG-11: P={o['P_d']:.5f} d, e={o['e']:.4f}, D_sec/D_pri={o['D_sec_hr']/o['D_pri_hr']:.2f}x, phi_sec={o['phi_sec']:.4f}, M_G={M_G_check:.3f}, 0/13 catalog hits.")
