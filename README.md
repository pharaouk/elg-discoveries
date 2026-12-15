# ELG Astronomical Discoveries (`ELG-1` through `ELG-61`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Release Date:** December 12, 2026 *(Full 50-Object Audit & Waves 14–21 `ELG-51`–`ELG-61` + MOND Follow-Up Additions: December 13–15, 2026)*  
**License:** MIT (verification scripts and derived tables; underlying survey data are public domain / public archive releases)

This repository provides **100% offline-reproducible verification scripts, frozen public archive tables, compressed cutouts, publication plates, and companion documentation** for the ELG astronomical candidate and follow-up ledger (`ELG-1` through `ELG-61`) across live **Gaia DR4** (including raw CCD-level `EPOCH_ASTROMETRY`, `MEAN_SPECTRUM_RVS`, `grav_lens_component`, and `qso_candidates`), **Nancy Grace Roman Space Telescope (`PID 1020`, 7-band `F062`–`F213` WFI raw science pixels & `L2` dithers)**, **NASA SPHEREx DR1 (`0.75–5.01 μm`)**, **DESI DR1**, **TESS (`2018–2026`)**, **SDSS DR18**, **AllWISE / 10-year NEOWISE-R**, **CatWISE2020**, **ZTF DR23/DR24**, **DECam Legacy DR10 / DES DR2 / DECaPS DR2**, **Pan-STARRS1**, **SkyMapper DR4**, **OGLE-IV EWS**, and all-sky X-ray/radio/UV archives (**eRASS1**, **2RXS**, **4XMM**, **CSC2**, **VLASS**, **NVSS**, **FIRST**, **RACS**, **LoTSS**, **GALEX**).

> **2026-12-13/15 Public Audit & Corrections Ledger (Zero Deletions):** Following independent community follow-ups (**Sahin Torlakcik / Dyson Atlas**, **Tharindu Jayasinghe**, **Ricardo Pinho**, **Varun Mathur** `doi:10.5281/zenodo.25157475`, **Rohan Bhatt**, **Joshua Wolk** PR `#973`, **Hailey Collet** PR `#2`, and **Stefan Berg** `@isbeorn` Issue `#1`) and full primary-source re-audits across Gaia DR4, ESO VLT/FORS2, DESI DR1, VizieR, SIMBAD, MAST PS1 DR2, LoTSS DR2, Zenodo, and Roman `PID 1020` L3/L4 products, all 61 entries are retained with updated statuses:
> - **16 Withdrawn in place (`status: withdrawn`, kept for transparency):** `ELG-2`, `ELG-3`, **`ELG-5`** *(2026-12-14: Legacy DR10 `REX`/`EXP` galaxy blend per `@rpinho`, `1.87″` GALEX UV, `W4` broadening & `3.55″` offset)*, `ELG-6`, `ELG-10`, `ELG-12`, `ELG-14`, `ELG-16`, **`ELG-22`** *(2026-12-14: active Kepler triple `KIC 9392583`, `P_rot = 1.755 d`, flares, `0.63+0.63 M_☉` inner pair fits `a_0`)*, `ELG-26`, `ELG-27`, `ELG-29`, **`ELG-38`** *(blended `C = 2.09/2.67`, no independent QSO proof on B)*, **`ELG-40`** *(100% BP/RP contam on A, star flags on B)*, **`ELG-42`** *(live DESI DR1 `Δv = 1,365.9 ± 84.3 km/s`, `16.21σ` non-lens)*, and **`ELG-44`** *(stray light from `G = 7.12` star `52.0″` away)*.
> - **Prior-Survey / Reclassified Candidates (`status: candidate`):** `ELG-4` *(prior `W3` excess in Mizuki+2024 `J/AJ/167/275` #622 per `@HaileyStorm` PR `#2`; on-star `Group E1` confirmed by `@rpinho`)*, `ELG-17` *(existing ESO VLT/FORS2 target `HVS40`, `RV_bary = -42.1 ± 5.0 km/s`; 6D `v_GC = 570 km/s` on inner-Galaxy `v_esc = 551–603 km/s` boundary, `P(unbound) = 30–63%`)*, `ELG-25`, `ELG-32`, **`ELG-45`** *(both spectra already in DESI DR1, `Δv = 34 ± 34 km/s`)*, and **`ELG-46`–`ELG-50`** *(real Roman `PID 1020` STScI L4 `#1258/#196/#682/#1224/#1136` `z ~ 2–4` dusty galaxies; `0.055″/px` `4×` flux bug fixed 2026-12-14)*.
> - **Revised Surviving Candidates (`status: candidate`):** `ELG-7`, `ELG-8`, `ELG-9`, `ELG-15`, `ELG-18` *(confirmed LoBAL)*, `ELG-19`, `ELG-20`, `ELG-23` *(confirmed orbit; thick disc + `1.10 M_☉` floor)*, `ELG-28`, `ELG-30` & `ELG-31` *(fixed Pecaut & Mamajek `M_G` table 2026-12-14, `MS+MS` kill holds `8.6×`/`5.4×`; `ELG-30` `b = -5°`, AllWISE `dd00`, `SOLARLIKE`)*, `ELG-33`, `ELG-34` & `ELG-35` *(fixed TIC IDs `100922047`/`451947059`, SIMBAD/`VHS Ks`, `ELG-35` 2MASS `Ks` `Qflg = U` upper limit)*, and **`ELG-39`, `ELG-41`, `ELG-43`** *(surviving `grav_lens_combination` candidates; `ELG-41` CatWISE fixed + `r = -0.72` AGN var; `ELG-43` live eROSITA `1eRASS J115804.6-350554` at `3.56″`)*.
> - **Flagship / Independently Confirmed Highlights:** `ELG-1` *(Dyson Atlas `12 μm` & `@rpinho` Group E1 confirmed)*, `ELG-11`, `ELG-13`, **`ELG-21`** *(confirmed by Pinho, Mathur & `@isbeorn`; PS1 `g-r` `T_eff,WD ≲ 6,000–6,500 K`, GALEX gap fixed)*, `ELG-24` *(confirmed halo orbit)*, **`ELG-36` (`Gaia-BH7 B` — audited w/ `@WoshuaJolk` PR `#973` & `@isbeorn` `1 in 948` 2D FAR)**, **`ELG-37` (ancient halo wide triple — `12×12` `r=-0.641` `2σ` floor `1.005 M_☉` & `2.7°` `all_source_astrometry` reflex confirmation)**, **`ELG-51` (`WDS 01155-4734` 6D `3+1` quadruple)**, **`ELG-52` (`Gaia-BHOI-085` / `FY Car` post-AGB BH refutation)**, **`ELG-53` (`TIC 367881745 B` `18,575 AU` wide tertiary)**, **`ELG-54` (`WDJ095721.07+424124.64` `17.5σ` eccentric `Ca II` WD gaseous debris disk)**, **`ELG-55` (`WDJ144819.48+322500.97` `12.2-yr` 3-epoch precessing helium-`DBA` gaseous debris disk)**, **`ELG-56` (`WDJ085921.91+043812.35` `+6.3σ` `2010→2022` gaseous-disk turn-on candidate)**, **`ELG-57` (`WDJ205249.27-032419.53` `97.70-min` detached `0.40 M_☉` He-core WD + `M7–M8`/BD binary synthesis)**, **`ELG-58` (`TIC 359122543` / `Gaia DR3 3956885891574234240` `139 pc` triple-proof `7.096-hr` `M4.5V` + ultra-cool massive WD binary, `+5.57σ` ellipsoidal)**, **`ELG-59`–`ELG-60` (Wave 20 audit-hardened Tier-A raw-`EPOCH_ASTROMETRY` non-retrograde hyper-runaway white dwarfs)**, **`ELG-61` (`OGLE-2016-BLG-0016` / `Gaia DR4 4062279819226739072` `5.73σ` / `4.80σ` daily / `4.17σ` LODO / `4.12σ` `2–7ψ` uncataloged astrometric-microlensing isolated dark compact-object / BH candidate, `θ_E = 3.59 ± 0.63 mas`, `20k` daily perm null `p = 1.5e-4`, `3,5ψ`-cleaned `M_best = 5.0 M_☉`, `2σ ≥ 1.11`, `3σ ≥ 0.65 M_☉`, MS `≥ 0.80 M_☉` killed `≥ 5.2σ` in Gaia `G`)**, and **[`FollowUp_GaiaDR4_MOND_WideBinaries_200pc`](FollowUp_GaiaDR4_MOND_WideBinaries_200pc/)** *(independent `1.9×`-larger `d < 200 pc` Gaia DR4 wide-binary gravity audit on `gaia-mond-wide-binaries`: `N = 2,973` Gold, unbiased Silverman KDE `α_grav = +0.020 ± 0.130`, `-5.51σ / -6.65σ` QUMOND, `-4.15σ / -4.98σ` AQUAL, `-5.55σ` `FLAME`, unclipped `Hwang+22` `+4.44σ` Q / `+3.09σ` A)*.
>
> Every per-object folder `README.md`, `paper/` manuscript (`Paper I`–`Paper XXII`), and corresponding `macrogrants/skydex` page carries dated `2026-12-13` / `2026-12-15` correction logs.

---

## Wave 1 — Mid-Infrared Stellar & Passive-Elliptical Anomalies (`ELG-1` – `ELG-5`)

> **Independent follow-up (2026-12-13):** ELG-4's W3 excess was already cataloged by [Mizuki et al. (2024), AJ 167, 275](https://arxiv.org/abs/2404.03907), VizieR `J/AJ/167/275`, record 622 (exact Gaia EDR3 ID). The 2026 result is a recovery and extension, not the first report of that excess. Quality-filtered ZTF g/r photometry confirms chromatic variability; the later W1/W2 correlation does not demonstrate variability of the inferred cool component. See the [follow-up measurements, methods, and reproducible data](paper/followups/2026-12-13_elg_ir/README.md), including ELG-1 and ELG-5 centroid and thermal checks. The original table below retains the historical headline measurements.

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-10) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-1`](ELG-1_GaiaDR4_1382999264817481088/)** *(Replicated `12 μm`)* | `Gaia DR4 1382999264817481088` (`WISEA J155337.86+402844.9`) · `238.40762°, +40.47922°` | Co-moving variable warm-MIR M2V dwarf (`d = 171.8 pc`) | `547 K`, `f_IR = 4.59%`, `W3 = 25.5σ`, `W4 = 6.1σ`; **CatWISE2020 `>21σ` PM & NEOWISE `κ = 0.978`**; `ΔW2 = 0.488m` (`8.8×` 22 red controls); live `104`-ch `SPHEREx` (`F(W2)/F(W1) = 0.831`); flat ZTF (`MAD = 0.016m`); UV-dead (`2.61σ`), `v_tan = 55.4 km/s`, `0` DECam galaxies | `python3 ELG-1_GaiaDR4_1382999264817481088/verify_elg1.py` |
| **[`ELG-2`](ELG-2_SDSS_J141627+355511/)** **[WITHDRAWN]** | `SDSS J141627.18+355511.0` (`DESI J214.1133+35.9196`) · `214.11333°, +35.91965°` | Passive warm-MIR elliptical (`z = 0.06701`) | **1 of 2 survivors in `36,252` SDSS DR18 dead ellipticals (`0.0055%`)**; `W2-W3 = +2.85`, `γ_MIR ≈ 46–52%`, `W1-W2 = +0.266`; `2,114 s` `DESI DR1` proves `-9.6σ Hα` & `-8.0σ Hβ` abs, `0` AGN/E+A lines; `110`-ch `SPHEREx` confirms **zero `3.29 μm` PAH**; `NVSS = -0.53σ`, `NUV = 2.73σ` | `python3 ELG-2_SDSS_J141627+355511/verify_elg2.py` |
| **[`ELG-3`](ELG-3_SDSS_J115942+674249/)** **[WITHDRAWN]** | `SDSS J115942.61+674249.7` (`WISEA J115942.61+674249.7`) · `179.92737°, +67.71381°` | Giant passive warm-MIR elliptical (`z = 0.11456`) | **2 of 2 survivors in `36,252` SDSS DR18 dead ellipticals**; `1.1 × 10¹¹ M_☉` (`fracDeV = 1.00, C = 3.02, D_n4000 = 1.98, log sSFR = -12.37`); `W2-W3 = +2.39`, `γ_MIR ≈ 30%`, `W3 = 15.2σ`, `W4 = 6.6σ (8.7σ img)`; `NVSS = 1.08σ`; `116`-ch `SPHEREx` flat (no PAH bump); `9.95`-yr NEOWISE steady (`σ_W1 = 0.0093m`) | `python3 ELG-3_SDSS_J115942+674249/verify_elg3.py` |
| **[`ELG-4`](ELG-4_GaiaDR4_1227155036451758208/)** *(Prior W3: Mizuki+24)* | `Gaia DR4 1227155036451758208` (`WISEA J141635.61+135935.0`) · `214.14846°, +13.99301°` | Cool-MIR K/M dwarf + correlated optical/IR wave (`d = 105.9 pc`) | `183 K`, `f_IR = 1.76%`, `W3 = 44.9σ`, `W4 = 17.8σ`, **`P_chance = 1 in 10.37M` (`0.5"`)**; `115`-ch `SPHEREx` pure `<5 μm` photosphere; `35%` multi-year ZTF wave (`1,470` pts) correlated with NEOWISE-R (`r = +0.81`); TESS `0.30%` flat (`0` flares); `0` DECam/PS1 galaxies | `python3 ELG-4_GaiaDR4_1227155036451758208/verify_elg4.py` |
| **[`ELG-5`](ELG-5_GaiaDR4_1692783985883621376/)** **[WITHDRAWN]** | `Gaia DR4 1692783985883621376` (`WISEA J120432.28+763304.8`) · `181.13412°, +76.55131°` | `~5-Gyr` steady cool-MIR M1V dwarf (`d = 133.6 pc`) | **`P_rot = 51.34 d` (~5 Gyr)**, `V = -36.7 km/s`, **`0.44%` W1 stability (`σ = 0.0048m`) across `514` NEOWISE-R epochs (`9.42 yr`)**; `180 K`, `f_IR = 1.18%`, `W3 = 24.3σ`, `W4 = 7.1σ`; `111`-ch `SPHEREx` confirms **zero hot dust & zero `3.3 μm` PAH (`-7.0σ`)**; `0` DECam/PS1 galaxies | `python3 ELG-5_GaiaDR4_1692783985883621376/verify_elg5.py` |

