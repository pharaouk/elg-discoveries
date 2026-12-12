# ELG Astronomical Discoveries (`ELG-1` through `ELG-35`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Release Date:** December 12, 2026  
**License:** MIT (verification scripts and derived tables; underlying survey data are public domain / public archive releases)

This repository provides **100% offline-reproducible verification scripts, frozen public archive tables, compressed cutouts, publication plates, and companion documentation** for thirty-five previously unreported astronomical discoveries across live **Gaia DR4** (including raw CCD-level `EPOCH_ASTROMETRY` and `MEAN_SPECTRUM_RVS`), **NASA SPHEREx DR1 (`0.75–5.01 μm`)**, **DESI DR1**, **TESS (`2018–2026`)**, **SDSS DR18**, **AllWISE / 10-year NEOWISE-R**, **CatWISE2020**, **ZTF DR23/DR24**, **DECam Legacy DR10 / DES DR2 / DECaPS DR2**, **Pan-STARRS1**, **SkyMapper DR4**, and all-sky X-ray/radio/UV archives (**eRASS1**, **2RXS**, **4XMM**, **CSC2**, **VLASS**, **NVSS**, **FIRST**, **RACS**, **LoTSS**, **GALEX**).

---

## Wave 1 — Mid-Infrared Stellar & Passive-Elliptical Anomalies (`ELG-1` – `ELG-5`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-10) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-1`](ELG-1_GaiaDR4_1382999264817481088/)** | `Gaia DR4 1382999264817481088` (`WISEA J155337.86+402844.9`) · `238.40762°, +40.47922°` | Co-moving variable warm-MIR M2V dwarf (`d = 171.8 pc`) | `547 K`, `f_IR = 4.59%`, `W3 = 25.5σ`, `W4 = 6.1σ`; **CatWISE2020 `>21σ` PM & NEOWISE `κ = 0.978`**; `ΔW2 = 0.488m` (`8.8×` 22 red controls); live `104`-ch `SPHEREx` (`F(W2)/F(W1) = 0.831`); flat ZTF (`MAD = 0.016m`); UV-dead (`2.61σ`), `v_tan = 55.4 km/s`, `0` DECam galaxies | `python3 ELG-1_GaiaDR4_1382999264817481088/verify_elg1.py` |
| **[`ELG-2`](ELG-2_SDSS_J141627+355511/)** | `SDSS J141627.18+355511.0` (`DESI J214.1133+35.9196`) · `214.11333°, +35.91965°` | Passive warm-MIR elliptical (`z = 0.06701`) | **1 of 2 survivors in `36,252` SDSS DR18 dead ellipticals (`0.0055%`)**; `W2-W3 = +2.85`, `γ_MIR ≈ 46–52%`, `W1-W2 = +0.266`; `2,114 s` `DESI DR1` proves `-9.6σ Hα` & `-8.0σ Hβ` abs, `0` AGN/E+A lines; `110`-ch `SPHEREx` confirms **zero `3.29 μm` PAH**; `NVSS = -0.53σ`, `NUV = 2.73σ` | `python3 ELG-2_SDSS_J141627+355511/verify_elg2.py` |
| **[`ELG-3`](ELG-3_SDSS_J115942+674249/)** | `SDSS J115942.61+674249.7` (`WISEA J115942.61+674249.7`) · `179.92737°, +67.71381°` | Giant passive warm-MIR elliptical (`z = 0.11456`) | **2 of 2 survivors in `36,252` SDSS DR18 dead ellipticals**; `1.1 × 10¹¹ M_☉` (`fracDeV = 1.00, C = 3.02, D_n4000 = 1.98, log sSFR = -12.37`); `W2-W3 = +2.39`, `γ_MIR ≈ 30%`, `W3 = 15.2σ`, `W4 = 6.6σ (8.7σ img)`; `NVSS = 1.08σ`; `116`-ch `SPHEREx` flat (no PAH bump); `9.95`-yr NEOWISE steady (`σ_W1 = 0.0093m`) | `python3 ELG-3_SDSS_J115942+674249/verify_elg3.py` |
| **[`ELG-4`](ELG-4_GaiaDR4_1227155036451758208/)** | `Gaia DR4 1227155036451758208` (`WISEA J141635.61+135935.0`) · `214.14846°, +13.99301°` | Cool-MIR K/M dwarf + correlated optical/IR wave (`d = 105.9 pc`) | `183 K`, `f_IR = 1.76%`, `W3 = 44.9σ`, `W4 = 17.8σ`, **`P_chance = 1 in 10.37M` (`0.5"`)**; `115`-ch `SPHEREx` pure `<5 μm` photosphere; `35%` multi-year ZTF wave (`1,470` pts) correlated with NEOWISE-R (`r = +0.81`); TESS `0.30%` flat (`0` flares); `0` DECam/PS1 galaxies | `python3 ELG-4_GaiaDR4_1227155036451758208/verify_elg4.py` |
| **[`ELG-5`](ELG-5_GaiaDR4_1692783985883621376/)** | `Gaia DR4 1692783985883621376` (`WISEA J120432.28+763304.8`) · `181.13412°, +76.55131°` | `~5-Gyr` steady cool-MIR M1V dwarf (`d = 133.6 pc`) | **`P_rot = 51.34 d` (~5 Gyr)**, `V = -36.7 km/s`, **`0.44%` W1 stability (`σ = 0.0048m`) across `514` NEOWISE-R epochs (`9.42 yr`)**; `180 K`, `f_IR = 1.18%`, `W3 = 24.3σ`, `W4 = 7.1σ`; `111`-ch `SPHEREx` confirms **zero hot dust & zero `3.3 μm` PAH (`-7.0σ`)**; `0` DECam/PS1 galaxies | `python3 ELG-5_GaiaDR4_1692783985883621376/verify_elg5.py` |

