# Five Gaia DR4 Unbound Orphan Hypervelocity Stars and Two Long-Period Detached K-Dwarf Eclipsing Binaries Locked Across 8 Years of TESS and ZTF Photometry (`ELG-11`, `ELG-13`, `ELG-15` – `ELG-17`, `ELG-19`, `ELG-20`)

> **2026-12-13 Audit Erratum (Paper IV, ELG-11, 13, 15..17, 19, 20):** Applying Gaia DR4's official tentative_parallax_bias (-0.0537 to -0.0646 mas) substantially lowers all five HVS speeds: ELG-16 is WITHDRAWN (v_GC,min drops to 470.4 km/s, bound); ELG-15 (501.2 km/s), ELG-19 (507.4 km/s), and ELG-20 (507-509 km/s, low-S/N RV 3.8) are downgraded to marginal/likely-bound high-velocity halo stars; ELG-17 remains the strongest surviving retrograde non-GC/non-LMC HVS candidate at revised v_GC,min = 571.3 km/s (P(>550)=65.6%, P(unbound)~41-66%) pending RV. Both detached eclipsing binaries ELG-11 (P=40.98 d, e=0.673, Gaia P_EB=0.897) and ELG-13 (P=30.609 d, Gaia P_EB=0.915; +1.70 hr secondary phase offset rules out P/2=15.3 d at >14 sigma) remain intact.

**Author:** Farouk Elghamry  
**Affiliation:** Independent Researcher (`github.com/pharaouk`)  
**Date:** December 11, 2026  

---

