# ELG-20 (Gaia DR4 6523504127999377024)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 359.68768°`, `Dec = -50.69278°`

## Overview

**ELG-20 (`Gaia DR4 6523504127999377024`)** is a bright (`G = 15.49`), isolated Southern-Halo (`b = -64.39°`) metal-poor `F`-type star whose full 6D phase-space kinematics were unlocked for the first time by **Gaia DR4**. Combining its ultra-precise `26.6σ` DR4 parallax (`d = 2,058 pc`) with its brand-new DR4 radial velocity (`+204.3 ± 7.0 km/s`, absent in Gaia DR3) yields a 3D Galactocentric space speed **`v_gal = 574.9 km/s`** — **`+65.1 km/s` above the local `MWPotential2014` escape velocity (`509.8 km/s`)**.

## Observational Evidence

- **Ultra-Precise 6D Gaia DR4 Kinematics:** `ϖ = 0.4859 ± 0.0182 mas` (`26.6σ`, `d = 2,058 pc`, consistent with DR3 `0.537 ± 0.028 mas`), `μ_α* = -31.09 mas/yr`, `μ_δ = -57.96 mas/yr` (`PM = 65.77 mas/yr`), `RV = +204.30 ± 7.02 km/s`, and clean single-star astrometry (`RUWE = 1.049`, `0` Gaia DR4 neighbors within `10"`).
- **Unbound Outer-Halo Plunging Trajectory:** Present Galactocentric coordinates `(x, y, z) = (-7.42, -0.54, -1.84) kpc` (`R = 7.44 kpc`). Backward integration in `MWPotential2014` over `80 Myr` traces ELG-20 straight back into the deep Southern outer halo (`R = 46 kpc, Z = -7.7 kpc`) with zero Galactic disk crossings, ruling out a Galactic Center Hills-mechanism origin.
- **Clean Multi-Band SED:** `G = 15.487`, `M_G = +3.92`, `BP - RP = 0.694`, `Teff = 6,400 K`, `log g = 4.26`, `[M/H] = -0.76`, `GALEX NUV = 18.79 ± 0.05`, `2MASS J = 14.588, H = 14.356, K = 14.120`, `AllWISE W1 = 14.223, W2 = 14.232`. DESI Legacy DR10 RGB imaging confirms a crisp isolated blue point source.

## Physical Interpretation & Recommended Follow-Up

An unbound, metal-poor (`[M/H] = -0.76`) F star plunging inward from the deep outer Southern halo (`R ~ 46 kpc`) at `575 km/s` is a strong candidate for either an extragalactic / Local Group interloper (e.g., ejected from a dwarf satellite or M31) or an extreme halo-cluster dynamical runaway. High-resolution southern optical spectroscopy (Magellan/VLT) measuring `[α/Fe]` and neutron-capture abundances can directly test whether its chemical signature matches the Magellanic Clouds, M31, or the Milky Way halo.

## Novelty & Literature Audit

Zero prior hits in SIMBAD, OpenAlex, arXiv, Zenodo, and SkyDex.

**Author:** Farouk Elghamry (`@pharaouk`)

## Offline Verification
```bash
python3 verify_elg20.py
```

![ELG-20 Verification Plate](figures/elg20_verification_plate.png)

---

## Reproducibility & Package Contents

- **Offline Verification Script:** [`verify_elg20.py`](verify_elg20.py) — recomputes all core diagnostics from frozen local archive data and regenerates the 4-panel verification plate.
- **Frozen Archive Bundle:** [`data/elg-20-j235845_bundle.json`](data/elg-20-j235845_bundle.json) (plus compact [`data/summary.json`](data/summary.json)).
- **Compressed Cutout:** [`assets/cutout.webp`](assets/cutout.webp).
- **Verification Plate:** [`figures/elg20_verification_plate.png`](figures/elg20_verification_plate.png).
- **Skydex Ledger Page:** [https://skydex.org/elg-20-j235845](https://skydex.org/elg-20-j235845)

```bash
python3 ELG-20_GaiaDR4_6523504127999377024/verify_elg20.py
```
