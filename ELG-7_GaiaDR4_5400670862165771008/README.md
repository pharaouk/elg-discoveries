# ELG-7 (`Gaia DR4 5400670862165771008`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 166.824955°`, `Dec = -36.114552°` (`b = +22.16°`, Centaurus)  
**Class:** Zero-jitter Gaia DR4 massive neutron-star binary candidate (1.90 M_sun, 422.8 d) with SPHEREx DR1 SED

## Summary
Zero-jitter (0.000 mas) Gaia DR4 astrometric massive neutron-star companion candidate (m2 = 1.90 [1.60, 2.26] M_sun, f_M = 1.201 M_sun) in a 422.77 d, e = 0.361 orbit (18.1σ, tuwe = 1.010, gof = -1.13, 720/762 AL obs) around an unblended K1V dwarf at 1,303 pc (b = +22.2 deg); live 2026 NASA SPHEREx DR1 (24 ch, 0.80-4.88 um), 2MASS AAA, and AllWISE confirm a bare 5,091 K photosphere with zero X-ray, radio, UV, or prior binary detections, ruling out both a single MS companion (+3.50 mag) and an equal-mass MS inner triple (+1.17 mag).

## Key Verified Parameters
- **Primary Star:** `K1V` main-sequence star (`d = 1303.0 pc`, `G = 16.314`, `M_G(dered) = 5.72`, `Teff = 5091 K`, `log g = 4.62`, `[M/H] = -0.2488`, `m1 = 0.759 M_sun`).
- **Gaia DR4 Astrometric Orbit (`Orbital`):** `P = 422.768 ± 1.700 d`, `e = 0.3609 ± 0.0745`, `a0 = 0.8992 ± 0.0496 mas` (`18.12σ`), `i = 58.69° ± 3.45°`, `gof = -1.13`, `tuwe = 1.0096`, `astrometric_jitter = 0.0000 mas`, `good AL obs = 720 / 762`, `flags = 0`.
- **Dark Companion Mass:** `f_M = 1.201 M_sun`, `m2 = 1.896 [1.597, 2.263] M_sun`, predicted `K1 = 27.6 km/s`.
- **Luminosity Exclusion (at 1σ lower bound `m2_lower = 1.60 M_sun`):** Single MS star brighter by `+3.50 mag`; equal-mass MS inner pair brighter by `+1.17 mag` (`F_pair / F_obs = 1.93×`).
- **Zero-Error Multi-Archive & Literature Shield (`0` errors):** `0` X-rays (`eRASS1`, `2RXS`, `4XMM`, `CSC2`), `0` radio (`VLASS`, `NVSS`, `FIRST`, `LoTSS`), `0` GALEX UV, `0` prior binary catalogs (`Gaia DR3 NSS`, `SB9`, `VSX`), `0` SIMBAD, `0` OpenAlex, `0` Zenodo, `0` arXiv (checked across Gaia DR4, WISEA, and 2MASS designations), `0/113` live Skydex entries.

## Offline Verification
```bash
python3 verify_elg7.py
```

![ELG-7 Verification Plate](figures/elg7_verification_plate.png)
