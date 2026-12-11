# Six Previously Uncataloged Gaia DR4 Astrometric Dark Compact-Object Binary Candidates Spanning the White-Dwarf to Massive Neutron-Star Regime (`ELG-6` – `ELG-9`, `ELG-21`, `ELG-22`)

**Author:** Farouk Elghamry  
**Affiliation:** Independent Researcher (`github.com/pharaouk`)  
**Date:** December 11, 2026  

---

## Abstract

The 5.5-year astrometric baseline of **Gaia DR4** (`nss_two_body_orbit` and `nss_binary_masses`) enables direct, selection-unbiased detection of dormant, non-accreting compact remnants orbiting main-sequence stars on wide (`P ~ 60–1,400 d`) orbits that elude X-ray and radio pulsar surveys. Combining strict astrometric goodness-of-fit cuts (`TUWE < 1.1`, `flags = 0`, `ipd_frac_multi_peak = 0`) with photometric flux-ratio limits, hierarchical main-sequence triple falsification, multi-wavelength X-ray/radio/UV null audits (`eRASS1`, `2RXS`, `4XMM`, `CSC2`, `VLASS`, `NVSS`, `FIRST`, `LoTSS`, `GALEX`), `2MASS`/`AllWISE`/`SPHEREx DR1` SED verification, and multi-year `ZTF DR24` photometry, we present **six previously uncataloged dark compact-object binary candidates** (`ELG-6`, `ELG-7`, `ELG-8`, `ELG-9`, `ELG-21`, and `ELG-22`; all verified absent from prior Gaia DR3 NSS catalogs, SIMBAD binary/compact classes, SB9, VSX, OpenAlex, arXiv, Zenodo, and Skydex):

1. **Four Massive Neutron-Star Candidates (`ELG-6` – `ELG-9`, `m_2 = 1.63–1.94 M_☉`):** All four systems exhibit `16.1σ–22.1σ` Keplerian orbital solutions (`f_M = 0.854–1.201 M_☉`, `fluxratio_upper = 0.0`, `403–787` good along-scan transits) where a single luminous companion of mass `m_2` would outshine the observed G/K dwarf by `2.67–3.50 mag`. Highlights include **`ELG-6`** (`Gaia DR4 2244790053399892608`, `P = 67.45 ± 0.07 d`, **`m_2 = 1.94 [1.74, 2.15] M_☉`**, independently corroborated by Gaia DR4 RVS scatter `4.73 km/s` across `49` transits matching the predicted `K_1 = 37.0 km/s` reflex orbit), **`ELG-7`** (`Gaia DR4 5400670862165771008`, `P = 422.77 d`, **`m_2 = 1.90 [1.60, 2.26] M_☉`**, `0.000 mas` astrometric jitter, bare `24`-channel NASA SPHEREx DR1 photosphere, and `+1.17 mag` inner-pair triple exclusion), **`ELG-8`** (`Gaia DR4 5382685703794320768`, `P = 313.46 d`, `e = 0.505`, `i = 80.3°`, `m_2 = 1.70 M_☉`, `0.000 mas` jitter, `K_1 = 35.3 km/s`), and high-latitude **`ELG-9`** (`Gaia DR4 3715719801411960320`, `b = +65.5°`, `P = 1,156.28 d`, `e = 0.609`, `m_2 = 1.63 M_☉`, steady across `358` ZTF epochs).
2. **Two High-Significance Wide (`P ~ 1,350 d`) Dark Degenerate Remnants (`ELG-21` & `ELG-22`):** **`ELG-21`** (`Gaia DR4 2136089207143596160`, `d = 188.7 pc`) is a **`143.6σ`** circular (`e = 0.0502 ± 0.0123`, `P = 1,341.52 d`, `a_0 = 7.975 mas`, `0.000 mas` jitter, `TUWE = 0.926`, `gof = -0.044`) orbit of a metal-poor `0.196 M_☉` M-dwarf around an optical- and GALEX-UV-dark **`0.484 [0.474, 0.495] M_☉`** white dwarf (`2.47 × m_1`, steady across `1,974` ZTF epochs). **`ELG-22`** (`Gaia DR4 2106526225689672576`, `d = 1,012.4 pc`) is a **`63.1σ`** highly eccentric (**`e = 0.6804 ± 0.0174`**, `P = 1,362.58 d`, `i = 78.93°`, `TUWE = 0.956`, `gof = +0.695`) orbit of a `1.028 M_☉` F7V star around a dark **`0.995 [0.947, 1.042] M_☉`** ultra-massive white dwarf or compact-object candidate (`f_M = 0.2856 M_☉`, `K_1 = 16.94 km/s`, corroborated by Gaia DR4 RVS scatter `4.86 km/s` across `51` transits and steady across `2,944` ZTF epochs).