---

## Wave 2 — Unindexed Gaia DR4 Dormant Compact-Object Binaries (`ELG-6` – `ELG-9`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-10) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-6`](ELG-6_GaiaDR4_2244790053399892608/)** **[WITHDRAWN]** | `Gaia DR4 2244790053399892608` · `303.36706°, +64.66653°` (`b = +16.2°`, Cepheus) | **Short-period massive NS candidate** (`G4V`, `d = 919.5 pc`) | **`m2 = 1.94 [1.74, 2.15] M_☉` (`f_M = 1.036 M_☉`)**, **`P = 67.45 ± 0.07 d`**, `e = 0.197`, `a0 = 0.357 mas` (`17.1σ`), `tuwe = 1.061`, `gof = 0.92`, `608/647 AL`; **Gaia RVS `err = 4.73 km/s` (`n = 49`) matches predicted `K1 = 37.0 km/s` (`3.74 km/s`)**; bare 2MASS AAA/AllWISE; single-MS `+3.03m`, MS-triple `+0.94m`; `0` OpenAlex/Zenodo/arXiv/SkyDex/X-ray/radio | `python3 ELG-6_GaiaDR4_2244790053399892608/verify_elg6.py` |
| **[`ELG-7`](ELG-7_GaiaDR4_5400670862165771008/)** *(Survives · Revised)* | `Gaia DR4 5400670862165771008` · `166.82496°, -36.11455°` (`b = +22.2°`, Centaurus) | **Zero-jitter massive NS candidate** (`K1V`, `d = 1,303 pc`) | **`m2 = 1.90 [1.60, 2.26] M_☉` (`f_M = 1.201 M_☉`)**, `P = 422.77 ± 1.70 d`, `e = 0.361`, `a0 = 0.899 mas` (`18.1σ`), `tuwe = 1.010`, `gof = -1.13`, **`jitter = 0.000 mas`**, `720/762 AL`; live `24`-ch `SPHEREx` bare `5,091 K` photosphere; single-MS `+3.50m`, MS-triple `+1.17m` (`1.93×`); `0` OpenAlex/Zenodo/arXiv/SkyDex/X-ray/radio | `python3 ELG-7_GaiaDR4_5400670862165771008/verify_elg7.py` |
| **[`ELG-8`](ELG-8_GaiaDR4_5382685703794320768/)** *(Survives · Revised)* | `Gaia DR4 5382685703794320768` · `172.74030°, -42.06858°` (`b = +18.4°`, Centaurus) | **Edge-on zero-jitter NS candidate** (`G6V`, `d = 1,538 pc`) | **`m2 = 1.70 [1.48, 1.94] M_☉` (`f_M = 0.957 M_☉`)**, `P = 313.46 ± 1.72 d`, **`e = 0.505`**, **`i = 80.3°`** (`K1 = 35.3 km/s`), `a0 = 0.579 mas` (`16.1σ`), `tuwe = 0.978`, `gof = -1.98`, **`jitter = 0.000 mas`**, `787/856 AL`; single-MS `+2.70m`, MS-triple `+0.66m`; `0` OpenAlex/Zenodo/arXiv/SkyDex/X-ray/radio | `python3 ELG-8_GaiaDR4_5382685703794320768/verify_elg8.py` |
| **[`ELG-9`](ELG-9_GaiaDR4_3715719801411960320/)** *(Survives · Revised)* | `Gaia DR4 3715719801411960320` · `200.43509°, +3.76885°` (`b = +65.5°`, Virgo) | **High-latitude eccentric NS candidate** (`G5V`, `d = 1,231 pc`) | **`m2 = 1.63 [1.49, 1.79] M_☉` (`f_M = 0.854 M_☉`)**, `P = 1,156.28 ± 10.93 d`, **`e = 0.609`**, `a0 = 1.662 mas` (`22.1σ`), `tuwe = 0.975`, `gof = 0.58`, `403/434 AL`; `358` flat ZTF epochs (`MAD = 0.0188m`); single-MS `+2.67m`, MS-triple `+0.65m`; `0` OpenAlex/Zenodo/arXiv/SkyDex/X-ray/radio | `python3 ELG-9_GaiaDR4_3715719801411960320/verify_elg9.py` |

---

## Wave 3 — Lensless Quasar Twins & Long-Period Eccentric Binaries (`ELG-10` – `ELG-13`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-11) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-10`](ELG-10_DESI_J165842+310400/)** **[WITHDRAWN]** | `DESI J165842.6+310400` · `254.67751°, +31.06672°` (Hercules) | **Lensless `5.52"` `z = 1.595` QSO twin** (`47 kpc` projected) | `z = 1.59551 / 1.59475` (`Δv = 88 km/s`); `0` foreground lens galaxies in DECam DR10; `7,781`-px DESI spectra match (`r_raw = 0.913`, `r_lines = 0.800`, smooth `1.42 -> 2.01` slope); `0` hits across 4 strong-lens catalogs, radio, OpenAlex, Zenodo, arXiv | `python3 ELG-10_DESI_J165842+310400/verify_elg10.py` |
| **[`ELG-11`](ELG-11_TIC198083655_GaiaDR4_1121130435856384512/)** | `TIC 198083655` (`Gaia DR4 1121130435856384512`) · `141.56194°, +73.53978°` (`b = +36.5°`, UMa) | **Ultra-eccentric `e = 0.673` `K4V+K4V` binary** (`d = 608.5 pc`) | **`P = 40.98223 d`**, `e = 0.6734`, `ω = 128.4°`; `3.17 h` periastron primary vs **`10.25 h` (`3.23×` wider!) flat-bottom apastron secondary** at `φ_sec = 0.1996`; locked to `1–3 min` across **7 TESS sectors + 3 ZTF dips** + Gaia RVS (`RV_err = 6.22 km/s`, `46` transits); `0/13` catalog/lit hits | `python3 ELG-11_TIC198083655_GaiaDR4_1121130435856384512/verify_elg11.py` |
| **[`ELG-12`](ELG-12_DESI_J082037+020805/)** **[WITHDRAWN]** | `DESI J082037.6+020805` · `125.15672°, +2.13475°` (Hydra) | **Achromatic lensless `9.11"` `z = 2.884` QSO twin** (`72 kpc` projected) | Single strict achromatic lensless survivor in `1,647,483` DESI-DR1 QSOs (`Δv = 35.1 km/s`); pitch-black DECam gap (`gapSNR = 0.55`); **`F_A/F_B = 2.015`, `R/B = 0.973` (`2.7%` flat over `5,000 Å`)**, `Lyα+NV r = +0.832`, `C IV r = +0.847`, **`Lyα forest r = +0.514`**; `0/15` catalog/lit hits | `python3 ELG-12_DESI_J082037+020805/verify_elg12.py` |
| **[`ELG-13`](ELG-13_GaiaDR4_5008051168444580608/)** | `Gaia DR4 5008051168444580608` · `22.94969°, -41.10045°` (`b = -73.8°`, Phoenix) | **Nearby `242 pc` `P = 30.61 d` `K1V+K1V` twin binary** (`G = 12.77`) | Isolated (`0` neighbors `< 44"`, `RUWE = 1.018`, `W1-W3 = +0.002`); **locked to `7 min` RMS over `8 yr`** across TESS S02 (2018), S69 (2023), S107 (2026) (`P = 30.609250 d`, **`φ_sec = 0.50230`**, `e cos ω = +0.0036`); `RV_err = 0.84 km/s` (`78` transits); `0/13` catalog/lit hits | `python3 ELG-13_GaiaDR4_5008051168444580608/verify_elg13.py` |

---

## Wave 4 — Extreme DESI-DR1 Quasars & Pure-Astrometric Unbound Orphan Hypervelocity Stars (`ELG-14` – `ELG-18`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-11) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-14`](ELG-14_DESI_J021903+121118/)** **[WITHDRAWN]** | `DESI J021903.3+121118` (`VLASS1QLCIR J021903.31+121118.4`) · `34.76376°, +12.18840°` (Aries) | **Dust-reddened `z = 2.0704` CSS radio quasar** (Redrock failure rescue) | `6` UV lines locked (`>34σ`: `Lyα, N V, Si IV, C IV, C III], Mg II`) after Redrock misclassified as `GALAXY z = 1.6524 (zwarn = 4)`; **`19.6 mJy NVSS -> 8.09 mJy VLASS` (`α = -1.16`)**, `β_λ = +1.23`, `W1-W2 = +1.06`, `W2-W3 = +3.85`; `0/10` catalog/lit hits | `python3 ELG-14_DESI_J021903+121118/verify_elg14.py` |
| **[`ELG-15`](ELG-15_GaiaDR4_2925474440614717312/)** *(Revised `501 km/s`)* | `Gaia DR4 2925474440614717312` · `100.19254°, -23.05979°` (Canis Major) | **Pure-astrometric unbound orphan HVS `G5V`** (`d = 1.704 kpc`) | **`v_GC(RV=0) = 602.0 km/s`** (`575.1 km/s` after `+0.025 mas` ZP); `17.9σ` parallax locked DR3→DR4 (`0.648 -> 0.587 mas`), `PM = 87.2 mas/yr`, `RUWE = 1.026`, `56` vis, `0` neighbors `< 15"`, `0` vari/NSS, inbound non-GC/non-LMC (`r_min_GC = 9.23 kpc`); `0/11` catalog/lit hits | `python3 ELG-15_GaiaDR4_2925474440614717312/verify_elg15.py` |
| **[`ELG-16`](ELG-16_GaiaDR4_2834349940557361152/)** **[WITHDRAWN]** | `Gaia DR4 2834349940557361152` · `339.32085°, +19.88989°` (Pegasus) | **Bright (`G = 14.55`) unbound orphan HVS `F2` SG** (`d = 2.039 kpc`) | **`v_GC(RV=0) = 577.9 km/s`** (`550.7 km/s` after ZP); **`26.8σ` parallax locked to `0.15%` DR3→DR4** (`0.4913 -> 0.4905 mas`); **ZTF steady `0.011 mag` RMS across `2,673` `g+r` epochs**; `0` vari/NSS, inbound non-GC/non-LMC (`r_min_GC = 8.22 kpc`); `0/10` catalog/lit hits | `python3 ELG-16_GaiaDR4_2834349940557361152/verify_elg16.py` |
| **[`ELG-17`](ELG-17_GaiaDR4_6739963161094198528/)** *(ESO `HVS40` · 6D `570 km/s`)* | `Gaia DR4 6739963161094198528` (`ESO HVS40`) · `295.17112°, -37.26168°` (Corona Australis) | **6D borderline-unbound retrograde HVS `F6` SG** (`d = 2.74 kpc` bias-corr) | **ESO VLT/FORS2 `ADP.2025-07-04T11:21:13.601` (`HVS40`, `RV_bary = -42.1 ± 5.0 km/s`)** + DR4 bias → **`v_GC(6D) = 570.0 [515, 635] km/s` vs inner-Galaxy `v_esc(R = 5.2–5.65 kpc) = 551–603 km/s` (`P(unbound) = 30–63%`)**; `2MASS AAA`, `AllWISE 0000`, `RUWE = 0.961` | `python3 ELG-17_GaiaDR4_6739963161094198528/verify_elg17.py` |
| **[`ELG-18`](ELG-18_DESI_J085741+691048/)** *(LoBAL rev.)* | `DESI J085741.3+691048` (`AllWISE J085741.26+691048.5`) · `134.42192°, +69.18014°` (UMa) | **Extreme `z = 1.900` 4-trough `LoBAL` quasar** (Redrock failure rescue) | Four synchronized `~10,000 km/s` outflow troughs (**`BI_CIV = 14,771 km/s` [`99.5%` sat], `BI_SiIV = 14,372`, `BI_AlIII = 7,576`, `BI_MgII = 7,237`**), **`W1-W2 = +1.602`**, `W2-W3 = +3.257`, Gaia zero plx/PM; Redrock failed (`GALAXY z = 1.1120`); `0/9` hits | `python3 ELG-18_DESI_J085741+691048/verify_elg18.py` |

