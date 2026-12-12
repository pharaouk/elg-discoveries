# Telescope Follow-Up Observing Specifications (`ELG-1` through `ELG-26`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Repository:** `https://github.com/pharaouk/elg-discoveries`  
**Date:** December 11, 2026

---

## 1. Wave-1 Master Observing Target Table (`ELG-1` – `ELG-5`, Mid-IR Anomalies)

| Target | Primary Designation | RA (ICRS) | Dec (ICRS) | Optical Mag | `W3` / `W4` (Vega) | Highest-Priority Facility & Mode | Est. On-Source Time | Decisive Physical Discriminant |
|---|---|---|---|---|---:|---|---:|---|
| **`ELG-1`** | `Gaia DR4 1382999264817481088` | `15:53:37.83` (`238.40762°`) | `+40:28:45.2` (`+40.47922°`) | `G = 16.10` (`zr = 16.45`) | `10.08` / `8.34` (`2.9 / 3.9 mJy`) | **JWST MIRI LRS** (`5–14 μm`) + **Keck/HIRES or Palomar/DBSP** | `15 min` MIRI; `20 min` optical | `10 μm` silicate vapor peak (giant impact) vs. featureless `547 K` blackbody; RV + `Li I 6708 Å` |
| **`ELG-2`** | `SDSS J141627.18+355511.0` | `14:16:27.20` (`214.11333°`) | `+35:55:10.7` (`+35.91965°`) | `r = 17.17` | `10.94` / `8.70` (`1.3 / 2.8 mJy`) | **JWST MIRI MRS** (`5–28 μm`) + **Chandra ACIS-S / VLA S-band (3 GHz)** | `30 min` MRS; `10 ks` X-ray / `15 min` VLA | `7.7/11.3 μm` PAH & `[Ne V] 14.3 μm` Compton-thick AGN lines vs. smooth `~300 K` thermal continuum |
| **`ELG-3`** | `SDSS J115942.61+674249.7` | `11:59:42.57` (`179.92737°`) | `+67:42:49.7` (`+67.71381°`) | `r = 16.85` | `10.69` / `7.96` (`1.7 / 5.5 mJy`) | **JWST MIRI MRS** (`5–28 μm`) + **Chandra ACIS-S / VLA S-band (3 GHz)** | `30 min` MRS; `15 ks` X-ray / `15 min` VLA | Same diagnostic on a `5×` more massive (`1.1×10¹¹ M_☉`) pure De Vaucouleurs giant elliptical |
| **`ELG-4`** | `Gaia DR4 1227155036451758208` | `14:16:35.63` (`214.14846°`) | `+13:59:34.8` (`+13.99301°`) | `G = 13.41` | `8.84` / `6.58` (`9.2 / 19.6 mJy`) | **JWST MIRI `F1280W`/`F1800W`** (`0.4"`) or **ALMA Band 7** + **Keck/HIRES** | `5 min` MIRI / `10 min` ALMA; `10 min` opt | Sub-arcsecond astrometric alignment (`183 K` circumstellar disk/ring vs. optically dark `<1"` DOG) + `Li I`/`Hα` |
| **`ELG-5`** | `Gaia DR4 1692783985883621376` | `12:04:32.19` (`181.13412°`) | `+76:33:04.7` (`+76.55131°`) | `G = 14.75` | `10.10` / `8.12` (`2.9 / 4.7 mJy`) | **JWST MIRI `F1280W`/`F1800W`** (`0.4"`) or **NOEMA / SMA `1.3 mm`** *(northern circumpolar at `Dec = +76.6°`)* | `8 min` MIRI / `25 min` NOEMA | Sub-arcsecond alignment (`~5-Gyr` `180 K` bound ring/structure vs. optically dark background DOG) |