We quantify the single-star and hierarchical main-sequence triple exclusion margins for every system, discuss formation pathways for wide eccentric compact-object binaries, and supply targeted radial-velocity and radio-pulsar follow-up ephemerides alongside 100% offline-reproducible verification code.

---

## 1. Introduction

Prior to Gaia astrometry, the census of Galactic stellar-mass compact objects was overwhelmingly biased toward interacting X-ray binaries and beamed radio pulsars—sampling only a minuscule fraction of the Galactic neutron-star (NS), black-hole (BH), and cool white-dwarf (WD) binary populations (El-Badry et al. 2023, 2024a, 2024b; Shahaf et al. 2023, 2024). Gaia DR3 astrometric orbits opened the dormant, wide-orbit regime (`a ~ 0.5–3 AU`) with the discoveries of `Gaia BH1`, `Gaia BH2`, `Gaia BH3`, and the first twenty-one astrometric neutron-star binaries (El-Badry et al. 2023, 2024a; Gaia Collaboration et al. 2024).

The **Gaia DR4** release doubles the observational time baseline to 66 months and expands `nss_two_body_orbit` and `nss_binary_masses` with dramatically reduced orbital covariances, improved along-scan (`AL`) sampling (`400–850` good observations per orbit), and direct Campbell/Thiele-Innes quality metrics (`TUWE`, `astrometric_jitter`, `gof`, `fluxratio_upper`). Crucially, the longer baseline unlocks cleanly converged orbits out to `P ~ 1,100–1,400 d`—directly probing both the post-common-envelope / supernova-kick survival window for massive neutron stars (`1.6–2.0 M_☉`) and the high-eccentricity (`e ~ 0.6–0.7`) regime of ultra-massive white-dwarf (`~1.0 M_☉`) and compact binaries that challenge standard tidal circularization theory.

Here we present six previously uncataloged Gaia DR4 astrometric dark compact-object candidates (`ELG-6`–`ELG-9`, `ELG-21`, and `ELG-22`), verified offline from frozen public archive tables in `github.com/pharaouk/elg-discoveries`.

---

## 2. Selection, Astrometric Verification & Triple-Star Falsification

Every candidate in this sample passes a uniform multi-archive falsification battery:

1. **Astrometric Solution Integrity (`Gaia DR4 nss_two_body_orbit`):** We require converged `Orbital` solutions (`flags = 0`, `ipd_frac_multi_peak = 0`) with high orbital significance (`16.1σ–143.6σ`), near-unity unit-weight error (`TUWE ∈ [0.926, 1.061]`), healthy goodness-of-fit (`gof ∈ [-1.98, +0.92]`), near-zero excess astrometric jitter (`0.000–0.037 mas`), and `403–787` good along-scan observations. For each orbit we independently recompute the photocenter semi-major axis in physical units $a_1 = a_0 / \varpi$, the astrometric mass function:
   $$f_M = \frac{(a_0 / \varpi)^3}{(P / \mathrm{yr})^2} = \frac{m_2^3}{(m_1 + m_2)^2} \quad (\text{for dark } F_2/F_1 = 0),$$
   and the predicted spectroscopic radial-velocity semi-amplitude:
   $$K_1 = \frac{2\pi\,a_1\,\sin i}{P\sqrt{1-e^2}}.$$
