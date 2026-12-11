#!/usr/bin/env python3
"""Offline verification for ELG-14 (DESI J021903.3+121118)."""
import json, math
from pathlib import Path

d = json.loads((Path(__file__).parent / "data/summary.json").read_text())
ls = d["lines"]
det = [v for k, v in ls.items() if v["snr_int"] >= 6.0]
assert len(det) == 6, f"Expected 6 lines >=6sigma, got {len(det)}"
comb_snr = math.sqrt(sum(v["snr_int"] ** 2 for v in det))
zs = sorted(v["z_line"] for v in det)
z_med = 0.5 * (zs[2] + zs[3])
alpha_rad = math.log(d["radio"]["vlass_3p0ghz_mjy"] / d["radio"]["nvss_1p4ghz_mjy"]) / math.log(3.0 / 1.4)
assert abs(z_med - 2.072) < 0.006 and comb_snr > 34.0
assert abs(alpha_rad - d["radio"]["alpha_rad"]) < 0.02
assert d["wise"]["W1_W2"] > 1.0 and d["sdss"]["g_minus_z"] > 2.2
assert all(v == 0 for v in d["catalog_shield"].values())
print(f"PASS ELG-14: 6 lines locked z={z_med:.4f} (comb SNR={comb_snr:.1f}sigma), alpha_rad={alpha_rad:.2f}, W1-W2=+{d['wise']['W1_W2']:.2f}, 0/10 catalog hits.")