### Wave-1 Diagnostic Decision Matrix
1. **`ELG-1` (Co-Moving Oscillating `547 K` M2V Dwarf):** Silicate emission at `9.7 / 18 μm` (`JWST MIRI LRS`) + optical youth/RV diagnostics confirms a post-giant-impact silicate vapor/debris cloud (`ASASSN-21qj` / `ID8` analog) around an older field M dwarf; a smooth featureless `547 K` continuum with single-star mature RV and zero `Li I` disfavors standard micron-scale silicate dust and prioritizes multi-epoch MIR monitoring.
2. **`ELG-2` & `ELG-3` (Passive Warm-MIR Ellipticals — `2 / 36,252` in SDSS DR18):** Strong `7.7/11.3 μm` PAH or `[Ne V] 14.3/24.3 μm` (`JWST MIRI MRS`) or hard X-ray (`Chandra`) / `VLA 3 GHz` core detection confirms a heavily obscured (`A_V > 5`) Compton-thick AGN torus or buried nuclear starburst; null X-ray/radio + smooth, PAH-weak, `[Ne V]`-free continuum isolates an exceptionally rare class of quiescent warm-MIR ellipticals.
3. **`ELG-4` & `ELG-5` (`180–183 K` Mature Dwarfs):** An offset sub-arcsecond centroid (`> 0.3"`) in `JWST MIRI F1280W` or `ALMA`/`NOEMA` confirms a chance alignment with an optically dark sub-mm galaxy; alignment `< 0.1"` centered on the Gaia DR4 star confirms an extreme `180 K` circumstellar emitter (`f_IR = 1.2%–1.8%`) around a mature (`~5 Gyr` for `ELG-5`) K/M dwarf.

---

## 2. Wave-2 & Wave-5 Compact-Object Binaries (`ELG-6` – `ELG-9`, `ELG-21`, `ELG-22`)

| Target | Gaia DR4 Source ID | RA / Dec (ICRS) | `G` Mag & SpType | Orbit (`P`, `e`, `m_2`) | Pred. `K_1` | Recommended Facility & Mode | Est. Time (2 Epochs) | Decisive Confirmation Test |
|---|---|---|---|---|---:|---|---:|---|
| **`ELG-6`** | `2244790053399892608` | `303.36706°, +64.66653°` | `G = 15.23` (`G4V`) | `67.45 d`, `e = 0.197`, **`1.94 [1.74, 2.15] M_☉`** | **`37.0 km/s`** | **Keck HIRES / Gemini-N MAROON-X** (`R ≥ 30,000`) + **GBT/FAST** | `2 × 15 min` (spaced `~34 d`) | Direct `~74 km/s` peak-to-peak RV lock confirms massive NS / mass-gap-edge remnant & rules out SB2 |
| **`ELG-7`** | `5400670862165771008` | `166.82496°, -36.11455°` | `G = 16.31` (`K1V`) | `422.77 d`, `e = 0.361`, **`1.90 [1.60, 2.26] M_☉`** | **`27.6 km/s`** | **VLT UVES / Magellan MIKE** (`R ≥ 25,000`) + **MeerKAT L-band** | `2 × 25 min` (spaced `~150 d`) | Confirms `K_1 ≈ 28 km/s` reflex orbit around zero-jitter massive neutron star; radio pulsar search |
| **`ELG-8`** | `5382685703794320768` | `172.74030°, -42.06858°` | `G = 16.16` (`G6V`) | `313.46 d`, `e = 0.505`, **`1.70 [1.48, 1.94] M_☉`** | **`35.3 km/s`** | **VLT UVES / Magellan MIKE** (`R ≥ 25,000`) + **MeerKAT L-band** | `2 × 25 min` (near periastron) | Captures steep `i = 80.3°`, `e = 0.51` `~71 km/s` peak-to-peak RV swing around zero-jitter NS |
| **`ELG-9`** | `3715719801411960320` | `200.43509°, +3.76885°` | `G = 15.62` (`G5V`) | `1,156.28 d`, `e = 0.609`, **`1.63 [1.49, 1.79] M_☉`** | **`15.3 km/s`** | **Keck HIRES / VLT UVES** (`R ≥ 20,000`) | `2 × 20 min` (near periastron) | Captures steep `e = 0.61` periastron RV swing for high-latitude (`b = +65.5°`) halo/thick-disk dormant NS |
| **`ELG-21`** | `2136089207143596160` | `293.35286°, +51.59949°` | `G = 17.21` (`M4V`, `188.7 pc`) | `1,341.52 d`, `e = 0.050`, **`0.484 [0.474, 0.495] M_☉`** | **`9.8 km/s`** | **Keck HIRES/NIRSPEC** or **HST/COS + WFC3 UVIS** | `2 × 25 min` RV; `1 orbit` UV | Confirms `9.8 km/s` circular orbit & constrains cooling age (`T_eff < 7,000 K`) of nearby `0.484 M_☉` cool WD |
| **`ELG-22`** | `2106526225689672576` | `285.99539°, +45.95913°` | **`G = 13.90`** (`F7V`, `1,012 pc`) | `1,362.58 d`, **`e = 0.680`**, **`0.995 [0.947, 1.042] M_☉`** | **`16.9 km/s`** | **Keck HIRES / HARPS-N / TRES** (`R ≥ 30,000`) + **Keck NIRES** | `2 × 10 min` optical; `15 min` NIR | Sharp `i = 78.9°`, `e = 0.68` periastron RV confirmation + NIR line-profile test ruling out inner `0.50+0.50 M_☉` M-dwarf pair |

