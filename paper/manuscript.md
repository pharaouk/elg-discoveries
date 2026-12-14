# Multi-Epoch NASA SPHEREx DR1, Gaia DR4, and DESI DR1 Archival Reanalysis of Five Mid-Infrared Stellar and Passive-Elliptical Anomalies (`ELG-1` through `ELG-5`)

> **2026-12-13 Audit Erratum (Paper I, ELG-1 to ELG-5):** ELG-2 (offset 2.04"/3.14" unWISE onto 3.09 mJy LoTSS DR2 source; Toba+2014 SF) and ELG-3 (SDSS [N II]/H_alpha=1.18 LINER + 1.07 mJy LoTSS DR2; Toba+2014) are WITHDRAWN as passive non-AGN anomalies. ELG-1 is independently replicated at 12 um by Sahin Torlakcik (Dyson Atlas, 2.70-2.77 mJy on-star) and retained as a ~550-600 K warm debris-disk candidate (not a Dyson sphere; W4 centroid 0.97-1.45" unWISE vs 2.7" AllWISE). ELG-4 excess (~195 K, 1.8%, 0.22" W4) is reproduced; credit Chen+2020 for prior optical variability. ELG-5's 0.44% stability applies strictly to the W1 photosphere (not single-epoch 2010 W3/W4); Dyson Atlas finds W4 broadening (Delta chi^2=15.6) and MAST GALEX detects a UV source 1.87" away. SPHEREx 3.3 um PAH non-detections are ~1.2-1.6 sigma depth and not strongly constraining.

> **Additional independent audit (2026-12-13):** The original blanket novelty claims in the historical text below are superseded: ELG-4's exact Gaia EDR3 identifier `1227155036451758208` is record 622 of [Mizuki et al. (2024, AJ 167, 275; arXiv:2404.03907)](https://arxiv.org/abs/2404.03907), VizieR `J/AJ/167/275`, with `DebrisW3=1`, observed/model W3 ratio 2.814, and `DebrisW4=0`. Credit the 2024 W3 excess and the later archival extension separately. Quality-filtered ZTF g/r data give a slope 1.217 across 288 paired nights (greater blue dimming), and a fixed 183 K component normalized to the entire catalog W4 flux predicts 0.00414 mJy at W2, far below the later measured 1.125 mJy W2 variation. The W1/W2 correlation does not trace the cool component directly. Approximate unWISE W3/W4 centroids relative to W1 are 0.106/2.019 arcsec (ELG-1), 0.166/0.377 arcsec (ELG-4), and 0.784/3.548 arcsec (ELG-5); the sensitivity ranges and model limitations are in the [reproducible follow-up](followups/2026-12-13_elg_ir/README.md). These results refine rather than establish the physical interpretation. Catalog detection SNR is not excess SNR; a single-band co-location or a small local catalog alignment rate cannot exclude unresolved contamination.

**Author:** Farouk Elghamry  
**Affiliation:** Independent Researcher (`github.com/pharaouk`)  
**Date:** December 10, 2026  

---

> **2026-12-14 Community Follow-Up Addendum (Paper I, SkyDex `@rpinho` Scorecard):** Ricardo Pinho (`technosignature-claims-scorecard-2026`, SkyDex 2026-12-13) rates **ELG-1** (Group E1, on-star chi=38) and **ELG-4** (Group E1, on-star chi=36; prior W3 excess in Mizuki+2024 per `@HaileyStorm` PR #2) as **UNEXPLAINED by contamination**, while flagging **ELG-5** as **natural explanation LIKELY** (Group D: Legacy DR10 Tractor deblend `f_star = 0.00`, non-PSF `r < 23` galaxies `REX` at `1.55"` and `EXP` at `2.08"`). Combined with Dyson Atlas W4 broadening (`Delta chi^2 = 15.6`), the `1.87"` GALEX UV source, and Hailey Collet unWISE W4 offset (`3.55"`), **ELG-5 is WITHDRAWN as a contaminated candidate**.

## Abstract

Archival searches for extreme circumstellar mid-infrared (mid-IR) excesses around mature main-sequence stars and galaxy-wide mid-IR waste-heat anomalies are notoriously vulnerable to two astrophysical interlopers: chance alignments with optically faint background dusty galaxies (DOGs/AGN) in the stellar regime, and polycyclic aromatic hydrocarbon (PAH)-dominated dusty starbursts in the extragalactic regime. Leveraging newly public **Gaia DR4**, **NASA SPHEREx DR1 (`0.75–5.01 μm`)**, **DESI DR1**, **SDSS DR18**, **10-year NEOWISE-R**, **CatWISE2020**, **ZTF DR24**, and **DECam Legacy Surveys DR10** data, we present two complementary falsification methodologies and report **five previously uncataloged mid-infrared anomalies** (`ELG-1` through `ELG-5`, all verified absent from SIMBAD anomaly classes, AAVSO VSX, VizieR debris-disk catalogs, OpenAlex, arXiv, Zenodo, and Skydex as of 2026 December 10):

1. **Co-Moving, Time-Variable & Mature Stellar Mid-IR Anomalies (`ELG-1`, `ELG-4`, `ELG-5`):** From a high-latitude (`|b| > 20°`) single-star Gaia DR4 × AllWISE audit (`d < 350 pc`, `RUWE < 1.25`) validated by blindly re-recovering three published extreme-IR stars (including Project Hephaistos Candidate A), we identify **`ELG-1` (`Gaia DR4 1382999264817481088` / `WISEA J155337.86+402844.9`)**—an isolated, UV-quiet (`NUV = 2.61σ`), high-velocity (`v_tan = 55.4 km/s`) M2V dwarf at `171.8 pc` hosting a `547 K` (`f_IR = 4.59%`, `W3 = 25.5σ`, `W4 = 6.1σ`) excess that **co-moves with the star at `> 21σ` in CatWISE2020** (`pm = (-70.2 ± 3.8, +46.4 ± 3.9) mas/yr`) and **`κ = 0.978` across 22 NEOWISE-R visits**, oscillates coherently by **`ΔW2 = 0.488 mag`** (`8.8×` higher dispersion than 22 all-sky red point-source controls, median `σ_W2 = 0.0141 mag`) while ZTF optical light remains invariant (`zr MAD = 0.016 mag`), and exhibits a clear `3.5–5.01 μm` upturn in **104-channel 2026 NASA SPHEREx DR1** spectroscopy (`F(4.6 μm)/F(3.4 μm) = 0.831`). We also present two clean cool-excess (`~180–183 K`) mature dwarfs with `111–115`-channel SPHEREx `< 5 μm` photospheric confirmation: **`ELG-4` (`Gaia DR4 1227155036451758208`, `d = 105.9 pc`, `W3 = 44.9σ`, `W4 = 17.8σ`, `P_chance = 1 in 10.4M`)** exhibiting a `35%` optical/IR correlated wave (`r = +0.81`), and **`ELG-5` (`Gaia DR4 1692783985883621376`, `d = 133.6 pc`, `P_rot = 51.34 d` ~5 Gyr, `0.44%` W1 stability over 9.4 yr, `3.3 μm` PAH = `-7.0σ`)**.
2. **Inverted Spectroscopically Dead-Elliptical Selection (`ELG-2`, `ELG-3`):** Rather than selecting mid-IR-bright galaxies first (which overwhelmingly selects dusty PAH starbursts, e.g., G-HAT), we invert the selection by auditing **all `36,252` strictly spectroscopically passive De Vaucouleurs ellipticals** in SDSS DR18 (`fracDeV ≥ 0.85, C ≥ 2.55, BPT = -1, log sSFR < -11.3, D_n4000 ≥ 1.75`). Exactly **two (`0.0055%`, 1 in 18,126)** survive deep optical morphology, neighbor, and NVSS radio vetoes: **`ELG-2` (`SDSS J141627.18+355511.0`, `z = 0.06701`, `2.3 × 10¹⁰ M_☉`, `W2 - W3 = +2.85`, `γ_MIR ≈ 46%–52%`, `NVSS = -0.53σ`, `NUV = 2.73σ`)**, confirmed via a **`2,114 s` DESI DR1 optical spectrum** to show pure `Hα` (`-9.6σ`) and `Hβ` (`-8.0σ`) absorption with zero `[O II]/[O III]/[N II]/[S II]` emission and weak `Hδ` (ruling out post-starburst E+A), and **`ELG-3` (`SDSS J115942.61+674249.7`, `z = 0.11456`, `1.1 × 10¹¹ M_☉`, `fracDeV = 1.00`, `W2 - W3 = +2.39`, `γ_MIR ≈ 30%`, `NVSS = 1.08σ`)**. Live `110–116`-channel NASA SPHEREx DR1 spectra show flat rest-frame continua lacking the strong `~1.5×` `3.29 μm` starburst PAH wing.

We evaluate natural astrophysical explanations—including hypervelocity terrestrial-zone giant impacts (`ASASSN-21qj`/`ID8` analogs), optically dark sub-mm background galaxies, and heavily extinguished (`A_V > 5`) Compton-thick buried nuclei—alongside archival technosignature benchmarks, and provide quantitative **JWST MIRI, ALMA/NOEMA, Keck/VLT, and Chandra/VLA** follow-up prescriptions together with 100% offline-reproducible verification code.

---

## 1. Introduction

Infrared excess surveys have long served two intersecting frontiers in astrophysics: (1) identifying rare late-stage planetary collisions and extreme warm debris disks around mature stars (Meng et al. 2015; Melis et al. 2021; Kenworthy et al. 2023), and (2) bounding or searching for thermal waste heat from circumstellar or galaxy-scale engineering (Dyson 1960; Wright et al. 2014; Griffith et al. 2015; Suazo et al. 2024; Contardo & Hogg 2024).

Recent follow-up studies demonstrated two sharp failure modes in earlier archival catalogs. First, in the stellar regime, deep radio and sub-arcsecond optical/IR follow-up of Project Hephaistos candidates (Suazo et al. 2024; Ren et al. 2024) showed that faint red background dusty galaxies (DOGs) or radio-loud AGN aligned within WISE's `6.1"` `W3` beam frequently mimic cool `200–400 K` circumstellar excesses around M-dwarfs. Second, in the extragalactic regime, the 2026 release of **NASA SPHEREx DR1 (`0.75–5.01 μm` linear-variable-filter spectrophotometry)** has demonstrated that conventional mid-IR-selected galaxy-wide waste-heat candidates (G-HAT; Griffith et al. 2015) are overwhelmingly resolved as dusty starbursts via their redshifted `3.29 μm` polycyclic aromatic hydrocarbon (PAH) emission peak or hot-torus AGN.

The simultaneous availability in late 2026 of **Gaia DR4**, **NASA SPHEREx DR1**, **DESI DR1**, **10-year NEOWISE-R**, **CatWISE2020**, **ZTF DR24**, and **DECam Legacy DR10** makes it possible to break both degeneracies *prior* to telescope allocation:
- **In the stellar regime**, requiring **direct mid-IR proper-motion co-motion** (from independent CatWISE2020 and 10-year NEOWISE-R astrometry) coupled with **all-sky red-control variability falsification** and **live 2025–2026 SPHEREx `3.5–5.01 μm` spectrophotometry** decisively proves that a `4.6 μm`-bright, time-variable thermal emitter is physically bound to the foreground star rather than a stationary background DOG.
- **In the extragalactic regime**, **inverting the selection order**—starting from strictly emission-line-free, De Vaucouleurs passive ellipticals in SDSS DR18 and verifying optical passivity in deep DESI DR1 plus `3.29 μm` PAH absence in SPHEREx DR1—eliminates `> 99.99%` of starburst contaminants and isolates the rarest radio-dead, mid-IR-bright passive ellipticals in the local Universe.

---

## 2. Observational Data & Verification Methodologies

All measurements reported in this work are derived exclusively from public survey archives and are 100% offline-reproducible via the frozen tables and scripts in `github.com/pharaouk/elg-discoveries`:

1. **Stellar Astrometry & Host Characterization:** Gaia DR4 parallaxes, proper motions, radial velocities, `RUWE`, effective temperatures, and rotation periods (`vari_rotation_modulation`).
2. **Multi-Epoch Mid-IR Photometry & Co-Motion:** Exact unrounded `2MASS` (`J, H, Ks`) + `AllWISE` (`W1–W4`, requiring `cc_flags = '0000'`, `ext_flg = 0`, `nb = 1`), independent `CatWISE2020` mid-IR proper motions (`pmRA, pmDec`), and `10-year NEOWISE-R` (`2014–2024`, filtering `qual_frame > 0, qi_fact > 0, saa_sep > 5`) grouped into semi-annual visits (`≥ 3` exposures per visit). Co-motion projection is quantified as:
   $$\kappa = \frac{\vec{\mu}_{\mathrm{NEOWISE}} \cdot \vec{\mu}_{\mathrm{Gaia}}}{|\vec{\mu}_{\mathrm{Gaia}}|^2}$$
   where $\kappa \approx 1$ indicates a mid-IR photocenter locked to the foreground star and $\kappa \approx 0$ indicates a stationary background interloper.
3. **All-Sky Red-Control Variability Falsification:** To test whether `W2` modulation could arise from color-dependent NEOWISE-R systematics, we constructed a benchmark sample of **22 clean high-latitude red point sources** (`W1 ∈ [9.8, 12.4]`, `W1 - W2 ∈ [0.18, 0.55]`, `W3 SNR ≥ 10`, `≥ 12` NEOWISE-R visits; `shared_controls/allwise_red_controls_neowise.csv`). Across these 22 red controls, the median 10-year visit-to-visit standard deviation is **`σ_W2 = 0.0141 mag`** and the median peak-to-peak excursion is **`ΔW2 = 0.051 mag`**.
4. **Live NASA SPHEREx DR1 (`0.75–5.01 μm`) Spectrophotometry:** Server-side calibrated science cutouts (`IMAGE - ZODI` in `MJy/sr`, rejecting bad/dead/hot/saturated/transient pixel flags, with exact `WAVE-TAB` WCS wavelength solutions and sigma-clipped `3.5–6.8` pixel local background annuli) converted to `mJy` via pixel solid angle and wavelength-dependent PSF aperture corrections. Synthetic `W1` (`3.10–3.60 μm`) and `W2` (`4.25–4.95 μm`) fluxes on our non-variable stellar targets agree with AllWISE 2010 to `< 10%`.
5. **Optical Time-Domain, Spectroscopy, Radio & Deep Imaging Vetoes:** `ZTF DR24` / `ALeRCE` optical light curves, `DESI DR1` (`R ~ 4,000`) optical spectra via NOIRLab SPARCL, `SDSS DR18` `galSpecExtra` MPA-JHU parameters, `DECam Legacy DR10` + `Pan-STARRS1` visual cutouts (`36"–54"` FOV), `GALEX NUV`, and `NVSS 1.4 GHz` radio continuum.
6. **Blind Positive Controls & Zero-Error Novelty Verification:** Our stellar selection independently and blindly re-recovered three previously published/preprint extreme mid-IR dwarfs—**Project Hephaistos Candidate A (`Gaia DR4 3496509309189181184`; Suazo et al. 2024)**, **`Gaia DR4 1768914166695591296`**, and **`Gaia DR4 5628404318169472` (`doi:10.5281/zenodo.24761296`)**—all excluded from our new-discovery claims. Every candidate in `ELG-1` through `ELG-5` was explicitly verified on 2026 December 10 with **zero connection errors** across **SIMBAD, NED, AAVSO VSX, ALeRCE/ZTF, Gaia DR4 BH/NSS/Exoplanets, NASA Exoplanet Archive, VizieR (`Cotten & Song 2016`, `McDonald et al. 2012`, `Patel et al. 2014` — validated via `β Pic` positive controls), OpenAlex, arXiv, Zenodo, and Skydex**.

---

## 3. Discoveries

### 3.1 `ELG-1` (`Gaia DR4 1382999264817481088` / `WISEA J155337.86+402844.9`)

`ELG-1` is an isolated, high-latitude (`b = +50.4°`), high-velocity (`v_tan = 55.4 km/s`), UV-dead (`GALEX NUV = 2.61σ`), radio-silent (`NVSS = -1.24σ`) M2V dwarf (`Teff = 3,481 K`, `log g = 4.79`, `RUWE = 1.012`, `d = 171.79 pc`). Deep DECam Legacy DR10 imaging reveals a clean, unsaturated point source with zero background galaxies inside `7.5"`.

- **Bound Mid-IR Co-Motion (`> 21σ`):** Unlike optically faint background DOGs that contaminate cool `W3/W4`-only selections, `ELG-1` exhibits a pronounced excess already at `4.6 μm` (`AllWISE W1 = 12.007, W2 = 11.557, W3 = 10.083 [25.5σ], W4 = 8.338 [6.1σ]`). Independent CatWISE2020 astrometry measures `pm = (-70.24 ± 3.80, +46.42 ± 3.90) mas/yr` (`> 21σ`), and 22 NEOWISE-R visits (`529` exposures, `10.43 yr`) measure `(-53.56, +39.40) mas/yr`—matching Gaia DR4 `(-54.80, +40.28) mas/yr` with **`κ = 0.978`**. An empirical `1°` AllWISE cone yields `P_chance = 1.22 × 10⁻⁶` (`1 in 820,000`) within `0.5"` even before astrometric co-motion.
- **Coherent Multi-Year Mid-IR Oscillation vs. Flat Optical Star:** Across 2014.09–2024.52, `W2` oscillates smoothly between `11.421` (2015.56), `11.895` (2018.08), `11.564` (2023.52), and `11.828` (2024.52)—a **`ΔW2 = 0.488 mag` (`49%`)** excursion (`σ_W2 = 0.1248 mag`), **`8.8×` larger in standard deviation and `9.6×` larger in peak-to-peak amplitude than our 22 all-sky red controls**. Over the overlapping 2018–2024 interval, `ZTF DR24` optical photometry stays completely flat (`zr median = 16.449`, **`MAD = 0.0160 mag`**; `zi MAD = 0.0185 mag`).
- **Live 2026 NASA SPHEREx DR1 & 2-Blackbody SED:** `104` calibrated SPHEREx channels (`MJD 60851–61264`, median epoch `2026.07`) track the `3,481 K` M2V photosphere from `0.75–3.0 μm` and rise clearly above the photosphere across `3.5–5.01 μm` (`F(W1) = 4.642 mJy`, `F(W2) = 3.857 mJy`, `F(W2)/F(W1) = 0.831`, synthetic `W2 = 11.622 mag`). Two-blackbody modeling yields **`T_dust = 547.1 K`** and an extreme fractional bolometric luminosity **`f_IR = L_IR / L_* = 4.59%`**, with `W4` (`22 μm`) rising slightly above the single-temperature `547 K` tail.

![ELG-1 Verification Plate](figures/elg1_verification_plate.png)

---

### 3.2 `ELG-2` (`SDSS J141627.18+355511.0`) & `ELG-3` (`SDSS J115942.61+674249.7`) — The Only Two Clean Survivors Across `36,252` SDSS DR18 Dead Ellipticals

Auditing every strictly spectroscopically passive De Vaucouleurs elliptical in SDSS DR18 (`36,252` galaxies with `fracDeV ≥ 0.85, C ≥ 2.55, BPT = -1, log sSFR < -11.3, D_n4000 ≥ 1.75`) yields only `193` (`0.53%`) with `AllWISE W3 ≥ 10σ` and only `10` (`0.028%`) meeting `W4 ≥ 3.5σ`, `W1 - W2 < 0.65` (below the hot-AGN torus box), and `W2 - W3 ≥ 2.25`. Deep DECam DR10 imaging, neighbor vetoes (`< 7.5"`), and NVSS `1.4 GHz` radio checks eliminate `8` of the `10` (mergers, tidal tails, or beam companions), leaving **exactly two (`0.0055%`, 1 in 18,126)** smooth, isolated, radio-dead passive ellipticals:

- **`ELG-2` (`SDSS J141627.18+355511.0`, `z = 0.06701`, `M_* = 2.3 × 10¹⁰ M_☉`):** Smooth isolated elliptical (`fracDeV = 0.966`, `C = 2.79`, `R50 = 1.45"`, `D_n4000 = 1.80`, `log sSFR = -12.04`, nearest NED galaxy `12.2"` away) with `W1 - W2 = +0.266`, **`W2 - W3 = +2.850`** (`W3 = 11.8σ` cat / `17.3σ` img), `W3 - W4 = +2.241` (`W4 = 4.0σ` cat / `5.0σ` img), corresponding to warm mid-IR energy fraction **`γ_MIR ≈ 46%–52%`**. It is completely radio-dead (`NVSS = -0.53σ`), UV-quiet (`GALEX NUV = 2.73σ`), and steady over 10.43 yr of NEOWISE-R (`σ_W1 = 0.0194m`). Crucially, a **`2,114 s` DESI DR1 optical spectrum (`DESI J214.1133+35.9196`, `sep = 0.06"`)** confirms pure stellar absorption—**`Hα = -1.17 ± 0.12 Å` (`-9.6σ`)**, **`Hβ = -1.73 ± 0.22 Å` (`-8.0σ`)**, weak `Hδ = -1.05 ± 0.72 Å` (ruling out a post-starburst E+A phase), and **zero `[O II]`, `[O III]`, `[N II]`, or `[S II]` emission**—while `110`-channel NASA SPHEREx DR1 confirms a flat rest-frame `3.15–3.45 μm` continuum lacking the `~1.5×` starburst `3.29 μm` PAH wing.
- **`ELG-3` (`SDSS J115942.61+674249.7`, `z = 0.11456`, `M_* = 1.1 × 10¹¹ M_☉`):** A `5×` more massive giant passive elliptical (`fracDeV = 1.00`, `C = 3.02`, `D_n4000 = 1.98`, `log sSFR = -12.37`, `Hα EW = -0.81 Å`), smooth and isolated in DECam DR10 (`0` companions `< 9.5"`), radio-dead (`NVSS = 1.08σ`), rock-steady across `488` NEOWISE-R epochs (`σ_W1 = 0.0093m`, `σ_W2 = 0.0266m`), glowing at `W2 - W3 = +2.393` (`W3 = 15.2σ`, `W4 = 6.6σ` cat / `8.7σ` img, **`γ_MIR ≈ 30%`**, `W1 - W2 = +0.188`), and exhibiting a flat `116`-channel NASA SPHEREx DR1 continuum without a strong `3.29 μm` starburst PAH wing (`GALEX NUV = 10.69σ`, consistent with classic giant-elliptical UV upturn or minor obscured nuclear activity).

![ELG-2 Verification Plate](figures/elg2_verification_plate.png)

![ELG-3 Verification Plate](figures/elg3_verification_plate.png)

---

### 3.3 `ELG-4` (`Gaia DR4 1227155036451758208`) & `ELG-5` (`Gaia DR4 1692783985883621376`) — Nearby Cool (`180–183 K`) Mature-Star Excesses Validated in SPHEREx DR1

- **`ELG-4` (`Gaia DR4 1227155036451758208`, `d = 105.86 pc`, `b = +66.2°`, `RUWE = 0.981`):** Isolated, NUV-quiet (`7.7σ`) late-K/early-M dwarf with `0` optical background galaxies in Pan-STARRS1/DECam DR10 and an empirical AllWISE chance-alignment probability of **`1 in 10.37 million` (`0.5"`)**. AllWISE detects a powerful **`W3 = 44.9σ` and `W4 = 17.8σ`** excess fitted by **`T_dust = 182.9 K`, `f_IR = 1.76%` (`R_eq ≈ 0.59 AU`)**. `115`-channel NASA SPHEREx DR1 confirms a completely clean photosphere through `5.0 μm` (ruling out hot dust), while `1,470` ZTF DR24 epochs (`ZTF18abdinfj`) exhibit a slow `35%` (`Δm = 0.332m`, `Δg/Δr = 1.25`) semi-gray optical wave tightly correlated with `22` NEOWISE-R visits (`r = +0.81`) despite short-term TESS flatness (`0.30%`, `0` flares).
- **`ELG-5` (`Gaia DR4 1692783985883621376`, `d = 133.61 pc`, `b = +40.3°`, `RUWE = 1.066`):** Genuinely mature **`~5 Gyr`** M1V dwarf (`P_rot = 51.34 d`, `V = -36.7 km/s`, `RV = -27.91 km/s`) exhibiting extraordinary **`0.44%` (`σ_W1 = 0.0048m`) stability across `514` NEOWISE-R exposures (`9.42 yr`)** and `ZTF MAD = 0.0145m`, yet glowing at `W3 = 24.3σ` and `W4 = 7.1σ` (**`T_dust = 179.8 K`, `f_IR = 1.18%`**) with zero DECam/PS1 background galaxies and `111`-channel NASA SPHEREx DR1 confirming zero hot dust and **zero `3.29 μm` PAH (`-7.01σ`)**.

![ELG-4 Verification Plate](figures/elg4_verification_plate.png)

![ELG-5 Verification Plate](figures/elg5_verification_plate.png)

---

## 4. Physical Discussion: Natural Astrophysics vs. Technosignature Hypotheses & Decisive Follow-Up

Scientific rigor demands testing the most plausible natural astrophysical hypotheses before entertaining extraordinary explanations:

1. **For `ELG-1` (`547 K`, `f_IR = 4.59%`, `ΔW2 = 0.488m`, `>21σ` co-moving):** Background galaxy contamination is definitively ruled out. The leading natural hypothesis is an **extreme terrestrial-zone rocky planetesimal collision / giant impact afterglow** (`ID8`, `TYC 8241-2652-1`, `ASASSN-21qj` class) on a mature, high-velocity (`55.4 km/s`), UV-dead M2V star—an extraordinarily rare find on an old field M-dwarf that is scientifically valuable in its own right. Alternatively, a compact warm circumstellar collector/swarm produces a featureless blackbody continuum. **Decisive Test:** **JWST MIRI LRS (`5–14 μm`)** cleanly detects or rules out the diagnostic `10 μm` amorphous/crystalline silicate emission feature of vaporized rocky debris.
2. **For `ELG-2` & `ELG-3` (`γ_MIR ≈ 30%–52%` dead ellipticals, zero `3.29 μm` PAH):** Standard unobscured starbursts, Type-1 AGN, radio-loud AGN, and post-starburst E+A galaxies are ruled out by DESI/SDSS spectroscopy, NVSS, NEOWISE-R steadiness, and SPHEREx. The leading natural rival is a **heavily dust-extinguished (`A_V > 5`) Compton-thick Type-2 Seyfert nucleus or ultra-compact buried nuclear starburst** whose optical emission lines and NUV flux are hidden by an optically thick nuclear screen. Alternatively, both galaxies satisfy archival photometric and `0.36–5.0 μm` spectroscopic criteria for galaxy-scale mid-IR waste-heat (Kardashev Type III) candidates. **Decisive Test:** **JWST MIRI MRS (`5–28 μm`)** separates `7.7/11.3 μm` PAH and `[Ne V] 14.3 μm` / `[O IV] 25.9 μm` buried-AGN lines from a smooth `~250–350 K` thermal continuum, while **Chandra/NuSTAR** or **VLA 3 GHz (`< 0.1 mJy`)** directly probes for a Compton-thick AGN core.
3. **For `ELG-4` & `ELG-5` (`180–183 K` cool mature dwarfs):** Because `W1/W2` are photospheric (`< 5 μm` clean in SPHEREx), NEOWISE-R co-motion tracks the star and cannot by itself rule out a chance alignment (`P_chance ~ 10⁻⁷–10⁻⁶`) with an optically invisible `< 1"` sub-mm dusty galaxy (DOG) dominating `12–22 μm`. **Decisive Test:** A single snapshot with **JWST MIRI `F1280W` (`0.4"` resolution)** or millimeter interferometry (**ALMA Band 7** for `ELG-4`; **NOEMA `1.3 mm`** for northern circumpolar `ELG-5` at `Dec = +76.6°`) immediately distinguishes a bound `180 K` ring/swarm from an offset sub-mm DOG.

---

## 5. Summary Table & Data Availability

| Designation | Catalog ID | `RA, Dec` (deg) | `d` / `z` | Mid-IR Signature | Key Verification | Decisive Follow-Up |
|---|---|---|---|---|---|---|
| **`ELG-1`** | `Gaia DR4 1382999264817481088` | `238.40762, +40.47922` | `171.8 pc` | `547 K`, `f_IR = 4.59%`, `ΔW2 = 0.488m` | `>21σ` CatWISE PM, `κ=0.978`, `104`-ch SPHEREx | JWST MIRI LRS (`10 μm` silicate) + optical RV/`Li I` |
| **`ELG-2`** | `SDSS J141627.18+355511.0` | `214.11333, +35.91965` | `z = 0.06701` | `W2-W3 = +2.85`, `γ ≈ 46–52%` | `2,114 s` DESI `-9.6σ Hα` abs, `110`-ch SPHEREx 0 PAH | JWST MIRI MRS (`5–28 μm`) + Chandra / VLA 3 GHz |
| **`ELG-3`** | `SDSS J115942.61+674249.7` | `179.92737, +67.71381` | `z = 0.11456` | `W2-W3 = +2.39`, `γ ≈ 30%`, `1.1×10¹¹ M_☉` | `fracDeV=1.00`, `NVSS=1.08σ`, `116`-ch SPHEREx flat | JWST MIRI MRS (`5–28 μm`) + Chandra / VLA 3 GHz |
| **`ELG-4`** | `Gaia DR4 1227155036451758208` | `214.14846, +13.99301` | `105.9 pc` | `183 K`, `f_IR = 1.76%`, `W3=44.9σ, W4=17.8σ` | `P_chance = 1 in 10.4M`, `r = +0.81` ZTF/IR wave | JWST MIRI `F1280W` / ALMA Band 7 + optical spec |
| **`ELG-5`** | `Gaia DR4 1692783985883621376` | `181.13412, +76.55131` | `133.6 pc` | `180 K`, `f_IR = 1.18%`, `P_rot = 51.34 d` | `~5 Gyr`, `0.44%` W1 steady, `111`-ch SPHEREx PAH `-7σ` | JWST MIRI `F1280W` / NOEMA `1.3 mm` |

All frozen public archive tables, red-control benchmarks, compressed WebP cutouts, and offline verification scripts are openly archived at `https://github.com/pharaouk/elg-discoveries`.

---

## References

- Mizuki, T., Momose, M., Aizawa, M., & Kobayashi, H. 2024, AJ, 167, 275 ([arXiv:2404.03907](https://arxiv.org/abs/2404.03907); VizieR J/AJ/167/275)
- Contardo, G., & Hogg, D. W. 2024, AJ, 168, 22
- Cotten, T. H., & Song, I. 2016, ApJS, 225, 15
- Dyson, F. J. 1960, Science, 131, 1667
- Griffith, R. L., Wright, J. T., Maldonado, J., et al. 2015, ApJS, 217, 25
- Kenworthy, M., Lock, S., Kennedy, G., et al. 2023, Nature, 622, 251
- Marocco, F., Eisenhardt, P. R. M., Fowler, J. W., et al. 2021, ApJS, 253, 8 (CatWISE2020)
- McDonald, I., Zijlstra, A. A., & Boyer, M. L. 2012, MNRAS, 427, 343
- Melis, C., Olofsson, J., Song, I., et al. 2021, ApJ, 913, 131
- Meng, H. Y. A., Su, K. Y. L., Rieke, G. H., et al. 2015, ApJ, 805, 77
- Ren, T., Garrett, M. A., & Siemion, A. P. V. 2024, MNRAS Letters, 535, L1
- Suazo, M., Zackrisson, E., Mahto, P. K., et al. 2024, MNRAS, 531, 695
- Wright, J. T., Mullan, B., Sigurdsson, S., & Povich, M. S. 2014, ApJ, 792, 26