---

## Wave 5 — Gaia DR4 Unbound Hypervelocity Stars & Dark Compact-Remnant Binaries (`ELG-19` – `ELG-22`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-11) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-19`](ELG-19_GaiaDR4_5678992473885604096/)** *(Revised `507 km/s`)* | `Gaia DR4 5678992473885604096` · `142.81184°, -17.55855°` (Hydra) | **RV-independent unbound HVS `F/G` dwarf** (`d = 1.969 kpc`) | **`v_gal >= 564.6 km/s` across ALL possible RVs** (`+66.2 km/s` above `MWPotential2014` `v_esc = 498.4 km/s`); `13.8σ` DR3→DR4 parallax lock (`0.31σ`), `RUWE = 0.993`, 7.1-yr ZTF `σ_r = 0.0185` (`487` ep), `0` nbs `< 10"`; `0` lit/SkyDex hits | `python3 ELG-19_GaiaDR4_5678992473885604096/verify_elg19.py` |
| **[`ELG-20`](ELG-20_GaiaDR4_6523504127999377024/)** *(Revised `508 km/s`)* | `Gaia DR4 6523504127999377024` · `359.68768°, -50.69278°` (Phoenix) | **DR4-RV-confirmed unbound halo HVS** (`d = 2.058 kpc`) | **Newly measured Gaia DR4 `RV = +204.3 ± 7.0 km/s`** + `26.6σ` parallax -> **`v_gal = 574.9 km/s` (`+65.1 km/s > v_esc`)**, plunging inbound from `R = 46, Z = -7.7 kpc`, `RUWE = 1.049`, `0` nbs `< 10"`; `0` lit/SkyDex hits | `python3 ELG-20_GaiaDR4_6523504127999377024/verify_elg20.py` |
| **[`ELG-21`](ELG-21_GaiaDR4_2136089207143596160/)** *(Confirmed)* | `Gaia DR4 2136089207143596160` · `293.35286°, +51.59949°` (Cygnus) | **Nearby (`188.7 pc`) M-dwarf + dark `0.484 M_☉` remnant** | **`143.6σ` Gaia DR4 circular (`e = 0.050`) `1,341.5 d` orbit (`gof = -0.044`)**: `0.196 M_☉` metal-poor M-dwarf orbiting an optical & GALEX-UV-dark `0.484 ± 0.011 M_☉` degenerate remnant (`2.47 × M_1`), 7.6-yr ZTF `σ_r = 0.0195` (`1,974` ep); `0` lit/SkyDex hits | `python3 ELG-21_GaiaDR4_2136089207143596160/verify_elg21.py` |
| **[`ELG-22`](ELG-22_GaiaDR4_2106526225689672576/)** **[WITHDRAWN]** | `Gaia DR4 2106526225689672576` (`KIC 9392583`) · `285.99539°, +45.95913°` (Lyra) | **Withdrawn dark-remnant candidate (active Kepler triple `KIC 9392583`)** | Kepler `P_rot = 1.755 d` (`1,752 ppm`, McQuillan+14, Santos+21), flares (Yang+19, Gao+19), `flBin = 2` (Mathur+23), DR4 `white_dwarf_candidate = False`, `0.63+0.63 M_☉` active inner pair matches `a_0` within `~1.6σ` | `python3 ELG-22_GaiaDR4_2106526225689672576/verify_elg22.py` |

---

## Wave 6 — Extreme-Eccentricity Halo Subdwarf Compact Remnants & `< 25 pc` `JerkColour` Dark-Companion Batch (`ELG-23` – `ELG-26`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-11) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-23`](ELG-23_GaiaDR4_1300098832567037568/)** *(Confirmed · Revised)* | `Gaia DR4 1300098832567037568` · `252.37502°, +24.67728°` (`b = +36.9°`, Hercules) | **`88.6σ` `e = 0.823` ancient halo subdwarf + dark `1.25 M_☉` remnant** (`d = 792.6 pc`) | **`1.75` full DR4 orbits (`P = 1,149.5 ± 5.2 d`, `1,117/1,186 AL`, `flags = 0`, `TUWE = 0.936`)**; `[M/H] = -1.22`, `m_1 = 0.632 M_☉` + dark **`1.249 [1.200, 1.300] M_☉`** (`q = 1.98`, `r_peri = 0.468 AU -> r_apo = 4.83 AU`, `10.3×` swing); **double kill-test (`+2.90m` single-MS; `+0.75m` & `76%` photocenter collapse for MS+MS triple)**; **`34.1 km/s` periastron whip on `2027-05-18`**; `0/19` archive hits | `python3 ELG-23_GaiaDR4_1300098832567037568/verify_elg23.py` |
| **[`ELG-24`](ELG-24_GaiaDR4_1523197786317099008/)** *(Confirmed)* | `Gaia DR4 1523197786317099008` · `197.45721°, +39.22168°` (`b = +77.3°`, Canes Venatici) | **Zero-jitter NGP `e = 0.858` Chandrasekhar-edge `1.34 M_☉` dark remnant** (`d = 578.9 pc`) | **Exact `0.000 mas` jitter (`TUWE = 0.929`, `gof = -0.675`, `754/824 AL`, `flags = 0`)**, `P = 2,628.8 d`, **`e = 0.8583`** (`13.1×` swing, `sep_apo = 14.85 mas`), `[M/H] = -0.91`, `m_1 = 0.576 M_☉` + dark **`1.337 [1.264, 1.417] M_☉`** (`q = 2.32`); **crushing double kill-test (`+3.50m` / `25×` single-MS; `+1.09m` & `92%` photocenter collapse for MS+MS triple)**; `0/19` archive hits | `python3 ELG-24_GaiaDR4_1523197786317099008/verify_elg24.py` |
| **[`ELG-25 & ELG-26`](ELG-25_26_Nearby_25pc_JerkColour_Companions/)** *(ELG-25 Revised; ELG-26 **[WITHDRAWN]**)* *(batch, `N = 2`)* | `PM J10326-5255` (`5357217647259627648`, `24.71 pc`, Vela) & `SCR J0723-8015` (`5207997014358306816`, `16.32 pc`, Mensa) | **Two `< 25 pc` `JerkColour` M-dwarfs with dark `~50–65 M_Jup` companions** | **`441.1σ` & `456.2σ` Gaia DR4 `JerkColour` (`TUWE = 0.960 / 1.016`)**; both sit on the single-star `M_K(BP-RP)` ridge (`ΔM_K = +0.054m / +0.269m`); independent DR3→DR4 2D PM vectors (`11.3 / 9.7 mas/yr`) lock within **`1.2°` / `0.6°`**; directly imageable **`~50` & `~65 M_Jup`** dark companions at **`0.132"` & `0.294"`**; `0/13` archive hits | `python3 ELG-25_26_Nearby_25pc_JerkColour_Companions/verify_elg25_26.py` |

---

## Wave 7 — Unindexed Lower-Mass-Gap Black Hole Discovery (`ELG-27`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-12) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-27`](ELG-27_GaiaDR4_4757064961993784576/)** **[WITHDRAWN]** | `Gaia DR4 4757064961993784576` (`TIC 149251007`) · `82.51959°, -63.63009°` (`b = -33.1°`, Dorado) | **Unindexed `2.57 M_☉` lower-mass-gap black hole candidate** (`G = 15.06`, `d = 1,630 pc`) | **`m_2 = 2.572 [2.196, 3.021] M_☉` (`q = 2.79`, `fluxratio_upper = 0.0`)** in **`P = 89.640 ± 0.174 d` (`22.5` DR4 orbits, `flags = 0`, `TUWE = 0.989`)**, omitted from Gaia DR4 `bh_two_body_orbit (126)`; **raw `618`-CCD `EPOCH_ASTROMETRY` refit `Δχ² = +359.4` (`F = 87.1`, `red_χ² = 1.032`, #1 blind peak, `70`-tr JK `0.8%`, both 2.6-yr halves, `0/80` blend/mp)**; double kill-test (`+3.14m` 1MS; `+1.19m` & `94.6%` wobble collapse for MS+MS triple); **`4.78σ` Gaia RVS velocity smearing (`11.96 km/s`, `0/150` controls, `0` SB2)**; `31`-ch live `SPHEREx` bare `5,700 K` SED; `27,117` TESS CVZ pts (`0` eclipses); `0/22` archive hits; `~85 km/s` RV swing (`2027-02-18` / `2027-04-04`) | `python3 ELG-27_GaiaDR4_4757064961993784576/verify_elg27.py` |

---