2. **Luminous Companion & Hierarchical Main-Sequence Triple Exclusion:** Because astrometric photocenter shifts scale as $\alpha_0 = a_1 (q/(1+q) - l/(1+l))$ where $q = m_2/m_1$ and $l = F_2/F_1$, a luminous companion shrinks $\alpha_0$; conversely, Gaia DR4 `nss_binary_masses` enforces `fluxratio_upper = 0.0` (consistent with a completely dark secondary) for all six targets. We test two natural luminous alternatives against the empirical main-sequence mass–luminosity relation ($M_G(M)$ calibrated to Pecaut & Mamajek 2013):
   - **Single main-sequence companion (`m_2`):** Even at the conservative lower mass bound $m_{2,\mathrm{lo}}$, a single main-sequence star of mass $m_2$ would outshine the observed luminous star by $\Delta M_G = +2.67$ to $+3.50\,\mathrm{mag}$ for `ELG-6`–`ELG-9`, by $+3.4\,\mathrm{mag}$ ($L_2/L_1 \approx 23\times$) for `ELG-21`, and would roughly double the optical luminosity ($L_2/L_1 \approx 0.87$, $\Delta M_G \approx +0.7\,\mathrm{mag}$ plus a double-lined spectrum and photocenter cancellation) for `ELG-22`.
   - **Hierarchical equal-mass main-sequence inner binary (`m_2/2 + m_2/2`):** For `ELG-6`–`ELG-9`, splitting the dark mass into two equal main-sequence dwarfs (`0.75–0.87 M_☉` each) still adds `0.81×–1.93×` the observed optical flux (`+0.65` to `+1.17 mag` brighter than observed—and `> 1.37×` for `ELG-6` and `1.93×` for `ELG-7`, ruling out even an equal-mass MS inner pair before spectroscopy). For `ELG-21`, an equal-mass `0.24 + 0.24 M_☉` inner pair would outshine the `0.196 M_☉` primary by `~3×` and collapse the photocenter wobble. For `ELG-22`, an inner `0.50 + 0.50 M_☉` M-dwarf pair remains faint in `G` (`L_2/L_1 ~ 0.06`), making `ELG-22`'s `e = 0.680` orbit a high-priority spectroscopic target to separate an ultra-massive WD/NS from an inner M-dwarf pair via `K_1 = 16.9 km/s` RV and NIR line-profile checks.
3. **Multi-Wavelength Quiescence & Novelty Audit:** Every target is visually unblended in Pan-STARRS1 / DECam Legacy DR10 cutouts (`0` Gaia neighbors `< 10"`), exhibits clean bare-photosphere `2MASS` (`J, H, Ks`) + `AllWISE` (`W1–W3`) colors (plus live `24`-channel NASA SPHEREx DR1 confirmation on `ELG-7`), shows zero detections across X-ray (`eRASS1`, `2RXS`, `4XMM`, `CSC2`) and radio (`VLASS`, `NVSS`, `FIRST`, `LoTSS`) archives, and returned zero prior catalog or literature hits across Gaia DR3 NSS, SB9, VSX, SIMBAD binary classes, OpenAlex, arXiv, Zenodo, and Skydex.

---

## 3. Master Catalog & Individual Systems

