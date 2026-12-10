# ELG-9 (`Gaia DR4 3715719801411960320`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 200.435086°`, `Dec = +3.768849°` (`b = +65.54°`, Virgo)  
**Class:** High-latitude eccentric (e = 0.609) Gaia DR4 dormant neutron-star candidate (1.63 M_sun, 22.1σ)

## Summary
High-Galactic-latitude (b = +65.5 deg) eccentric (e = 0.609, P = 1,156.28 d) Gaia DR4 astrometric dormant neutron-star companion candidate (m2 = 1.63 [1.49, 1.79] M_sun, f_M = 0.854 M_sun, 22.1σ, tuwe = 0.975, gof = 0.58, 403/434 AL obs) orbiting a solar-type G5V dwarf at 1,231 pc; 358 ZTF DR23 epochs confirm quiescence (MAD = 0.0188 mag) with bare 2MASS/AllWISE photosphere and zero X-ray, radio, UV, or prior binary catalog detections, ruling out a single MS companion (+2.67 mag) and disfavoring an MS inner triple via luminosity (+0.65 mag) and photocenter dilution.

## Key Verified Parameters
- **Primary Star:** `G5V` main-sequence star (`d = 1230.7 pc`, `G = 15.616`, `M_G(dered) = 5.17`, `Teff = 5615 K`, `log g = 4.49`, `[M/H] = -0.069`, `m1 = 0.863 M_sun`).
- **Gaia DR4 Astrometric Orbit (`Orbital`):** `P = 1156.285 ± 10.927 d`, `e = 0.6088 ± 0.0337`, `a0 = 1.6621 ± 0.0754 mas` (`22.05σ`), `i = 39.09° ± 3.31°`, `gof = 0.58`, `tuwe = 0.9747`, `astrometric_jitter = 0.0372 mas`, `good AL obs = 403 / 434`, `flags = 0`.
- **Dark Companion Mass:** `f_M = 0.854 M_sun`, `m2 = 1.630 [1.488, 1.786] M_sun`, predicted `K1 = 15.3 km/s`.
- **Luminosity Exclusion (at 1σ lower bound `m2_lower = 1.49 M_sun`):** Single MS star brighter by `+2.67 mag`; equal-mass MS inner pair brighter by `+0.65 mag` (`F_pair / F_obs = 0.81×`).
- **Zero-Error Multi-Archive & Literature Shield (`0` errors):** `0` X-rays (`eRASS1`, `2RXS`, `4XMM`, `CSC2`), `0` radio (`VLASS`, `NVSS`, `FIRST`, `LoTSS`), `0` GALEX UV, `0` prior binary catalogs (`Gaia DR3 NSS`, `SB9`, `VSX`), `0` SIMBAD, `0` OpenAlex, `0` Zenodo, `0` arXiv (checked across Gaia DR4, WISEA, and 2MASS designations), `0/113` live Skydex entries.

## Offline Verification
```bash
python3 verify_elg9.py
```

![ELG-9 Verification Plate](figures/elg9_verification_plate.png)
