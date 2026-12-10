# Telescope Follow-Up Observing Specifications (`ELG-1` through `ELG-9`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Repository:** `https://github.com/pharaouk/elg-discoveries`  
**Date:** December 10, 2026

---

## 1. Wave-1 Master Observing Target Table (`ELG-1` – `ELG-5`, Mid-IR Anomalies)

| Target | Primary Designation | RA (ICRS) | Dec (ICRS) | Optical Mag | `W3` / `W4` (Vega) | Highest-Priority Facility & Mode | Est. On-Source Time | Decisive Physical Discriminant |
|---|---|---|---|---|---:|---|---:|---|
| **`ELG-1`** | `Gaia DR4 1382999264817481088` | `15:53:37.83` (`238.40762°`) | `+40:28:45.2` (`+40.47922°`) | `G = 16.10` (`zr = 16.45`) | `10.08` / `8.34` (`2.9 / 3.9 mJy`) | **JWST MIRI LRS** (`5–14 μm`) + **Keck/HIRES or Palomar/DBSP** | `15 min` MIRI; `20 min` optical | `10 μm` silicate vapor peak (giant impact) vs. featureless `547 K` blackbody; RV + `Li I 6708 Å` |
| **`ELG-2`** | `SDSS J141627.18+355511.0` | `14:16:27.20` (`214.11333°`) | `+35:55:10.7` (`+35.91965°`) | `r = 17.17` | `10.94` / `8.70` (`1.3 / 2.8 mJy`) | **JWST MIRI MRS** (`5–28 μm`) + **Chandra ACIS-S / VLA S-band (3 GHz)** | `30 min` MRS; `10 ks` X-ray / `15 min` VLA | `7.7/11.3 μm` PAH & `[Ne V] 14.3 μm` Compton-thick AGN lines vs. smooth `~300 K` thermal continuum |
| **`ELG-3`** | `SDSS J115942.61+674249.7` | `11:59:42.57` (`179.92737°`) | `+67:42:49.7` (`+67.71381°`) | `r = 16.85` | `10.69` / `7.96` (`1.7 / 5.5 mJy`) | **JWST MIRI MRS** (`5–28 μm`) + **Chandra ACIS-S / VLA S-band (3 GHz)** | `30 min` MRS; `15 ks` X-ray / `15 min` VLA | Same diagnostic on a `5×` more massive (`1.1×10¹¹ M_☉`) pure De Vaucouleurs giant elliptical |
| **`ELG-4`** | `Gaia DR4 1227155036451758208` | `14:16:35.63` (`214.14846°`) | `+13:59:34.8` (`+13.99301°`) | `G = 13.41` | `8.84` / `6.58` (`9.2 / 19.6 mJy`) | **JWST MIRI `F1280W`/`F1800W`** (`0.4"`) or **ALMA Band 7** + **Keck/HIRES** | `5 min` MIRI / `10 min` ALMA; `10 min` opt | Sub-arcsecond astrometric alignment (`183 K` circumstellar disk/ring vs. optically dark `<1"` DOG) + `Li I`/`Hα` |
| **`ELG-5`** | `Gaia DR4 1692783985883621376` | `12:04:32.19` (`181.13412°`) | `+76:33:04.7` (`+76.55131°`) | `G = 14.75` | `10.10` / `8.12` (`2.9 / 4.7 mJy`) | **JWST MIRI `F1280W`/`F1800W`** (`0.4"`) or **NOEMA / SMA `1.3 mm`** *(northern circumpolar at `Dec = +76.6°`)* | `8 min` MIRI / `25 min` NOEMA | Sub-arcsecond alignment (`~5-Gyr` `180 K` bound ring/structure vs. optically dark background DOG) |

---

## 2. Diagnostic Decision Matrix

1. **`ELG-1` (Co-Moving Oscillating `547 K` M2V Dwarf):**
   - **Silicate emission at `9.7 / 18 μm` (`JWST MIRI LRS`) + optical youth/RV diagnostics (`Hα`, `Li I 6708 Å`):** Confirms a post-giant-impact silicate vapor/debris cloud (`ASASSN-21qj` / `ID8` analog) around an older field M dwarf.
   - **Smooth featureless `547 K` blackbody continuum across `5–14 μm` with single-star mature RV and zero `Li I`:** Strongly disfavors standard micron-scale silicate collision dust and prioritizes multi-epoch MIR monitoring.