---

## Wave 2 — Unindexed Gaia DR4 Dormant Compact-Object Binaries (`ELG-6` – `ELG-9`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-10) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-6`](ELG-6_GaiaDR4_2244790053399892608/)** | `Gaia DR4 2244790053399892608` · `303.36706°, +64.66653°` (`b = +16.2°`, Cepheus) | **Short-period massive NS candidate** (`G4V`, `d = 919.5 pc`) | **`m2 = 1.94 [1.74, 2.15] M_☉` (`f_M = 1.036 M_☉`)**, **`P = 67.45 ± 0.07 d`**, `e = 0.197`, `a0 = 0.357 mas` (`17.1σ`), `tuwe = 1.061`, `gof = 0.92`, `608/647 AL`; **Gaia RVS `err = 4.73 km/s` (`n = 49`) matches predicted `K1 = 37.0 km/s` (`3.74 km/s`)**; bare 2MASS AAA/AllWISE; single-MS `+3.03m`, MS-triple `+0.94m`; `0` OpenAlex/Zenodo/arXiv/SkyDex/X-ray/radio | `python3 ELG-6_GaiaDR4_2244790053399892608/verify_elg6.py` |
| **[`ELG-7`](ELG-7_GaiaDR4_5400670862165771008/)** | `Gaia DR4 5400670862165771008` · `166.82496°, -36.11455°` (`b = +22.2°`, Centaurus) | **Zero-jitter massive NS candidate** (`K1V`, `d = 1,303 pc`) | **`m2 = 1.90 [1.60, 2.26] M_☉` (`f_M = 1.201 M_☉`)**, `P = 422.77 ± 1.70 d`, `e = 0.361`, `a0 = 0.899 mas` (`18.1σ`), `tuwe = 1.010`, `gof = -1.13`, **`jitter = 0.000 mas`**, `720/762 AL`; live `24`-ch `SPHEREx` bare `5,091 K` photosphere; single-MS `+3.50m`, MS-triple `+1.17m` (`1.93×`); `0` OpenAlex/Zenodo/arXiv/SkyDex/X-ray/radio | `python3 ELG-7_GaiaDR4_5400670862165771008/verify_elg7.py` |
| **[`ELG-8`](ELG-8_GaiaDR4_5382685703794320768/)** | `Gaia DR4 5382685703794320768` · `172.74030°, -42.06858°` (`b = +18.4°`, Centaurus) | **Edge-on zero-jitter NS candidate** (`G6V`, `d = 1,538 pc`) | **`m2 = 1.70 [1.48, 1.94] M_☉` (`f_M = 0.957 M_☉`)**, `P = 313.46 ± 1.72 d`, **`e = 0.505`**, **`i = 80.3°`** (`K1 = 35.3 km/s`), `a0 = 0.579 mas` (`16.1σ`), `tuwe = 0.978`, `gof = -1.98`, **`jitter = 0.000 mas`**, `787/856 AL`; single-MS `+2.70m`, MS-triple `+0.66m`; `0` OpenAlex/Zenodo/arXiv/SkyDex/X-ray/radio | `python3 ELG-8_GaiaDR4_5382685703794320768/verify_elg8.py` |
| **[`ELG-9`](ELG-9_GaiaDR4_3715719801411960320/)** | `Gaia DR4 3715719801411960320` · `200.43509°, +3.76885°` (`b = +65.5°`, Virgo) | **High-latitude eccentric NS candidate** (`G5V`, `d = 1,231 pc`) | **`m2 = 1.63 [1.49, 1.79] M_☉` (`f_M = 0.854 M_☉`)**, `P = 1,156.28 ± 10.93 d`, **`e = 0.609`**, `a0 = 1.662 mas` (`22.1σ`), `tuwe = 0.975`, `gof = 0.58`, `403/434 AL`; `358` flat ZTF epochs (`MAD = 0.0188m`); single-MS `+2.67m`, MS-triple `+0.65m`; `0` OpenAlex/Zenodo/arXiv/SkyDex/X-ray/radio | `python3 ELG-9_GaiaDR4_3715719801411960320/verify_elg9.py` |

---

