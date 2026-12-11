# ELG-19 (Gaia DR4 5678992473885604096)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 142.81184°`, `Dec = -17.55855°`

## Overview

**ELG-19 (`Gaia DR4 5678992473885604096`)** is an uncataloged, completely isolated unbound hypervelocity `F/G` main-sequence star (`RA = 142.81184°`, `Dec = -17.55855°`, `b = +24.04°`). Even without a Gaia RVS radial velocity, its `13.8σ` DR3→DR4-locked parallax and `58.08 mas/yr` proper motion force its 3D Galactocentric space velocity above the local Milky Way escape velocity (`498.4 km/s` in `MWPotential2014`) across **every physically possible radial velocity from `-∞` to `+∞`**.

## Observational Evidence

- **DR3→DR4 Astrometric Lock:** Gaia DR4 measures `ϖ = 0.5078 ± 0.0367 mas` (`13.8σ`, `d = 1,969 pc`, `0.31σ` consistent with Gaia DR3 `0.5285 ± 0.0547 mas`), `μ_α* = +57.32 mas/yr`, `μ_δ = -9.34 mas/yr` (`PM = 58.08 mas/yr`, `v_tan = 542.2 km/s`), and unity astrometric quality (`RUWE = 0.993`, `0` Gaia DR4 neighbors within `10"`).
- **RV-Independent Escape Proof:** Minimizing 3D Galactocentric speed over all possible line-of-sight radial velocities yields an absolute floor **`v_gal,min = 564.6 km/s`** (attained at `RV = +210 km/s`), still **`+66.2 km/s` above the local `MWPotential2014` escape speed (`498.4 km/s`)** (`v_gal(RV=0) = 602.9 km/s`).
- **Multi-Band SED & 7.1-Year ZTF Stability:** `G = 16.490`, `M_G = +5.02`, `BP - RP = 0.897`, `Teff = 6,012 K`, `log g = 4.50`, `[M/H] = -0.45`, `GALEX NUV = 20.93 ± 0.17`, `2MASS J = 15.310, H = 15.041, K = 14.792`, `AllWISE W1 = 14.817, W2 = 14.791`. ZTF DR23 confirms a non-variable single star across `7.1 years` (`487` epochs: `zg σ = 0.0237`, `zr σ = 0.0185`, `zi σ = 0.0207 mag`).

## Physical Interpretation & Recommended Follow-Up

A single, non-variable, moderately metal-poor (`[M/H] = -0.45`) main-sequence `G0V` dwarf guaranteed to exceed Milky Way escape velocity for any radial velocity is a prime candidate for dynamical 3-body ejection or a surviving Type Ia supernova companion. Medium-resolution spectroscopy (`R ~ 5,000`) to lock its radial velocity and `[α/Fe]` abundance pattern will pin down its ejection site.

## Novelty & Literature Audit

Zero prior hits in SIMBAD, OpenAlex, arXiv, Zenodo, and SkyDex.

**Author:** Farouk Elghamry (`@pharaouk`)

## Offline Verification
```bash
python3 verify_elg19.py
```

![ELG-19 Verification Plate](figures/elg19_verification_plate.png)

---

## Reproducibility & Package Contents

- **Offline Verification Script:** [`verify_elg19.py`](verify_elg19.py) — recomputes all core diagnostics from frozen local archive data and regenerates the 4-panel verification plate.
- **Frozen Archive Bundle:** [`data/elg-19-j093115_bundle.json`](data/elg-19-j093115_bundle.json) (plus compact [`data/summary.json`](data/summary.json)).
- **Compressed Cutout:** [`assets/cutout.webp`](assets/cutout.webp).
- **Verification Plate:** [`figures/elg19_verification_plate.png`](figures/elg19_verification_plate.png).
- **Skydex Ledger Page:** [https://skydex.org/elg-19-j093115](https://skydex.org/elg-19-j093115)

```bash
python3 ELG-19_GaiaDR4_5678992473885604096/verify_elg19.py
```