## Wave 8 — `123σ` Hot Subdwarf (`sdB`) + Dark Chandrasekhar Companion & Raw-CCD Heavy Neutron Stars (`ELG-28` – `ELG-31`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-12) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-28`](ELG-28_EC21292-5934_GaiaDR4_6458289756891994240/)** *(Revised `1.27 M_☉`)* | `EC 21292-5934` (`TIC 231695087` / `Gaia DR4 6458289756891994240`) · `323.23034°, -59.34699°` (`b = -43.3°`, Indus) | **`123.2σ` hot subdwarf `sdB` + IR-dark `≥ 1.43 M_☉` compact remnant** (`d = 900.4 pc`) | **Omitted from Gaia DR4 `nss_masses` (`m_2 = NULL`) & `bh_two_body_orbit`**; `P = 1,339.3 ± 9.0 d` (`3.67 yr`), `e = 0.110`, `a_0 = 2.463 mas` (`123.2σ`), `i = 71.9°`, `f_M = 0.8108 M_☉` -> **`m_2 ≥ 1.431 M_☉` (above Chandrasekhar limit)**; **raw `1,024`-CCD `Δχ² = +72,317`, `0/125` blended, `JK = 0.06%`**; **14-band FUV-to-4.6 μm pure Rayleigh-Jeans blue SED (`G - W1 = -0.79`)** kills single MS (`+3.41m`, `23×` K) & MS+MS triple (`+2.00m`, `6.3×` K); `K_1 = 17.2 km/s` + `~2,104 s` TESS `O-C` LTT; `0/18` hits | `python3 ELG-28_EC21292-5934_GaiaDR4_6458289756891994240/verify_elg28.py` |
| **[`ELG-29`](ELG-29_GaiaDR4_5486406346493956096/)** **[WITHDRAWN]** | `Gaia DR4 5486406346493956096` (`TIC 340138617`) · `113.31938°, -56.91704°` (`b = -17.1°`, Carina) | **Circular `79.9 d` `2.06 M_☉` TOV-limit heavy NS around `778 pc` K-dwarf** | **`25.1` circular DR4 cycles (`P = 79.927 d`, `e = 0.016`, `TUWE = 0.885`, `flags = 0`)**; **`m_2 = 2.061 [1.758, 2.406] M_☉` (`q = 2.91`, `f_M = 1.308 M_☉`)**; **raw `637`-CCD `#1` blind peak (`Δχ² = +266.5`, `red_χ² = 0.904`, `0/80` mp/bl, split halves `+109/+124`)**; crushing double kill-test (**`82.4×` `+4.79m` 1MS; `7.97×` `+2.25m` & `77.3%` collapse triple**); `~76 km/s` RV swing every `40 d` (`2027-02-11` / `2027-03-23`); `0/22` hits | `python3 ELG-29_GaiaDR4_5486406346493956096/verify_elg29.py` |
| **[`ELG-30 & ELG-31`](ELG-30_31_Wide_Heavy_NS_Binaries/)** *(Revised)* *(batch, `N = 2`)* | `441882251351598336` (`957 pc`, Perseus) & `6810010431261026432` (`1,717 pc`, `b = -50.2°`, PsA) | **Two wide raw-CCD `~1.87 M_☉` heavy NS bracketing `e = 0.057` vs `e = 0.787`** | **`m_2 = 1.881` (`e = 0.057`, `P = 1,024 d`, `21.4σ`) & `1.860 M_☉` (`e = 0.787`, `P = 2,266 d`, `13.9σ`)**; raw `610`- & `544`-CCD refits (`0` mp/bl, `Δχ² = +568 / +860`, `red_χ² = 0.883 / 1.067`); crushing double kill-tests (`72.4×` & `19.5×` 1MS; `72.8%` & `92.6%` triple collapse); `0/22` hits | `python3 ELG-30_31_Wide_Heavy_NS_Binaries/verify_elg30_31.py` |

---

## Wave 9 — `nss_masses = NULL` Ultra-Massive White Dwarf + Neutron Star & Hot Subdwarf + Neutron Star Binaries (`ELG-32` – `ELG-35`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-12) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-32`](ELG-32_GaiaDR4_6480059498710590208/)** *(Downgraded)* | `Gaia DR4 6480059498710590208` (`TIC 1989759395`) · `316.46787°, -47.30656°` (`b = -42.0°`, Indus) | **Ultra-massive `1.21 M_☉` O–Ne WD + `1.91 M_☉` heavy NS / mass-gap boundary** (`d = 210.2 pc`) | **`M_tot ≈ 3.11 M_☉`** (`m_1 = 1.214 ± 0.237 M_☉` H / `1.152 M_☉` He, `Pwd = 0.9988`, `log g = 9.04`, `0` nbs `< 10"`, omitted from `nss_masses` & DR3 NSS); kicked **`P = 1,672.2 d`, `e = 0.518`** (`9.8σ`, `TUWE = 0.915`, `f_M = 0.730 M_☉`); **`m_2 = 1.905 [1.415, 2.621] M_☉` (`84.8% > 1.40 M_☉`)**; **raw `478`-CCD `Δχ² = +493.3`, `red_χ² = 0.995`, `0/478` outliers, blind `#1 = 1.03×`**; zero MS/triple contamination (`+12.3m`/`+9.6m G`, WISE-undetected); `0/16` hits | `python3 ELG-32_GaiaDR4_6480059498710590208/verify_elg32.py` |
| **[`ELG-33`](ELG-33_GaiaDR4_4480561186576873856/)** *(Indep. recovery)* | `Gaia DR4 4480561186576873856` (`TIC 1679051920`) · `278.86499°, +10.12148°` (`b = +8.1°`, Ophiuchus) | **Nearby `120.6 pc` (`393 ly`) massive `1.03 M_☉` WD + `1.56 M_☉` NS** (`7.1` kicked orbits) | **Closer than `RX J1856.5-3754` (`123 pc`)!** `m_1 = 1.032 ± 0.106 M_☉` H (`Pwd = 0.9976`, 8-band flat blue PS1+Gaia SED, omitted from `nss_masses` & DR3 NSS); **`P = 245.72 d`, `e = 0.379`, `20.9σ`, `TUWE = 0.926`**, **`m_2 = 1.558 [1.406, 1.723] M_☉` (`84.9% > 1.40 M_☉`, `M_tot ≈ 2.59 M_☉`)**; **raw `981`-CCD `Δχ² = +1,061.8`, `red_χ² = 1.031`, blind `#1 = 0.992×`, split-half `+468/+257`, `JK = 0.37%`**; **`~57 km/s` RV swing `2027-04-24`→`2027-06-29`**; `0/16` hits | `python3 ELG-33_GaiaDR4_4480561186576873856/verify_elg33.py` |
| **[`ELG-34 & ELG-35`](ELG-34_35_Hot_Subdwarf_NS_Binaries/)** *(Revised `1.36/1.32 M_☉`)* *(batch, `N = 2`)* | `4128534564505282816` (`968 pc`, Oph) & `5342704677904582912` (`2,039 pc`, Cen) | **Two `nss_masses = NULL` hot subdwarfs (`sdB/sdO`) + `1.51–1.63 M_☉` neutron stars** | **`59.6σ` (`e = 0.035`, `P = 1,193 d`, `m_2 = 1.511 M_☉`, `85% > 1.4`) & `26.5σ` (`e = 0.105`, `P = 1,207 d`, `m_2 = 1.625 M_☉`, `81% > 1.4`)**; raw `442`- & `879`-CCD refits (`Δχ² = +13,081 / +1,998`, clipped `red_χ² = 0.936 / 1.002`, blind `#1 = 1.00×`); `ELG-34` 13-band `G-W1 = -0.24` (`26.3×` 1MS / `7.1×` triple K) & `ELG-35` live `17`-ch `SPHEREx DR1` (`2.36 -> 0.30 mJy`); `0/16` hits | `python3 ELG-34_35_Hot_Subdwarf_NS_Binaries/verify_elg34_35.py` |

---

## Wave 10 — First Resolved Wide Hierarchical Triple Around a Confirmed Gaia DR4 Dormant Black Hole (`ELG-36`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-12) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-36`](ELG-36_GaiaDR4_1107730515848486016/)** | `Gaia-BH7 B` (`Gaia DR4 1107730515848486016` / `TIC 705158429`) · `90.62790°, +71.25025°` (`b = +21.8°`, Camelopardalis) | **Wide `11,981 AU` K5–K6V hierarchical tertiary orbiting the confirmed `14.30 M_☉` dormant black hole `Gaia-BH7`** | **Sole bound wide tertiary across all 26 confirmed Gaia DR4 black holes (`5.656″` N = `11,981 AU`, `3.4×` wider than `V404 Cygni`)**; `RUWE = 1.0098`, `1,115` good AL CCDs (`54` vis), DR3→DR4 PM lock onto `Gaia-BH7`'s `92.4th`-%ile Northward PM (**`Δμ = 0.1124 mas/yr`, `χ² = 1.75`, `Δv_tan = 1.13 ± 0.87 < v_esc = 1.54 km/s`**); **`1.0°` (`22,140`-star) empirical `P_chance = 1 in 135,029` PM-only / `1 in 202,544` full / `1 in 7,790` 26-BH global (`0 / 50,000` shifted cones, `0` comoving stars `< 120″`)**; 7-band Gaia+PS1 SED locks `d_phot = 2,420 pc` / joint `2,390 pc` (**`Δχ² = +198.7`, `14.1σ` foreground rejection**); `100k`-trial MC proves **`v_kick < 1.59 km/s` (`90%` CL) / `< 1.87 km/s` (`95%` CL)** (`0% ≥ 3 km/s`); `0` SIMBAD/arXiv/OpenAlex/`nss_resolved_pair`/SkyDex hits | `python3 ELG-36_GaiaDR4_1107730515848486016/verify_elg36.py` |

---

## Wave 11 — Ancient Metal-Poor Galactic Halo Wide Compact-Remnant Triple (`ELG-37`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-12) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-37`](ELG-37_GaiaDR4_1485978179549964288/)** | `Gaia DR4 1485978179549964288` + `1485978183845369856` (`TIC 1000902652` / `1000902653`) · `212.63981°, +39.93710°` (`b = +69.2°`, Boötes / NGP) | **Ancient metal-poor halo (`[M/H] = -1.04`, `250 km/s`) `11,399 AU` wide triple hosting a dark `1.85 M_☉` compact remnant** | **`5.048″` WNW = `11,399 AU` K4V halo tertiary (`RUWE = 0.983`, `1,022` CCDs)** locked to inner `P = 1,765.7 d` (`12.94σ`, `TUWE = 0.941`, `flags = 0`) dark remnant (**DPAC-biased `m_2 = 1.852 [1.391, 2.573] M_☉`, `84.9%` NS / `15.1%` ultra-massive WD**; 1-MS `+3.97m` & MS+MS `+1.26m` / `93.4%` wobble collapse killed); **external DR3→DR4 orbital-reflex proof matches predicted drag to `3.6°` (`0.239` vs `0.272 mas` excess noise) & snaps pair `11.2×` tighter to `Δμ = 0.0813 mas/yr` (`χ² = 0.474`, `p = 0.789`)**; **`3.0°` (`43,845`-star) empirical `P_chance = 1 in 46,152,356` (`0/50,000` shifted cones)**; 10-band SDSS+PS1 SED & `2,224` flat ZTF epochs (`MAD = 0.017–0.020m`); **`v_kick < 0.96 km/s` (`90%` CL) / `< 1.13 km/s` (`95%` CL)** (`0% ≥ 3 km/s`); `0` archive hits | `python3 ELG-37_GaiaDR4_1485978179549964288/verify_elg37.py` |

---

## Wave 12 — Gaia DR4 `grav_lens_combination` Matched-Redshift Quasar Pairs (`ELG-38` – `ELG-45`; 3 Surviving Candidates, 4 Withdrawn, 1 Prior DESI DR1)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Audited Status (2026-12-14) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-38`](ELG-38_GaiaDR4_1144725646149849600/)** **[WITHDRAWN]** | `J094605.4+812320.7` (`Gaia DR4 1144725646149849600` + `1144725641860316160`) · `146.52293°, +81.38909°` | **Withdrawn blended pair (`1.284″`, `C = 2.09/2.67`)** | Both in Gaia DR3 `I/356/qsocand` & DR4 `grav_lens_combination`; Image B absent from `vari_agn`, flagged `star` across 5 DSC sub-classifiers, `0` simultaneous clean epochs (`@isbeorn` Issue `#1`) | `python3 ELG-38_GaiaDR4_1144725646149849600/verify_elg38.py` |
| **[`ELG-39` – `ELG-45`](ELG-39_to_45_GaiaDR4_MatchedZ_Quasar_Pairs/)** *(3 Surviving: `39, 41, 43`; 3 Withdrawn: `40, 42, 44`; 1 Prior DESI: `45`)* | `J2211-2908` (`ELG-39`), `J0004-2628` (`ELG-40`), `J2345-0908` (`ELG-41`), `J0342-0606` (`ELG-42`), `J1158-3505` (`ELG-43`), `J1514-1857` (`ELG-44`), `J1336+0308` (`ELG-45`) | **Gaia DR4 `grav_lens_combination` (`arXiv:2612.05683`) & DR3 `I/356/qsocand` pairs** | **`ELG-39`**, **`ELG-41`** (CatWISE fixed + DR4 `r=-0.72` AGN var), and **`ELG-43`** (**live `1eRASS J115804.6-350554` at `3.56″`** + `0.70/0.82m` var) survive; **`ELG-42`** lens falsified by live DESI DR1 (`Δv = 1,365.9 ± 84.3 km/s`, `16.21σ`); **`ELG-45`** already in DESI DR1 (`Δv = 34 km/s`); **`ELG-44`** `G = 7.12` stray light (`52.0″`); **`ELG-40`** `100%` BP/RP contam + B star flags | `python3 ELG-39_to_45_GaiaDR4_MatchedZ_Quasar_Pairs/verify_elg39_45.py` |