## Wave 3 — Lensless Quasar Twins & Long-Period Eccentric Binaries (`ELG-10` – `ELG-13`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-11) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-10`](ELG-10_DESI_J165842+310400/)** | `DESI J165842.6+310400` · `254.67751°, +31.06672°` (Hercules) | **Lensless `5.52"` `z = 1.595` QSO twin** (`47 kpc` projected) | `z = 1.59551 / 1.59475` (`Δv = 88 km/s`); `0` foreground lens galaxies in DECam DR10; `7,781`-px DESI spectra match (`r_raw = 0.913`, `r_lines = 0.800`, smooth `1.42 -> 2.01` slope); `0` hits across 4 strong-lens catalogs, radio, OpenAlex, Zenodo, arXiv | `python3 ELG-10_DESI_J165842+310400/verify_elg10.py` |
| **[`ELG-11`](ELG-11_TIC198083655_GaiaDR4_1121130435856384512/)** | `TIC 198083655` (`Gaia DR4 1121130435856384512`) · `141.56194°, +73.53978°` (`b = +36.5°`, UMa) | **Ultra-eccentric `e = 0.673` `K4V+K4V` binary** (`d = 608.5 pc`) | **`P = 40.98223 d`**, `e = 0.6734`, `ω = 128.4°`; `3.17 h` periastron primary vs **`10.25 h` (`3.23×` wider!) flat-bottom apastron secondary** at `φ_sec = 0.1996`; locked to `1–3 min` across **7 TESS sectors + 3 ZTF dips** + Gaia RVS (`RV_err = 6.22 km/s`, `46` transits); `0/13` catalog/lit hits | `python3 ELG-11_TIC198083655_GaiaDR4_1121130435856384512/verify_elg11.py` |
| **[`ELG-12`](ELG-12_DESI_J082037+020805/)** | `DESI J082037.6+020805` · `125.15672°, +2.13475°` (Hydra) | **Achromatic lensless `9.11"` `z = 2.884` QSO twin** (`72 kpc` projected) | Single strict achromatic lensless survivor in `1,647,483` DESI-DR1 QSOs (`Δv = 35.1 km/s`); pitch-black DECam gap (`gapSNR = 0.55`); **`F_A/F_B = 2.015`, `R/B = 0.973` (`2.7%` flat over `5,000 Å`)**, `Lyα+NV r = +0.832`, `C IV r = +0.847`, **`Lyα forest r = +0.514`**; `0/15` catalog/lit hits | `python3 ELG-12_DESI_J082037+020805/verify_elg12.py` |
| **[`ELG-13`](ELG-13_GaiaDR4_5008051168444580608/)** | `Gaia DR4 5008051168444580608` · `22.94969°, -41.10045°` (`b = -73.8°`, Phoenix) | **Nearby `242 pc` `P = 30.61 d` `K1V+K1V` twin binary** (`G = 12.77`) | Isolated (`0` neighbors `< 44"`, `RUWE = 1.018`, `W1-W3 = +0.002`); **locked to `7 min` RMS over `8 yr`** across TESS S02 (2018), S69 (2023), S107 (2026) (`P = 30.609250 d`, **`φ_sec = 0.50230`**, `e cos ω = +0.0036`); `RV_err = 0.84 km/s` (`78` transits); `0/13` catalog/lit hits | `python3 ELG-13_GaiaDR4_5008051168444580608/verify_elg13.py` |

---

## Wave 4 — Extreme DESI-DR1 Quasars & Pure-Astrometric Unbound Orphan Hypervelocity Stars (`ELG-14` – `ELG-18`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-11) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-14`](ELG-14_DESI_J021903+121118/)** | `DESI J021903.3+121118` (`VLASS1QLCIR J021903.31+121118.4`) · `34.76376°, +12.18840°` (Aries) | **Dust-reddened `z = 2.0704` CSS radio quasar** (Redrock failure rescue) | `6` UV lines locked (`>34σ`: `Lyα, N V, Si IV, C IV, C III], Mg II`) after Redrock misclassified as `GALAXY z = 1.6524 (zwarn = 4)`; **`19.6 mJy NVSS -> 8.09 mJy VLASS` (`α = -1.16`)**, `β_λ = +1.23`, `W1-W2 = +1.06`, `W2-W3 = +3.85`; `0/10` catalog/lit hits | `python3 ELG-14_DESI_J021903+121118/verify_elg14.py` |
| **[`ELG-15`](ELG-15_GaiaDR4_2925474440614717312/)** | `Gaia DR4 2925474440614717312` · `100.19254°, -23.05979°` (Canis Major) | **Pure-astrometric unbound orphan HVS `G5V`** (`d = 1.704 kpc`) | **`v_GC(RV=0) = 602.0 km/s`** (`575.1 km/s` after `+0.025 mas` ZP); `17.9σ` parallax locked DR3→DR4 (`0.648 -> 0.587 mas`), `PM = 87.2 mas/yr`, `RUWE = 1.026`, `56` vis, `0` neighbors `< 15"`, `0` vari/NSS, inbound non-GC/non-LMC (`r_min_GC = 9.23 kpc`); `0/11` catalog/lit hits | `python3 ELG-15_GaiaDR4_2925474440614717312/verify_elg15.py` |
| **[`ELG-16`](ELG-16_GaiaDR4_2834349940557361152/)** | `Gaia DR4 2834349940557361152` · `339.32085°, +19.88989°` (Pegasus) | **Bright (`G = 14.55`) unbound orphan HVS `F2` SG** (`d = 2.039 kpc`) | **`v_GC(RV=0) = 577.9 km/s`** (`550.7 km/s` after ZP); **`26.8σ` parallax locked to `0.15%` DR3→DR4** (`0.4913 -> 0.4905 mas`); **ZTF steady `0.011 mag` RMS across `2,673` `g+r` epochs**; `0` vari/NSS, inbound non-GC/non-LMC (`r_min_GC = 8.22 kpc`); `0/10` catalog/lit hits | `python3 ELG-16_GaiaDR4_2834349940557361152/verify_elg16.py` |
| **[`ELG-17`](ELG-17_GaiaDR4_6739963161094198528/)** | `Gaia DR4 6739963161094198528` · `295.17112°, -37.26168°` (Corona Australis) | **`710.5 km/s` retrograde orphan HVS `F6` SG** (`d = 3.217 kpc`) | **`v_GC(RV=0) = 710.5 km/s`** (`639.6 km/s` after ZP, `v_tan = 953.4 km/s`); **`0.07σ` DR3→DR4 parallax lock** (`0.3143 -> 0.3109 mas`, `11.5σ`), `RUWE = 0.961`, `GOF = -1.35`, `0` neighbors `< 15"`, `0` vari/NSS, pure retrograde (`v_y = -705 km/s`), `0` disk crossings; `0/13` hits | `python3 ELG-17_GaiaDR4_6739963161094198528/verify_elg17.py` |
| **[`ELG-18`](ELG-18_DESI_J085741+691048/)** | `DESI J085741.3+691048` (`AllWISE J085741.26+691048.5`) · `134.42192°, +69.18014°` (UMa) | **Extreme `z = 1.900` 4-trough `LoBAL` quasar** (Redrock failure rescue) | Four synchronized `~10,000 km/s` outflow troughs (**`BI_CIV = 14,771 km/s` [`99.5%` sat], `BI_SiIV = 14,372`, `BI_AlIII = 7,576`, `BI_MgII = 7,237`**), **`W1-W2 = +1.602`**, `W2-W3 = +3.257`, Gaia zero plx/PM; Redrock failed (`GALAXY z = 1.1120`); `0/9` hits | `python3 ELG-18_DESI_J085741+691048/verify_elg18.py` |

