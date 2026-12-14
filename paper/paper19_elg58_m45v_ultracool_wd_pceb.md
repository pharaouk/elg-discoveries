# Paper XIX — `ELG-58` (`Gaia DR3 3956885891574234240` / `TIC 359122543`): A Nearby (`139 pc`), Triple-Proof `7.096-hr` Detached `M4.5V` + Ultra-Cool Massive White Dwarf Post-Common-Envelope Binary Discovered Across `4.0 Million` DESI DR1 Stars

**Author:** Farouk Elghamry (`@pharaouk`)  
**Date:** December 14, 2026  
**Code & Data Availability:** [`ELG-58_TIC359122543_Gaia3956885891574234240/`](../ELG-58_TIC359122543_Gaia3956885891574234240/) (`python3 -I verify_elg58.py`)

---

## Abstract

We report the discovery of **`ELG-58`** (`Gaia DR3 3956885891574234240` / `TIC 359122543` / `2MASS 12582818+2402385` / `SDSS 1237667910597083270` / `DESI DR1 TARGETID 39628351622613525`), an uncataloged, nearby (`d = 139.09 ± 2.35 pc`, North Galactic Pole `b = +86.53°`, `RUWE = 1.030`, `0` Gaia DR3 neighbors within `10″`), triple-proof `7.096-hr` detached post-common-envelope binary (PCEB) identified from an all-sky multi-epoch radial-velocity sweep across `8,882,899` exposures (`3,990,508` unique stars) in DESI DR1. The visible star sits squarely on the single-star `M4.5V` main sequence (`G = 17.730`, `BP − RP = 2.790`, `M_G = +12.01`, `M_Ks = +7.970 ± 0.050`, `0.00 mag` CMD overluminosity), yielding `50,000`-draw Gaia DR3 Monte Carlo primary parameters `M_1 = 0.1823 ± 0.0070 M_☉` (Mann et al. 2019) and `R_1 = 0.2132 ± 0.0076 R_☉` (Mann et al. 2015). Five independent DESI DR1 `sv3/bright` nights and fibers spanning `21.91 d` reveal a `ΔRV = 443.03 km/s` swing (`-204.72` to `+238.31 km/s`, all `warn = 0`), which jointly with `7.3 yr` of SNAD ZTF DR23 photometry (`N = 1,689` clean `zg+zr+zi` epochs, Baluev Lomb-Scargle `FAP = 3.98 × 10⁻¹⁰`) locks **`P_orb = 0.29567850 ± 0.00000230 d` (`7.096284 ± 0.000055 hr`)**, **`K_1 = 233.12 ± 2.82 km/s`**, **`γ = +6.97 km/s`**, and `T_0 = 59344.987526 MJD` (`RMS = 2.50 km/s`; constant-RV `χ² = 96,964.5`), crushing all blind RV aliases (`2P Δχ² = +158.0`, `f + 1 +367.2`, `f − 1 +16,243.7`, `P/2 +27,238.6`). Raw DESI `cframe` pixels independently recover the `+446 km/s` `z`-arm `Na I 8185/8197 + TiO` and `+444 km/s` `r`-arm `Hα` shifts with `1.00×` flux constancy (`Fz = 0.989–1.016`), pure single-lined profiles (`sb2 Δχ² = 0.0`, `α = 0.00`), and `< 1.0 km/s` instrumental lock across real non-zero `sky-z` OH airglow spectra (`-4.25 km/s` Earth barycentric projection drift over `22 d`). With zero free phase parameters, fixed-ephemeris harmonic fits recover in-phase `2f` ellipsoidal tidal distortion across ZTF DR23 (`+3.36σ`) and `TESScut` FFI Sectors 23 + 49 (`N = 3,723`, `+4.63σ`; S23 `+3.91σ`, S49 `+2.49σ`), combining across `5,412` epochs to **`a2_cos = +0.0063 ± 0.0011 mag (+5.57σ)`** with zero out-of-phase signal (`a2_sin = +0.29σ`) and no conjunction eclipses (`φ = 0: -1.55σ`, `i ≲ 80°`). The Keplerian mass function `f(M) = 0.3883 ± 0.0139 M_☉` establishes **`M_2 ≥ 0.6406 ± 0.0176 M_☉`** (`3σ` floor `0.588 M_☉`, `q ≥ 3.51`, detached `R_1 / R_L1 = 0.440`), excluding both a single `0.64 M_☉` `K6V` star (`+4.71 mag` / `77×` too bright) and any hierarchical `M+M` inner binary (`P_in,max = 1.51 hr < P_touch = 1.78 hr < P_Roche = 2.70 hr`). Both SDSS DR18 (`u − g = +1.494`, `~+1.0 mag` `u`-excess → `M_g,ex = +15.53`, `M_u,ex = +15.89`, `(u − g)_ex = +0.36`) and steady 5-night line-free DESI `b`-arm continuum (`F_3737 = 2.93–3.50 × 10⁻¹⁷`, `6.1%` scatter, zero flare correlation with `Hα` EW) match an ultra-cool `T_eff ≈ 5,500–6,500 K` (`~3–6 Gyr`), GALEX-invisible white dwarf whose ellipsoidal inclination (`i ≈ 52°–75°`) implies `M_2 ≈ 0.69–1.09 M_☉` (with steady chromospheric Balmer continuum / lower-`i` remnant noted as a testable alternative).

