# ELG-6 (`Gaia DR4 2244790053399892608`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 303.367060°`, `Dec = +64.666533°` (`b = +16.18°`, Cepheus)  
**Class:** Short-period (67.45 d) Gaia DR4 massive neutron-star candidate (1.94 M_sun) with 49-transit RVS match

## Summary
Short-period (P = 67.45 d, e = 0.197) Gaia DR4 astrometric massive neutron-star / mass-gap-edge companion candidate (m2 = 1.94 [1.74, 2.15] M_sun, f_M = 1.036 M_sun, 17.1σ, tuwe = 1.061, gof = 0.92, 608/647 AL obs) orbiting a solar-metallicity G4V dwarf at 919.5 pc (b = +16.2 deg); Gaia DR4 RVS velocity error (4.73 km/s across 49 transits) independently matches the predicted K1 = 37.0 km/s orbital scatter (3.74 km/s) while bare 2MASS AAA / AllWISE photometry and zero X-ray, radio, UV, or prior detections exclude both a single MS companion (+3.03 mag) and an equal-mass MS inner triple (+0.94 mag).

## Key Verified Parameters
- **Primary Star:** `G4V` main-sequence star (`d = 919.5 pc`, `G = 15.230`, `M_G(dered) = 4.94`, `Teff = 5712 K`, `log g = 4.48`, `[M/H] = -0.006`, `m1 = 0.922 M_sun`).
- **Gaia DR4 Astrometric Orbit (`Orbital`):** `P = 67.447 ± 0.071 d`, `e = 0.1973 ± 0.1025`, `a0 = 0.3568 ± 0.0209 mas` (`17.07σ`), `i = 43.21° ± 6.70°`, `gof = 0.92`, `tuwe = 1.0611`, `astrometric_jitter = 0.0357 mas`, `good AL obs = 608 / 647`, `flags = 0`.
- **Dark Companion Mass:** `f_M = 1.036 M_sun`, `m2 = 1.936 [1.735, 2.154] M_sun`, predicted `K1 = 37.0 km/s`.
- **Luminosity Exclusion (at 1σ lower bound `m2_lower = 1.74 M_sun`):** Single MS star brighter by `+3.03 mag`; equal-mass MS inner pair brighter by `+0.94 mag` (`F_pair / F_obs = 1.37×`).
- **Zero-Error Multi-Archive & Literature Shield (`0` errors):** `0` X-rays (`eRASS1`, `2RXS`, `4XMM`, `CSC2`), `0` radio (`VLASS`, `NVSS`, `FIRST`, `LoTSS`), `0` GALEX UV, `0` prior binary catalogs (`Gaia DR3 NSS`, `SB9`, `VSX`), `0` SIMBAD, `0` OpenAlex, `0` Zenodo, `0` arXiv (checked across Gaia DR4, WISEA, and 2MASS designations), `0/113` live Skydex entries.

## Offline Verification
```bash
python3 verify_elg6.py
```

![ELG-6 Verification Plate](figures/elg6_verification_plate.png)