2. **`ELG-2` & `ELG-3` (Passive Warm-MIR Ellipticals — `2 / 36,252` in SDSS DR18):**
   - **Strong `7.7/11.3 μm` PAH or high-ionization `[Ne V] 14.3/24.3 μm` lines (`JWST MIRI MRS`) or hard X-ray (`Chandra` `2–8 keV`) / `VLA 3 GHz` core detection:** Confirms a heavily obscured (`A_V > 5`) Compton-thick AGN torus or buried nuclear starburst.
   - **Null X-ray/radio detection + smooth, PAH-weak, `[Ne V]`-free `~250–350 K` mid-IR continuum across `5–28 μm`:** Isolates an exceptionally rare class of quiescent warm-MIR elliptical galaxies requiring resolved mid-IR imaging.
3. **`ELG-4` & `ELG-5` (`180–183 K` Mature Dwarfs):**
   - **Offset sub-arcsecond centroid (`> 0.3"`) in `JWST MIRI F1280W` or `ALMA` (`ELG-4`) / `NOEMA` (`ELG-5`):** Confirms a rare chance alignment with an optically invisible dusty submillimeter galaxy.
   - **Point-source or symmetric disk alignment (`< 0.1"`) centered on the Gaia DR4 star:** Confirms an extreme `180 K` circumstellar emitter (`f_IR = 1.2%–1.8%`) around a mature (`~5 Gyr` for `ELG-5`) K/M dwarf.

---

## 3. Wave-2 Observing Target Table (`ELG-6` – `ELG-9`, Gaia DR4 Compact-Object Binaries)

| Target | Gaia DR4 Source ID | RA / Dec (ICRS) | `G` Mag & SpType | Orbit (`P`, `e`, `m2`) | Pred. `K1` | Recommended Facility & Mode | Est. Time (2 Epochs) | Decisive Confirmation Test |
|---|---|---|---|---|---:|---|---:|---|
| **`ELG-6`** | `2244790053399892608` | `303.36706°, +64.66653°` | `G = 15.23` (`G4V`) | `67.45 d`, `e = 0.197`, **`1.94 [1.74, 2.15] M_☉`** | **`37.0 km/s`** | **Keck HIRES / Gemini-N MAROON-X** (`R ≥ 30,000`) | `2 × 15 min` (spaced `~34 d`) | Direct `~74 km/s` peak-to-peak RV lock confirms massive NS / mass-gap-edge remnant & rules out SB2 |
| **`ELG-7`** | `5400670862165771008` | `166.82496°, -36.11455°` | `G = 16.31` (`K1V`) | `422.77 d`, `e = 0.361`, **`1.90 [1.60, 2.26] M_☉`** | **`27.6 km/s`** | **VLT UVES / Magellan MIKE** (`R ≥ 25,000`) | `2 × 25 min` (spaced `~150 d`) | Confirms `K1 ≈ 28 km/s` reflex orbit around zero-jitter massive neutron star; MeerKAT L-band pulsar search |
| **`ELG-8`** | `5382685703794320768` | `172.74030°, -42.06858°` | `G = 16.16` (`G6V`) | `313.46 d`, `e = 0.505`, **`1.70 [1.48, 1.94] M_☉`** | **`35.3 km/s`** | **VLT UVES / Magellan MIKE** (`R ≥ 25,000`) | `2 × 25 min` (near periastron) | Captures steep `i = 80.3°`, `e = 0.51` `~71 km/s` peak-to-peak RV swing around zero-jitter NS; MeerKAT pulsar search |
| **`ELG-9`** | `3715719801411960320` | `200.43509°, +3.76885°` | `G = 15.62` (`G5V`) | `1,156.28 d`, `e = 0.609`, **`1.63 [1.49, 1.79] M_☉`** | **`15.3 km/s`** | **Keck HIRES / VLT UVES** (`R ≥ 20,000`) | `2 × 20 min` (near periastron) | Captures steep `e = 0.61` periastron RV swing for a high-latitude (`b = +65.5°`) halo/thick-disk dormant NS |

### Wave-2 Scientific Priority Note
- **`ELG-6` (`m2 = 1.94 [1.74, 2.15] M_☉`, `P = 67.45 d`, `G = 15.23`)** is the highest-priority immediate follow-up target: its short `67-day` period enables full orbital phase coverage in a single observing semester, its Gaia DR4 RVS error (`4.73 km/s` across `49` transits) already independently confirms strong orbital reflex motion matching the predicted `3.74 km/s` scatter of a `K1 = 37.0 km/s` orbit, and its mass probes the upper neutron-star / lower mass-gap boundary (`~2.0 M_☉`).
- **`ELG-8` (`m2 = 1.70 M_☉`, `P = 313.5 d`, `i = 80.3°`, `0.000 mas` jitter)** offers the second-largest radial-velocity amplitude (`K1 = 35.3 km/s`, `71 km/s` peak-to-peak) and sits only `7.4°` on the sky from `ELG-7`, enabling joint southern-hemisphere VLT UVES / Magellan MIKE + MeerKAT scheduling.