---

## Wave 13 — 7-Band Roman Space Telescope (`PID 1020`, STScI L4 `#1258/#196/#682/#1224/#1136`) Extragalactic Sources (`ELG-46` – `ELG-50`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Audited Status (2026-12-14) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-46` – `ELG-50`](ELG-46_to_50_Roman_PID1020_Extragalactic/)** *(Pixel-scale `0.055″/px` fixed; STScI L4 credited)* *(batch, `N = 5`)* | `L4 #1258` (`ELG-46`), `L4 #196` (`ELG-47`), `L4 #682` (`ELG-48`), `L4 #1224` (`ELG-49`), `L4 #1136` (`ELG-50`) | **Five real 7-band Roman `PID 1020` `z ~ 2–4` dusty extragalactic sources (reclassified & scale-fixed)** | Fixed `0.11″/px → 0.055″/px` (`4×` / `1.505m` flux bug) + empirical sky-aperture SNRs (`r = 0.31″` = `5.64 px`): `F213 = 24.44 (9.4σ), 23.97 (8.7σ), 22.92 (82.8σ), 23.97 (23.9σ), 23.69 (18.3σ)`; STScI Dec 8 L4 Kron `F213 = 23.94, 22.97, 22.63, 23.44, 23.57`; `ELG-47` `z ~ 9.8` & `ELG-49` `F087`/`0.4″` merger claims retracted; `DES`/`eRASS1-DE`/`VHS` footprint errors corrected | `python3 ELG-46_to_50_Roman_PID1020_Extragalactic/verify_elg46_50.py` |

---

## Wave 14 — Upgrading `WDS 01155-4734` into a 6D-Bound `3+1` Hierarchical Quadruple With Doubly-Confirmed Coplanar Inner Triple (`ELG-51`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-13) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-51`](ELG-51_WDS01155-4734_GaiaDR4_4932280626718920704/)** | `WDS 01155-4734` (`TYC 8036-482-1` / `Gaia DR4 4932280626718920704` + `4932280557999444224`) · `18.88333°, -47.56515°` (`b = -69.0°`, Sculptor/Phoenix) | **6D-bound `3+1` hierarchical quadruple (`29.43" = 4,749 AU`, `d = 161.4 pc`) upgrading a 1998 visual double** | **1 of only 51 `strict_sample = True` triples in Gaia DR4 doubly confirmed by BOTH `OrbitalAlternativeMultiple` (`70.53 / 615.15 d`, `8.72:1`, `sig = 80.1`, `flags = 0`, `hill = 1.133`) AND 48-RV `SB1SB1` (`K_1 = 18.62`, `K_2 = 7.70 km/s`, `gof = -0.291`)**; epoch mean-longitude phase locks (`Δλ = -179.5°, +177.3°`) break the `180°` node flip directly by spectroscopy, proving **`i_mut = 2.61°`** (`ESA P(<20°) = 99.90%`, excluding `148.8°`); `a_0/a_1 = 0.935 & 0.939` matches ESA `flag = 'A'` masses `(0.87+0.45)+0.45+0.66 = 2.43 M_☉`; **DR4 snaps DR3's `5.79σ` parallax offset (`RUWE_DR3 = 7.03`) `42.5×` tighter to `1.11σ`**, with `ΔRV = 0.11 ± 0.97 km/s` (`0.11σ`), `Δv_tan = 0.499 < v_esc = 0.953 km/s`, **`3.0°` (`9,124`-star) `P_chance = 1 in 317M` (5D) / `0/50,000` shifted cones**, `Y_MA01 = 1.008`, 2,000-orbit true-phase N-body stable; `0` MSC / El-Badry+2021 / `nss_resolved_pair` / `nss_multiplicity` / Paliwal / Zenodo / SkyDex hits | `python3 ELG-51_WDS01155-4734_GaiaDR4_4932280626718920704/verify_elg51.py` |

---

## Wave 15 — Forensic Refutation of Unrefuted Gaia DR4 Black-Hole Candidate `Gaia-BHOI-085` (`FY Car`) & Face-On Dusty Post-AGB Candidate `Gaia-BHOI-072` (`IRAS 17339-2821`) (`ELG-52`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-13) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-52`](ELG-52_GaiaBHOI085_072_PostAGB_Impostors/)** *(Refutation + Candidate · `N = 2` + `126`-row audit)* | `Gaia-BHOI-085` (`FY Car` / `IRAS 10486-6216` / `AKARI 0.82"`, `5241913370370766848`, `162.64457°, -62.53812°`) & `Gaia-BHOI-072` (`IRAS 17339-2821` / `AKARI 0.96"`, `4060423843624457728`, `264.28019°, -28.38981°`) | **Refutation of unrefuted DR4 `conf=2` BH `Gaia-BHOI-085` (`FY Car`) via parallax-independent RVS + conjunction RVb dimming & face-on dusty post-AGB candidate `Gaia-BHOI-072`** | **Complete `126/126` `gaiadr4.bh_two_body_orbit` audit** (verifying `118/119` rows already apply `tentative_parallax_bias` and `26/26` `conf=1` BHs are quiet/dust-free): **`Gaia-BHOI-085`** (listed `8.32 M_☉`, `refute=NULL`, `LPV=False`) is VSX `RVB` **`FY Car`** / **`IRAS 10486-6216`** / unsaturated **`AKARI 0.82"` (`1.68/1.48 Jy`)** (`prob_rv=97.6%`, `L_tot=2,645 L_☉`, `L_IR/L_*=1.04`); combining post-AGB `M_1=0.60±0.08 M_☉` with An et al.'s (`arXiv:2612.09953`) parallax-independent `f_RV/sin³i=0.840 M_☉` yields **`M_2,RV=1.59 [1.20, 2.07] M_☉` (`P>3=0.63%`)**, while visit-grouped (`N=54`) RVb dimming (`ΔG=0.471m`, `p=2.21e-6`) locks to orbital conjunction (`u_min=258.8°`, `r(sin u)=-0.518`) and `a_0=0.535` vs `a_1,RV=0.333 mas` (`+0.202 mas/+1.14 AU` excess) explains `K_RV/K_pred=0.62` via circumbinary-disk VIM/residual bias; **`Gaia-BHOI-072`** (`IRAS 17339-2821` / `AKARI 0.96"` `3.42 Jy`, `prob_rv=69.1%`, `L_tot=4,337 L_☉`, `L_IR/L_*=1.02`, face-on `i=23.5°` null RVb `p=0.623`) confirms disk viewing-angle physics with borderline `M_2,astro=3.03 [2.33, 4.02] M_☉` awaiting RVs | `python3 ELG-52_GaiaBHOI085_072_PostAGB_Impostors/verify_elg52.py` |

---

## Wave 16 — Uncataloged `18,575 AU` Wide Hierarchical Tertiary Around Known Gaia DR4 Dark-Companion Giant `TIC 367881745` (`ELG-53`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-14) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-53`](ELG-53_TIC367881745B_GaiaDR4_4299153381592403712/)** *(Wide tertiary · known host)* | `TIC 367881745 B` (`Gaia DR4 4299153381592403712` / `PSO J301.4465+08.9189`) · `301.44645°, +8.91888°` (`b = -12.1°`, Aquila) | **5D comoving `18,575 AU` (`0.090 pc`) F9V–G0V wide tertiary candidate to known `~2.2–2.4 M_☉` dark-companion giant `TIC 367881745`** | **`7.173″` NNE = `18,575 AU` at `d = 2,589 ± 77 pc` (`Δϖ = 0.47σ`, `RUWE = 0.990`)**; DR4 orbit removes Host A's `1.012 mas/yr` DR3 reflex drag (`114.6×` snap to **`ΔPM_DR4 = 0.0092 mas/yr`, `χ²_PM = 0.056`, `Δv_tan = 0.11 < v_esc = 0.66 km/s`**); **non-post-hoc `0.5°` (`7,077`-star) `P_1 = 2.37×10⁻⁶` (`1.94×10⁻⁴` after `×82` trials) at projected `v_esc = 0.0541 mas/yr` & `8.10×10⁻⁶` (`6.64×10⁻⁴` after `×82` trials) in `0.10 mas/yr` `2σ` box (`0` cluster)**; clean **PS1 DR2 PSF** (`g=16.958, r=16.506, i=16.347`, disclosing `5.58″` NE fg star `4299153381592404352` contaminating Comp B Gaia XP) confirms coeval `~1.05–1.12 M_☉` F9V–G0V (`~5–8 Gyr`, favoring `M_1 ≈ 1.15–1.25`, `12×12` cov MC `M_2 = 2.21–2.29 [1.89, 2.69] M_☉`; `2.40` at ESA `1.403`); true joint linear-prior fit (`75` clipped AL + `1.432×` 33 RVs + Comp B) refines `P = 1,880 d` (`1,840–1,940 d`, `γ = +40.2 ± 0.8 km/s`, `a_0/a_1 = 0.999`, `RV_2028 ≈ 41.7 km/s`; `76` AL gives `1,800 d`); raw `GALEX NUV > 21.40 AB` (`r=6″`) + `L_1 = 36.9 L_☉` rules out 1-MS & MS+MS while zero-kick `ONe WD+K` & `DWD` survive alongside low-kick heavy NS/BH (`v_kick < 1.5–2.5 km/s` for `a_init = 3–12 kAU`, `< 0.68 km/s` in-situ circular); `0` hits across all 6 Gaia DR4 mult tables, EB21, OpenAlex, Zenodo, arXiv, SkyDex (host credited to ESA, Srivastava, Shahaf+, Bhatt 2026); awaiting Comp B RV (`+39–41 km/s`) for 6D lock | `python3 -I ELG-53_TIC367881745B_GaiaDR4_4299153381592403712/verify_elg53.py` |

---

## Wave 17 — Uncataloged `17.5σ` Eccentric `Ca II` Gaseous Planetary-Debris Disk Around a Hot DA White Dwarf in DESI DR1 (`ELG-54`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-14) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-54`](ELG-54_WDJ095721+424124_Gaia807939359048085888/)** *(Gaseous debris disk · known DA host)* | `WDJ095721.07+424124.64` (`Gaia DR3 807939359048085888` / `DESI 39633126514756589`) · `149.33779°, +42.69015°` (`b = +51.6°`) | **Eccentric, optically thick `Ca II` gaseous planetary-debris disk around a `21,029 K` DA white dwarf (`d = 555 pc`)** | **Independent two-night raw DESI DR1 `cframe` `Ca II 8500/8544/8664 Å` detection (`Δt = 11.96 d`)**: Night 1 (`1,077 s`: `+6.20/+11.71/+7.21σ`, `15.08σ` quad), Night 2 (`184 s`: `+5.09/+6.38/+4.82σ`, `9.48σ` quad), **IVAR coadd `17.51σ` quad (`17.01σ` eq; EWs `17.9/24.6/21.9 Å`)**; **optically thick flux ratio `0.736:1.000:0.856`** eliminates dM chromosphere (`0.11:1:0.56`); pure DA Balmer abs (`Hβ -11.51σ`, `Hα -4.73σ`), flat He I/II, blue SDSS `ugriz`, `12 d` stationary (`Δv = +15 km/s`, `χ²_red = 0.903`), `7.57 yr` flat ZTF (`1,457` ep, `0` dips); adjacent slit (`4393 SKY -1.55σ`, `4395 TGT -12.91σ`) & `25` clean petal-8 `SKY` fibers null; **eccentric profile (`+130 km/s` sharp red horn, `-190 km/s` blue peak, `e_est ~ 0.19`)** inside `R_Roche = 1.18 R_☉` predicts `2027–2028` apsidal precession; secondary tentative B-band `Fe II 5170 / Mg I 5169 Å` blend (`+4.59σ`, `N1 +4.30σ`, `N2 +1.84σ`; `Ca II K` undetected `N2 = -0.56σ`); **mid-IR dust excess strictly unconstrained** (blended by `7.06″` NW `G = 15.95` star `807939565206515968`, `fracflux_w1 = 10.87`, `fracflux_w2 = 9.71`); plain DA host credited to GF21 & Swan+2026 (`arXiv:2609.04314`, `Conf = 1.000`, gas missed); `0` prior gas-disk hits | `python3 -I ELG-54_WDJ095721+424124_Gaia807939359048085888/verify_elg54.py` |