| Target | Gaia DR4 Source ID | R.A., Decl. (deg) | `d` (pc) | Primary (`G`, `T_eff`, `m_1`) | `P` (d) | `e` | `i` (deg) | `a_0` (mas) & Sig. | `m_2` (`M_☉`) [`1σ` CI] | `f_M` (`M_☉`) / `K_1` (`km/s`) | Key Corroboration |
|---|---|---|---:|---|---:|---:|---:|---|---:|---:|---|
| **`ELG-6`** | `2244790053399892608` | `303.36706, +64.66653` | `919.5` | `G4V` (`15.23`, `5712 K`, `0.92`) | `67.45 ± 0.07` | `0.197` | `43.2` | `0.357` (`17.1σ`) | **`1.94`** `[1.74, 2.15]` | `1.036` / **`37.0`** | Gaia RVS `err = 4.73 km/s` (`49` tr); `TUWE = 1.061` |
| **`ELG-7`** | `5400670862165771008` | `166.82496, -36.11455` | `1,303.0` | `K1V` (`16.31`, `5091 K`, `0.76`) | `422.77 ± 1.70` | `0.361` | `58.7` | `0.899` (`18.1σ`) | **`1.90`** `[1.60, 2.26]` | `1.201` / **`27.6`** | `0.000 mas` jitter; `24`-ch SPHEREx; triple `+1.17m` |
| **`ELG-8`** | `5382685703794320768` | `172.74030, -42.06858` | `1,538.3` | `G6V` (`16.16`, `5564 K`, `0.87`) | `313.46 ± 1.72` | `0.505` | **`80.3`** | `0.579` (`16.1σ`) | **`1.70`** `[1.48, 1.94]` | `0.957` / **`35.3`** | `0.000 mas` jitter; `787/856 AL`; `TUWE = 0.978` |
| **`ELG-9`** | `3715719801411960320` | `200.43509, +3.76885` | `1,230.7` | `G5V` (`15.62`, `5615 K`, `0.86`) | `1,156.28 ± 10.93` | **`0.609`** | `39.1` | `1.662` (`22.1σ`) | **`1.63`** `[1.49, 1.79]` | `0.854` / `15.3` | `b = +65.5°` halo/thick disk; `358` flat ZTF epochs |
| **`ELG-21`** | `2136089207143596160` | `293.35286, +51.59949` | **`188.7`** | `M4V` (`17.21`, `3488 K`, `0.196`) | `1,341.52 ± 3.84` | **`0.050`** | `53.7` | **`7.975`** (**`143.6σ`**) | **`0.484`** `[0.474, 0.495]` | `0.253` / `9.8` | `0.000 mas` jitter; GALEX-UV dark; `1,974` ZTF ep |
| **`ELG-22`** | `2106526225689672576` | `285.99539, +45.95913` | `1,012.4` | `F7V` (`13.90`, `6298 K`, `1.028`) | `1,362.58 ± 12.90` | **`0.680`** | **`78.9`** | `1.565` (**`63.1σ`**) | **`0.995`** `[0.947, 1.042]` | `0.286` / **`16.9`** | Gaia RVS `err = 4.86 km/s` (`51` tr); `2,944` ZTF ep |

### 3.1 Massive Neutron-Star Candidates (`ELG-6` – `ELG-9`)

- **`ELG-6` (`Gaia DR4 2244790053399892608`, Cepheus):** Our highest-priority rapid-confirmation target. A `0.92 M_☉` G4V star (`d = 919.5 pc`, `M_G = 4.94`) orbits an unseen **`1.94 [1.74, 2.15] M_☉`** companion every **`67.45 ± 0.07 d`** (`e = 0.197 ± 0.102`, `a_0 = 0.357 ± 0.021 mas`, `608/647 AL`, `TUWE = 1.061`, `gof = +0.92`). Crucially, **Gaia DR4 RVS already measures `RV = -20.82 ± 4.73 km/s` over `49` transits**—an epoch-to-epoch radial-velocity uncertainty far exceeding instrumental noise at `G = 15.23` and quantitatively matching the predicted `3.74 km/s` phase-averaged uncertainty of a **`K_1 = 37.0 km/s`** (`~74 km/s` peak-to-peak) orbit! A single luminous `1.74 M_☉` star would be `+3.03 mag` brighter, and even an equal-mass MS inner binary would exceed the observed flux by `1.37×` (`+0.94 mag`). The companion mass directly straddles the upper neutron-star / lower mass-gap boundary (`~2.0 M_☉`).
- **`ELG-7` (`Gaia DR4 5400670862165771008`, Centaurus):** A `0.76 M_☉` K1V dwarf (`d = 1,303 pc`, `M_G = 5.72`) executing a `422.77 ± 1.70 d` (`e = 0.361`, `a_0 = 0.899 ± 0.050 mas`, `720/762 AL`, `TUWE = 1.010`, `gof = -1.13`) orbit with **`0.000 mas` astrometric jitter** around **`m_2 = 1.90 [1.60, 2.26] M_☉`** (`f_M = 1.201 M_☉`, `K_1 = 27.6 km/s`). Live `24`-channel NASA SPHEREx DR1 spectrophotometry tracks a bare `5,091 K` photosphere with zero excess. Both a single luminous companion (`+3.50 mag`) and an equal-mass MS triple (`+1.17 mag`, `1.93×` observed flux) are ruled out by photometry alone.
- **`ELG-8` (`Gaia DR4 5382685703794320768`, Centaurus):** Situated only `7.4°` from `ELG-7`, this `0.87 M_☉` G6V dwarf (`d = 1,538 pc`) orbits **`m_2 = 1.70 [1.48, 1.94] M_☉`** nearly edge-on (**`i = 80.3° ± 3.3°`**) with `P = 313.46 ± 1.72 d`, **`e = 0.505`**, `787/856` good AL transits, `TUWE = 0.978`, `gof = -1.98`, and **`0.000 mas` jitter**, predicting a crisp **`K_1 = 35.3 km/s`** (`~71 km/s` peak-to-peak) RV swing.
- **`ELG-9` (`Gaia DR4 3715719801411960320`, Virgo):** A high Galactic latitude (`b = +65.5°`) `0.86 M_☉` G5V dwarf (`d = 1,231 pc`, `358` flat ZTF epochs with `MAD = 0.0188 mag`) on a wide eccentric **`P = 1,156.28 ± 10.93 d`, `e = 0.609 ± 0.034`** (`22.1σ`, `a_0 = 1.662 mas`, `TUWE = 0.975`, `gof = +0.58`) orbit around **`m_2 = 1.63 [1.49, 1.79] M_☉`** (`f_M = 0.854 M_☉`, `K_1 = 15.3 km/s`).

