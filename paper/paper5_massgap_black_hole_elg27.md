# Paper V: An Unindexed 2.57 $M_\odot$ Lower-Mass-Gap Black Hole Candidate Orbiting a Quiet Field G-Dwarf in Gaia DR4 (*ELG-27* / Gaia DR4 4757064961993784576)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Date:** December 12, 2026  
**Repository:** [https://github.com/pharaouk/elg-discoveries](https://github.com/pharaouk/elg-discoveries) (`ELG-27_GaiaDR4_4757064961993784576`)

---

## Abstract

We report the discovery and six-way multi-observatory verification of **ELG-27** (`Gaia DR4 4757064961993784576`, `RA = 82.51959°`, `Dec = -63.63009°`, `b = -33.09°`, `d = 1,629.5 ± 39.2 pc`), a previously uncataloged, optically and multi-wavelength dark **`m_2 = 2.572 [2.196, 3.021] M_☉`** lower-mass-gap black hole candidate orbiting a quiet, isolated Sun-like G-dwarf (`G = 15.062`, `Teff = 5,699 ± 30 K`, `log g = 4.09`, `[M/H] = -0.15`, `m_1 = 0.922 [0.873, 0.988] M_☉`, `NON_VARIABLE`, `0` Gaia neighbors `< 5.79"`) in a tight **`P = 89.640 ± 0.174 d`** (`22.5` full Gaia DR4 cycles) Keplerian orbit (`e = 0.2051 ± 0.1034`, `a_0 = 0.2959 ± 0.0227 mas` [`13.06σ`], `i = 135.0° ± 7.8°`, `TUWE = 0.989`, `gof = +0.308`, `jitter = 0.019 mas`, `586/621` good AL observations, `flags = 0`, `fluxratio_upper = 0.0`). Despite sitting cleanly above the `~2.1–2.2 M_☉` neutron-star Tolman–Oppenheimer–Volkoff limit, `ELG-27` was omitted from Gaia DR4's 126-object `bh_two_body_orbit` catalog and has zero prior detections across 22 public archives and literature indices.

To rule out astrometric pipeline artifacts, we independently retrieve Gaia DR4's raw along-scan CCD centroids (`EPOCH_ASTROMETRY`, `80` transits, `618` valid AGIS AL measurements, `0/80` multipeak, `0/80` blended) and refit the orbit from scratch: adding the Keplerian signal collapses the 5-parameter single-star `χ² = 987.65` (`red_χ² = 1.611`) to **`χ² = 628.22` (`Δχ² = +359.43`, `F = 87.11`, `red_χ² = 1.032`)**, recovers **`a_0 = 0.2942 mas`** (`0.07σ` from Gaia DR4), identifies **`P = 89.68 d` as the #1 global blind periodogram peak** over `15–400 d`, remains stable to **`0.78%` (`±0.0023 mas`)** across a 70-transit leave-one-out jackknife, and persists independently in both 2.6-year split halves (`Δχ² = +73.0` and `+37.7`). Even at the conservative 16th-percentile lower mass (`m_2,lo = 2.196 M_☉`), both a single main-sequence companion (`18.1×` total flux, `+3.14 mag`) and an equal-mass `1.10 + 1.10 M_☉` MS+MS inner triple (`3.00×` total flux, `+1.19 mag`, and `94.6%` photocenter collapse) are excluded *a priori*. Independent spectroscopic corroboration comes from **`4.78σ` Gaia DR4 RVS velocity smearing** (`RV = +3.46 ± 11.96 km/s` across `36` transits — exceeded by **`0 / 150` matched single field G-dwarfs**, `0` SB2 flags, `Ca II` triplet confirmed), directly echoing the predicted **`K_1 = 42.3 km/s` (`~85 km/s` peak-to-peak)** orbital reflex swing. Live `31`-channel NASA SPHEREx DR1 (`0.76–4.34 μm`) + `2MASS AAA` + `AllWISE` photometry tracks a bare `5,700 K` photosphere; `27,117` TESS Southern CVZ FFI measurements across Sectors `1, 29, 61, 88` show zero eclipses; and all X-ray (`eRASS1`, `2RXS`, `4XMM`, `CSC2`), radio (`RACS`, `SUMSS`), and UV (`GALEX`) archives yield null detections. Circumpolar from Chile (`Dec = -63.63°`), `ELG-27` can be decisively locked down with just two 15-minute `R ≥ 20,000` spectra separated by `44.8 d` (next periastron `2027-02-18`, opposite phase `2027-04-04`).

---

## 1. Introduction

The mass distribution of stellar-mass compact remnants exhibits a long-standing paucity between the heaviest observed neutron stars (`~2.1–2.2 M_☉`) and the lightest Galactic X-ray-binary black holes (`~5 M_☉`), widely termed the **lower mass gap**. Recent gravitational-wave mergers (`GW190814`, `2.59 M_☉`; `GW230529`, `2.5–4.5 M_☉`) and globular-cluster pulsar timing (`PSR J0514-4002E`, `2.09–2.71 M_☉`) have demonstrated that compact objects inside the `2.2–5 M_☉` gap exist, yet detached field binaries hosting a non-accreting lower-mass-gap black hole around a bright, solar-type star remain extraordinarily rare. While Gaia DR3 revealed the first dormant astrometric black holes (`Gaia BH1`, `BH2`, `BH3`) and 21 neutron-star binaries (`Gaia NS1–NS21`), Gaia DR4's 66-month baseline and raw CCD-level `EPOCH_ASTROMETRY` archive now allow independent, spacecraft-level vetting of short-period (`P < 100 d`) dark compact companions.

Here we present **ELG-27** (`Gaia DR4 4757064961993784576`), an unindexed `P = 89.64 d` lower-mass-gap black hole candidate (`m_2 = 2.572 [2.196, 3.021] M_☉`) verified independently from raw Gaia DR4 CCD astrometry, `150`-control RVS velocity smearing, live NASA SPHEREx DR1 spectrophotometry, TESS CVZ photometry, and 22 public catalogs.

---

## 2. Observational Data & Verified Measurements

| Property | Value | Source / Verification |
|---|---|---|
| **Designation / Gaia DR4 ID** | `ELG-27` (`4757064961993784576`) | `TIC 149251007`, `2MASS J05300465-6337483`, `AllWISE J053004.68-633748.4` |
| **Coordinates (ICRS, J2017.5)** | `RA = 82.51959°`, `Dec = -63.63009°` | Dorado (`l = 273.12°`, `b = -33.09°`), `0` Gaia nbs `< 5.79"` |
| **Parallax & Distance** | `ϖ = 0.6137 ± 0.0148 mas` (`41.6σ`) | `d = 1,629.5 ± 39.2 pc` (`M_G0 = +3.81`, `A_G = 0.194`) |
| **Primary Host Star** | `G = 15.062`, `BP - RP = 0.907` | `Teff = 5,699 ± 30 K`, `log g = 4.09`, `[M/H] = -0.15`, `m_1 = 0.922 [0.873, 0.988] M_☉` |
| **Orbital Period & Cycles** | `P = 89.640 ± 0.174 d` | `22.5` complete Gaia DR4 cycles (`flags = 0`, `586/621` good AL) |
| **Orbit Geometry & Quality** | `e = 0.2051 ± 0.1034`, `i = 135.0° ± 7.8°` | `a_0 = 0.2959 ± 0.0227 mas` (`13.06σ`), `TUWE = 0.989`, `gof = +0.308`, `jit = 0.019 mas` |
| **Dark Companion Mass** | `m_2 = 2.572 [2.196, 3.021] M_☉` (`q = 2.79`) | `fluxratio_upper = 0.0`, `f_M(raw plx) = 1.861 M_☉`, `K_1 = 42.3 km/s` (`~85 km/s` p2p) |
| **Raw `618`-CCD Refit** | `Δχ² = +359.43` (`F = 87.11`, `red_χ² = 1.032`) | `a_0,rec = 0.2942 mas`; #1 blind peak `89.68 d`; 70-tr JK `±0.0023 mas` (`0.78%`); `0/80` blend/mp |
| **Gaia DR4 RVS Smearing** | `RV = +3.46 ± 11.96 km/s` (`36` transits) | **`4.78σ` vs `150` controls** (`0/150 ≥ 11.96`; med `5.27 km/s`), `0` SB2, `Ca II` triplet confirmed |
| **Infrared & Time-Domain** | `31` SPHEREx ch (`0.76–4.34 μm`), `2MASS AAA`, `AllWISE` | Bare `5,700 K` photosphere (`J-K = 0.47`, `W1-W2 = -0.02`); TESS CVZ `27,117` pts (`0` eclipses) |
| **22-Archive Novelty Shield** | **`0 / 22` hits** | Clear across Gaia BH(126), DR3 NSS, X-ray, radio, UV, SIMBAD, OpenAlex, Zenodo, arXiv, SkyDex |

---

## 3. Six-Way Independent Verification

### 3.1 From-Scratch Raw `618`-CCD Gaia DR4 `EPOCH_ASTROMETRY` Refit & Jackknife
Retrieving Gaia DR4's raw along-scan CCD centroids via `DATA_STRUCTURE=DATAMODEL_STANDARD` (`80` transits, `618` valid AGIS AL measurements spanning `5.155 yr`) reveals `0 / 80` multipeak transits and `0 / 80` blended transits. Solving the 5-parameter single-star weighted linear least-squares design matrix (`[sin ψ, cos ψ, f_ϖ, t sin ψ, t cos ψ]`) directly on the raw centroids yields `χ²_5 = 987.65` (`dof = 613`, `red_χ² = 1.611`). Adding the four linear Thiele–Innes orbital basis functions (`[X cos ψ, X sin ψ, Y cos ψ, Y sin ψ]`) at Gaia's `(P = 89.640 d, e = 0.2051, t_peri = +23.62 d)` collapses residuals cleanly to unit variance: **`χ²_9 = 628.22` (`dof = 609`, `red_χ² = 1.032`, `Δχ² = +359.43`, `F = 87.11`)**, recovering **`a_0 = 0.2942 mas`** (`0.07σ` from Gaia's `0.2959 mas`).

Three stability tests rule out scan-law aliasing or outlier transits:
1. **Blind Astrometric Periodogram (`P = 15–400 d`):** Evaluating 1,200 log-spaced trial periods directly on the 618 raw centroids recovers **`P = 89.68 d` (`Δχ² = +351.8` circular; `+359.4` elliptical) as the #1 global peak** — beating the #2 scan alias (`48.4 d`, `Δχ² = +330.3`) by `> 5.4σ`. Crucially, any shorter-period alias would force an even *heavier* (`> 5–7 M_☉`) dark companion.
2. **70-Transit Leave-One-Out Jackknife:** Dropping each active transit in turn restricts `a_0 ∈ [0.2894, 0.3022] mas` (`mean = 0.2942 ± 0.0023 mas`, `0.78%` scatter) and `Δχ² ∈ [336.7, 362.3]`.
3. **Independent Split-Half Persistence:** Partitioning chronologically into two disjoint 2.6-year halves (`309` CCDs each) recovers the orbit cleanly in both: Half 1 (`a_0 = 0.344 mas`, `Δχ² = +73.0`, `red_χ² = 1.034`) and Half 2 (`a_0 = 0.297 mas`, `Δχ² = +37.7`, `red_χ² = 1.032`).

### 3.2 Double Luminous-Companion Kill-Test (Single MS & Equal-Mass MS+MS Triple)
Using the empirical Pecaut & Mamajek (2013) main-sequence mass–luminosity relation at the exact `M_G0 = +3.81` (`d = 1,629.5 pc`) and conservative 16th-percentile lower companion mass (`m_2,lo = 2.196 M_☉`):
- **Single Main-Sequence Companion (`2.20 M_☉`, `M_G ≈ +0.72`):** Injects `17.1×` the primary's optical flux (`18.1×` total system flux = **`+3.14 mag` brighter**) -> decisively excluded.
- **Equal-Mass MS+MS Inner Triple (`1.10 + 1.10 M_☉`, `M_G,pair ≈ +3.05`):** Injects `2.00×` the primary's flux (`3.00×` total system flux = **`+1.19 mag` brighter**) **AND** drags the system photocenter toward the barycenter, collapsing the observable astrometric semi-major axis by **`94.6%`** (`|q/(1+q) - f/(1+f)| / [q/(1+q)] = 0.054`), which would require an unphysical `> 18×` mass scale to reproduce `a_0 = 0.296 mas` -> decisively excluded.

### 3.3 Independent `4.78σ` Gaia DR4 RVS Velocity-Smearing Confirmation
Across `36` Gaia DR4 RVS transits, `ELG-27` exhibits `RV = +3.46 ± 11.96 km/s` with `0` double-lined detections (`EPOCH_PARAMETERS_RVS_DOUBLE`) and a clean single-lined `Ca II` infrared triplet (`850.1, 854.5, 866.5 nm` in the `961`-pixel `MEAN_SPECTRUM_RVS`). Against **`150` matched single Gaia DR4 field G-dwarfs** (`G = 14.95–15.15`, `grvs = 14.35–14.65`, `30–45` transits: median `5.27 ± 1.40 km/s`, `p99 = 10.88`, `max = 11.72`), **`0 / 150` control stars reach `11.96 km/s` (`4.78σ`)**. This excess transit-to-transit velocity scatter directly echoes the orbital reflex semi-amplitude **`K_1 = 42.3 km/s` (`~85 km/s` peak-to-peak)** sampled across 22 cycles.

### 3.4 Multi-Wavelength SED, TESS CVZ & Verification Plate
Live `31`-channel NASA SPHEREx DR1 (`0.76–4.34 μm`), `2MASS AAA`, and `AllWISE` (`W1-W2 = -0.021`) track a bare `5,700 K` single G-dwarf photosphere with zero warm dust or cool companion. `TESS` Southern CVZ FFI extractions (`TIC 149251007`, `44` sectors total; `27,117` points checked across Sectors `1, 29, 61, 88`) rule out short-period eclipsing triples.

![ELG-27 6-Panel Offline Verification Plate](figures/elg27_verification_plate.png)

---

## 4. Discussion & Immediate Spectroscopic Confirmation

Sitting squarely inside the `2.2–5 M_☉` lower mass gap at `P = 89.64 d` (`a_tot ≈ 0.59 AU`, `e = 0.205`) — tighter than `Gaia BH1` (`185.6 d`), `BH2` (`1,277 d`), and `BH3` (`4,253 d`) — `ELG-27` offers a rare field laboratory for common-envelope survival and fallback black-hole formation, while also motivating radio-pulsar timing (`MeerKAT` / `Murriyang`) to test the secondary dark compact-pair (`1.3 + 1.3 M_☉` inner DNS) hypothesis.

Because `ELG-27` is bright (`G = 15.06`), circumpolar from Chile (`Dec = -63.63°`), and sweeps **`~85 km/s` peak-to-peak every `44.8 d`**, **just two 15-minute `R ≥ 20,000` spectra** on `VLT/UVES`, `Magellan/MIKE`, or `SALT` — scheduled around the upcoming periastron (**`2027-02-18`**, MJD `61454.7`) and opposite phase (**`2027-04-04`**, MJD `61499.5`) — will definitively confirm the spectroscopic mass function within a single observing semester. All six verification proofs regenerate in `< 3 seconds` offline via `python3 ELG-27_GaiaDR4_4757064961993784576/verify_elg27.py`.

---

## References
- El-Badry, K., et al. (2023), *MNRAS*, 518, 1057 (*Gaia BH1*).
- El-Badry, K., et al. (2024), *OJAp*, 7, 58 (*Gaia NS1–NS21*).
- Gaia Collaboration, Panuzzo, P., et al. (2024), *A&A*, 686, L2 (*Gaia BH3*).
- Barr, E. D., et al. (2024), *Science*, 383, 275 (*PSR J0514-4002E*).
- Abac, A. G., et al. (2024), *ApJL*, 970, L34 (*GW230529*).
- Pecaut, M. J., & Mamajek, E. E. (2013), *ApJS*, 208, 9.