### Compact-Binary Priority Notes
- **`ELG-6` (`P = 67.45 d`, `m_2 = 1.94 M_☉`, `G = 15.23`)** is the fastest semester-scale NS confirmation target (`K_1 = 37.0 km/s`, already echoed by Gaia DR4 RVS `err = 4.73 km/s` over `49` transits).
- **`ELG-22` (`G = 13.90`, `P = 1,362.6 d`, `e = 0.680`, `m_2 = 0.995 M_☉`)** is the brightest target in the compact-binary cohort and requires only `10 min` per epoch on `4m–10m` echelle spectrographs to confirm `K_1 = 16.9 km/s` (echoed by Gaia DR4 RVS `err = 4.86 km/s` over `51` transits) and test ultra-massive ONe WD / low-mass NS vs. inner M-dwarf triple.
- **`ELG-7` & `ELG-8`** sit only `7.4°` apart in Centaurus, enabling joint southern-hemisphere VLT UVES / Magellan MIKE + MeerKAT pulsar campaigns.

---

## 3. Wave-3 & Wave-4 Extragalactic DESI DR1 Targets (`ELG-10`, `ELG-12`, `ELG-14`, `ELG-18`)

| Target | Primary Designation | RA / Dec (ICRS) | Mag & Redshift | Key Archival Signature | Highest-Priority Facility & Mode | Est. Time | Decisive Physical Discriminant |
|---|---|---|---|---|---|---:|---|
| **`ELG-10`** | `DESI J165842.6+310400` | `254.67751°, +31.06672°` | `G = 20.63`, `z = 1.5955 / 1.5948` | `5.52"` lensless twin (`47 kpc`, `Δv = 88 km/s`, `r_raw = 0.913`, `0` DECam lens) | **Keck NIRC2 AO (`Ks`)** or **HST WFC3/IR** + **Keck LRIS** | `20 min` NIR; `30 min` spec | Searches gap for optically faint `z > 0.8` lens galaxy; checks time-delayed vs. independent flux variability |
| **`ELG-12`** | `DESI J082037.6+020805` | `125.15672°, +2.13475°` | `G = 21.14`, `z = 2.8839 / 2.8844` | **Achromatic `9.11"` lensless twin (`72 kpc`, `Δv = 35 km/s`, `R/B = 0.973`, `gap SNR = 0.55`, `Lyα` forest `r = 0.514`)** | **JWST NIRCam (`F150W/F277W`)** or **Keck NIRC2 AO** + **VLT X-shooter** (`2` ep) | `15 min` NIRCam; `2 × 45 min` spec | Detects/rules out a high-`z` dark cluster/group lens inside the `9.11"` gap; resolves `R > 6,000` transverse `Lyα` forest absorption & time-delay coherence |
| **`ELG-14`** | `DESI J021903.3+121118` | `34.76376°, +12.18840°` | `G = 20.26`, `z = 2.0704` | Rescued reddened CSS radio quasar (`19.6 -> 8.09 mJy`, `α = -1.16`, `W1-W2 = +1.06`) | **Keck NIRES / Gemini GNIRS (`JHK`)** + **VLBA `1.4/5 GHz`** | `30 min` NIR; `1 hr` VLBA | Measures rest-frame `Hβ`/`[O III]` `M_BH` & outflow kinematics; VLBA resolves compact `< 1 kpc` young CSS jet |
| **`ELG-18`** | `DESI J085741.3+691048` | `134.42192°, +69.18014°` | `G = 20.57`, `z = 1.8999` | Rescued extreme 4-trough `LoBAL` (**`BI_CIV = 14,771 km/s`**, `99.5%` sat, `W1-W2 = +1.60`) | **Keck NIRES / Gemini GNIRS (`JHK`)** + **Keck LRIS** (2nd epoch) | `30 min` NIR; `25 min` opt | Measures systemic `Hβ`/`[O III]` redshift & Eddington ratio; tests BAL trough variability (`Δt ~ 3–5 yr` vs. DESI) |