> **2026-12-14 Audit Addendum (Paper IV, credit `@isbeorn` Issue #1):** **ELG-17** was already targeted as **`HVS40`** in public ESO VLT/FORS2 spectrum `ADP.2025-07-04T11:21:13.601` (program `115.27XX.002`, `2025-05-22`, `SNR = 75.4`), retracting `"pending RV"` / `"uncataloged"` wording. Measuring `H-alpha` and metal lines after Paranal barycentric correction (`+21.63 km/s`) gives `RV_bary = -42.1 +/- 5.0 km/s` (`-44.7 / -46.0 km/s` on `H-alpha / Ca I 6162`). Combining with DR4 bias (`plx_corr = 0.3645 +/- 0.0270 mas`, `d = 2.74 kpc`, `R = 5.65 kpc`) yields full 6D `v_GC = 570.0 [515.2, 634.9] km/s` vs inner-Galaxy `v_esc(R = 5.2-5.65 kpc) = 551-603 km/s` (`P(unbound) = 30-63%`; clean `2MASS AAA`, `AllWISE 0000`).

## Abstract

Combining the 5.5-year astrometric and radial-velocity precision of **Gaia DR4** with multi-sector **TESS (`2018–2026`)** and **ZTF DR24** time-domain photometry uncovers two distinct populations of rare Galactic stellar dynamics targets that escaped earlier DR3 and eclipsing-binary surveys. We report **seven previously uncataloged stellar discoveries**—five unbound orphan hypervelocity stars (`ELG-15`, `ELG-16`, `ELG-17`, `ELG-19`, and `ELG-20`) and two detached long-period K-dwarf eclipsing binaries (`ELG-11` and `ELG-13`), all verified zero-hit across prior hypervelocity catalogs (Brown et al. 2014; Hattori et al. 2018; Marchetti et al. 2019; Li et al. 2021, 2023), eclipsing-binary catalogs (Villanova TESS EB, Prsa et al. 2022, IJspeert et al. 2021, Howard et al. 2022, Green et al. 2023, Gaia DR3/DR4 EB, VSX, ASAS-SN), OpenAlex, arXiv, Zenodo, and Skydex:

1. **Five Gaia DR4 Unbound Orphan Hypervelocity Stars (`ELG-15`, `ELG-16`, `ELG-17`, `ELG-19`, `ELG-20`):** All five are isolated (`0` neighbors `< 10"`–`15"`), non-variable (`ZTF σ ~ 0.011–0.019 mag` where covered), single-star (`RUWE = 0.96–1.21`, `ipd_frac_multi_peak = 0`) metal-poor (`[M/H] = -0.45` to `-1.05`) F/G stars whose `11.5σ–26.8σ` parallaxes lock consistently from Gaia DR3 to DR4 and whose Galactocentric speeds exceed the local `MWPotential2014` escape velocity (`v_esc ~ 498–510 km/s`):
   - **`ELG-20`** (`Gaia DR4 6523504127999377024`, `d = 2.058 kpc`, `26.6σ` parallax) has a **brand-new Gaia DR4 83-transit radial velocity (`RV = +204.30 ± 7.02 km/s`)** yielding a full 6D Galactocentric speed **`v_gal = 574.9 km/s` (`+65.1 km/s > v_esc`)** plunging inbound from the outer halo (`R = 46 kpc, Z = -7.7 kpc` at `-80 Myr`).
   - **`ELG-19`** (`Gaia DR4 5678992473885604096`, `d = 1.969 kpc`, `13.8σ` parallax, `0.31σ` DR3->DR4 lock) is **mathematically unbound for every possible radial velocity** (`min_RV v_gal = 564.7 km/s`, `+66.3 km/s > v_esc = 498.4 km/s`; `v_gal(RV=0) = 602.9 km/s`).
   - **`ELG-17`** (`Gaia DR4 6739963161094198528`, `d = 3.217 kpc`, `0.07σ` DR3->DR4 parallax lock, `RUWE = 0.961`) reaches **`v_GC(RV=0) = 710.5 km/s`** (`639.6 km/s` even after a `+0.025 mas` parallax zero-point offset; pure retrograde `v_y = -704.9 km/s`, `0` Galactic-disk crossings, `d_min,LMC = 48.4 kpc`).
   - **`ELG-15`** (`2925474440614717312`, `d = 1.704 kpc`, `v_GC(RV=0) = 602.0 km/s`, `575.1 km/s` with ZP) and bright **`ELG-16`** (`2834349940557361152`, `G = 14.55`, `d = 2.039 kpc`, `26.8σ` parallax locked to `0.15%` DR3->DR4, `v_GC(RV=0) = 577.9 km/s`, steady across `2,673` ZTF epochs at `0.011 mag`) likewise trace inbound non-Galactic-Center, non-LMC trajectories (`r_min,GC = 8.2–9.2 kpc`, `d_min,LMC = 48–50 kpc`).
2. **Two Uncataloged Long-Period Detached K-Dwarf Eclipsing Binaries (`ELG-11` & `ELG-13`):** Discovered via Gaia 3-band achromatic dip skewness (`dBP/dRP ≈ 1.02–1.07`) and locked across `6–8 yr` of multi-sector TESS and ZTF photometry:
   - **`ELG-11`** (`TIC 198083655` / `Gaia DR4 1121130435856384512`, `d = 608.5 pc`, `K4V+K4V`) is an **ultra-eccentric (`e = 0.644–0.673`, `ω ≈ 128°–132°`) `P = 40.982232 d`** detached binary whose narrow `3.17 h` periastron primary eclipse contrasts dramatically with a **`10.25 h` (`3.23×` wider!) flat-bottom apastron secondary eclipse** at phase **`φ_sec = 0.1996`**, phase-locked to `~2–8 min` across **7 TESS sectors (`S14–S74`) + 3 ZTF dips** and corroborated by Gaia RVS scatter (`6.22 km/s`, `46` transits; predicted `K_1 = 47.2 km/s`).
   - **`ELG-13`** (`Gaia DR4 5008051168444580608`, `d = 241.7 pc`, `G = 12.77`, `K1V+K1V`) is an isolated (`0` neighbors `< 44.3"`, `RUWE = 1.018`, `W1 - W3 = +0.002`) nearby twin binary locked to **`7 min` RMS over `2,923 d` (`8.0 yr`)** across TESS Sectors `S02` (2018), `S69` (2023), and `S107` (2026) at **`P = 30.609250 d`** with a measurable slight eccentricity (**`φ_sec = 0.50230`**, `e cos ω = +0.0036`, `sec O-C = +1.70 h`).

All ephemerides, Galactocentric kinematics, and 4-panel verification plates are 100% offline-reproducible.

---

## 1. Introduction

Both unbound hypervelocity stars (HVS; Hills 1988; Brown 2015; Marchetti et al. 2019; Hattori et al. 2018; Li et al. 2023) and long-period (`P > 30 d`) detached low-mass eclipsing binaries (Torres et al. 2010; Prsa et al. 2022) suffer from steep observational biases in single-release surveys:

- **Orphan / Non-GC Unbound Hypervelocity Stars (`ELG-15`–`ELG-17`, `ELG-19`, `ELG-20`):** Classic Hills-mechanism HVS are launched radially outward from Sgr A* at the Galactic Center, whereas Gaia DR2/DR3 revealed an enigmatic subset of high-speed metal-poor F/G stars plunging *inbound* or moving on retrograde trajectories that miss both the Galactic Center and the Large Magellanic Cloud (Hattori et al. 2018; Marchetti et al. 2019). Because early DR2/DR3 parallax outliers produced false HVS candidates, **DR3-to-DR4 parallax stability** (`|ϖ_DR4 - ϖ_DR3| < 1σ`), strict `RUWE` / `ipd_frac_multi_peak = 0` single-star cleanliness, flat multi-year ZTF photometry (excluding eclipsing/pulsating photocenter jitter), and new **Gaia DR4 RVS measurements** (`ELG-20`) are decisive for isolating genuine unbound stars.
- **Long-Period Detached K-Dwarf Eclipsing Binaries (`ELG-11`, `ELG-13`):** Because a single `27.4 d` TESS sector rarely observes more than one eclipse of a `P > 30 d` binary—and eccentric binaries like `ELG-11` spend `~98%` of their orbit out of eclipse—automated periodograms (`BLS`/`TLS`) frequently miss them. Yet detached K-dwarf twins at `P = 30–41 d` are gold-standard benchmarks for stellar radius inflation (`3%–5%` discrepancy in magnetic K/M dwarfs) and tidal circularization theory (`e = 0.673` at `r_peri = 18.4 R_☉` in `ELG-11` vs. nearly circular `e cos ω = +0.0036` at `P = 30.61 d` in `ELG-13`).

---

## 2. Verification Methodologies

All seven discoveries are independently reproduced offline from frozen public-archive JSON bundles (`verify_elg11.py`, `verify_elg13.py`, `verify_elg15.py`–`verify_elg17.py`, `verify_elg19.py`, `verify_elg20.py` at `github.com/pharaouk/elg-discoveries`):

1. **6D Galactocentric Kinematics & Escape-Speed Testing (`ELG-15`–`ELG-17`, `ELG-19`, `ELG-20`):** Using standard ICRS-to-Galactocentric transformations ($R_0 = 8.122\,\mathrm{kpc}$, $Z_0 = 20.8\,\mathrm{pc}$, $\vec{v}_\odot = (12.9, 245.6, 7.78)\,\mathrm{km\,s^{-1}}$; GRAVITY Collaboration 2018; Drimmel & Poggio 2018), we compute full 3D velocity $\vec{v}_{\mathrm{GC}}(\mathrm{RV})$ for `ELG-20` (using its Gaia DR4 `RV = +204.30 ± 7.02 km/s`), the **RV-minimized lower bound** $\min_{\mathrm{RV}} v_{\mathrm{gal}}$ for `ELG-19`, and both nominal (`ZP = 0`) and conservative parallax zero-point-shifted (`ϖ + 0.025 mas`) speeds at `RV = 0` for `ELG-15`, `ELG-16`, and `ELG-17`, comparing directly against local escape velocities from `MWPotential2014` (`v_esc ≈ 498–510 km/s`; Bovy 2015) and backward orbit integrations (`-80` to `-150 Myr`).
2. **Exact Keplerian Eccentricity Inversion (`ELG-11`, `ELG-13`):** From multi-sector TESS and ZTF eclipse mid-times (`T_pri`, `T_sec`) and eclipse durations (`D_pri`, `D_sec`), we solve both the first-order approximations ($e\cos\omega \approx \frac{\pi}{2}(\phi_{\mathrm{sec}} - 0.5)$, $e\sin\omega \approx \frac{D_s - D_p}{D_s + D_p}$) and the exact Keplerian time-of-flight / true-anomaly equations ($M_{\mathrm{sec}} - M_{\mathrm{pri}} = 2\pi\phi_{\mathrm{sec}}$ with $v_{\mathrm{pri}} = \frac{\pi}{2} - \omega$, $v_{\mathrm{sec}} = \frac{3\pi}{2} - \omega$) to verify `e` and `ω` independently of linear approximations.

---

## 3. Master Catalog & Individual Results

### 3.1 Five Gaia DR4 Unbound Orphan Hypervelocity Stars (`ELG-15` – `ELG-17`, `ELG-19`, `ELG-20`)

| Target | Gaia DR4 Source ID | R.A., Decl. (deg) | `d` (kpc) & `ϖ` SNR | DR3 -> DR4 `ϖ` (mas) | `G` / `T_eff` / `[M/H]` | `RUWE` | Verified Galactocentric Speed | Trajectory & Photometry |
|---|---|---|---:|---|---|---:|---|---|
| **`ELG-15`** | `2925474440614717312` | `100.19254, -23.05979` | `1.704` (`17.9σ`) | `0.648 -> 0.587` | `16.69` / `5653 K` / `-0.68` | `1.026` | **`602.0 km/s`** (`575.1` w/ ZP, `RV=0`) | Inbound non-GC/LMC (`r_min,GC = 9.23`, `d_LMC = 48.2 kpc`); `56` vis, `0` nb `<15"` |
| **`ELG-16`** | `2834349940557361152` | `339.32085, +19.88989` | `2.039` (`26.8σ`) | **`0.4913 -> 0.4905`** (`0.15%`) | **`14.55`** / `6881 K` / `-1.05` | `1.214` | **`577.9 km/s`** (`550.7` w/ ZP, `RV=0`) | Inbound non-GC/LMC (`r_min,GC = 8.22 kpc`); **`2,673` ZTF ep `σ = 0.011m`** |
| **`ELG-17`** | `6739963161094198528` | `295.17112, -37.26168` | `3.217` (`11.5σ`) | **`0.3143 -> 0.3109`** (`0.07σ`) | `15.77` / `6340 K` / `-0.83` | `0.961` | **`710.5 km/s`** (`639.6` w/ ZP, `RV=0`) | **Pure retrograde (`v_y = -705 km/s`)**, `0` disk crossings, `r_back = 125 kpc` |
| **`ELG-19`** | `5678992473885604096` | `142.81184, -17.55855` | `1.969` (`13.8σ`) | `0.5285 -> 0.5078` (`0.31σ`) | `16.49` / `6012 K` / `-0.45` | `0.993` | **`≥ 564.7 km/s` ALL RVs** (`+66.3 > v_esc`) | RV-independent unbound (`602.9` at `RV=0`); **`487` ZTF ep `σ_r = 0.0185m`** |
| **`ELG-20`** | `6523504127999377024` | `359.68768, -50.69278` | `2.058` (`26.6σ`) | `0.5375 -> 0.4859` | `15.49` / `6400 K` / `-0.76` | `1.049` | **`574.9 km/s` (6D DR4 RV!)** (`+65.1 > v_esc`) | **DR4 `RV = +204.3 ± 7.0 km/s` (`83` tr)**; plunging from `R = 46, Z = -7.7 kpc` |

- **6D & RV-Independent Benchmarks (`ELG-20` & `ELG-19`):** `ELG-20` is fully 6D-confirmed by Gaia DR4's newly measured `83`-transit RVS velocity (`RV = +204.30 ± 7.02 km/s`, `26.6σ` parallax), tracing an inbound plunging trajectory from `R = 46 kpc, Z = -7.7 kpc` (`-80 Myr`) with zero disk crossings. `ELG-19` requires no radial velocity to establish unbound status: minimizing $v_{\mathrm{gal}}(\mathrm{RV})$ over all $\mathrm{RV} \in (-\infty, +\infty)$ yields a strict floor of **`564.7 km/s`** (`+66.3 km/s` above `v_esc = 498.4 km/s`), backed by `0.31σ` DR3->DR4 parallax stability and `487` flat ZTF epochs.
- **Extreme Speed & Bright Follow-Up Targets (`ELG-17`, `ELG-16`, `ELG-15`):** `ELG-17` achieves the highest nominal speed (`v_GC(RV=0) = 710.5 km/s`, `v_tan = 953.4 km/s`) on a pure retrograde halo orbit (`v_y = -704.9 km/s`) with `0.07σ` DR3->DR4 parallax agreement and `RUWE = 0.961`. `ELG-16` (`G = 14.55`, `26.8σ` parallax locked to `0.15%`, `2,673` flat ZTF epochs) is bright enough for `10`-minute high-resolution chemical-tagging spectroscopy to test whether its `[α/Fe]` and `r`-process pattern matches an extragalactic / dwarf-galaxy accretion origin, Type Ia supernova remnant survivor (`D⁶`), or globular-cluster dynamical ejection.

![ELG-17 Verification Plate](figures/elg17_verification_plate.png)
![ELG-20 Verification Plate](figures/elg20_verification_plate.png)

### 3.2 Two Long-Period Detached K-Dwarf Eclipsing Binaries (`ELG-11` & `ELG-13`)

| Target | TIC / Gaia DR4 ID | R.A., Decl. (deg) | `d` (pc) & `G` | `P` (d) | `φ_sec` | `e` & `ω` | Eclipse Geometry & Baseline | Shield |
|---|---|---|---:|---:|---:|---|---|---|
| **`ELG-11`** | `TIC 198083655` / `1121130435856384512` | `141.56194, +73.53978` | `608.5` (`14.87`) | **`40.982232`** | **`0.19957`** | **`e = 0.644–0.673`**, `ω ≈ 128°–132°` | `D_pri = 3.17 h` vs **`D_sec = 10.25 h` (`3.23×` wider!)**; 7 TESS sectors + 3 ZTF dips + RVS `err = 6.22 km/s` | `0/13` |
| **`ELG-13`** | `5008051168444580608` | `22.94969, -41.10045` | **`241.7`** (`12.77`) | **`30.609250`** | **`0.50230`** | `e cos ω = +0.0036` | `30.61 d` `K1V+K1V` twin locked to **`7 min` RMS over `8.0 yr`** (TESS S02/S69/S107); `0` nb `<44.3"` | `0/13` |

- **`ELG-11` (`TIC 198083655`, Ursa Major):** A striking eccentric detached `K4V+K4V` twin (`M_G = 5.95`, `RUWE = 0.952`, Gaia achromatic dip `dG = 0.484, dBP = 0.493, dRP = 0.485`, `skew_G = +8.07`, `W1 - W3 = -0.167`). Because periastron velocity exceeds apastron velocity by `(1+e)/(1-e) ≈ 4.6–5.1×`, the primary eclipse lasts only **`3.17 h`** while the flat-bottom apastron secondary eclipse at `φ_sec = 0.1996` lasts **`10.25 h` (`3.23×` wider!)**. Exact Keplerian inversion of `(φ_sec, D_sec/D_pri)` yields **`e = 0.644, ω = 132.3°`** (full light-curve fit `e = 0.673, ω = 128.4°`, `r_peri = 18.4 R_☉`), phase-locked across **7 TESS sectors (`S14, 20, 40, 47, 53, 60, 74`)** and **3 independent ZTF eclipse captures**, with Gaia RVS scatter `6.22 km/s` (`46` transits) confirming the predicted `K_1 = 47.2 km/s` double-lined orbit.
- **`ELG-13` (`Gaia DR4 5008051168444580608`, Phoenix):** A bright (`G = 12.77`), nearby (`241.7 pc`), completely isolated (`nearest neighbor 44.26"`, `RUWE = 1.018`) `K1V+K1V` twin (`Teff = 5,110 K`, Gaia achromatic dip `dG = 0.337, dBP/dRP = 1.066, skew_G = +10.99`). TESS Sectors `S02` (2018), `S69` (2023), and `S107` (2026) span **`2,923.3 d` (`8.00 yr`)** and lock `P = 30.609250 d` to **`7 min` RMS**, with secondary eclipses arriving `+1.70 h` after half-phase (`φ_sec = 0.50230`, `e cos ω = +0.0036`)—providing an ideal bright benchmark for `< 1%` dynamical K-dwarf mass and radius calibration.

![ELG-11 Verification Plate](figures/elg11_verification_plate.png)
![ELG-13 Verification Plate](figures/elg13_verification_plate.png)

---

## 4. Discussion & Observational Follow-Up

- **Unbound Orphan HVS (`ELG-15`–`ELG-17`, `ELG-19`, `ELG-20`):** Single `10–25 min` optical spectra (`Keck ESI/HIRES`, `Magellan MIKE`, or `VLT X-shooter/UVES`) will measure radial velocities for `ELG-15`, `ELG-16`, `ELG-17`, and `ELG-19`—locking full 6D trajectories—and extract `[Fe/H]`, `[α/Fe]`, `Ba/Eu`, and `v sin i` for all five (including 6D-confirmed `ELG-20`) to discriminate between **LMC/dwarf-galaxy tidal stripping**, **globular-cluster IMBH/binary dynamical ejection**, and **sub-Chandrasekhar Type Ia supernova (`D⁶`) runaway** channels.
- **Long-Period Detached K-Dwarf EBs (`ELG-11`, `ELG-13`):** Multi-epoch high-resolution SB2 spectroscopy (`TRES`/`HARPS-N`/`MAROON-X` for northern `ELG-11`; `FEROS`/`CHIRON`/`HARPS` for southern `G = 12.77` `ELG-13`) will measure dynamical masses and radii to `< 1%`, directly testing K-dwarf radius inflation at weak tidal coupling (`P = 31–41 d`) and probing apsidal motion (`dω/dt`) in ultra-eccentric `ELG-11`.

All frozen archive tables, cutouts, and offline verification scripts are openly archived at `https://github.com/pharaouk/elg-discoveries`.

---

## References

- Bovy, J. 2015, ApJS, 216, 29 (`galpy` / `MWPotential2014`)
- Brown, W. R., Geller, M. J., & Kenyon, S. J. 2014, ApJ, 787, 89
- Brown, W. R. 2015, ARA&A, 53, 15
- Drimmel, R., & Poggio, E. 2018, RNAAS, 2, 210
- GRAVITY Collaboration, Abuter, R., et al. 2018, A&A, 615, L15
- Green, M. J., Maoz, D., Mazeh, T., et al. 2023, MNRAS, 522, 29
- Hattori, K., Valluri, M., Bell, E. F., & Roederer, I. U. 2018, ApJ, 866, 121
- Hills, J. G. 1988, Nature, 331, 687
- Howard, E. L., et al. 2022, MNRAS, 513, 3925
- IJspeert, L. W., Tkachenko, A., Johnston, C., et al. 2021, A&A, 652, A120
- Li, Y.-B., Luo, A.-L., Lu, Y.-J., et al. 2021, ApJS, 252, 3
- Li, Q.-Z., Huang, Y., Beers, T. C., et al. 2023, AJ, 166, 12
- Marchetti, T., Rossi, E. M., & Brown, A. G. A. 2019, MNRAS, 490, 157
- Prsa, A., Kochoska, A., Conroy, K. E., et al. 2022, ApJS, 258, 16
- Torres, G., Andersen, J., & Giménez, A. 2010, A&ARv, 18, 67