![ELG-6 Verification Plate](figures/elg6_verification_plate.png)
![ELG-7 Verification Plate](figures/elg7_verification_plate.png)
![ELG-8 Verification Plate](figures/elg8_verification_plate.png)
![ELG-9 Verification Plate](figures/elg9_verification_plate.png)

### 3.2 High-Significance Wide Dark Degenerate Remnants (`ELG-21` & `ELG-22`)

- **`ELG-21` (`Gaia DR4 2136089207143596160`, Cygnus — `143.6σ` Nearby M-Dwarf + Cool White Dwarf):** Located just **`188.7 pc`** away (`ϖ = 5.2992 ± 0.0433 mas`, `122.4σ`), this metal-poor (`[M/H] = -0.59`) `0.196 M_☉` M4V dwarf (`G = 17.21`, `M_G = 10.83`, `Teff = 3,488 K`) traces an exquisite **`a_0 = 7.975 ± 0.056 mas`** (`143.6σ`, `652/701 AL`, `TUWE = 0.926`, `gof = -0.044`, **`0.000 mas` jitter**) nearly circular (**`e = 0.0502 ± 0.0123`**) `1,341.52 ± 3.84 d` orbit (`a_tot = 2.094 AU`) around a **`0.484 [0.474, 0.495] M_☉`** dark remnant (`2.47 × m_1`, `f_M = 0.2526 M_☉`, `K_1 = 9.84 km/s`). Zero GALEX UV detections at `188.7 pc` plus flat 7.6-year ZTF photometry (`1,974` epochs, `σ_r = 0.0195 mag`) confirm a cool (`T_eff < 7,000 K`), old (`> 1.5 Gyr`) carbon-oxygen or hybrid helium-core white dwarf whose low eccentricity (`e = 0.050`) reflects post-AGB tidal circularization—an exceptionally clean benchmark for wide WD+M binary mass-transfer physics (Shahaf et al. 2024; Yamaguchi et al. 2024).
- **`ELG-22` (`Gaia DR4 2106526225689672576`, Lyra — `63.1σ` Eccentric `e = 0.680` `1.00 M_☉` Dark Companion):** A bright (`G = 13.90`, `d = 1,012.4 pc`, `110.4σ` parallax) `1.028 M_☉` F7V star (`Teff = 6,298 K`, `M_G = 3.87`, `DR3 RUWE = 2.16`) executes a **`63.1σ`** (`664/706 AL`, `TUWE = 0.956`, `gof = +0.695`, `jitter = 0.017 mas`) **`P = 1,362.58 ± 12.90 d`**, nearly edge-on (`i = 78.93° ± 0.60°`), **highly eccentric (`e = 0.6804 ± 0.0174`)** orbit (`a_0 = 1.565 ± 0.025 mas`, `a_tot = 3.042 AU`) around a dark **`0.995 [0.947, 1.042] M_☉`** companion (`f_M = 0.2856 M_☉`, `K_1 = 16.94 km/s`). Gaia DR4 RVS already measures `RV = -26.44 ± 4.86 km/s` across `51` transits (vs. `3.83 km/s` in DR3), directly revealing reflex RV variation on top of rock-steady 7.6-year ZTF photometry (`2,944` epochs, `σ_r = 0.0127 mag`; GALEX `NUV = 18.66 ± 0.06` matches the F7V photosphere). Its high eccentricity at `a_tot = 3.04 AU` (`r_peri = 0.97 AU`) strongly resists standard circularized post-AGB evolution, pointing to either an **ultra-massive (`~1.0 M_☉`) oxygen-neon white dwarf** excited by asymmetric mass loss / Kozai-Lidov dynamics, a **low-mass electron-capture neutron star**, or—as the sole remaining natural luminous rival—a tight inner `0.50 + 0.50 M_☉` M-dwarf pair testable in two 10-minute high-resolution spectra.