---

## Wave 18 — 100% DESI DR1 White Dwarf Sweep (`97,977` Spectra): Precessing Helium-`DBA` Gas Disk, `2010→2022` Turn-On Disk Candidate & `97.70-min` He-Core WD Binary (`ELG-55` – `ELG-57`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-14) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-55`](ELG-55_WDJ144819+322500_Gaia1283510882895711872/)** *(Helium-DBA precessing gas disk)* | `WDJ144819.48+322500.97` (`Gaia DR3 1283510882895711872` / `DESI 39632931110519992`) · `222.08122°, +32.41685°` | **12.2-yr, 3-epoch precessing `Ca II` gaseous debris disk around a rare helium-`DBA` WD (`19,802 K, 431 pc`)** | **One of `< 10` known `DB/DBA/DBZ` `Ca II` gas disks** (SDSS BOSS misclassified as `QSO z = 2.5238`; Swan+2026 plain `DBA` `Conf=0.833`, `log g=8.316`, `M ≈ 0.785 M_☉`); **3 epochs across 2 telescopes (`12.22 yr`)**: 2010 SDSS (`+5.34σ`; clean `and_mask=0` `8544 Å = +7.13σ`), 2021 DESI bright (`+7.50σ`), 2022 DESI dark (`+8.84σ`, optically thick `0.82:1.00:1.15`) → **`12.59σ` comb EW (`13.61σ` clean quad)**; **`+3.62σ` morphological precession** (2010 central peak → 2021–22 double-horned ring, total EW steady `+0.70σ`); all 8 `He I` lines (`-16.4σ` to `-3.1σ`) + trace `Hα` (`-5.8σ`); `0/34` SKY `>3σ`, `2,253` flat ZTF epochs (`0` dips); **WISE dust non-detection (`W1 = -0.16 nMgy, -0.3σ`)** & null `Ca II K` disclosed upfront | `python3 -I ELG-55_WDJ144819+322500_Gaia1283510882895711872/verify_elg55.py` |
| **[`ELG-56`](ELG-56_WDJ085921+043812_Gaia578709631539357440/)** *(Archival `2010→2022` turn-on candidate)* | `WDJ085921.91+043812.35` (`Gaia DR3 578709631539357440` / `TIC 800046362`) · `134.84120°, +4.63678°` | **`2010→2022` turn-on candidate for an eccentric `Ca II` gaseous debris disk (`263 pc DA` WD, `NEXP=1`)** | **2010 SDSS BOSS (`NEXP=8, 3,603 s`) flat (`-0.73σ`) → 2022 DESI (`NEXP=1, 1,220 s`) broad `~700 km/s` optically thick (`0.90:1.00:0.77`) `Ca II` emergence (`+9.27σ`; blue wing `+4.97σ`, sharp red horn `+8.99σ`)** → **`ΔEW_full = +13.67 ± 2.16 Å (+6.32σ)`, `ΔEW_horn = +6.46σ`**; `0/7` Petal-3 SKY `>3σ`, flat TESS S72 (`13,854 pts, FAP=0.996`); **3 caveats disclosed upfront**: `NEXP=1` awaiting confirmation spectrum, real **`+3.69σ` `Hα` core fill-in (`0.588→0.706` while `Hβ/Hγ` stayed identical)**, and **`3.32″` NNE `REX` galaxy (`W2 = 4.97 > WD 3.05 nMgy`)** blending WISE | `python3 -I ELG-56_WDJ085921+043812_Gaia578709631539357440/verify_elg56.py` |
| **[`ELG-57`](ELG-57_WDJ205249-032419_Gaia6914922055508553984/)** *(Reclassification & synthesis · `known_host`)* | `WDJ205249.27-032419.53` (`Gaia DR3 6914922055508553984` / `TIC 1997276088`) · `313.20532°, -3.40548°` | **Reclassification of VSX `DSCT` as a `97.70-min` detached `0.40 M_☉` He-core WD + `M7–M8`/BD PCEB** | Uniting VSX/Chen+20 (`DSCT`), Swan+26 (`WD+MS, 21,395 K, log g=7.470, 319 pc, 0.40 M_☉`), & TESS SPOC: **`736-d` TESS S55+S81 locks `P = 97.7034 min` (`A_1=10.46%`)**, `81,111` `20s` cadences rule out eclipses (`-1.18σ`, `i ≲ 78°`); **barycentric phase lock places DESI at `φ = 0.8755` (`+0.705 K_2`)**, matching `+191.8 ± 7.6 km/s` narrow `Hα` (`+12.7σ`) & `Ca II` (`+7.1/+12.6/+8.4σ`, `8675` CR masked) with WD `Hβ/Hγ` anti-phase (`-60/-90 km/s`); `1,138` ZTF epochs confirm `4.2×` chromatic reflection (`0.060→0.144→0.255 m`); clean WISE (`W1=+32.1σ`) gives `M_z=+11.55, M_W1=+9.35, M_W2=+9.17` (`M7–M8`/BD boundary, detached `R_L2=0.141 R_☉`) | `python3 -I ELG-57_WDJ205249-032419_Gaia6914922055508553984/verify_elg57.py` |

---

## Wave 19 — `4.00M`-Star (`8.88M`-Exposure) DESI DR1 Compact-Object Sweep: Nearby Triple-Proof `7.096-hr` `M4.5V` + Ultra-Cool Massive White Dwarf Binary (`ELG-58`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-14) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-58`](ELG-58_TIC359122543_Gaia3956885891574234240/)** *(Triple-proof PCEB)* | `Gaia DR3 3956885891574234240` (`TIC 359122543` / `2MASS 12582818+2402385` / `DESI 39628351622613525`) · `194.61737°, +24.04399°` (`b = +86.5°`) | **Nearby (`139.1 pc`), triple-proof `7.096-hr` detached `M4.5V` + ultra-cool massive WD PCEB** | **Clean single-MS `M4.5V` (`M_G=+12.01, M_Ks=+7.970`, `0.00m` excess, `M_1=0.182 M_☉, R_1=0.213 R_☉`, `RUWE=1.030`, `0` Gaia stars `<10″`)**; **5 DESI nights/fibers (`ΔRV=443.0 km/s`) + `1,689` ZTF DR23 (`FAP=3.98e-10`) lock `P=7.096284 hr`, `K_1=233.12 ± 2.82 km/s`, `RMS=2.50 km/s`** (`2P +158`, `f+1 +367`, `f-1 +16k`, `P/2 +27k` crushed); **raw `cframe` `Na I` (`+446 km/s`) & `Hα` (`+444 km/s`) pure `SB1` (`sb2 Δχ²=0.0`)** + real `sky-z` OH lock (`<1 km/s` nights 1–4, `-4.25 km/s` Earth barycentric drift `+22 d`); **`f(M)=0.3883 M_☉ → M_2 ≥ 0.641 ± 0.018 M_☉` (`3σ ≥ 0.588`, detached `R_1/R_L1=0.440`)**, single-MS `+4.71m` (`77×`) killed, **triple impossible (`P_in,max=1.51h < P_touch=1.78h < P_Roche=2.70h`)**; **zero-free-phase `+5.57σ` ellipsoidal (`a2_cos=+0.0063 ± 0.0011 m`, `a2_sin=+0.29σ`) across ZTF (`+3.36σ`) + TESScut FFI S23/49 (`+4.63σ`, `N=5,412`, conj eclipse null `-1.55σ`) → `i ≈ 52°–75°` (`M_2 ≈ 0.69–1.09 M_☉`)**; steady **`SDSS u-g=+1.494` (`+1.0m` `u`-excess: `M_g,ex=+15.53, M_u,ex=+15.89`) + 5-night `b`-arm `F_3737` (`6.1%` scatter)** match ultra-cool `~5,500–6,500 K` GALEX-invisible WD; `0` prior hits | `python3 -I ELG-58_TIC359122543_Gaia3956885891574234240/verify_elg58.py` |

---

## Wave 20 — Audit-Hardened Tier-A `Gaia DR4` Hyper-Runaway White Dwarfs (`ELG-59` – `ELG-60`) & Independent `d < 200 pc` MOND Wide-Binary Audit

