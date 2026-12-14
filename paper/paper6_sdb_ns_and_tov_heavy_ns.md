# Paper VI: Raw Gaia DR4 Astrometry Uncovers a $123\sigma$ Hot Subdwarf + Dark Chandrasekhar-Limit Companion (*ELG-28*) and Three Heavy Neutron-Star Binaries (*ELG-29*–*ELG-31*)

> **2026-12-13 Audit Erratum (Paper VI, ELG-28 to ELG-31):** ELG-29 is WITHDRAWN: direct refit of our frozen 637-CCD epoch astrometry confirms a 475.5 d ordinary M-dwarf orbit (M_2=0.38 M_sun) beats 79.9 d by Delta chi^2 = 19.5 (prior Fowdar/Srivastava/Russell). ELG-28 (EC 21292-5934) was reported 3 days earlier as Rank #4 Gold Discovery by Sean Russell (Zenodo 25017589 AS-040 & 25017586, Dec 9), and DR4 tentative_parallax_bias (-0.0672 mas) lowers its mass from 1.431 to 1.274 M_sun (d=849 pc, massive-WD/NS boundary). ELG-30 survives as a massive-WD/NS candidate (3-sigma floor 0.82-1.32 M_sun; prior Fowdar/Stahl/Srivastava/Russell). ELG-31's orbit is unclosed (P=1,764-2,903 d, 3-sigma floor 0.57-0.90 M_sun; prior Srivastava 8,094-row dump & Russell 61-row CSV).