---

## Wave 5 — Gaia DR4 Unbound Hypervelocity Stars & Dark Compact-Remnant Binaries (`ELG-19` – `ELG-22`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-11) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-19`](ELG-19_GaiaDR4_5678992473885604096/)** | `Gaia DR4 5678992473885604096` · `142.81184°, -17.55855°` (Hydra) | **RV-independent unbound HVS `F/G` dwarf** (`d = 1.969 kpc`) | **`v_gal >= 564.6 km/s` across ALL possible RVs** (`+66.2 km/s` above `MWPotential2014` `v_esc = 498.4 km/s`); `13.8σ` DR3→DR4 parallax lock (`0.31σ`), `RUWE = 0.993`, 7.1-yr ZTF `σ_r = 0.0185` (`487` ep), `0` nbs `< 10"`; `0` lit/SkyDex hits | `python3 ELG-19_GaiaDR4_5678992473885604096/verify_elg19.py` |
| **[`ELG-20`](ELG-20_GaiaDR4_6523504127999377024/)** | `Gaia DR4 6523504127999377024` · `359.68768°, -50.69278°` (Phoenix) | **DR4-RV-confirmed unbound halo HVS** (`d = 2.058 kpc`) | **Newly measured Gaia DR4 `RV = +204.3 ± 7.0 km/s`** + `26.6σ` parallax -> **`v_gal = 574.9 km/s` (`+65.1 km/s > v_esc`)**, plunging inbound from `R = 46, Z = -7.7 kpc`, `RUWE = 1.049`, `0` nbs `< 10"`; `0` lit/SkyDex hits | `python3 ELG-20_GaiaDR4_6523504127999377024/verify_elg20.py` |
| **[`ELG-21`](ELG-21_GaiaDR4_2136089207143596160/)** | `Gaia DR4 2136089207143596160` · `293.35286°, +51.59949°` (Cygnus) | **Nearby (`188.7 pc`) M-dwarf + dark `0.484 M_☉` remnant** | **`143.6σ` Gaia DR4 circular (`e = 0.050`) `1,341.5 d` orbit (`gof = -0.044`)**: `0.196 M_☉` metal-poor M-dwarf orbiting an optical & GALEX-UV-dark `0.484 ± 0.011 M_☉` degenerate remnant (`2.47 × M_1`), 7.6-yr ZTF `σ_r = 0.0195` (`1,974` ep); `0` lit/SkyDex hits | `python3 ELG-21_GaiaDR4_2136089207143596160/verify_elg21.py` |
| **[`ELG-22`](ELG-22_GaiaDR4_2106526225689672576/)** | `Gaia DR4 2106526225689672576` · `285.99539°, +45.95913°` (Lyra) | **Eccentric (`e = 0.680`) dark `1.00 M_☉` compact-object binary** | **`63.1σ` Gaia DR4 `1,362.6 d` orbit (`gof = +0.695`)**: `1.03 M_☉` F7V dwarf (`d = 1,012 pc`, `110.4σ` plx) + dark `0.995 ± 0.047 M_☉` ultra-massive WD/CO candidate (`fluxratio = 0`), 7.6-yr ZTF `σ_r = 0.0127` (`2,944` ep), `0` nbs `< 10"`; `0` lit/SkyDex hits | `python3 ELG-22_GaiaDR4_2106526225689672576/verify_elg22.py` |

---