> **Hostile-Vetting Funnel:** From 6 initial `Gaia DR4` high-proper-motion white-dwarf candidates, 4 were pruned prior to publication (`6385712609249327616` killed due to `< 0.5″` `16.6σ` unWISE galaxy blend; `1021962763431473280` & `4487852804090104576` killed as bound retrograde halo WDs once `E(B-V)` was applied; `4701640917282015104` held due to `0.79σ` raw / `0.94σ` corr parallax non-detection). Only the two Tier-A (`> 3.4σ` parallax) non-retrograde hyper-runaway white dwarfs survive, with full `GF19/GF21` credit, Schlafly & Finkbeiner (2011) dereddening, `0.60 M_☉` WD tension, and WD-radius Bayesian posteriors.

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-15) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-59`](ELG-59_WDJ221208+183007_GaiaDR4_1777818394110147840/)** *(Tier A · DR4-recovered bloated WD)* | `WDJ221208.34+183007.95` (`Gaia DR4 1777818394110147840`) · `333.03425°, +18.50188°` (`b = -30.4°`, Pegasus) | **DR4-recovered bloated `15.7 kK` hot DA runaway WD** (`d = 924 pc`, dropped to 2-param in DR3/`GF21`) | **`4.14σ` DR4 parallax (`1.082 ± 0.262 mas`; DR2 `2.24 ± 0.59` disclosed)**; **raw `692`-obs / `80`-tr `EPOCH_ASTROMETRY` 6-param chromaticity refit (`c0 = -0.437 ± 0.123 mas [-3.55σ]`, `Δχ² = 12.61`, `rχ² = 0.980`, `ϖ_fit = 1.104 ± 0.263`, JK `[1.044, 1.198]`, `0` mp/bl)**; steep out-of-plane `(U,V,W)_0 = [+406, -29, -316] km/s` → **`v_Gal,min = 472.7 km/s` (`2σ ≥ 287.6`, WD-prior `435 km/s`), `v_tan = 579.5 km/s`**; SF11 `E(B-V) = 0.0432` dereddened `SDSS griz` (`T_BB = 15,714 K`, `R_nom = 0.0229 R_☉`) disfavors a canonical `0.60 M_☉` WD (`516 pc`) at **`+3.27σ`**; `2,438` ZTF ep + `1950s POSS-I` `~8.5″` N bullseye streak | `python3 -I ELG-59_WDJ221208+183007_GaiaDR4_1777818394110147840/verify_elg59.py` |
| **[`ELG-60`](ELG-60_WDJ041232-140732_GaiaDR4_3176610210722924160/)** *(Tier A · Prograde high-`W` DECam+ZTF WD)* | `WDJ041232.53-140732.72` (`Gaia DR4 3176610210722924160`) · `63.13615°, -14.12516°` (`b = -41.4°`, Eridanus) | **Prograde high-`W` (`+379 km/s`) DECam+ZTF-verified `9.5 kK` hyper-runaway WD** (`d = 578 pc`, `DR2/3/4 < 0.7σ`) | **`3.43σ` DR4 parallax (`1.729 ± 0.504 mas`, consistent `< 0.7σ` w/ DR2 `2.40 ± 0.88` & DR3 `2.19 ± 0.81`)**; **raw `443`-obs / `50`-tr `EPOCH_ASTROMETRY` (`0` mp/bl, `rχ² = 1.010`, JK `[1.451, 2.076]`)**; prograde `(U,V,W)_0 = [-344, +212, +379] km/s` → **`v_Gal,min = 545.9 km/s` (`2σ ≥ 380.7 km/s`; WD-prior `542 km/s`, `P(>500) = 67.6%`)**; SF11 `E(B-V) = 0.0384` dereddened `DECam LS10 griz` (`SNR 76–296, T_BB = 9,539 K, R_nom = 0.0186 R_☉`, `W1 = 0.6σ`) + `GF19` (`9.9 kK`) rescue DR4 faint-RP `OUTLIER` (`0.60 M_☉` at `392 pc` is `+1.63σ` and STILL moves at `v_Gal,min = 400.5 km/s`); `469` ZTF DR24 epochs (`7.13 yr`) + DECam `g→i` centroid PM lock | `python3 -I ELG-60_WDJ041232-140732_GaiaDR4_3176610210722924160/verify_elg60.py` |
| **[`Follow-Up: MOND 200 pc`](FollowUp_GaiaDR4_MOND_WideBinaries_200pc/)** *(SkyDex follow-up on `gaia-mond-wide-binaries`)* | All-sky `d < 200 pc` Gaia DR4 (`875,153` stars → `9,305` pairs; `N = 2,973` Gold vs `6,308` excised triple/non-gold pairs) | **Independent `1.9×`-larger Gaia DR4 wide-binary gravity pipeline + Silverman KDE AQUAL/`FLAME`/eccentricity audit** | **Cut-by-cut collapse (`1.1222 → 0.9990 ± 0.0677`, while `6,308` excised triple/non-gold pairs alone yield `+4.88σ` above Newton)**; unbiased unreflected Silverman KDE lands dead-center on Newton (**`α_grav = +0.020 ± 0.130`**) rejecting **QUMOND at `-5.51σ / -6.65σ`** (`Δln L = +15.19 / +22.02`), **conservative AQUAL at `-4.15σ / -4.98σ`** (`Δln L = +8.61 / +12.34`), **no-`erv<2` (`N=341`) at `-5.96σ` Q / `-4.42σ` A**, **`ESA mass_flame` at `-5.55σ` Q / `-4.16σ` A**, **`0.19%` shifted-sky null**, and **unclipped `p(a)^(-1.56)` `Hwang+22` `0.8→1.3` at `-4.55σ` (`+4.44σ` dir) Q / `-3.24σ` (`+3.09σ` dir) A** (obs Gold `γ_vr = 39.1° → 49.1°`, no radial steepening) | `python3 -I FollowUp_GaiaDR4_MOND_WideBinaries_200pc/verify_mond_followup.py` |

---

## Wave 21 — Uncataloged `Gaia DR4` × `OGLE-IV` Astrometric Microlensing Isolated Dark Compact-Object / Black-Hole Candidate (`ELG-61`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-15) | Offline Verification |
|---|---|---|---|---|
| **[`ELG-61`](ELG-61_OGLE2016BLG0016_GaiaDR4_4062279819226739072/)** *(Astrometric dark microlens)* | `OGLE-2016-BLG-0016` (`Gaia DR4 4062279819226739072`) · `269.91212°, -29.40999°` (`l = 1.15°, b = -2.88°`, Galactic Bulge) | **Uncataloged `5.73σ` (`4.80σ` daily / `4.17σ` LODO) astrometric-microlensing isolated dark compact-object / BH candidate** (`D_S = 8.95 kpc` Bulge RC giant) | **Recovered from `11,284` OGLE-IV (2014–2019) alerts × raw `Gaia DR4` `EPOCH_ASTROMETRY` (`0` hits in ESA `vari_microlensing`, `bh_two_body_orbit`, Wyrzykowski+26, & Sharma 2026 [`phot_g_scanangle_sig24 = 5.062 > 5.0` gate; `astro_scanangle_sig35 = 4.828` also disclosed, driven by `4.02″` NE giant `OGLE-BLG-LPV-163651` `G = 14.47` + `2015.98` excursion])**; `14,464` OGLE-IV epochs (`5-yr` 10-d std `0.0080m`, `t_0 = 2015.976`, winter-gap `f_s ∈ [0.10, 1.00]` disclosed) + `75` Gaia `G` (`10.27σ`, `7/7` in-event `≤ 0.0177m`, `0/68` out `< -0.05m`); isolated Bulge RC giant (`RUWE = 1.024`, `ϖ_corr = +0.105 ± 0.085 mas`, `VVV DR2 K_s = 13.634, J-K_s = 1.081 → A_V = 2.4–3.1, D_RC ≈ 8.0–9.7 kpc`); **transit `strict_no_b49` (`N = 71`, `619` CCDs): `θ_E = 3.593 ± 0.627 mas (5.73σ, ΔBIC_r = +25.56)`**, **Daily `N_day = 32`: `4.80σ` (`+16.97`; Daily ALL-8 `4.10σ`)**, **`2–7ψ (12p)`: `4.12σ` (`rχ² = 1.17`)**, **LODO worst day (`2016.27`): `4.17σ` (`GR+3,5ψ vs VIM = +9.63`) / Daily `3.58σ` (`+7.44`)**, **`3,5ψ`-cleaned held-out `45.5 → 3.8` (`+41.7`) & blind `t_0` `+0.84` (`<1σ`)**, **`GR+3,5ψ vs VIM = +12.07` (Daily `+9.98`)**, **`20,000`-trial non-Gaussian daily perm null `3/20,000` (`p = 1.5e-4`, `103`-tr `p_global = 0.0154`)**, `DR3 pmDec 4.12σ` excursion (`3.35σ` drop-2-out → `0.34σ` `-GR` / `1.52σ` `-VIM`), & `0/15` brighter Bulge controls `> +5`; **true Gaia `G`-band `plx_G` kills `0.08–10 M_☉` MS at nominal `θ_E(f_s)` & kills `≥ 0.80 M_☉` MS at `≥ 5.2σ` along the `3,5ψ`-cleaned free-`f_s` 10-d profile (`M_best = 5.0 M_☉`, no upper bound `M=15 Δχ²=0.22`; `2σ ≥ 1.11`, `3σ ≥ 0.65 M_☉`; `0.6–0.7 M_☉` K/M disfavored `2.85–3.13σ`; NS/WD `1.5–2.2σ`)**; **`237 ± 41 mas` (`2027.0`) AO/HST test** | `python3 -I ELG-61_OGLE2016BLG0016_GaiaDR4_4062279819226739072/verify_elg61.py` |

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

# Wave 10 — Wide 11,981 AU Hierarchical Triple Around Confirmed 14.30 M_sun Dormant Black Hole Gaia-BH7
python3 ELG-36_GaiaDR4_1107730515848486016/verify_elg36.py

# Wave 11 — Ancient Halo 11,399 AU Wide Triple Hosting Dark 1.85 M_sun Compact Remnant (1 in 46.2M)
python3 ELG-37_GaiaDR4_1485978179549964288/verify_elg37.py

# Wave 12 — Eight Gaia DR4 Lensed / Dual Quasar Candidates (Audited)
python3 ELG-38_GaiaDR4_1144725646149849600/verify_elg38.py
python3 ELG-39_to_45_GaiaDR4_MatchedZ_Quasar_Pairs/verify_elg39_45.py

# Wave 13 — Five 7-Band Roman PID 1020 Dusty / Balmer-Break Galaxies (Reclassified)
python3 ELG-46_to_50_Roman_PID1020_Extragalactic/verify_elg46_50.py

# Wave 14 — WDS 01155-4734 6D-Bound 3+1 Hierarchical Quadruple (Doubly-Confirmed Coplanar Inner Triple)
python3 ELG-51_WDS01155-4734_GaiaDR4_4932280626718920704/verify_elg51.py

# Wave 15 — Refutation of Gaia-BHOI-085 (FY Car) & Gaia-BHOI-072 (IRAS 17339-2821) + 126-Row DR4 BH Audit
python3 ELG-52_GaiaBHOI085_072_PostAGB_Impostors/verify_elg52.py

# Wave 16 — ELG-53 (TIC 367881745 B): Uncataloged 18,575 AU Wide Tertiary Around Dark-Companion Giant TIC 367881745
python3 -I ELG-53_TIC367881745B_GaiaDR4_4299153381592403712/verify_elg53.py

# Wave 17 — ELG-54 (WDJ095721.07+424124.64): Uncataloged 17.5-Sigma Eccentric Ca II Gaseous Planetary-Debris Disk (DESI DR1)
python3 -I ELG-54_WDJ095721+424124_Gaia807939359048085888/verify_elg54.py

# Wave 18 — 100% DESI DR1 WD Sweep (ELG-55 Precessing DBA Gas Disk, ELG-56 Turn-On Candidate, ELG-57 97.70-min He-WD Binary)
python3 -I ELG-55_WDJ144819+322500_Gaia1283510882895711872/verify_elg55.py
python3 -I ELG-56_WDJ085921+043812_Gaia578709631539357440/verify_elg56.py
python3 -I ELG-57_WDJ205249-032419_Gaia6914922055508553984/verify_elg57.py

# Wave 19 — 4.00M-Star DESI DR1 Sweep (ELG-58 Nearby 139 pc Triple-Proof 7.096-hr M4.5V + Ultra-Cool Massive WD Binary)
python3 -I ELG-58_TIC359122543_Gaia3956885891574234240/verify_elg58.py

# Wave 20 — Audit-Hardened Tier-A Gaia DR4 Hyper-Runaway White Dwarfs (ELG-59 & ELG-60) & MOND 200 pc Follow-Up
python3 -I ELG-59_WDJ221208+183007_GaiaDR4_1777818394110147840/verify_elg59.py
python3 -I ELG-60_WDJ041232-140732_GaiaDR4_3176610210722924160/verify_elg60.py
python3 -I FollowUp_GaiaDR4_MOND_WideBinaries_200pc/verify_mond_followup.py

# Wave 21 — ELG-61 (OGLE-2016-BLG-0016): Uncataloged 5.73-Sigma Gaia DR4 Astrometric Microlensing Dark Compact-Object / BH Candidate
python3 -I ELG-61_OGLE2016BLG0016_GaiaDR4_4062279819226739072/verify_elg61.py
```

Every script reads only local frozen public-archive CSV/JSON files and compressed cutouts inside its own folder (plus `shared_controls/allwise_red_controls_neowise.csv` for Wave 1), prints a full verification ledger, and regenerates the verification plate under `figures/`.

## Companion Papers & Telescope Follow-Up Proposals

Twenty-two self-contained thematic manuscripts (each in Markdown `.md` and LaTeX `.tex`, indexed in [`paper/README.md`](paper/README.md) with all 49 figures in [`paper/figures/`](paper/figures/), each updated with 2026-12-13/15 Audit notes) cover the complete `ELG-1` through `ELG-61` catalog:

