#!/usr/bin/env python3
"""Offline verification for ELG-21 (Gaia DR4 2136089207143596160)."""
import json
from pathlib import Path

d = json.loads((Path(__file__).parent / "data/summary.json").read_text())
poe = d["plx_dr4_mas"] / d["plx_dr4_err"]
q = d["m2_msun"] / d["m1_msun"]
assert poe >= 120.0 and d["significance"] >= 140.0 and abs(d["gof"]) < 0.5
assert q >= 2.4 and d["ecc"] < 0.08 and d["fluxratio_upper"] == 0.0 and not d["galex_detected"]
assert d["gaia_neighbors_5as"] == 0 and all(v == 0 for v in d["catalog_shield"].values())
print(f"PASS ELG-21: d={d['d_pc']}pc ({poe:.1f}sigma), P={d['period_d']:.1f}d, e={d['ecc']:.3f}, M2/M1={q:.2f} ({d['m2_msun']:.3f}/{d['m1_msun']:.3f} M_sun), 0/4 lit hits.")