## Wave 6 — Extreme-Eccentricity Halo Subdwarf Compact Remnants & `< 25 pc` `JerkColour` Dark-Companion Batch (`ELG-23` – `ELG-26`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-11) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-23`](ELG-23_GaiaDR4_1300098832567037568/)** | `Gaia DR4 1300098832567037568` · `252.37502°, +24.67728°` (`b = +36.9°`, Hercules) | **`88.6σ` `e = 0.823` ancient halo subdwarf + dark `1.25 M_☉` remnant** (`d = 792.6 pc`) | **`1.75` full DR4 orbits (`P = 1,149.5 ± 5.2 d`, `1,117/1,186 AL`, `flags = 0`, `TUWE = 0.936`)**; `[M/H] = -1.22`, `m_1 = 0.632 M_☉` + dark **`1.249 [1.200, 1.300] M_☉`** (`q = 1.98`, `r_peri = 0.468 AU -> r_apo = 4.83 AU`, `10.3×` swing); **double kill-test (`+2.90m` single-MS; `+0.75m` & `76%` photocenter collapse for MS+MS triple)**; **`34.1 km/s` periastron whip on `2027-05-18`**; `0/19` archive hits | `python3 ELG-23_GaiaDR4_1300098832567037568/verify_elg23.py` |
| **[`ELG-24`](ELG-24_GaiaDR4_1523197786317099008/)** | `Gaia DR4 1523197786317099008` · `197.45721°, +39.22168°` (`b = +77.3°`, Canes Venatici) | **Zero-jitter NGP `e = 0.858` Chandrasekhar-edge `1.34 M_☉` dark remnant** (`d = 578.9 pc`) | **Exact `0.000 mas` jitter (`TUWE = 0.929`, `gof = -0.675`, `754/824 AL`, `flags = 0`)**, `P = 2,628.8 d`, **`e = 0.8583`** (`13.1×` swing, `sep_apo = 14.85 mas`), `[M/H] = -0.91`, `m_1 = 0.576 M_☉` + dark **`1.337 [1.264, 1.417] M_☉`** (`q = 2.32`); **crushing double kill-test (`+3.50m` / `25×` single-MS; `+1.09m` & `92%` photocenter collapse for MS+MS triple)**; `0/19` archive hits | `python3 ELG-24_GaiaDR4_1523197786317099008/verify_elg24.py` |
| **[`ELG-25 & ELG-26`](ELG-25_26_Nearby_25pc_JerkColour_Companions/)** *(batch, `N = 2`)* | `PM J10326-5255` (`5357217647259627648`, `24.71 pc`, Vela) & `SCR J0723-8015` (`5207997014358306816`, `16.32 pc`, Mensa) | **Two `< 25 pc` `JerkColour` M-dwarfs with dark `~50–65 M_Jup` companions** | **`441.1σ` & `456.2σ` Gaia DR4 `JerkColour` (`TUWE = 0.960 / 1.016`)**; both sit on the single-star `M_K(BP-RP)` ridge (`ΔM_K = +0.054m / +0.269m`); independent DR3→DR4 2D PM vectors (`11.3 / 9.7 mas/yr`) lock within **`1.2°` / `0.6°`**; directly imageable **`~50` & `~65 M_Jup`** dark companions at **`0.132"` & `0.294"`**; `0/13` archive hits | `python3 ELG-25_26_Nearby_25pc_JerkColour_Companions/verify_elg25_26.py` |

---

## Wave 7 — Unindexed Lower-Mass-Gap Black Hole Discovery (`ELG-27`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-12) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-27`](ELG-27_GaiaDR4_4757064961993784576/)** | `Gaia DR4 4757064961993784576` (`TIC 149251007`) · `82.51959°, -63.63009°` (`b = -33.1°`, Dorado) | **Unindexed `2.57 M_☉` lower-mass-gap black hole candidate** (`G = 15.06`, `d = 1,630 pc`) | **`m_2 = 2.572 [2.196, 3.021] M_☉` (`q = 2.79`, `fluxratio_upper = 0.0`)** in **`P = 89.640 ± 0.174 d` (`22.5` DR4 orbits, `flags = 0`, `TUWE = 0.989`)**, omitted from Gaia DR4 `bh_two_body_orbit (126)`; **raw `618`-CCD `EPOCH_ASTROMETRY` refit `Δχ² = +359.4` (`F = 87.1`, `red_χ² = 1.032`, #1 blind peak, `70`-tr JK `0.8%`, both 2.6-yr halves, `0/80` blend/mp)**; double kill-test (`+3.14m` 1MS; `+1.19m` & `94.6%` wobble collapse for MS+MS triple); **`4.78σ` Gaia RVS velocity smearing (`11.96 km/s`, `0/150` controls, `0` SB2)**; `31`-ch live `SPHEREx` bare `5,700 K` SED; `27,117` TESS CVZ pts (`0` eclipses); `0/22` archive hits; `~85 km/s` RV swing (`2027-02-18` / `2027-04-04`) | `python3 ELG-27_GaiaDR4_4757064961993784576/verify_elg27.py` |

---