- **Paper I (`ELG-1` – `ELG-5`):** [`paper/manuscript.md`](paper/manuscript.md) · [`paper/manuscript.tex`](paper/manuscript.tex) — *Mid-Infrared Stellar and Passive-Elliptical Anomalies*
- **Paper II (`ELG-6` – `ELG-9`, `ELG-21` – `ELG-26`):** [`paper/paper2_compact_object_binaries.md`](paper/paper2_compact_object_binaries.md) · [`paper/paper2_compact_object_binaries.tex`](paper/paper2_compact_object_binaries.tex) — *Ten Gaia DR4 Astrometric Dark-Companion Systems Spanning Substellar Remnants to Massive Neutron Stars*
- **Paper III (`ELG-10`, `ELG-12`, `ELG-14`, `ELG-18`):** [`paper/paper3_desi_extreme_quasars_lensless_twins.md`](paper/paper3_desi_extreme_quasars_lensless_twins.md) · [`paper/paper3_desi_extreme_quasars_lensless_twins.tex`](paper/paper3_desi_extreme_quasars_lensless_twins.tex) — *Wide-Separation Lensless DESI DR1 Quasar Twins and Redrock-Failure Extreme Quasar Rescues*
- **Paper IV (`ELG-11`, `ELG-13`, `ELG-15` – `ELG-17`, `ELG-19`, `ELG-20`):** [`paper/paper4_unbound_hvs_and_eccentric_binaries.md`](paper/paper4_unbound_hvs_and_eccentric_binaries.md) · [`paper/paper4_unbound_hvs_and_eccentric_binaries.tex`](paper/paper4_unbound_hvs_and_eccentric_binaries.tex) — *Five Gaia DR4 Unbound Orphan Hypervelocity Stars and Two Long-Period Detached K-Dwarf Eclipsing Binaries*
- **Paper V (`ELG-27` standalone — **[WITHDRAWN 2026-12-13]**):** [`paper/paper5_massgap_black_hole_elg27.md`](paper/paper5_massgap_black_hole_elg27.md) · [`paper/paper5_massgap_black_hole_elg27.tex`](paper/paper5_massgap_black_hole_elg27.tex) — *An Unindexed `2.57 M_☉` Lower-Mass-Gap Black Hole Candidate Orbiting a Quiet Field G-Dwarf in Gaia DR4*
- **Paper VI (`ELG-28` – `ELG-31`):** [`paper/paper6_sdb_ns_and_tov_heavy_ns.md`](paper/paper6_sdb_ns_and_tov_heavy_ns.md) · [`paper/paper6_sdb_ns_and_tov_heavy_ns.tex`](paper/paper6_sdb_ns_and_tov_heavy_ns.tex) — *Raw Gaia DR4 Astrometry Uncovers a `123σ` Hot Subdwarf + Dark Chandrasekhar-Limit Companion and Three Heavy Neutron-Star Binaries*
- **Paper VII (`ELG-32` – `ELG-35`):** [`paper/paper7_ultramassive_wd_and_sdb_neutron_stars.md`](paper/paper7_ultramassive_wd_and_sdb_neutron_stars.md) · [`paper/paper7_ultramassive_wd_and_sdb_neutron_stars.tex`](paper/paper7_ultramassive_wd_and_sdb_neutron_stars.tex) — *Mining the `gaiadr4.nss_masses = NULL` Degenerate Blind Spot: Two Ultra-Massive White Dwarf + Neutron Star Binaries and Two Hot Subdwarf + Neutron Star Binaries*
- **Paper VIII (`ELG-36` standalone):** [`paper/paper8_gaia_bh7_hierarchical_triple.md`](paper/paper8_gaia_bh7_hierarchical_triple.md) · [`paper/paper8_gaia_bh7_hierarchical_triple.tex`](paper/paper8_gaia_bh7_hierarchical_triple.tex) — *`ELG-36` (`Gaia-BH7 B`): A Wide `12,000 AU` Candidate Comoving Hierarchical Tertiary Around the Confirmed `14.30 M_☉` Dormant Black Hole `Gaia-BH7` and Free-`a_init` Direct-Collapse Kick Limits (`< 3.57–5.15 km/s`)*
- **Paper IX (`ELG-37` standalone):** [`paper/paper9_elg37_halo_compact_triple.md`](paper/paper9_elg37_halo_compact_triple.md) · [`paper/paper9_elg37_halo_compact_triple.tex`](paper/paper9_elg37_halo_compact_triple.tex) — *`ELG-37`: An Ancient Metal-Poor Galactic Halo Wide Hierarchical Triple Candidate (`11,400 AU`) Hosting a Dark `1.85 M_☉` Compact Remnant or Degenerate Pair (`< 1.99–3.17 km/s` Free-`a_init` Kick) With External DR3–DR4 Orbital Reflex Confirmation*
- **Paper X (`ELG-38` – `ELG-45`):** [`paper/paper10_elg38_to_45_gaia_dr4_quasar_pairs.md`](paper/paper10_elg38_to_45_gaia_dr4_quasar_pairs.md) · [`paper/paper10_elg38_to_45_gaia_dr4_quasar_pairs.tex`](paper/paper10_elg38_to_45_gaia_dr4_quasar_pairs.tex) — *Eight Uncataloged Gaia DR4 Lensed / Dual Quasar Candidates (With `BP/RP` Blending & Look-Elsewhere Audit)*
- **Paper XI (`ELG-46` – `ELG-50`):** [`paper/paper11_elg46_to_50_roman_pid1020_extragalactic.md`](paper/paper11_elg46_to_50_roman_pid1020_extragalactic.md) · [`paper/paper11_elg46_to_50_roman_pid1020_extragalactic.tex`](paper/paper11_elg46_to_50_roman_pid1020_extragalactic.tex) — *Five Uncataloged 7-Band Roman Space Telescope (`PID 1020`) Optically Dark & Balmer-Break Dusty Galaxies (`z ~ 2–4`)*
- **Paper XII (`ELG-51` standalone):** [`paper/paper12_elg51_wds01155_3plus1_quadruple.md`](paper/paper12_elg51_wds01155_3plus1_quadruple.md) · [`paper/paper12_elg51_wds01155_3plus1_quadruple.tex`](paper/paper12_elg51_wds01155_3plus1_quadruple.tex) — *`ELG-51` (`WDS 01155-4734`): Upgrading a Visual Double into a 6D-Bound `3+1` Hierarchical Quadruple With a Doubly-Confirmed (`OrbitalAlternativeMultiple` + `SB1SB1`) Coplanar (`i_mut = 2.61°`) Inner Triple*
- **Paper XIII (`ELG-52` standalone):** [`paper/paper13_elg52_dr4_bh_impostors.md`](paper/paper13_elg52_dr4_bh_impostors.md) · [`paper/paper13_elg52_dr4_bh_impostors.tex`](paper/paper13_elg52_dr4_bh_impostors.tex) — *`ELG-52` (`Gaia-BHOI-085` = `FY Car` & `Gaia-BHOI-072` = `IRAS 17339-2821`): Refutation of Unrefuted Gaia DR4 Black-Hole Candidate `Gaia-BHOI-085` via Parallax-Independent RVS & Conjunction RVb Obscuration, Face-On Post-AGB Candidate `Gaia-BHOI-072`, and Complete `126`-Row Audit*
- **Paper XIV (`ELG-53` standalone):** [`paper/paper14_elg53_tic367881745b_wide_triple.md`](paper/paper14_elg53_tic367881745b_wide_triple.md) · [`paper/paper14_elg53_tic367881745b_wide_triple.tex`](paper/paper14_elg53_tic367881745b_wide_triple.tex) — *`ELG-53` (`TIC 367881745 B` / `Gaia DR4 4299153381592403712`): An Uncataloged `18,575 AU` Wide Hierarchical Tertiary Candidate Around a `~2.2–2.4 M_☉` Gaia DR4 Dark-Companion Red Giant*
- **Paper XV (`ELG-54` standalone):** [`paper/paper15_elg54_wd_gaseous_debris_disk.md`](paper/paper15_elg54_wd_gaseous_debris_disk.md) · [`paper/paper15_elg54_wd_gaseous_debris_disk.tex`](paper/paper15_elg54_wd_gaseous_debris_disk.tex) — *`ELG-54` (`WDJ095721.07+424124.64` / `Gaia DR3 807939359048085888`): Discovery of an Uncataloged `17.5σ` Eccentric, Optically Thick `Ca II` Gaseous Planetary-Debris Disk Around a Hot `21,029 K` DA White Dwarf in DESI DR1*
- **Paper XVI (`ELG-55` standalone):** [`paper/paper16_elg55_dba_precessing_gas_disk.md`](paper/paper16_elg55_dba_precessing_gas_disk.md) · [`paper/paper16_elg55_dba_precessing_gas_disk.tex`](paper/paper16_elg55_dba_precessing_gas_disk.tex) — *`ELG-55` (`WDJ144819.48+322500.97` / `Gaia DR3 1283510882895711872`): A `12.2-Year`, Three-Epoch Precessing `Ca II` Gaseous Planetary-Debris Disk Around a Rare Helium-Atmosphere `DBA` White Dwarf*
- **Paper XVII (`ELG-56` standalone):** [`paper/paper17_elg56_transient_turnon_gas_disk.md`](paper/paper17_elg56_transient_turnon_gas_disk.md) · [`paper/paper17_elg56_transient_turnon_gas_disk.tex`](paper/paper17_elg56_transient_turnon_gas_disk.tex) — *`ELG-56` (`WDJ085921.91+043812.35` / `Gaia DR3 578709631539357440`): A `2010 → 2022` (`+6.32σ`) Turn-On Candidate for an Eccentric `Ca II` Gaseous Planetary-Debris Disk Around a `263 pc` `DA` White Dwarf*
- **Paper XVIII (`ELG-57` standalone):** [`paper/paper18_elg57_97min_he_wd_vlm_binary.md`](paper/paper18_elg57_97min_he_wd_vlm_binary.md) · [`paper/paper18_elg57_97min_he_wd_vlm_binary.tex`](paper/paper18_elg57_97min_he_wd_vlm_binary.tex) — *`ELG-57` (`WDJ205249.27-032419.53` / `TIC 1997276088`): Multi-Survey Reclassification of `ZTF J205249.27-032419.6` as a Non-Eclipsing `97.70-Minute` Detached `0.40 M_☉` Helium-Core White Dwarf + Irradiated `M7–M8`/Brown-Dwarf-Boundary Binary*
- **Paper XIX (`ELG-58` standalone):** [`paper/paper19_elg58_m45v_ultracool_wd_pceb.md`](paper/paper19_elg58_m45v_ultracool_wd_pceb.md) · [`paper/paper19_elg58_m45v_ultracool_wd_pceb.tex`](paper/paper19_elg58_m45v_ultracool_wd_pceb.tex) — *`ELG-58` (`Gaia DR3 3956885891574234240` / `TIC 359122543`): A Nearby (`139 pc`), Triple-Proof `7.096-hr` Detached `M4.5V` + Ultra-Cool Massive White Dwarf Post-Common-Envelope Binary Discovered Across `4.0 Million` DESI DR1 Stars*
- **Paper XX (`ELG-59` standalone):** [`paper/paper20_elg59_dr4_recovered_hot_runaway_wd.md`](paper/paper20_elg59_dr4_recovered_hot_runaway_wd.md) · [`paper/paper20_elg59_dr4_recovered_hot_runaway_wd.tex`](paper/paper20_elg59_dr4_recovered_hot_runaway_wd.tex) — *`ELG-59` (`WDJ221208.34+183007.95` / `Gaia DR4 1777818394110147840`): A DR4-Recovered Bloated `15.7 kK` Hot DA Runaway White Dwarf Dropped in Gaia DR3/GF21 (`v_Gal,min = 473 km/s`, `0.60 M_☉` `+3.27σ` Disfavored)*
- **Paper XXI (`ELG-60` standalone):** [`paper/paper21_elg60_decam_ztf_prograde_hyper_runaway_wd.md`](paper/paper21_elg60_decam_ztf_prograde_hyper_runaway_wd.md) · [`paper/paper21_elg60_decam_ztf_prograde_hyper_runaway_wd.tex`](paper/paper21_elg60_decam_ztf_prograde_hyper_runaway_wd.tex) — *`ELG-60` (`WDJ041232.53-140732.72` / `Gaia DR4 3176610210722924160`): A Prograde High-`W` (`v_Gal,min = 546 km/s`) DECam+ZTF-Verified `9.5 kK` Hyper-Runaway White Dwarf*
- **Paper XXII (`ELG-61` standalone):** [`paper/paper22_elg61_ogle2016blg0016_dark_lens.md`](paper/paper22_elg61_ogle2016blg0016_dark_lens.md) · [`paper/paper22_elg61_ogle2016blg0016_dark_lens.tex`](paper/paper22_elg61_ogle2016blg0016_dark_lens.tex) — *`ELG-61` (`OGLE-2016-BLG-0016` / `Gaia DR4 4062279819226739072`): An Uncataloged `5.73σ` (`4.80σ` Daily / `4.17σ` LODO) Gaia DR4 Astrometric Microlensing Isolated Dark Compact-Object / Black-Hole Candidate (`θ_E = 3.59 ± 0.63 mas`, `20k` Perm `p = 1.5e-4`, `3,5ψ` `M_best = 5.0 M_☉`, `2σ ≥ 1.11 M_☉`)*
- **Follow-Up Observing Proposals (`ELG-1` – `ELG-57`, 2026-12-14 Audited — ESO DDT, NOIRLab 2027B Open Skies, Collaborator 4–10m & JWST Cycle 7):** [`outreach/telescope_followup_proposals.md`](outreach/telescope_followup_proposals.md).

## Citation

If you use these catalogs, verification scripts, or follow-up target lists in your research, please cite:

```bibtex
@misc{elg2026_discoveries,
  author       = {Elghamry, Farouk},
  title        = {The ELG Astronomical Discovery Ledger (ELG-1 through ELG-61, 2026-12-15 Audited): Multi-Archive Gaia DR4, DESI DR1, Roman WFI, NASA SPHEREx DR1, TESS, SDSS, OGLE-IV, and ZTF Verification Catalog},
  year         = {2026},
  month        = dec,
  howpublished = {GitHub repository and SkyDex Astronomical Ledger},
  url          = {https://github.com/pharaouk/elg-discoveries}
}
```

