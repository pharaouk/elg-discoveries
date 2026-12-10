#!/usr/bin/env python3
"""Offline verification for ELG-10 (DESI J165842.6+310400)."""
import json, math
from pathlib import Path

d = json.loads((Path(__file__).parent / "data/summary.json").read_text())
A, B = d["component_A"], d["component_B"]
cosd = math.cos(math.radians(0.5 * (A["dec"] + B["dec"])))
sep = math.hypot((A["ra"] - B["ra"]) * cosd, A["dec"] - B["dec"]) * 3600.0
dz = abs(A["z"] - B["z"])
dv = 299792.458 * dz / (1.0 + 0.5 * (A["z"] + B["z"]))
sp = d["desi_spectra_7781px"]
assert abs(sep - 5.523) < 0.05, f"sep mismatch: {sep}"
assert dz < 0.001 and dv < 100.0
assert sp["corr_raw"] > 0.90 and sp["corr_lines_hp"] >= 0.799
assert d["decam_dr10_foreground_lens_galaxies"] == 0
assert all(v == 0 for v in d["catalog_shield"].values())
print(f"PASS ELG-10: sep={sep:.3f} arcsec, dz={dz:.6f} (dv={dv:.1f} km/s), r_raw={sp['corr_raw']}, r_lines={sp['corr_lines_hp']}, 0 lens/lit hits.")