## Wave 8 — `123σ` Hot Subdwarf (`sdB`) + Dark Chandrasekhar Companion & Raw-CCD Heavy Neutron Stars (`ELG-28` – `ELG-31`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-12) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-28`](ELG-28_EC21292-5934_GaiaDR4_6458289756891994240/)** | `EC 21292-5934` (`TIC 231695087` / `Gaia DR4 6458289756891994240`) · `323.23034°, -59.34699°` (`b = -43.3°`, Indus) | **`123.2σ` hot subdwarf `sdB` + IR-dark `≥ 1.43 M_☉` compact remnant** (`d = 900.4 pc`) | **Omitted from Gaia DR4 `nss_masses` (`m_2 = NULL`) & `bh_two_body_orbit`**; `P = 1,339.3 ± 9.0 d` (`3.67 yr`), `e = 0.110`, `a_0 = 2.463 mas` (`123.2σ`), `i = 71.9°`, `f_M = 0.8108 M_☉` -> **`m_2 ≥ 1.431 M_☉` (above Chandrasekhar limit)**; **raw `1,024`-CCD `Δχ² = +72,317`, `0/125` blended, `JK = 0.06%`**; **14-band FUV-to-4.6 μm pure Rayleigh-Jeans blue SED (`G - W1 = -0.79`)** kills single MS (`+3.41m`, `23×` K) & MS+MS triple (`+2.00m`, `6.3×` K); `K_1 = 17.2 km/s` + `~2,104 s` TESS `O-C` LTT; `0/18` hits | `python3 ELG-28_EC21292-5934_GaiaDR4_6458289756891994240/verify_elg28.py` |
| **[`ELG-29`](ELG-29_GaiaDR4_5486406346493956096/)** | `Gaia DR4 5486406346493956096` (`TIC 340138617`) · `113.31938°, -56.91704°` (`b = -17.1°`, Carina) | **Circular `79.9 d` `2.06 M_☉` TOV-limit heavy NS around `778 pc` K-dwarf** | **`25.1` circular DR4 cycles (`P = 79.927 d`, `e = 0.016`, `TUWE = 0.885`, `flags = 0`)**; **`m_2 = 2.061 [1.758, 2.406] M_☉` (`q = 2.91`, `f_M = 1.308 M_☉`)**; **raw `637`-CCD `#1` blind peak (`Δχ² = +266.5`, `red_χ² = 0.904`, `0/80` mp/bl, split halves `+109/+124`)**; crushing double kill-test (**`82.4×` `+4.79m` 1MS; `7.97×` `+2.25m` & `77.3%` collapse triple**); `~76 km/s` RV swing every `40 d` (`2027-02-11` / `2027-03-23`); `0/22` hits | `python3 ELG-29_GaiaDR4_5486406346493956096/verify_elg29.py` |
| **[`ELG-30 & ELG-31`](ELG-30_31_Wide_Heavy_NS_Binaries/)** *(batch, `N = 2`)* | `441882251351598336` (`957 pc`, Perseus) & `6810010431261026432` (`1,717 pc`, `b = -50.2°`, PsA) | **Two wide raw-CCD `~1.87 M_☉` heavy NS bracketing `e = 0.057` vs `e = 0.787`** | **`m_2 = 1.881` (`e = 0.057`, `P = 1,024 d`, `21.4σ`) & `1.860 M_☉` (`e = 0.787`, `P = 2,266 d`, `13.9σ`)**; raw `610`- & `544`-CCD refits (`0` mp/bl, `Δχ² = +568 / +860`, `red_χ² = 0.883 / 1.067`); crushing double kill-tests (`72.4×` & `19.5×` 1MS; `72.8%` & `92.6%` triple collapse); `0/22` hits | `python3 ELG-30_31_Wide_Heavy_NS_Binaries/verify_elg30_31.py` |

---

## Wave 9 — `nss_masses = NULL` Ultra-Massive White Dwarf + Neutron Star & Hot Subdwarf + Neutron Star Binaries (`ELG-32` – `ELG-35`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-12) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-32`](ELG-32_GaiaDR4_6480059498710590208/)** | `Gaia DR4 6480059498710590208` (`TIC 1989759395`) · `316.46787°, -47.30656°` (`b = -42.0°`, Indus) | **Ultra-massive `1.21 M_☉` O–Ne WD + `1.91 M_☉` heavy NS / mass-gap boundary** (`d = 210.2 pc`) | **`M_tot ≈ 3.11 M_☉`** (`m_1 = 1.214 ± 0.237 M_☉` H / `1.152 M_☉` He, `Pwd = 0.9988`, `log g = 9.04`, `0` nbs `< 10"`, omitted from `nss_masses` & DR3 NSS); kicked **`P = 1,672.2 d`, `e = 0.518`** (`9.8σ`, `TUWE = 0.915`, `f_M = 0.730 M_☉`); **`m_2 = 1.905 [1.415, 2.621] M_☉` (`84.8% > 1.40 M_☉`)**; **raw `478`-CCD `Δχ² = +493.3`, `red_χ² = 0.995`, `0/478` outliers, blind `#1 = 1.03×`**; zero MS/triple contamination (`+12.3m`/`+9.6m G`, WISE-undetected); `0/16` hits | `python3 ELG-32_GaiaDR4_6480059498710590208/verify_elg32.py` |
| **[`ELG-33`](ELG-33_GaiaDR4_4480561186576873856/)** | `Gaia DR4 4480561186576873856` (`TIC 1679051920`) · `278.86499°, +10.12148°` (`b = +8.1°`, Ophiuchus) | **Nearby `120.6 pc` (`393 ly`) massive `1.03 M_☉` WD + `1.56 M_☉` NS** (`7.1` kicked orbits) | **Closer than `RX J1856.5-3754` (`123 pc`)!** `m_1 = 1.032 ± 0.106 M_☉` H (`Pwd = 0.9976`, 8-band flat blue PS1+Gaia SED, omitted from `nss_masses` & DR3 NSS); **`P = 245.72 d`, `e = 0.379`, `20.9σ`, `TUWE = 0.926`**, **`m_2 = 1.558 [1.406, 1.723] M_☉` (`84.9% > 1.40 M_☉`, `M_tot ≈ 2.59 M_☉`)**; **raw `981`-CCD `Δχ² = +1,061.8`, `red_χ² = 1.031`, blind `#1 = 0.992×`, split-half `+468/+257`, `JK = 0.37%`**; **`~57 km/s` RV swing `2027-04-24`→`2027-06-29`**; `0/16` hits | `python3 ELG-33_GaiaDR4_4480561186576873856/verify_elg33.py` |
| **[`ELG-34 & ELG-35`](ELG-34_35_Hot_Subdwarf_NS_Binaries/)** *(batch, `N = 2`)* | `4128534564505282816` (`968 pc`, Oph) & `5342704677904582912` (`2,039 pc`, Cen) | **Two `nss_masses = NULL` hot subdwarfs (`sdB/sdO`) + `1.51–1.63 M_☉` neutron stars** | **`59.6σ` (`e = 0.035`, `P = 1,193 d`, `m_2 = 1.511 M_☉`, `85% > 1.4`) & `26.5σ` (`e = 0.105`, `P = 1,207 d`, `m_2 = 1.625 M_☉`, `81% > 1.4`)**; raw `442`- & `879`-CCD refits (`Δχ² = +13,081 / +1,998`, clipped `red_χ² = 0.936 / 1.002`, blind `#1 = 1.00×`); `ELG-34` 13-band `G-W1 = -0.24` (`26.3×` 1MS / `7.1×` triple K) & `ELG-35` live `17`-ch `SPHEREx DR1` (`2.36 -> 0.30 mJy`); `0/16` hits | `python3 ELG-34_35_Hot_Subdwarf_NS_Binaries/verify_elg34_35.py` |