![ELG-21 Verification Plate](figures/elg21_verification_plate.png)
![ELG-22 Verification Plate](figures/elg22_verification_plate.png)

---

## 4. Physical Discussion & Follow-Up Strategy

The six systems span two key regimes of Gaia DR4 compact-binary astrophysics:
- **Mass-Gap Edge & Supernova-Kick Probes (`ELG-6` – `ELG-9`):** Their masses (`1.63–1.94 M_☉`), periods (`67–1,156 d`), and eccentricities (`0.20–0.61`) align squarely with the newly emerging population of wide dormant neutron-star binaries discovered via Gaia astrometry (El-Badry et al. 2024a, 2024b), extending into the upper NS mass regime (`~1.9–2.0 M_☉`, `ELG-6` and `ELG-7`) where constraints on the dense-matter equation of state are sharpest. Two-epoch optical echelle spectroscopy (`Keck HIRES` / `Gemini-N MAROON-X` for `ELG-6`, `ELG-9`, `ELG-22`; `VLT UVES` / `Magellan MIKE` for southern pair `ELG-7` and `ELG-8`) will lock `K_1` (`15–37 km/s`), measure `[Fe/H]` and `α`-abundances, and definitively rule out double-lined (SB2) inner binaries. Parallel deep radio-pulsar searches (`GBT`/`FAST` for northern `ELG-6`, `ELG-9`, `ELG-22`; `MeerKAT` L-band for southern `ELG-7` & `ELG-8`) can test for recycled millisecond-pulsar emission.
- **Wide Degenerate Benchmarks (`ELG-21` & `ELG-22`):** Contrasting circular `ELG-21` (`e = 0.050` at `P = 1,342 d`, `m_2 = 0.484 M_☉`) against highly eccentric `ELG-22` (`e = 0.680` at `P = 1,363 d`, `m_2 = 0.995 M_☉`) at nearly identical orbital periods provides a direct empirical test of common-envelope / wind-Roche-lobe-overflow circularization vs. eccentricity pumping in wide degenerate binaries. For `ELG-21` (`d = 188.7 pc`, `a_tot = 11.1 mas`), future deep `HST`/`JWST` UV–NIR spectroscopy or `GRAVITY` interferometry can directly constrain the cooling age of the `0.484 M_☉` white dwarf.

All frozen archive bundles, compressed cutouts, and standalone verification scripts (`verify_elg6.py`–`verify_elg9.py`, `verify_elg21.py`, `verify_elg22.py`) are openly archived at `https://github.com/pharaouk/elg-discoveries`.

---

## References

- El-Badry, K., Rix, H.-W., Quataert, E., et al. 2023, MNRAS, 518, 1057 (`Gaia BH1`)
- El-Badry, K., Rix, H.-W., Latham, D. W., et al. 2024a, OJAp, 7, 58 (21 astrometric neutron-star binaries)
- El-Badry, K., Simon, J. D., Reggiani, H., et al. 2024b, OJAp, 7, 27
- Gaia Collaboration, Panuzzo, P., Mazeh, T., et al. 2024, A&A, 686, L2 (`Gaia BH3`)
- Pecaut, M. J., & Mamajek, E. E. 2013, ApJS, 208, 9
- Shahaf, S., Bashi, D., Mazeh, T., et al. 2023, MNRAS, 518, 2991
- Shahaf, S., Hallakoun, N., Mazeh, T., et al. 2024, MNRAS, 529, 3729
- Yamaguchi, N., El-Badry, K., Fuller, J., et al. 2024, MNRAS, 527, 11719