---

## 4. Wave-3, Wave-4 & Wave-5 Galactic Dynamics Targets (`ELG-11`, `ELG-13`, `ELG-15` – `ELG-17`, `ELG-19`, `ELG-20`)

| Target | Gaia DR4 Source ID | RA / Dec (ICRS) | `G` & Dist. | Class & Key Verified Metric | Highest-Priority Facility & Mode | Est. Time | Decisive Confirmation Test |
|---|---|---|---|---|---|---:|---|
| **`ELG-11`** | `1121130435856384512` (`TIC 198083655`) | `141.56194°, +73.53978°` | `14.87` (`608.5 pc`) | Ultra-eccentric `K4V+K4V` EB (`P = 40.98 d`, **`e = 0.673`**, `3.17 h` vs `10.25 h`) | **Keck HIRES / Gemini-N MAROON-X / HARPS-N** (`R ≥ 40,000`) | `4 × 15 min` (quadratures + peri) | Double-lined (`SB2`) dynamical masses & radii (`< 1%`) to test K-dwarf inflation & apsidal precession (`dω/dt`) |
| **`ELG-13`** | `5008051168444580608` | `22.94969°, -41.10045°` | **`12.77`** (`241.7 pc`) | Nearby twin `K1V+K1V` EB (`P = 30.61 d`, `φ_sec = 0.5023`, `8 yr` lock) | **ESO 2.2m FEROS / CTIO CHIRON / HARPS** (`R ≥ 40,000`) | `4 × 10 min` | `< 1%` dynamical masses/radii for bright isolated wide K1V twin benchmark |
| **`ELG-15`** | `2925474440614717312` | `100.19254°, -23.05979°` | `16.69` (`1.70 kpc`) | Unbound orphan HVS `G5V` (`v_GC(RV=0) = 602.0 km/s`, `RUWE = 1.026`) | **Magellan MIKE / VLT X-shooter / Keck ESI** | `20 min` | Measures `RV` for full 6D backward orbit + `[Fe/H]`, `[α/Fe]` origin tag (LMC/GC/cluster/D⁶) |
| **`ELG-16`** | `2834349940557361152` | `339.32085°, +19.88989°` | **`14.55`** (`2.04 kpc`) | Bright unbound orphan HVS `F2` (`v_GC(RV=0) = 577.9 km/s`, `26.8σ` plx, `2,673` flat ZTF) | **Keck HIRES / VLT UVES** (`R ≥ 30,000`) | `10 min` | Highest-SNR chemical tagging (`[α/Fe]`, `Ba/Eu`, `v sin i`) + full 6D `RV` lock |
| **`ELG-17`** | `6739963161094198528` | `295.17112°, -37.26168°` | `15.77` (`3.22 kpc`) | **`710.5 km/s`** pure retrograde orphan HVS (`v_y = -705 km/s`, `0.07σ` DR3->DR4 lock) | **Magellan MIKE / VLT UVES** (`R ≥ 25,000`) | `20 min` | Measures full 6D speed (likely `> 710 km/s`!) + chemical abundances to test extragalactic vs. `D⁶` ejection |
| **`ELG-19`** | `5678992473885604096` | `142.81184°, -17.55855°` | `16.49` (`1.97 kpc`) | **RV-independent unbound HVS (`v_gal ≥ 564.7 km/s` ALL RVs)**, `487` flat ZTF | **Magellan MIKE / VLT X-shooter / Keck ESI** | `20 min` | Locks exact 3D launch vector (`RV`) & chemical fingerprint of guaranteed unbound star |
| **`ELG-20`** | `6523504127999377024` | `359.68768°, -50.69278°` | `15.49` (`2.06 kpc`) | **6D DR4-RV-confirmed unbound halo HVS (`RV = +204.3 ± 7.0`, `v_gal = 574.9 km/s`)** | **Magellan MIKE / VLT UVES** (`R ≥ 30,000`) | `15 min` | High-resolution `[α/Fe]`, `Li`, `C/N`, `r`-process chemical forensics of an already-6D-confirmed plunging halo interloper |

