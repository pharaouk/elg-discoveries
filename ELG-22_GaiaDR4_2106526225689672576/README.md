# ELG-22 (Gaia DR4 2106526225689672576)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 285.99539°`, `Dec = 45.95913°`

## Overview

**ELG-22 (`Gaia DR4 2106526225689672576`)** is a clean, bright (`G = 13.90`), completely isolated F7V main-sequence star inside the Kepler field (`RA = 285.99539°`, `Dec = +45.95913°`, `d = 1,012.4 pc`) newly resolved by **Gaia DR4** into a high-eccentricity (**`e = 0.680 ± 0.017`**), `3.73-year` (`1,362.58 ± 12.90 d`) astrometric binary (`63.1σ`, `gof = +0.695`) around a dark **`0.995 ± 0.047 M_☉`** companion (`M_1 = 1.028 ± 0.085 M_☉`).

## Observational Evidence

- **High-Significance Eccentric Gaia DR4 Orbit:** Flagged only as elevated `RUWE = 2.16` in Gaia DR3, Gaia DR4 unlocks the full `Orbital` solution (`P = 1,362.58 ± 12.90 d`, `e = 0.6804 ± 0.0174`, `significance = 63.15σ`, `gof = +0.695`, `ϖ = 0.9878 ± 0.0090 mas` = `110.4σ`, `RV = -26.4 ± 4.9 km/s`).
- **Photocenter-Cancellation Dark-Companion Proof:** An equal-mass `1.00 M_☉` main-sequence twin would contribute `~47%` of the system's optical light (`L_2/L_1 ~ 0.87`), pulling the photocenter directly onto the barycenter (`a_0 -> 0`). Observing a massive `63.1σ` astrometric wobble (`f_M = 0.2856 M_☉`, `fluxratio_upper = 0.0`) strictly rules out a single luminous MS star, requiring either an **ultra-massive (`~1.0 M_☉`) dark white dwarf**, a **low-mass neutron star**, or an inner tight `K+K` hierarchical binary.
- **Photospheric Purity & 7.6-Year ZTF Stability:** `M_G = +3.87`, `Teff = 6,298 K`, `log g = 4.20`, `[M/H] = -0.09`, `GALEX NUV = 18.66 ± 0.06` (consistent with the F7V primary), `2MASS J = 12.923, H = 12.564, K = 12.501`, `AllWISE W1 = 12.490, W2 = 12.477, W3 = 11.995`. ZTF DR23 confirms extreme photometric stability across `2,944` epochs (`zg σ = 0.0122`, `zr σ = 0.0127`, `zi σ = 0.0126 mag`). Zero Gaia DR4 neighbors within `10"`.

## Physical Interpretation & Recommended Follow-Up

High-eccentricity (`e = 0.68`) `~1.0 M_☉` dark companions in `~3.7 yr` orbits around solar-type stars challenge standard tidal circularization during AGB mass transfer, pointing either to an asymmetric natal kick (ultra-massive O-Ne white dwarf or neutron star) or dynamical Kozai-Lidov pumping. Multi-epoch optical radial-velocity monitoring (`R >= 20,000`) across periastron will separate a single `~1.0 M_☉` compact remnant from a faint inner binary immediately.

## Novelty & Literature Audit

Zero prior publications or binary/compact-object classifications in OpenAlex, arXiv, Zenodo, and SkyDex (SIMBAD contains only a generic `2MASS` star listing).

**Author:** Farouk Elghamry (`@pharaouk`)

## Offline Verification
```bash
python3 verify_elg22.py
```

![ELG-22 Verification Plate](figures/elg22_verification_plate.png)

---

## Reproducibility & Package Contents

- **Offline Verification Script:** [`verify_elg22.py`](verify_elg22.py) — recomputes all core diagnostics from frozen local archive data and regenerates the 4-panel verification plate.
- **Frozen Archive Bundle:** [`data/elg-22-j190359_bundle.json`](data/elg-22-j190359_bundle.json) (plus compact [`data/summary.json`](data/summary.json)).
- **Compressed Cutout:** [`assets/cutout.webp`](assets/cutout.webp).
- **Verification Plate:** [`figures/elg22_verification_plate.png`](figures/elg22_verification_plate.png).
- **Skydex Ledger Page:** [https://skydex.org/elg-22-j190359](https://skydex.org/elg-22-j190359)

```bash
python3 ELG-22_GaiaDR4_2106526225689672576/verify_elg22.py
```
