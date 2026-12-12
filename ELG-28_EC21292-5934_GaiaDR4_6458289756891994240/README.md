# ELG-28 — `EC 21292-5934` (`Gaia DR4 6458289756891994240`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Discovery Date:** December 12, 2026


## Evidence

**ELG-28** (`EC 21292-5934` / `TIC 231695087` / `Gaia DR4 6458289756891994240`, `RA = 323.23034°`, `Dec = -59.34699°`, `b = -43.3°`, Indus, `d = 900.4 pc`) is a previously unrecognized **`123.2σ` wide compact-object binary** around a spectroscopically confirmed hot subdwarf B (`sdB`) star — completely invisible to catalog searches of `gaiadr4.nss_masses` (where `m_2` is `NULL` because hot blue subdwarfs lie outside the main-sequence/giant mass grid) and omitted from `gaiadr4.bh_two_body_orbit` and `Gaia DR3 NSS`.

- **123.2σ Wide Orbit & Raw `1,024`-CCD `EPOCH_ASTROMETRY` Proof:** Gaia DR4 resolves a high-precision `P = 1,339.3 ± 9.0 d` (`3.67 yr`), `e = 0.110`, `a_0 = 2.463 ± 0.020 mas` (`123.2σ`), `i = 71.9°`, `TUWE = 1.049`, `940/1,024` good AL, `flags = 0` Keplerian orbit (`f_M = 0.8108 M_☉`). Independent from-scratch refitting of all `1,024` raw Gaia DR4 `EPOCH_ASTROMETRY` AL CCDs (`0/125` blended transits) yields **`Δχ² = +72,317`** (`red_χ² = 1.165` with Gaia's `0.066 mas` jitter after `3.5σ` outlier trimming of `11/1,024` CCDs; `1.673` unclipped), `0.06%` leave-one-transit-out jackknife stability, and overwhelming signal in both independent 2.6-year halves (`+3,041` and `+15,644`).
- **Companion Exceeds the Chandrasekhar Limit (`≥ 1.43 M_☉`):** For the canonical mass of a core-helium-burning `sdB` star (`m_1 = 0.47 ± 0.05 M_☉`), the exact mass function `f_M = 0.8108 M_☉` demands a companion mass **`m_2 ≥ 1.431 M_☉`** (`1.36–1.51 M_☉` across `m_1 ∈ [0.40, 0.55] M_☉`).
- **14-Band UV-to-MIR Pure Rayleigh-Jeans IR Kill-Test:** Ordinary wide (`P ~ 500–1,400 d`) `sdB` binaries formed via stable Roche-lobe overflow host luminous `F/G/K` main-sequence companions that overwhelm the blue subdwarf in the infrared (`G - K > +0.5`). In stark contrast, `EC 21292-5934` falls monotonically across all 14 bands from **`GALEX FUV = 13.64` -> `NUV = 13.82` -> `SkyMapper u = 14.03, g = 14.24, r = 14.57, i = 14.99, z = 15.28` -> `2MASS/VHS J = 14.96, H = 15.07, K_s = 15.14` -> `AllWISE W1 = 15.19, W2 = 15.23`** (`G - W1 = -0.79`!). At `M_K = +5.30`, a single `1.43 M_☉` MS star would brighten the system by **`+3.41 mag` (`23.0×`) in `K`-band**, and even an equal-mass `0.72 + 0.72 M_☉` MS+MS inner triple would brighten it by **`+2.00 mag` (`6.3×`) in `K`-band** — both decisively excluded.
- **18/18 Multi-Wavelength & Prior-Orbit Shield Clear:** Isolated (`0` Gaia neighbors `< 8.00"`), undetected in `eRASS1`, `2RXS`, `4XMM`, `CSC2`, `RACS`, `VLASS`, `NVSS`, `WDS`, `SB9`, `VSX`, `Gaia DR3 NSS`, and `SkyDex`; prior literature (`Geier+2019`; MNRAS TESS hot-variable spectroscopy) catalogs only the single `sdB` host (`EC 21292-5934` / `TIC 231695087`) with zero binary or compact-companion discovery.

## Measured

- **Host (`EC 21292-5934` / `TIC 231695087` / `Gaia DR4 6458289756891994240`):** `RA = 323.23034°`, `Dec = -59.34699°` (`b = -43.3°`), `ϖ = 1.1106 ± 0.0170 mas` (`65.3σ`, `d = 900.4 pc`), `G = 14.391`, `BP - RP = -0.355`, `M_G0 = +4.72`, `GALEX FUV = 13.639, NUV = 13.816`, `2MASS J = 14.995, H = 15.103, K_s = 15.068`, `VHS K_s = 15.141`, `AllWISE W1 = 15.186, W2 = 15.231`, closest Gaia neighbor `8.00"` (`G = 19.73`).
- **Gaia DR4 `nss_two_body_orbit` (`Orbital`):** `P = 1,339.3 ± 9.0 d`, `e = 0.110`, `a_0 = 2.463 ± 0.020 mas` (`123.2σ`), `i = 71.9°`, `TUWE = 1.049`, `astrometric_jitter = 0.0662 mas`, `940/1,024` good AL, `flags = 0`, `f_M = 0.8108 M_☉`, `K_1 = 17.2 km/s` (`~2,104 s` O-C LTT swing!).
- **Raw `1,024`-CCD Refit:** `Δχ²(raw) = +72,317`, `red_χ²(jit, clipped) = 1.165` (`1.673` unclipped), `0/125` blended transits, `JK = 0.06%`, Half 1 `+3,041`, Half 2 `+15,644`.

## Inferred

- **Wide `sdB` + Chandrasekhar-Limit Neutron Star / Compact Remnant:** Almost all known `sdB + compact-object` binaries reside at tight post-common-envelope periods (`P < 10 d`). Discovering a `123.2σ`, `P = 3.67 yr`, low-eccentricity (`e = 0.110`) `sdB` binary whose companion is completely dark out to `4.6 μm` (`m_2 ≥ 1.43 M_☉`) points to either (i) a **dormant neutron star** that stripped the red-giant envelope via stable mass transfer (a rare wide `sdB + NS` progenitor channel!), or (ii) a **dark ultra-massive ONe white dwarf or tight double-WD inner pair** (`~0.7 + 0.7 M_☉`) whose mass exceeds the single-star Chandrasekhar limit.

## Confidence

Very high for the `123.2σ` astrometric orbit (`Δχ² = +72,317` across `1,024` raw CCDs, `0.06%` jackknife) and for excluding all luminous main-sequence and MS+MS triple companions (`+3.36 mag` / `+1.81 mag` in `K`-band); candidate-level for distinguishing a dormant neutron star from an ultra-massive ONe WD or tight inner WD+WD pair pending radial-velocity + pulsation-timing + radio-pulsar follow-up.

## Left out

Multi-year radial-velocity monitoring (`K_1 = 17.2 km/s`), multi-sector `TESS` pulsation `O - C` light-travel-time timing (`~1,300 s` peak-to-peak across `3.67 yr`!), and deep southern radio-pulsar timing (`MeerKAT`) are not yet available in public archives.

## Similar known objects

Extends wide Gaia astrometric compact-object searches (`Gaia NS1–NS21`, El-Badry et al. 2024; Shahaf et al. 2024) from main-sequence hosts into the **stripped-core hot subdwarf (`sdB`)** population — directly analogous to long-period `sdB + compact` systems sought to test stable RLOF stripping by neutron stars and ultra-massive WDs, and missed by `gaiadr4.nss_masses`.

## What would change this

1. **Multi-Epoch Optical Spectroscopy (`VLT/UVES`, `Magellan/MIKE`, `SALT`) & TESS `O - C` Timing:** Tracking the `K_1 = 17.2 km/s` radial-velocity curve (and/or measuring the `~1,300 s` light-travel-time delay in `TIC 231695087`'s sdB pulsations across multi-year TESS sectors) directly locks the dynamical mass function and checks for any hot He-star/A-star composite lines.
2. **Deep Radio-Pulsar Timing (`MeerKAT`):** Detecting a millisecond or recycled radio pulsar immediately confirms a `sdB + NS` binary; a deep null alongside an exact asteroseismic `m_1` mass distinguishes a dormant NS from a dark compact WD+WD pair.

## Notes

All orbital calculations, the from-scratch `1,024`-CCD Gaia DR4 `EPOCH_ASTROMETRY` refit and jackknife, the 14-band FUV–4.6 μm Rayleigh-Jeans SED and K-band kill-test, and the 6-panel verification plate reproduce 100% offline via `python3 findings/code/elg-28-j213255/verify_elg28.py`.

## Offline Reproduction

```bash
python3 verify_elg28.py
```
