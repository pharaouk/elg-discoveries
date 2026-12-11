#!/usr/bin/env python3
"""Offline verification for ELG-18 (DESI J085741.3+691048)."""
import json
from pathlib import Path

d = json.loads((Path(__file__).parent / "data/summary.json").read_text())
tr = d["troughs"]
assert len(tr) == 4
assert tr["CIV_1549"]["BI_kms"] >= 14000 and tr["CIV_1549"]["max_depth_frac"] >= 0.99
assert tr["SiIV_1397"]["BI_kms"] >= 14000 and tr["MgII_2799"]["BI_kms"] >= 7000 and tr["AlIII_1857"]["BI_kms"] >= 7000
assert d["allwise_phot"]["W1_W2"] >= 1.60
assert abs(d["gaia_dr4_astrom"]["plx"] / d["gaia_dr4_astrom"]["plx_err"]) < 1.0
assert all(v == 0 for v in d["catalog_shield"].values())
print(f"PASS ELG-18: z_sys={d['z_sys']:.4f}, BI(CIV/SiIV/AlIII/MgII)={tr['CIV_1549']['BI_kms']:.0f}/{tr['SiIV_1397']['BI_kms']:.0f}/{tr['AlIII_1857']['BI_kms']:.0f}/{tr['MgII_2799']['BI_kms']:.0f} km/s, W1-W2=+{d['allwise_phot']['W1_W2']:.3f}, 0/9 hits.")
