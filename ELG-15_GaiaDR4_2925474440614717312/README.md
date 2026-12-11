# ELG-15 (Gaia DR4 2925474440614717312)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 100.192535°`, `Dec = -23.059792°`

## Overview

**ELG-15 (`Gaia DR4 2925474440614717312`)** is an uncataloged, pure-astrometric unbound orphan hypervelocity `G5V` star in Canis Major (`RA = 100.19253°`, `Dec = -23.05979°`). Unlike faint-RVS velocity claims that can suffer from radial-velocity template aliases, **ELG-15** exceeds the local Milky Way escape velocity (`~530 km/s`) strictly from its `17.9σ` Gaia DR4 parallax and proper motion even when `RV = 0 km/s` is assumed and a conservative `+0.025 mas` parallax zero-point offset is applied.

## Observational Evidence

- **DR3→DR4 Astrometric Lock:** Gaia DR4 measures `ϖ = 0.5869 ± 0.0328 mas` (`17.9σ`, `d = 1.704 kpc`, consistent with DR3 `0.648 ± 0.054 mas`), `μ_α* = +33.78 mas/yr`, `μ_δ = -80.38 mas/yr` (`PM = 87.19 mas/yr`, `v_tan = 704.3 km/s`), with clean single-star quality across `56` visibility periods (`RUWE = 1.026`, `GOF = 1.31`, `ipd_frac_multi_peak = 0`).
- **Conservative Velocity Stress Test (`RV = 0`):** Galactocentric space velocity `v_GC(RV=0) = 602.0 km/s` (`v = [+574.9, -178.2, -13.0] km/s`); applying a `+0.025 mas` zero-point penalty yields `v_GC = 575.1 km/s` (still strictly unbound). Any non-zero true radial velocity adds in quadrature along the line of sight or shifts the vector further above escape speed.
- **Clean Photometry & Isolation:** `G = 16.693`, `M_G = +5.54`, `BP - RP = 0.951`, `T_eff = 5,653 K`, `log g = 4.56`, `[M/H] = -0.68`, matched at `1.56"` to `2MASS` epoch ~1999 (`J = 15.296, H = 15.079, K = 14.990`, matching its `87.2 mas/yr` proper motion). Pan-STARRS1 imaging confirms a crisp isolated point source with `0` Gaia neighbors `< 15"`, `0` rows in Gaia DR4 `vari_classifier_result` and `nss_*` tables, `0` VSX, and `0` ALeRCE alerts.
- **250-Myr Backward Orbit:** Integrates inbound from the outer halo (`r_min_GC = 9.23 kpc`, outer disk crossing `R = 20.8 kpc`, `d_min_LMC = 48.2 kpc`), ruling out both Galactic Center Hills ejection and LMC ejection.

## Physical Interpretation & Recommended Follow-Up

Its metal-rich disk/thick-disk metallicity (`[M/H] = -0.68`), main-sequence `G5V` nature, and inbound non-GC/non-LMC trajectory point toward either an extragalactic runaway (e.g., from a nearby dwarf/M31), a dynamical 3-body ejection from an outer-disk star cluster/binary, or a surviving companion to a thermonuclear supernova. Medium-resolution spectroscopy (`R ~ 5,000`) to measure its true radial velocity and `[α/Fe]` / `s,r`-process abundance pattern will immediately pinpoint its origin.

## Novelty & Literature Audit

Zero prior hits in Marchetti+2019, Hattori+2018, Li+2021, Li+2023, Brown+2014 MMT HVS, VSX, WDS, OpenAlex, arXiv, Zenodo, web search, and SkyDex.

**Author:** Farouk Elghamry (`@pharaouk`)

## Offline Verification
```bash
python3 verify_elg15.py
```

![ELG-15 Verification Plate](figures/elg15_verification_plate.png)

---

## Reproducibility & Package Contents

- **Offline Verification Script:** [`verify_elg15.py`](verify_elg15.py) — recomputes all core diagnostics from frozen local archive data and regenerates the 4-panel verification plate.
- **Frozen Archive Bundle:** [`data/elg-15-j064046_bundle.json`](data/elg-15-j064046_bundle.json) (plus compact [`data/summary.json`](data/summary.json)).
- **Compressed Cutout:** [`assets/cutout.webp`](assets/cutout.webp).
- **Verification Plate:** [`figures/elg15_verification_plate.png`](figures/elg15_verification_plate.png).
- **Skydex Ledger Page:** [https://skydex.org/elg-15-j064046](https://skydex.org/elg-15-j064046)

```bash
python3 ELG-15_GaiaDR4_2925474440614717312/verify_elg15.py
```
