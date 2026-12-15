# Paper XVI — `ELG-55` (`WDJ144819.48+322500.97` / `Gaia DR3 1283510882895711872`): A `12.2-Year`, Three-Epoch `Ca II` Gaseous Planetary-Debris Disk Around a Rare Helium-Atmosphere `DBA` White Dwarf

**Author:** Farouk Elghamry (`@pharaouk`)  
**Date:** December 14, 2026 (Revised December 15, 2026)  
**Code & Data Availability:** [`ELG-55_WDJ144819+322500_Gaia1283510882895711872/`](../ELG-55_WDJ144819+322500_Gaia1283510882895711872/) (`python3 -I verify_elg55.py`)

> **2026-12-15 Audit Revision (SkyDex PR `#1622`, `@SinatrasC`):** Downgraded the 2010→2022 morphological precession claim from `+3.62σ` (which had used unmasked `BRIGHTSKY` bit-23 pixels on 2010 `8664.52 Å` [`11/11`] and `8500.35 Å` [`3/11`], unequal bin widths, and unmatched DESI/SDSS resolution) to a **tentative `2.4–2.9σ` hint** based on resolution-matched (`σ_kern = 54 km/s`), strictly unmasked `Ca II 8544.44 Å` (`0/11` `BRIGHTSKY`) pure-shape tests (`χ² = 28.72/12, p = 0.00433, 2.85σ` on author sidebands; `26.35/12, p = 0.00956, 2.59σ` on wide sidebands [`24.55/12, 2.38σ` in PR `#1622`]) and width-normalized `C_norm` (`+3.04σ` author bins vs `+1.14σ` symmetric `v = 0` bins). The core rare `DBA` 3-epoch `Ca II` gaseous debris disk discovery (`12.59σ` / `13.61σ`, clean 2010 `8544 Å = +7.13σ`, `0` prior gas reports) is confirmed unchanged.

---

## Abstract

We report the discovery of **`ELG-55`**, a previously unreported, broad (`~700 km/s`), optically thick circumstellar `Ca II` (`8500.35 / 8544.44 / 8664.52 Å` vacuum) gaseous planetary-debris disk persisting over **`12.22 years`** (with a **tentative `2.4–2.9σ` resolution-matched profile-evolution hint**) around the rare helium-atmosphere `DBA` white dwarf **`WDJ144819.48+322500.97`** (`Gaia DR3 1283510882895711872`, `DESI DR1 TARGETID 39632931110519992`; `G = 19.383`, `RUWE = 1.049`, Swan et al. 2026 live Warwick DB spectroscopic fit: plain `DBA`, `Conf = 0.833`, `T_eff = 19,802 ± 241 K`, `log g = 8.316 ± 0.059`, `log(H/He) = -3.406 ± 0.121`, `d = 431 ± 18 pc`, `M_WD ≈ 0.785 M_☉`). Placing it among fewer than ~10 known helium-atmosphere (`DB/DBA/DBZ`) white dwarfs with `Ca II` gaseous debris disks, the system went unreported because SDSS BOSS (`spec-3869-55273-0780`, `2010-03-18`) misclassified it as a `z = 2.5238` quasar and Swan et al. (2026, `arXiv:2609.04314`) performed no targeted DESI DR1 gas-disk search. Raw-pixel analysis across three independent epochs and two telescopes (`[-350, +480] km/s`) recovers strong `Ca II` emission in `2010-03-18` SDSS BOSS (`EW = +15.74 ± 3.05 Å`, `+5.34σ`; strictly `and_mask = 0` clean `8544.44 Å = +7.13σ` with `0/11` `BRIGHTSKY` bit-23 pixels in `[-300,+460]`, vs `3/11` on `8500.35 Å` and `11/11` on `8664.52 Å`), `2021-05-19` DESI `main/bright` (`EXPID 00089264`, `566 s`: `EW = +19.64 ± 2.60 Å`, `+7.50σ`), and `2022-06-04` DESI `main/dark` (`EXPID 00138137`, `1,023 s`: `EW = +17.29 ± 1.99 Å`, `+8.84σ`, optically thick ratio `0.817 : 1.000 : 1.149`), yielding `12.59σ` combined 3-epoch EW SNR (`13.61σ` strict clean quadrature). Total disk `EW` stayed constant (`+0.70σ`), and smoothing DESI (`R ~ 4,600`) by `σ_kern = 54 km/s` to SDSS BOSS (`R ~ 2,100`) on strictly unmasked `8544.44 Å` yields a tentative bin-free pure-shape change (`χ² = 28.72/12`, `2.85σ` author sidebands; `26.35/12`, `2.59σ` wide sidebands [`24.55/12, 2.38σ` PR `#1622`]; width-normalized `C_norm = +3.04σ` author bins vs `+1.14σ` symmetric `v = 0` bins). All eight optical `He I` lines (`-16.4σ` to `-3.1σ`), persistent trace `Hα` absorption (`-5.8σ`, zero emission core), `0/25` (2021) and `0/9` (2022) petal `SKY` outliers, isolated Legacy DR10 PSF, and `2,253` quiescent ZTF DR24 epochs (`0 > 4σ` dips) eliminate stellar, CV, and instrumental impostors. We disclose zero WISE dust detection (`W1 = -0.16 nMgy, -0.3σ`, sensitivity-limited at `431 pc` or gas-dominated) and null `Ca II K 3935 Å` (`+0.99 / -0.56 / +2.91σ`).

---

## 1. Three-Epoch Verification & Precession Ledger

| Epoch & Instrument | Date / MJD | `FULL [-350, +480]` EW (Å) | `FULL` SNR | `BLUE / MID / RED` EW (Å) | Notes & Controls |
|---|---|---:|---:|---|---|
| **SDSS BOSS** (`3869-55273-0780`) | `2010-03-18` / `55273` | `+15.74 ± 3.05` | `+5.34σ` | `+3.06 / +7.74 / +2.94` | Clean `8544 Å = +7.13σ` (`0/12` masked); `8664 Å` `12/12` `and_mask` |
| **DESI bright** (`EXPID 00089264`) | `2021-05-19` / `59354.25` | `+19.64 ± 2.60` | `+7.50σ` | `+8.28 / +3.90 / +6.27` | `0/25` Petal-0 SKY `> 3σ`; `FIBER 441` `-21.2σ` abs |
| **DESI dark** (`EXPID 00138137`) | `2022-06-04` / `59735.24` | `+17.29 ± 1.99` | `+8.84σ` | `+7.33 / +2.97 / +7.07` | `0/9` Petal-4 SKY `> 3σ`; optically thick `0.817:1.000:1.149` |

For `M_WD = 0.785 M_☉` (`R_WD = 0.0102 R_☉`, `v_grav = +49.0 km/s`, `R_Roche ≈ 1.38 R_☉`), Keplerian projection places the emitting gas at `R_in = 0.28–0.50 R_☉`, `R_out = 0.70–1.25 R_☉` for `i = 35°–50°`, predicting continued horn precession in `2027–2028` spectroscopy and motivating deep `JWST/MIRI` or AO `K`-band dust imaging.

![ELG-55 5-panel verification plate](figures/elg55_plate.png)
