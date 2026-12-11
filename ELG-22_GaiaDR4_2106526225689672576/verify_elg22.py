#!/usr/bin/env python3
"""Offline verification for ELG-22 (Gaia DR4 2106526225689672576)."""
import json
from pathlib import Path

d = json.loads((Path(__file__).parent / "data/summary.json").read_text())
poe = d["plx_dr4_mas"] / d["plx_dr4_err"]
assert poe >= 105.0 and d["significance"] >= 60.0 and d["gof"] < 1.5
assert d["m2_lower"] >= 0.94 and d["ecc"] >= 0.65 and d["fluxratio_upper"] == 0.0
assert d["gaia_neighbors_10as"] == 0 and d["ztf_r_std"] < 0.02
assert all(v == 0 for v in d["catalog_shield"].values())
print(f"PASS ELG-22: d={d['d_pc']}pc ({poe:.1f}sigma), P={d['period_d']:.1f}d, e={d['ecc']:.3f}, M2={d['m2_msun']:.3f} M_sun (dark), 0/4 lit hits.")