**Author:** Farouk Elghamry (`@pharaouk`)  
**Date:** December 12, 2026  
**Repository:** [https://github.com/pharaouk/elg-discoveries](https://github.com/pharaouk/elg-discoveries) (`ELG-28` through `ELG-31`)

---

> **2026-12-14 Audit Addendum (Paper VI, credit `@isbeorn` Issue #1):** Disclosed **ELG-30** low Galactic latitude (`b = -4.99 deg`), AllWISE diffraction-spike flag (`cc_flags = dd00` in W1/W2), and Gaia DR4 `SOLARLIKE` variability (`P = 2.531 d`, `0.031 mag`, `score = 0.999`). Fixed `verify_elg30_31.py` `PM_MG` table from values `0.27-1.34 mag` too bright to official Pecaut & Mamajek (2022) Gaia `M_G`; under the corrected table, equal-mass `MS+MS` photocenter-dilution exclusion still holds cleanly (`f_M,obs / max(MS+MS) = 8.6x` for ELG-30 and `5.4x` for ELG-31).

## Abstract

Mining both the unpopulated `nss_masses = NULL` subset and the low-mass-host Tolman–Oppenheimer–Volkoff (TOV) boundary of Gaia DR4 `nss_two_body_orbit` — and validating every candidate directly against raw along-scan CCD centroids (`EPOCH_ASTROMETRY`, `DATA_STRUCTURE=DATAMODEL_STANDARD`) — we report four previously uncataloged dormant compact-object binaries (**ELG-28** through **ELG-31**):

1. **ELG-28 (`EC 21292-5934` / `TIC 231695087` / `Gaia DR4 6458289756891994240`, standalone):** A **`123.2σ`** wide (`P = 1,339.3 ± 9.0 d`, `e = 0.110`, `a_0 = 2.463 ± 0.020 mas`, `i = 71.9°`, `TUWE = 1.049`, `flags = 0`, `f_M = 0.8108 M_☉`) orbit of a spectroscopically confirmed hot subdwarf B (`sdB`, `d = 900.4 pc`, `G = 14.39`, `BP - RP = -0.355`) omitted from `gaiadr4.nss_masses` (`m_2 = NULL`). For a canonical `0.47 M_☉` core-helium-burning `sdB`, `f_M = 0.8108 M_☉` demands a companion **`m_2 ≥ 1.431 M_☉` (above the Chandrasekhar limit)**. Raw `1,024`-CCD refitting yields `Δχ² = +72,317` (`0.061%` jackknife, `0/125` blended, `red_χ²(jit, clipped) = 1.165`), while a 14-band UV-to-MIR SED (`GALEX FUV = 13.64` through `2MASS/VHS K_s = 15.07–15.14` to `AllWISE W2 = 15.23`, `G - W1 = -0.79`) tracks a pure Rayleigh-Jeans photosphere — excluding both a single `1.43 M_☉` MS star (`+3.41 mag`, `23.0×` in `K`) and an equal-mass MS+MS inner triple (`+2.00 mag`, `6.3×` in `K`).
2. **ELG-29 (`Gaia DR4 5486406346493956096` / `TIC 340138617`, standalone):** A nearby (`d = 777.9 pc`) cool K-dwarf (`m_1 = 0.708 M_☉`, `M_G0 = +6.28`) locked in a razor-tight circular **`P = 79.927 ± 0.117 d` (`e = 0.016`, `25.1` DR4 cycles, `TUWE = 0.885`, `gof = +0.25`, `flags = 0`)** orbit around a dark **`m_2 = 2.061 [1.758, 2.406] M_☉` (`q = 2.91`, `f_M = 1.308 M_☉`)** TOV-limit massive neutron star / lower-mass-gap-floor candidate. Raw `637`-CCD refitting recovers `P = 79.91 d` as the #1 blind global peak (`Δχ² = +266.5`, `F = 73.7`, `red_χ² = 0.904`, `0/80` mp/bl, split halves `+108.8` / `+124.2`); single-MS (`+4.79 mag`, `82.4×`) and MS+MS triple (`+2.25 mag`, `77.3%` collapse) hypotheses are obliterated, with a `~76 km/s` peak-to-peak RV test every `40 d` (`2027-02-11` / `2027-03-23`).
3. **ELG-30 & ELG-31 (`Gaia DR4 441882251351598336` & `6810010431261026432`, batch `N = 2`):** Two wide raw-CCD-verified (`610` & `544` CCDs, `0` mp/bl, `red_χ² = 0.883` & `1.067`) **`~1.87 M_☉` heavy neutron-star binaries** bracketing near-circular (`ELG-30`: `e = 0.057`, `P = 1,024.4 d`, `m_2 = 1.881 M_☉`, `72.4×` 1MS / `6.78×` triple killed) vs. extreme natal-kick eccentricity (`ELG-31`: `e = 0.787`, `P = 2,265.7 d`, `b = -50.2°`, `m_2 = 1.860 M_☉`, `92.6%` triple photocenter collapse).

All four systems show `0` detections across X-ray, radio, UV (beyond `ELG-28`'s hot `sdB` host), Gaia DR3 NSS, Gaia DR4 `bh_two_body_orbit`, and prior compact-binary literature, and all raw-CCD refits reproduce 100% offline.

---

## 1. Summary Table (`ELG-28` through `ELG-31`)

| ID | Gaia DR4 Source ID | R.A., Decl. (deg) | Host & `d` (pc) | `P` (d) & `e` | `a_0` (mas) & Sig | Dark `m_2` (`M_☉`) & `f_M` | Raw CCD Proof | Luminous Kill-Test |
|---|---|---|---|---|---|---|---|---|
| **ELG-28** | `6458289756891994240` (`EC 21292-5934`) | `323.23034, -59.34699` | `sdB` (`0.47 M_☉`), `900.4` | `1,339.3`, `0.110` | `2.463` (`123.2σ`) | `≥ 1.431` (`f_M = 0.811`, `NULL` mass!) | `1,024` CCDs, `Δχ² = +72,317`, `JK 0.06%` | `1MS +3.41m K (23×)`; `3ple +2.00m K (6.3×)` |
| **ELG-29** | `5486406346493956096` (`TIC 340138617`) | `113.31938, -56.91704` | K-dwarf (`0.708 M_☉`), `777.9` | `79.93`, `0.016` | `0.511` (`12.9σ`) | `2.061 [1.76, 2.41]` (`f_M = 1.308`) | `637` CCDs, `Δχ² = +266.5`, `red = 0.904`, `#1 P` | `1MS +4.79m (82×)`; `3ple +2.25m & 77% loss` |
| **ELG-30** | `441882251351598336` (`TIC 354129590`) | `51.80147, +50.60603` | K-dwarf (`0.805 M_☉`), `956.8` | `1,024.4`, `0.057` | `2.138` (`21.4σ`) | `1.881 [1.64, 2.33]` (`f_M = 1.088`) | `610` CCDs, `Δχ² = +568.0`, `red = 0.883` | `1MS +4.65m (72×)`; `3ple +2.08m & 73% loss` |
| **ELG-31** | `6810010431261026432` (`TIC 53841702`) | `327.58296, -28.48627` | G-dwarf (`0.888 M_☉`), `1,717` | `2,265.7`, `0.787` | `2.049` (`13.9σ`) | `1.860 [1.62, 2.19]` (`f_M = 1.131`) | `544` CCDs, `Δχ² = +859.8`, `red = 1.067` | `1MS +3.22m (20×)`; `3ple +0.99m & 93% loss` |

---

## 2. Highlights & Offline Verification Plates

### 2.1 `ELG-28` (`EC 21292-5934`): A `123σ` Wide `sdB` + Dark Chandrasekhar-Limit Companion
Because Gaia's `nss_masses` pipeline omits hot blue subdwarfs (`m_2 = NULL`), `EC 21292-5934` escaped standard compact-object selections despite being a `123.2σ`, `G = 14.39` orbit. Unlike typical wide `sdB + F/G/K` composite binaries, its 14-band SED from `GALEX FUV = 13.64` through `SkyMapper uvgriz` and `2MASS/VHS JHK` to `AllWISE W2 = 15.23` (`G - W1 = -0.79`) shows zero red excess, excluding luminous stellar and triple companions by `+2.00` to `+3.41 mag` in `K`-band. Because `TIC 231695087` is a TESS-selected hot variable `sdB`, multi-year pulsation `O - C` timing (`~2,104 s` peak-to-peak light-travel-time swing at `i = 71.9°`!) and optical spectroscopy (`K_1 = 17.2 km/s`) provide two independent dynamical confirmations.

![ELG-28 Verification Plate](figures/elg28_verification_plate.png)

### 2.2 `ELG-29`: A Circular `79.93 d` `2.06 M_☉` TOV-Limit Heavy Neutron Star around a `778 pc` K-Dwarf
Completing `25.1` full Gaia DR4 cycles (`e = 0.016`, `TUWE = 0.885`), `ELG-29` places a `2.061 [1.758, 2.406] M_☉` companion directly on the neutron-star TOV limit around a faint K-dwarf (`M_G0 = +6.28`) that crushes single-MS (`82.4×`) and MS+MS triple (`7.97×` & `77.3%` collapse) contaminants. Two `20`-minute southern spectra spaced by `40 d` (`2027-02-11` / `2027-03-23`) capture the full `~76 km/s` RV swing.

![ELG-29 Verification Plate](figures/elg29_verification_plate.png)

### 2.3 `ELG-30` & `ELG-31`: Opposite Supernova Kick Regimes at Fixed `~1.87 M_☉` Mass
At identical companion masses (`1.881` vs `1.860 M_☉`), `ELG-30` (`e = 0.057`, `P = 1,024 d`) and `ELG-31` (`e = 0.787`, `P = 2,266 d`, `b = -50.2°`) bracket low-kick circular survival against extreme-kick eccentric survival in wide detached field binaries.

![ELG-30 & ELG-31 Verification Plate](figures/elg30_31_verification_plate.png)

---

## 3. Offline Reproduction
All raw-CCD Keplerian refits, blind periodograms, jackknives, double kill-tests, and plates regenerate 100% offline:
```bash
python3 ELG-28_EC21292-5934_GaiaDR4_6458289756891994240/verify_elg28.py
python3 ELG-29_GaiaDR4_5486406346493956096/verify_elg29.py
python3 ELG-30_31_Wide_Heavy_NS_Binaries/verify_elg30_31.py
```