---

## 5. Wave-6 Extreme-Eccentricity Halo Compact Remnants & `< 25 pc` Direct-Imaging Batch (`ELG-23` – `ELG-26`)

| Target | Gaia DR4 Source ID | RA / Dec (ICRS) | `G` & Dist. | Orbit / Kinematic Signature | Highest-Priority Facility & Mode | Est. Time | Decisive Confirmation Test |
|---|---|---|---|---|---|---:|---|
| **`ELG-23`** | `1300098832567037568` | `252.37502°, +24.67728°` | `15.72` (`792.6 pc`, `[M/H] = -1.22`) | **`88.6σ`, `1.75`-orbit `P = 1,149.5 d`, `e = 0.823`, `m_2 = 1.249 M_☉` (double MS & MS+MS triple excluded)** | **Keck HIRES / Gemini-N MAROON-X / HARPS-N** + **GBT / FAST** | `3 × 20 min` (**Apr–Jun 2027!**) | Captures the razor-sharp **`ΔRV = 34.1 km/s` periastron whip on `2027-05-18` (MJD `61543.9`)**, locking `e = 0.823`, `m_2 = 1.25 M_☉`, and halo `[α/Fe]` chemistry |
| **`ELG-24`** | `1523197786317099008` | `197.45721°, +39.22168°` | `15.36` (`578.9 pc`, `b = +77.3°`) | **`0.000 mas` jitter NGP `e = 0.858`, `P = 2,628.8 d`, `m_2 = 1.337 M_☉` Chandrasekhar-edge (92% triple collapse)** | **Keck HIRES / HARPS-N / LBT PEPSI** + **GBT / FAST** | `2 × 20 min` (+ `2030` peri) | Measures baseline RV & `[α/Fe]` now and locks `K_1 = 16.2 km/s` (`ΔRV = 32.5 km/s`) through `2030-09-10` periastron; radio pulsar search |
| **`ELG-25`** | `5357217647259627648` (`PM J10326-5255`) | `158.16552°, -52.91729°` | `15.58` (`24.71 pc`, `M5.5V`, `K = 11.01`) | **`441.1σ` `JerkColour` (`|a|=7.21, |j|=3.17`), `ΔM_K = +0.054m`, dark `~50 M_Jup` at `0.132"` (`3.25 AU`)** | **VLT SPHERE (`IRDIS H23/K12`) / ERIS** or **JWST NIRCam / Roman CGI** | `30 min` AO / `15 min` JWST | Direct imaging of a dynamically weighed `~50 M_Jup` dark companion at `0.132"` (`3.25 AU`) on the sky plane |
| **`ELG-26`** | `5207997014358306816` (`SCR J0723-8015`) | `110.98651°, -80.25143°` | `15.03` (`16.32 pc`, `M6V`, `K = 10.44`) | **`456.2σ` `JerkColour` (`|a|=6.53, |j|=1.57`), `ΔM_K = +0.269m`, dark `~65 M_Jup` at `0.294"` (`4.79 AU`)** | **VLT SPHERE (`IRDIS H23/K12`) / ERIS** or **JWST NIRCam / Roman CGI** | `25 min` AO / `15 min` JWST | Wide `0.294"` (`4.79 AU`) separation at just `16.3 pc` — immediate direct-imaging benchmark for cool brown-dwarf / ultracool companion atmospheres |