---

## Quickstart: Reproduce Every Number & Figure Offline (< 15 Seconds)

```bash
pip install -r requirements.txt

# Wave 1 — Mid-Infrared Stellar & Passive-Elliptical Anomalies
python3 ELG-1_GaiaDR4_1382999264817481088/verify_elg1.py
python3 ELG-2_SDSS_J141627+355511/verify_elg2.py
python3 ELG-3_SDSS_J115942+674249/verify_elg3.py
python3 ELG-4_GaiaDR4_1227155036451758208/verify_elg4.py
python3 ELG-5_GaiaDR4_1692783985883621376/verify_elg5.py

# Wave 2 — Unindexed Gaia DR4 Dormant Compact-Object Binaries
python3 ELG-6_GaiaDR4_2244790053399892608/verify_elg6.py
python3 ELG-7_GaiaDR4_5400670862165771008/verify_elg7.py
python3 ELG-8_GaiaDR4_5382685703794320768/verify_elg8.py
python3 ELG-9_GaiaDR4_3715719801411960320/verify_elg9.py

# Wave 3 — Lensless Quasar Twins & Long-Period Eccentric Binaries
python3 ELG-10_DESI_J165842+310400/verify_elg10.py
python3 ELG-11_TIC198083655_GaiaDR4_1121130435856384512/verify_elg11.py
python3 ELG-12_DESI_J082037+020805/verify_elg12.py
python3 ELG-13_GaiaDR4_5008051168444580608/verify_elg13.py

# Wave 4 — Extreme DESI-DR1 Quasars & Pure-Astrometric Unbound Orphan HVS
python3 ELG-14_DESI_J021903+121118/verify_elg14.py
python3 ELG-15_GaiaDR4_2925474440614717312/verify_elg15.py
python3 ELG-16_GaiaDR4_2834349940557361152/verify_elg16.py
python3 ELG-17_GaiaDR4_6739963161094198528/verify_elg17.py
python3 ELG-18_DESI_J085741+691048/verify_elg18.py

# Wave 5 — Gaia DR4 Unbound Hypervelocity Stars & Dark Compact-Remnant Binaries
python3 ELG-19_GaiaDR4_5678992473885604096/verify_elg19.py
python3 ELG-20_GaiaDR4_6523504127999377024/verify_elg20.py
python3 ELG-21_GaiaDR4_2136089207143596160/verify_elg21.py
python3 ELG-22_GaiaDR4_2106526225689672576/verify_elg22.py

# Wave 6 — Extreme-Eccentricity Halo Subdwarf Compact Remnants & <25 pc JerkColour Batch
python3 ELG-23_GaiaDR4_1300098832567037568/verify_elg23.py
python3 ELG-24_GaiaDR4_1523197786317099008/verify_elg24.py
python3 ELG-25_26_Nearby_25pc_JerkColour_Companions/verify_elg25_26.py

# Wave 7 — Unindexed Lower-Mass-Gap Black Hole Candidate (Raw 618-CCD Astrometry + 150-Ctrl RVS)
python3 ELG-27_GaiaDR4_4757064961993784576/verify_elg27.py

# Wave 8 — 123-Sigma sdB + Dark Chandrasekhar Companion & Raw-CCD Heavy Neutron Stars
python3 ELG-28_EC21292-5934_GaiaDR4_6458289756891994240/verify_elg28.py
python3 ELG-29_GaiaDR4_5486406346493956096/verify_elg29.py
python3 ELG-30_31_Wide_Heavy_NS_Binaries/verify_elg30_31.py

# Wave 9 — nss_masses=NULL Ultra-Massive WD + Neutron Star & Hot Subdwarf + Neutron Star Binaries
python3 ELG-32_GaiaDR4_6480059498710590208/verify_elg32.py
python3 ELG-33_GaiaDR4_4480561186576873856/verify_elg33.py
python3 ELG-34_35_Hot_Subdwarf_NS_Binaries/verify_elg34_35.py
```