---

## 1. Five-Epoch Raw DESI Pixel & Real OH Sky Verification Ledger

| Exposure (`EXPID`) | UT Date / MJD | Fiber | Phase `φ` | `v_rad` (km/s) | `Na I z-CCF` (km/s) | `Hα r-CCF` (km/s) | Real `OH sky` (km/s) | `F_z` Ratio | `Hα` EW (Å) | `F_3737` (`10⁻¹⁷`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`00087599`** | `2021-05-07` / `59342.27162` | `633` | `0.815` | `-204.72 ± 0.53` | `+0.0` | `+0.0` | `+0.00` | `1.000` | `+2.48` | `3.50` |
| **`00087936`** | `2021-05-10` / `59345.29916` | `145` | `0.054` | `+87.63 ± 0.68` | `+302.0` | `+276.0` | `-1.00` | `1.016` | `+3.98` | `3.07` |
| **`00088034`** | `2021-05-11` / `59346.14605` | `250` | `0.918` | `-109.08 ± 0.70` | `+100.0` | `+100.0` | `-0.50` | `1.006` | `+2.32` | `3.16` |
| **`00088146`** | `2021-05-12` / `59347.13513` | `407` | `0.263` | `+238.31 ± 0.58` | `+446.0` | `+444.0` | `-0.90` | `0.989` | `+5.52` | `3.29` |
| **`00090227`** | `2021-05-29` / `59364.17969` | `421` | `0.909` | `-122.83 ± 0.69` | `+74.0` | `+90.0` | `-4.25` | `1.003` | `+4.80` | `2.93` |

## 2. Zero-Free-Phase ZTF + TESS FFI Harmonics & Physical Interpretation

| Dataset | `N` | `1f cos` (`a1_cos`, mag) | `1f sin` (`a1_sin`, mag) | `2f cos` (`a2_cos`, ell+) | `2f sin` (`a2_sin`, null) |
|---|---:|---:|---:|---:|---:|
| **ZTF DR23 `zg + zr + zi`** | `1,689` | `-0.0049 (-3.19σ)` | `+0.0108 (+7.27σ)` | **`+0.0050 (+3.36σ)`** | `+0.0008 (+0.53σ)` |
| **TESScut FFI S23** | `933` | `-0.0048 (-2.45σ)` | `+0.0062 (+3.16σ)` | **`+0.0077 (+3.91σ)`** | `-0.0006 (-0.32σ)` |
| **TESScut FFI S49** | `2,790` | `-0.0065 (-1.63σ)` | `+0.0104 (+2.61σ)` | **`+0.0099 (+2.49σ)`** | `+0.0011 (+0.27σ)` |
| **TESScut FFI Combined** | `3,723` | `-0.0051 (-2.93σ)` | `+0.0070 (+4.00σ)` | **`+0.0081 (+4.63σ)`** | `-0.0003 (-0.17σ)` |
| **Joint All-ZTF + All-TESS** | **`5,412`** | — | — | **`+0.0063 ± 0.0011 (+5.57σ)`** | **`+0.0003 (+0.29σ)`** |

The negative `1f` cosine (`-0.005 mag`, opposite to hot-WD heating) rules out a hot irradiating WD, while positive `1f` sine matches relativistic Doppler beaming (`~+0.004–0.005 mag` at `K_1 = 233 km/s`) plus a tidally locked starspot. Deep `3,100–5,200 Å` quadrature spectroscopy (`Keck/LRIS`, `Gemini/GMOS`, `VLT/X-shooter`) and precision `griz` ellipsoidal photometry will directly separate a `~5,500–6,500 K` DA/DC white dwarf from chromospheric Balmer continuum and measure `M_2` to `±0.05 M_☉`.

![ELG-58 6-panel verification plate](figures/elg58_plate.png)
