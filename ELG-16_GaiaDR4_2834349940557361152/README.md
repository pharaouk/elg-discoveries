# ELG-16 (Gaia DR4 2834349940557361152)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 339.320854°`, `Dec = +19.889892°`

## Overview

**ELG-16 (`Gaia DR4 2834349940557361152`)** is an uncataloged, bright (`G = 14.55`), pure-astrometric unbound orphan hypervelocity `F2` subgiant in Pegasus (`RA = 339.32085°`, `Dec = +19.88989°`). Its `26.8σ` Gaia DR4 parallax agrees with Gaia DR3 to **`0.15%`** (`0.4913 → 0.4905 mas`), and `2,673` epochs of IRSA ZTF `g+r` photometry confirm it is photometrically rock-steady (`0.011 mag` RMS), ruling out instability-strip pulsation or eclipsing binarity.

## Observational Evidence

- **0.15% DR3→DR4 Astrometric Lock:** Gaia DR4 measures `ϖ = 0.4905 ± 0.0183 mas` (`26.8σ`, `d = 2.039 kpc`; DR3 `0.4913 ± 0.0261 mas`), `μ_α* = -22.48 mas/yr`, `μ_δ = -59.54 mas/yr` (`PM = 63.64 mas/yr`, `v_tan = 615.2 km/s`), `ipd_frac_multi_peak = 0`, `35` visibility periods, `RUWE = 1.214`. Zero entries exist in Gaia DR4 `vari_classifier_result`, `nss_two_body_orbit`, `nss_acceleration_astro`, or `nss_non_linear_spectro`.
- **2,673-Epoch ZTF Photometric Verification:** IRSA ZTF yields `r = 14.5531` (`std = 0.0124 mag`, `n = 1,464`) and `g = 14.7398` (`std = 0.0108 mag`, `n = 1,209`) over ~7 years, completely excluding RR Lyrae, SX Phe, Cepheid, or eclipsing-binary contamination. Two sparse `ndet = 2` ALeRCE alerts (`stellar: false`) out of `3,545` visits are textbook high-proper-motion (`63.6 mas/yr`) difference-image residuals.
- **Conservative Velocity Floor (`RV = 0`):** `v_GC(RV=0) = 577.9 km/s` (`v = [+506.1, +15.2, -278.6] km/s`), remaining strictly unbound at **`550.7 km/s`** after a `+0.025 mas` parallax zero-point shift (`500.1 km/s` even at `ZP + 3σ`).
- **250-Myr Backward Orbit:** Plunges inbound from the northern extragalactic halo (`r_min_GC = 8.22 kpc`, `d_min_LMC = 50.2 kpc`), missing both the Galactic Center and the Magellanic Clouds.

## Physical Interpretation & Recommended Follow-Up

At `G = 14.55`, **ELG-16** is bright enough for immediate single-exposure high-resolution spectroscopy (`R > 20,000`) on 2–4 m telescopes to measure its radial velocity, exact 3D space velocity, and detailed chemical tagging (`[α/Fe]`, `[Ba/Fe]`, `[Eu/Fe]`) to test extragalactic (M31/Local Group) vs. dynamical-ejection origins.

## Novelty & Literature Audit

Zero prior hits in Marchetti+2019, Hattori+2018, Li+2021, Li+2023, Brown+2014 MMT HVS, VSX, WDS, OpenAlex, arXiv, Zenodo, web search, and SkyDex.

**Author:** Farouk Elghamry (`@pharaouk`)

## Offline Verification
```bash
python3 verify_elg16.py
```

![ELG-16 Verification Plate](figures/elg16_verification_plate.png)

---

## Reproducibility & Package Contents

- **Offline Verification Script:** [`verify_elg16.py`](verify_elg16.py) — recomputes all core diagnostics from frozen local archive data and regenerates the 4-panel verification plate.
- **Frozen Archive Bundle:** [`data/elg-16-j223717_bundle.json`](data/elg-16-j223717_bundle.json) (plus compact [`data/summary.json`](data/summary.json)).
- **Compressed Cutout:** [`assets/cutout.webp`](assets/cutout.webp).
- **Verification Plate:** [`figures/elg16_verification_plate.png`](figures/elg16_verification_plate.png).
- **Skydex Ledger Page:** [https://skydex.org/elg-16-j223717](https://skydex.org/elg-16-j223717)

```bash
python3 ELG-16_GaiaDR4_2834349940557361152/verify_elg16.py
```
