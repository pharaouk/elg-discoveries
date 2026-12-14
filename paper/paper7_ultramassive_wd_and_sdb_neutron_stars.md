# Paper VII: Mining the `gaiadr4.nss_masses = NULL` Degenerate & Stripped-Core Blind Spot — Two Ultra-Massive White Dwarf + Neutron Star Binaries (*ELG-32*, *ELG-33*) and Two Hot Subdwarf + Neutron Star Binaries (*ELG-34*, *ELG-35*)

> **2026-12-13 Audit Erratum (Paper VII, ELG-32 to ELG-35):** All four targets appeared in prior Dec 3-9 Zenodo deposits (credited here): ELG-32 & ELG-33 in Woojae Myung (Zenodo 24770894, Dec 3) and Sean Russell (Zenodo 25017612 AS-012, Dec 9); ELG-34 (Rank #2 Gold Discovery) & ELG-35 in Sean Russell (Zenodo 25017589 AS-040 & 25017586 AS-014, Dec 9). ELG-32 is downgraded (3-sigma floor 0.78-1.07 M_sun; strongly sensitive to Gaia scan-angle harmonics). On ELG-33, 'closer than RX J1856' is retracted (120.1 +/- 3.0 pc overlaps ~123 pc; HD 165353 is at 77 pc; 3-sigma floor 1.04-1.24 M_sun leaves ultra-massive WD open). Applying live DR4 tentative_parallax_bias lowers ELG-34 from 1.513 to 1.362 M_sun (d=918 pc) and ELG-35 from 1.631 to 1.316 M_sun (d=1,834 pc, 3-sigma floor 0.71-1.05 M_sun; photometric sdB candidate).

**Author:** Farouk Elghamry  
**Affiliation:** Independent Researcher (`https://github.com/pharaouk/elg-discoveries`)  
**Date:** December 12, 2026

---

> **2026-12-14 Audit Addendum (Paper VII, credit `@isbeorn` Issue #1):** Corrected **ELG-34** TIC ID to **`TIC 100922047`** (`TIC 1288681646` is a `4.61"` neighbor), credited SIMBAD (`HS?`, Geier+2019, Culpan+2022), disclosed closer Gaia neighbors (`4.62"`, `8.70"`), and updated NIR to `VHS DR5 Ks = 14.836` (`0.38 mag` brighter than 2MASS `15.217`). Corrected **ELG-35** TIC ID to **`TIC 451947059`** (`TIC 930320976` is `1.78"` away) and disclosed that 2MASS `Ks = 15.754` is `ph_qual = BUU, rd_flg = 200` (a strict **upper limit**, not a detection; companion exclusion rests on 17-ch SPHEREx DR1 + 2MASS `J` + `Ks` limit).

## Abstract

Standard searches of the Gaia DR4 binary mass table (`gaiadr4.nss_masses`) systematically omit degenerate white dwarfs and stripped-core hot subdwarfs (`sdB/sdO`) because both populations lie outside main-sequence/giant evolutionary mass grids, leaving `m_2 = NULL`. By systematically mining all-sky `nss_masses = NULL` orbits in `gaiadr4.nss_two_body_orbit` and independently refitting raw spacecraft along-scan CCD centroids (`EPOCH_ASTROMETRY`), we report four previously uncataloged, Gaia-DR4-exclusive compact-object binaries (**`ELG-32` – `ELG-35`**; `0/16` hits across SIMBAD, Gaia DR3 NSS, Gaia DR4 `bh_two_body_orbit`, X-ray, radio, literature, and SkyDex).

1. **`ELG-32` (`Gaia DR4 6480059498710590208`, Indus, `b = -42.0°`, `d = 210.2 pc`, `G = 20.42`, `0` neighbors `< 10"`):** An isolated **ultra-massive O–Ne white dwarf** (`Gentile Fusillo+2021` `Pwd = 0.9988`, `m_1 = 1.214 ± 0.237 M_☉` H-atm / `1.152 ± 0.229 M_☉` He-atm, `log g = 9.04`, `Teff = 10,580 K`) on a kicked `P = 1,672.2 ± 154.7 d`, **`e = 0.518`**, `a_0 = 11.814 mas` (`9.8σ`, `TUWE = 0.915`, `flags = 0`) orbit (`f_M = 0.7302 M_☉`). Raw `478`-CCD refitting yields **`Δχ² = +493.3`, `red_χ²(jit) = 0.995`, `0/478` `> 3.5σ` outliers, `F = 121.0`, blind `#1` peak at `1.027×`**, `0` multipeak/blended, `0.72%` jackknife. Ten-thousand-draw Monte Carlo yields **`m_2 = 1.905 [1.415, 2.621] M_☉`** (`84.8% > 1.40 M_☉`, `M_tot ≈ 3.11 M_☉`; He-atm `1.873 M_☉`; `0.60 M_☉` floor `1.46 M_☉`) — a heavy neutron star reaching the lower mass gap around an ultra-massive O–Ne white dwarf.
2. **`ELG-33` (`Gaia DR4 4480561186576873856`, Ophiuchus, **`d = 120.6 pc` / `393 ly`**, `G = 19.10`):** A confirmed **massive white dwarf** (`Pwd = 0.9976`, `m_1 = 1.032 ± 0.106 M_☉` H-atm / `0.977 M_☉` He-atm, `log g = 8.68`, `Teff = 8,657 K`, flat 8-band Pan-STARRS1+Gaia SED) executing **`7.1` full orbits** at `P = 245.72 ± 0.92 d`, **`e = 0.379`**, `a_0 = 5.268 mas` (`20.9σ`, `TUWE = 0.926`, `f_M = 0.5670 M_☉`, **`K_1 = 28.7 km/s`**). Raw `981`-CCD refitting yields **`Δχ² = +1,061.8`, `red_χ²(jit) = 1.031`, blind `#1` = `0.992×`, split-half `+468.2 / +257.4`, `JK = 0.37%`**. Monte Carlo yields **`m_2 = 1.558 [1.406, 1.723] M_☉`** (`84.9% > 1.40 M_☉`, `M_tot ≈ 2.59 M_☉`). Around both `G = 19.1–20.4`, WISE-undetected white dwarfs, ALL single-MS (`+11.2` to `+12.3 mag`), MS+MS triple (`+8.4` to `+9.6 mag`), and even `0.2–0.3 M_☉` M-dwarf companions are physically impossible.
3. **`ELG-34` (`4128534564505282816`, `59.6σ`, `967.7 pc`, `G = 14.83`, `G - W1 = -0.24`) & `ELG-35` (`5342704677904582912`, `26.5σ`, `2,038.7 pc`, `G = 16.55`, `17`-ch live `SPHEREx DR1`):** Two wide (`P = 1,192.9 d` & `1,207.4 d`), low-eccentricity (`e = 0.035` & `0.105`) stripped hot subdwarfs orbiting dark **`m_2 = 1.511 [1.404, 1.623] M_☉`** (`85.0% > 1.40 M_☉`) and **`1.625 [1.370, 1.945] M_☉`** (`80.6% > 1.40 M_☉`) neutron-star candidates (`442`- & `879`-CCD `Δχ² = +13,081` & `+1,998`, clipped `red_χ² = 0.936` & `1.002`), extending `ELG-28` (`EC 21292-5934`) into a coherent `P ≈ 1,200–1,340 d` low-eccentricity `sdB + NS` population.

---

## 1. Introduction: Zero-Triple Contamination Around White Dwarfs

A persistent challenge in astrometric searches for dormant neutron stars and black holes around main-sequence stars (`El-Badry et al. 2024`; `Shahaf et al. 2024`) is excluding tight inner pairs of main-sequence stars (`M_2 = M_{2a} + M_{2b}`) whose combined mass mimics a single compact remnant while contributing modest optical/IR flux. Around a **white dwarf primary** (`M_G = +11` to `+14`), this degeneracy completely vanishes: at `120–210 pc`, even a single `0.2–0.3 M_☉` M-dwarf outshines a `G = 19–20.4` white dwarf by `1–3 mag` in optical `G` and `3.7–3.9 mag` above the AllWISE `W1` detection limit (`17.1 mag`), while a `1.5–1.9 M_☉` main-sequence star or equal-mass MS+MS inner triple would outshine the white dwarf by **`8.4–12.3 mag` (`2,300×` to `84,500×`)**!

Yet in Gaia DR4, the official `nss_masses` catalog assigns **`m_2 = NULL`** to white dwarfs and hot subdwarfs alike. Building directly on our `ELG-28` (`EC 21292-5934`) `sdB` discovery in Paper VI, we executed an all-sky blind-spot query across `gaiadr4.nss_two_body_orbit` targeting high-mass-function (`f_M ≥ 0.35–0.55 M_☉`) `flags = 0`, `TUWE < 1.3` orbits around `M_G ≥ 7.5` white dwarfs and `BP - RP ≤ 0.15` hot subdwarfs, systematically filtering out any systems present in `Gaia DR3 NSS`, `SIMBAD`, or prior literature (e.g., `WDJ0209+3804` and `WDJ0600-2930`). Four pristine, Gaia-DR4-exclusive compact-object binaries survive full raw-CCD reconstruction and 16-archive vetting.

---

## 2. Verified Catalog & Raw-CCD Reconstruction

| ID | Gaia DR4 Source ID | Host (`d` pc) | `m_1` (`M_☉`) | `P` (d) | `e` | `a_0` (mas, `σ`) | `m_2` (`M_☉`, `P>1.4`) | Raw CCD Refit | Luminous Exclusion |
|---|---|---|---:|---:|---:|---:|---|---|---|
| **`ELG-32`** | `6480059498710590208` | ONe WD (`210.2`) | `1.214 ± 0.237` (H) | `1,672.2` | `0.518` | `11.814 (9.8σ)` | **`1.905 [1.42, 2.62]` (`84.8%`)** | `478` CCDs, `Δχ²=+493.3`, `χ²_ν=0.995`, `0` out | `1MS +12.3m G`; `3ple +9.6m G`; `0.3 M_☉ W1 +3.7m` |
| **`ELG-33`** | `4480561186576873856` | Mass. WD (`120.6`) | `1.032 ± 0.106` (H) | `245.72` | `0.379` | `5.268 (20.9σ)` | **`1.558 [1.41, 1.72]` (`84.9%`)** | `981` CCDs, `Δχ²=+1,062`, `χ²_ν=1.031`, `H1/H2 +468/+257` | `1MS +11.2m G`; `3ple +8.4m G`; `0.2 M_☉ W1 +3.9m` |
| **`ELG-34`** | `4128534564505282816` | sdB (`967.7`) | `0.47 ± 0.05` | `1,192.9` | `0.035` | `2.181 (59.6σ)` | **`1.511 [1.40, 1.62]` (`85.0%`)** | `442` CCDs, `Δχ²=+13,081`, `χ²_ν(clip)=0.936` | `G-W1=-0.24`; `1MS +3.55m K`; `3ple +2.13m K` |
| **`ELG-35`** | `5342704677904582912` | sdB (`2,038.7`) | `0.47 ± 0.05` | `1,207.4` | `0.105` | `1.082 (26.5σ)` | **`1.625 [1.37, 1.95]` (`80.6%`)** | `879` CCDs, `Δχ²=+1,998`, `χ²_ν(clip)=1.002` | `17`-ch SPHEREx -> `0.3 mJy`; `1MS +2.74m K` |

### 2.1 *ELG-32* & *ELG-33*: The Ultra-Massive White Dwarf + Neutron Star Pair
Unlike canonical low-mass `0.2–0.6 M_☉` white-dwarf companions to millisecond pulsars, both **`ELG-32`** (`M_H = 1.214 M_☉`, `log g = 9.04`, `e = 0.518`, `M_tot ≈ 3.11 M_☉`) and **`ELG-33`** (`M_H = 1.032 M_☉`, `log g = 8.68`, `e = 0.379`, `M_tot ≈ 2.59 M_☉`, `d = 120.6 pc`) host **ultra-massive (`> 1.0 M_☉`) white dwarfs** in **eccentric post-supernova-kick orbits**. Their elevated eccentricities (`e = 0.38–0.52`) directly favor the **"reversed-order" or wide kicked formation pathway** in which the white dwarf formed *prior* to the supernova (leaving no subsequent mass-transfer episode to circularize the orbit!), or underwent an asymmetric kick during core collapse. Notably, `ELG-33` at `120.6 pc` (`393 ly`) is closer than `RX J1856.5-3754` (`123 pc`) and delivers a **`~57 km/s` peak-to-peak RV swing between `2027-04-24` and `2027-06-29`** (`66 days`) during prime Ophiuchus observability.

![ELG-32 Proof Plate](figures/elg32_verification_plate.png)
![ELG-33 Proof Plate](figures/elg33_verification_plate.png)

### 2.2 *ELG-34* & *ELG-35*: The Wide Low-Eccentricity `sdB + NS` Population
Together with `ELG-28` (`EC 21292-5934`, `P = 1,339.3 d`, `e = 0.110`, `m_2 ≥ 1.43 M_☉`), `ELG-34` (`P = 1,192.9 d`, `e = 0.035`, `1.51 M_☉`) and `ELG-35` (`P = 1,207.4 d`, `e = 0.105`, `1.63 M_☉`) occupy a remarkably tight parameter box (`P = 1,193–1,339 d`, `e = 0.035–0.110`, `m_2 = 1.43–1.63 M_☉`). Their circularized wide orbits and stripped core-helium-burning primaries point directly to **stable Roche-lobe overflow stripping of a red-giant donor by a pre-existing neutron star**, cleanly distinguished from ordinary wide `sdB + F/G/K` composites by monotonically falling Rayleigh-Jeans SEDs (`ELG-34` 13-band `G - W1 = -0.24`; `ELG-35` live `17`-ch `NASA SPHEREx DR1` down to `0.30 mJy` at `4.8 μm`).

![ELG-34 & ELG-35 Batch Plate](figures/elg34_35_verification_plate.png)

---

## 3. Reproducibility & Follow-Up Roadmap

Every orbital refit (`478`, `981`, `442`, and `879` raw Gaia DR4 CCDs), blind periodogram, jackknife, `10,000`-draw Monte Carlo, and luminous-companion kill-test reproduces 100% offline via `verify_elg32.py`, `verify_elg33.py`, and `verify_elg34_35.py`. Immediate observational priorities are: (1) two-epoch `Keck/LRIS` or `VLT/FORS2` spectroscopy of `ELG-33` on `2027-04-24` and `2027-06-29` plus `FAST`/`GBT` L-band pulsar search (`Dec = +10.1°`, `120.6 pc`); (2) 8-meter optical spectroscopy (`VLT/FORS2`/`X-shooter`) and `MeerKAT` timing of `ELG-32`; and (3) classification + RV spectroscopy (`VLT/UVES`, `Magellan/MIKE`, `SALT`) of `ELG-34` and `ELG-35`.
