#!/usr/bin/env python3
"""Offline verification for ELG-12 (DESI J082037.6+020805)."""
import json, math
from pathlib import Path

d = json.loads((Path(__file__).parent / "data/summary.json").read_text())
A, B = d["component_A"], d["component_B"]
cosd = math.cos(math.radians(0.5 * (A["dec"] + B["dec"])))
sep = math.hypot((A["ra"] - B["ra"]) * cosd, A["dec"] - B["dec"]) * 3600.0
dz = abs(A["z"] - B["z"])
dv = 299792.458 * dz / (1.0 + 0.5 * (A["z"] + B["z"]))
sp = d["desi_spectra_7781px"]
assert abs(sep - 9.114) < 0.05
assert dv < 40.0
assert 0.95 <= sp["red_over_blue"] <= 1.05
assert sp["corr_lines"] >= 0.75
assert d["line_correlations"]["LyA_forest_3950_4550"] >= 0.50
assert d["decam_gap_snr"] < 1.0
assert all(v == 0 for v in d["catalog_shield"].values())
print(f"PASS ELG-12: sep={sep:.3f} arcsec, z={A['z']:.5f}/{B['z']:.5f} (dv={dv:.1f} km/s), R/B={sp['red_over_blue']}, r_lines={sp['corr_lines']}, LyA_forest_r={d['line_correlations']['LyA_forest_3950_4550']}, 0/15 catalog hits.")