### Wave-6 Priority Note
- **`ELG-23`'s `2027-05-18` periastron passage (`MJD 61543.9`, `r_peri = 0.468 AU`)** is the single most time-critical northern spectroscopic window in the catalog: because `e = 0.8233`, almost the entire **`34.1 km/s` RV swing** occurs inside a narrow `~60`-day window centered on **May 18, 2027** (when Hercules transits overhead in the northern spring sky!). Three `20`-minute `R ≥ 30,000` spectra in April, May, and June 2027 will definitively lock the orbit before the next periastron waits until **July 2030**.

---

## Rapid Director's Discretionary / Queue Brief — Wave 7 Crown Jewel: `ELG-27` (`2.57 M_☉` Lower-Mass-Gap Black Hole Candidate)

- **Target:** `ELG-27` = `Gaia DR4 4757064961993784576` (`TIC 149251007`, Dorado, circumpolar from Chile)
- **Coordinates (ICRS):** `RA = 05h 30m 04.70s` (`82.51959°`), `Dec = -63° 37' 48.3"` (`-63.63009°`)
- **Brightness & Host:** `G = 15.062`, `BP - RP = 0.907`, quiet Sun-like G-dwarf (`Teff = 5,699 K`, `m_1 = 0.922 M_☉`, `0` Gaia neighbors `< 5.79"`)
- **Science Case:** Unindexed **`m_2 = 2.572 [2.196, 3.021] M_☉`** lower-mass-gap black hole candidate (`P = 89.640 ± 0.174 d`, `22.5` full Gaia DR4 cycles, `flags = 0`, `TUWE = 0.989`), independently verified via raw `618`-CCD `EPOCH_ASTROMETRY` refit (`Δχ² = +359.4`, `F = 87.1`, `red_χ² = 1.032`, #1 blind periodogram peak, `0.8%` jackknife stability, split-half persistence), double MS (`+3.14 mag`) / MS+MS triple (`+1.19 mag` & `94.6%` photocenter collapse) exclusion, **`4.78σ` Gaia DR4 RVS velocity smearing (`11.96 km/s` over 36 transits, `0/150` matched single G-dwarfs, `0` SB2)**, live `31`-ch NASA SPHEREx DR1 bare SED, `44`-sector TESS Southern CVZ (`0` eclipses), and `0/22` X-ray/radio/UV/catalog/literature hits.
- **Minimal Decisive Program (`30 min` total on-source!):**
  - **Optical Spectroscopy (`VLT/UVES`, `Magellan/MIKE`, or `SALT/HRS`):** **Two `15`-minute exposures (`R ≥ 20,000`, `SNR ~ 30`) separated by `44.8 d`** capture the full **`~85 km/s` peak-to-peak radial-velocity swing** (`K_1 = 42.3 km/s`) and check for any hidden SB2 lines at `< 1%` flux ratio. Optimal upcoming pair: **Periastron `2027-02-18` (MJD `61454.7`)** and **Opposite Phase `2027-04-04` (MJD `61499.5`)** (or any `Δt ≈ 45 d` pair, since `ELG-27` is circumpolar from Chile!).
  - **Radio Pulsar Check (`MeerKAT` L-band / UHF or `Murriyang` UWL):** One `1`-hour search-mode pointing rules out or discovers a tight inner double-neutron-star pulsar (`1.3 + 1.3 M_☉`) alternative.

---

## Wave 8 Follow-Up Brief (`ELG-28` through `ELG-31`)

- **`ELG-28` (`EC 21292-5934` / `TIC 231695087`, `RA = 323.23034°`, `Dec = -59.34699°`, `G = 14.39`):** Multi-year southern optical spectroscopy (`VLT/UVES`, `Magellan/MIKE`, `SALT`, `K_1 = 17.2 km/s`) + multi-sector **TESS pulsation `O - C` timing** (`~2,104 s` = `35-min` light-travel-time swing across the `3.67 yr` orbit!) + `MeerKAT` L-band pulsar search (`m_2 ≥ 1.43 M_☉` dark companion around a stripped-core `sdB`).
- **`ELG-29` (`Gaia DR4 5486406346493956096`, `RA = 113.31938°`, `Dec = -56.91704°`, `G = 16.57`):** **Two `20`-minute `VLT/UVES` or `Magellan/MIKE` spectra spaced by `40.0 d` (`2027-02-11` and `2027-03-23`)** measure the full **`~76 km/s` peak-to-peak circular RV swing** around the `2.061 [1.758, 2.406] M_☉` TOV-limit heavy NS companion; pair with `MeerKAT` radio timing.
- **`ELG-30` (`441882251351598336`, Perseus) & `ELG-31` (`6810010431261026432`, PsA):** `Keck/HIRES` (`ELG-30`, `K_1 = 20.7 km/s`) & `VLT/UVES` (`ELG-31`, `K_1 = 26.5 km/s`) + `GBT`/`MeerKAT` pulsar timing to confirm bimodal low-kick (`e = 0.057`) vs extreme-kick (`e = 0.787`) heavy `~1.87 M_☉` neutron stars.

---

## Wave 9 Follow-Up Brief (`ELG-32` through `ELG-35` — `nss_masses = NULL` Ultra-Massive WD + NS & `sdB + NS`)

- **`ELG-33` (`Gaia DR4 4480561186576873856` / `TIC 1679051920`, `RA = 278.86499°`, `Dec = +10.12148°`, `G = 19.10`, `d = 120.6 pc`):** **HIGHEST TIME-CRITICAL SPRING/SUMMER 2027 TARGET!** Two `20`-minute `Keck/LRIS`, `VLT/FORS2`, or `Gemini/GMOS` spectra separated by just **`66 days` — `2027-04-24` (RV max) and `2027-06-29` (RV min) bracketing `2027-05-20` periastron** — directly measure the full **`~57 km/s` peak-to-peak Balmer-line RV swing** and fix the massive WD `log g` (`m_1 ≈ 1.03 M_☉`). Pair with a 30-minute **`FAST` or `GBT` L-band pulsar search** (at `Dec = +10.1°`, `120.6 pc` — nearer than `RX J1856.5-3754`!).
- **`ELG-32` (`Gaia DR4 6480059498710590208` / `TIC 1989759395`, `RA = 316.46787°`, `Dec = -47.30656°`, `G = 20.42`, `d = 210.2 pc`):** `VLT/FORS2` or `X-shooter` optical spectroscopy (`1 h`) locks atmospheric composition (`DA` vs `DB/DC`) and `log g ≈ 9.04` (`m_1 ≈ 1.21 M_☉` O–Ne WD), tracking the `K_1 = 17.7 km/s` kicked orbit through **`2029-07-01` RV max** and **`2029-12-21` periastron** (`M_tot ≈ 3.11 M_☉`); pair with deep `MeerKAT` L-band pulsar timing.
- **`ELG-34` (`4128534564505282816`, `G = 14.83`, Ophiuchus) & `ELG-35` (`5342704677904582912`, `G = 16.55`, Centaurus):** `VLT/UVES`, `Magellan/MIKE`, or `SALT` classification & RV spectroscopy (`K_1 = 16.4` and `8.1 km/s`; `ELG-34` periastron `2027-05-04`, `ELG-35` RV max `2027-01-10` / periastron `2027-07-16`) + `GBT`/`MeerKAT` pulsar timing.
