#!/usr/bin/env python3
"""Offline verification for ELG-20 (Gaia DR4 6523504127999377024)."""
import json
from pathlib import Path

d = json.loads((Path(__file__).parent / "data/summary.json").read_text())
poe = d["plx_dr4_mas"] / d["plx_dr4_err"]
assert poe >= 26.0 and d["v_gal_kms"] > d["v_esc_kms"] + 60.0
assert d["ruwe"] <= 1.06 and d["gaia_neighbors_10as"] == 0 and d["rv_dr4_kms"] > 195.0
assert all(v == 0 for v in d["catalog_shield"].values())
print(f"PASS ELG-20: plx={d['plx_dr4_mas']:.4f} mas ({poe:.1f}sigma), RV={d['rv_dr4_kms']:.1f} km/s, v_gal={d['v_gal_kms']} > v_esc={d['v_esc_kms']} km/s, 0/5 catalog hits.")
