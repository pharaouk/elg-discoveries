# ELG-17 (Gaia DR4 6739963161094198528)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 295.17112°`, `Dec = -37.26168°`

## Overview

**ELG-17 (`Gaia DR4 6739963161094198528`)** is an uncataloged **`710.5 km/s`** pure-astrometric, pure-retrograde unbound orphan hypervelocity `F6` subgiant in Corona Australis (`RA = 295.17112°`, `Dec = -37.26168°`). Its parallax is locked to **`0.07σ`** between Gaia DR3 and Gaia DR4, and even at `RV = 0 km/s` after a conservative `+0.025 mas` parallax zero-point penalty, it remains deeply unbound at **`639.6 km/s`** — over `100 km/s` above local Milky Way escape velocity.

## Observational Evidence

- **0.07σ DR3→DR4 Astrometric Lock:** Gaia DR4 measures `ϖ = 0.3109 ± 0.0270 mas` (`11.5σ`, `d = 3.217 kpc`), matching Gaia DR3 (`0.3143 ± 0.0406 mas`, `0.07σ` difference), with `μ_α* = -20.31 mas/yr`, `μ_δ = -59.13 mas/yr` (`PM = 62.52 mas/yr`, `v_tan = 953.4 km/s`), textbook single-star fit (`RUWE = 0.961`, `GOF = -1.35`, `ipd_frac_multi_peak = 0`, `29` visibility periods), `0` Gaia DR4 neighbors within `15"`, and `0` rows across Gaia DR4 `vari_summary`, `vari_classifier_result`, `nss_two_body_orbit`, `nss_acceleration_astro`, and `nss_non_linear_spectro`.
- **Deeply Unbound Pure-Retrograde Kinematics (`RV = 0`):** Galactocentric velocity `v_GC(RV=0) = 710.5 km/s` (`v = [+71.9, -704.9, +53.3] km/s` — plunging directly counter to Galactic disk rotation!). Applying `+0.025 mas` zero-point offset gives `v_GC = 639.6 km/s` (still >100 km/s above `v_esc ~ 530 km/s`).
- **250-Myr Backward Orbit:** Integrates monotonically outward to `125.4 kpc` below the plane (`Z ~ -1.8 kpc`) with **zero Galactic disk crossings**, `r_min_GC = 5.39 kpc`, and `d_min_LMC = 48.36 kpc` — cleanly excluding both Galactic Center Hills slingshot and LMC origin.

## Physical Interpretation & Recommended Follow-Up

An inbound, `710+ km/s` pure-retrograde `F6` subgiant (`G = 15.77`, `T_eff = 6,340 K`, `log g = 3.91`, `[M/H] = -0.83`) that never intersected the Milky Way disk is a premier candidate for either an extragalactic interloper (M31/Local Group runaway) or an ultra-fast thermonuclear supernova / massive-binary runaway from the outer halo. Single-epoch southern spectroscopy (Magellan, VLT, SALT, or AAT) will immediately determine its radial velocity and chemical signature.

## Novelty & Literature Audit

Zero prior hits in Marchetti+2019, Hattori+2018, Li+2021, Li+2023, GALAH, APOGEE, LAMOST, VSX, ALeRCE, OpenAlex, arXiv, Zenodo, web search, and SkyDex.

**Author:** Farouk Elghamry (`@pharaouk`)

## Offline Verification
```bash
python3 verify_elg17.py
```

![ELG-17 Verification Plate](figures/elg17_verification_plate.png)

---

## Reproducibility & Package Contents

- **Offline Verification Script:** [`verify_elg17.py`](verify_elg17.py) — recomputes all core diagnostics from frozen local archive data and regenerates the 4-panel verification plate.
- **Frozen Archive Bundle:** [`data/elg-17-j194041_bundle.json`](data/elg-17-j194041_bundle.json) (plus compact [`data/summary.json`](data/summary.json)).
- **Compressed Cutout:** [`assets/cutout.webp`](assets/cutout.webp).
- **Verification Plate:** [`figures/elg17_verification_plate.png`](figures/elg17_verification_plate.png).
- **Skydex Ledger Page:** [https://skydex.org/elg-17-j194041](https://skydex.org/elg-17-j194041)

```bash
python3 ELG-17_GaiaDR4_6739963161094198528/verify_elg17.py
```