Every script reads only local frozen public-archive CSV/JSON files and compressed cutouts inside its own folder (plus `shared_controls/allwise_red_controls_neowise.csv` for Wave 1), prints a full verification ledger, and regenerates the verification plate under `figures/`.

## Companion Papers & Telescope Follow-Up Proposals

Seven self-contained thematic manuscripts (each in Markdown `.md` and LaTeX `.tex`, indexed in [`paper/README.md`](paper/README.md) with all 32 figures in [`paper/figures/`](paper/figures/)) cover the complete `ELG-1` through `ELG-35` catalog:

- **Paper I (`ELG-1` – `ELG-5`):** [`paper/manuscript.md`](paper/manuscript.md) · [`paper/manuscript.tex`](paper/manuscript.tex) — *Mid-Infrared Stellar and Passive-Elliptical Anomalies*
- **Paper II (`ELG-6` – `ELG-9`, `ELG-21` – `ELG-26`):** [`paper/paper2_compact_object_binaries.md`](paper/paper2_compact_object_binaries.md) · [`paper/paper2_compact_object_binaries.tex`](paper/paper2_compact_object_binaries.tex) — *Ten Gaia DR4 Astrometric Dark-Companion Systems Spanning Substellar Remnants to Massive Neutron Stars*
- **Paper III (`ELG-10`, `ELG-12`, `ELG-14`, `ELG-18`):** [`paper/paper3_desi_extreme_quasars_lensless_twins.md`](paper/paper3_desi_extreme_quasars_lensless_twins.md) · [`paper/paper3_desi_extreme_quasars_lensless_twins.tex`](paper/paper3_desi_extreme_quasars_lensless_twins.tex) — *Wide-Separation Lensless DESI DR1 Quasar Twins and Redrock-Failure Extreme Quasar Rescues*
- **Paper IV (`ELG-11`, `ELG-13`, `ELG-15` – `ELG-17`, `ELG-19`, `ELG-20`):** [`paper/paper4_unbound_hvs_and_eccentric_binaries.md`](paper/paper4_unbound_hvs_and_eccentric_binaries.md) · [`paper/paper4_unbound_hvs_and_eccentric_binaries.tex`](paper/paper4_unbound_hvs_and_eccentric_binaries.tex) — *Five Gaia DR4 Unbound Orphan Hypervelocity Stars and Two Long-Period Detached K-Dwarf Eclipsing Binaries*
- **Paper V (`ELG-27` standalone):** [`paper/paper5_massgap_black_hole_elg27.md`](paper/paper5_massgap_black_hole_elg27.md) · [`paper/paper5_massgap_black_hole_elg27.tex`](paper/paper5_massgap_black_hole_elg27.tex) — *An Unindexed `2.57 M_☉` Lower-Mass-Gap Black Hole Candidate Orbiting a Quiet Field G-Dwarf in Gaia DR4*
- **Paper VI (`ELG-28` – `ELG-31`):** [`paper/paper6_sdb_ns_and_tov_heavy_ns.md`](paper/paper6_sdb_ns_and_tov_heavy_ns.md) · [`paper/paper6_sdb_ns_and_tov_heavy_ns.tex`](paper/paper6_sdb_ns_and_tov_heavy_ns.tex) — *Raw Gaia DR4 Astrometry Uncovers a `123σ` Hot Subdwarf + Dark Chandrasekhar-Limit Companion and Three Heavy Neutron-Star Binaries*
- **Paper VII (`ELG-32` – `ELG-35`):** [`paper/paper7_ultramassive_wd_and_sdb_neutron_stars.md`](paper/paper7_ultramassive_wd_and_sdb_neutron_stars.md) · [`paper/paper7_ultramassive_wd_and_sdb_neutron_stars.tex`](paper/paper7_ultramassive_wd_and_sdb_neutron_stars.tex) — *Mining the `gaiadr4.nss_masses = NULL` Degenerate Blind Spot: Two Ultra-Massive White Dwarf + Neutron Star Binaries and Two Hot Subdwarf + Neutron Star Binaries*
- **Follow-Up Observing Proposals (`ELG-1` – `ELG-35`, JWST MIRI/NIRCam, Keck/VLT/Magellan, SPHERE/Roman, ALMA/NOEMA/VLBA, Chandra/VLA/MeerKAT/FAST):** [`outreach/telescope_followup_proposals.md`](outreach/telescope_followup_proposals.md).

## Citation

If you use these catalogs, verification scripts, or follow-up target lists in your research, please cite:

```bibtex
@misc{elg2026_discoveries,
  author       = {Elghamry, Farouk},
  title        = {The ELG Astronomical Discovery Ledger (ELG-1 through ELG-35): Multi-Archive Gaia DR4, NASA SPHEREx DR1, DESI DR1, TESS, and ZTF Verification Catalog},
  year         = {2026},
  month        = dec,
  howpublished = {GitHub repository and Skydex Astronomical Ledger},
  url          = {https://github.com/pharaouk/elg-discoveries}
}
```

