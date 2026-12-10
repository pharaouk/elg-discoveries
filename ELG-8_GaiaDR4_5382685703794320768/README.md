# ELG-8 (`Gaia DR4 5382685703794320768`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 172.740296°`, `Dec = -42.068577°` (`b = +18.35°`, Centaurus)  
**Class:** Edge-on (i = 80.3 deg) zero-jitter Gaia DR4 eccentric neutron-star candidate (1.70 M_sun, K1 = 35.3 km/s)

## Summary
Nearly edge-on (i = 80.3 deg), zero-jitter (0.000 mas) Gaia DR4 astrometric eccentric (e = 0.505, P = 313.46 d) dormant neutron-star companion candidate (m2 = 1.70 [1.48, 1.94] M_sun, f_M = 0.957 M_sun, 16.1σ, tuwe = 0.978, gof = -1.98, 787/856 AL obs, predicted K1 = 35.3 km/s) orbiting a solar-metallicity G6V dwarf at 1,538 pc (b = +18.4 deg); bare 2MASS/AllWISE photometry and zero X-ray, radio, UV, or prior binary detections exclude a single MS companion (+2.70 mag) and disfavor an MS inner triple (+0.66 mag plus photocenter dilution).

## Key Verified Parameters
- **Primary Star:** `G6V` main-sequence star (`d = 1538.3 pc`, `G = 16.157`, `M_G(dered) = 5.21`, `Teff = 5564 K`, `log g = 4.51`, `[M/H] = -0.0303`, `m1 = 0.871 M_sun`).
- **Gaia DR4 Astrometric Orbit (`Orbital`):** `P = 313.462 ± 1.716 d`, `e = 0.5048 ± 0.1076`, `a0 = 0.5785 ± 0.0359 mas` (`16.11σ`), `i = 80.28° ± 3.32°`, `gof = -1.98`, `tuwe = 0.9783`, `astrometric_jitter = 0.0000 mas`, `good AL obs = 787 / 856`, `flags = 0`.
- **Dark Companion Mass:** `f_M = 0.957 M_sun`, `m2 = 1.696 [1.484, 1.939] M_sun`, predicted `K1 = 35.3 km/s`.
- **Luminosity Exclusion (at 1σ lower bound `m2_lower = 1.48 M_sun`):** Single MS star brighter by `+2.70 mag`; equal-mass MS inner pair brighter by `+0.66 mag` (`F_pair / F_obs = 0.83×`).
- **Zero-Error Multi-Archive & Literature Shield (`0` errors):** `0` X-rays (`eRASS1`, `2RXS`, `4XMM`, `CSC2`), `0` radio (`VLASS`, `NVSS`, `FIRST`, `LoTSS`), `0` GALEX UV, `0` prior binary catalogs (`Gaia DR3 NSS`, `SB9`, `VSX`), `0` SIMBAD, `0` OpenAlex, `0` Zenodo, `0` arXiv (checked across Gaia DR4, WISEA, and 2MASS designations), `0/113` live Skydex entries.

## Offline Verification
```bash
python3 verify_elg8.py
```

![ELG-8 Verification Plate](figures/elg8_verification_plate.png)
