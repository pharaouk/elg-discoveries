# Wide-Separation Lensless DESI DR1 Quasar Twins and Redrock-Failure Rescues of Extreme Dust-Reddened Radio and Four-Trough LoBAL Quasars (`ELG-10`, `ELG-12`, `ELG-14`, `ELG-18`)

**Author:** Farouk Elghamry  
**Affiliation:** Independent Researcher (`github.com/pharaouk`)  
**Date:** December 11, 2026  

---

## Abstract

Large-scale fiber spectroscopic surveys such as **DESI DR1** (`> 1.64 million` confirmed quasars plus millions of pipeline-flagged `zwarn > 0` spectra) harbor two rare extragalactic populations that routinely evade automated pipelines: (1) wide-separation (`5"–10"`) quasar pairs whose optical spectra exhibit remarkably tight line-profile and continuum similarity despite the complete absence of a visible foreground lensing galaxy in deep DECam DR10 imaging, and (2) extreme dust-reddened or heavily self-absorbed (`LoBAL`) high-redshift quasars whose unusual continua cause automated template fitters (`Redrock`) to misclassify them as low-confidence galaxies (`zwarn = 4`). Auditing full `7,781`-pixel DESI DR1 spectra via NOIRLab SPARCL together with DECam Legacy DR10 cutouts, `AllWISE`, `VLASS`/`NVSS`, and `Gaia DR4` astrometry, we report **four previously uncataloged extragalactic discoveries** (`ELG-10`, `ELG-12`, `ELG-14`, and `ELG-18`; zero prior hits across Milliquas v8, SDSS DR16Q, Lemon et al. 2019/2023, Dawes et al. 2022, He et al. 2023, BZCAT5, OpenAlex, arXiv, Zenodo, and Skydex):

1. **Lensless Wide-Separation Quasar Twins (`ELG-10` & `ELG-12`):** **`ELG-10`** (`DESI J165842.6+310400`, `z = 1.59551 / 1.59475`, `Δv = 87.7 km/s`, `θ = 5.523"`, `47.0 kpc` projected) exhibits `r_raw = 0.913` and continuum-subtracted `r_lines = 0.800` across `491` spectral bins (`7,781` pixels) with zero foreground galaxies in DECam DR10 and a smooth `1.42 -> 2.01` blue-to-red flux ratio slope. **`ELG-12`** (`DESI J082037.6+020805`, `z = 2.88392 / 2.88437`, **`Δv = 35.1 km/s`**, **`θ = 9.114"`**, `72.0 kpc` projected) is the single strict achromatic lensless survivor across `1,647,483` DESI DR1 quasars: its DECam DR10 inter-image gap is pitch black (`gap SNR = 0.55`), yet the two independent spectra maintain an achromatic flux ratio **`F_A/F_B = 2.015` (`R/B = 0.973`, `2.77%` deviation over `5,000 Å`)** with tight `Lyα+N V` (`r = +0.832`), `C IV` (`r = +0.847`), and foreground **`Lyα` forest (`3,950–4,550 Å`, `r = +0.514`)** cross-correlation.
2. **Redrock-Failure Extreme Quasar Rescues (`ELG-14` & `ELG-18`):** **`ELG-14`** (`DESI J021903.3+121118` / `VLASS1QLCIR J021903.31+121118.4`)—misclassified by Redrock as `GALAXY z = 1.6524 (zwarn = 4)`—is rescued via **six locked UV emission lines (`Lyα`, `N V`, `Si IV`, `C IV` `21.5σ`, `C III]` `14.8σ`, `Mg II` `18.0σ`)** at **`z_true = 2.0704 ± 0.0037`**, revealing a heavily dust-reddened (`g - z = +2.30`, `W1 - W2 = +1.063`, `W2 - W3 = +3.845`) steep-spectrum compact radio quasar (`19.6 mJy` NVSS `1.4 GHz` -> `8.09 mJy` VLASS `3.0 GHz`, **`α_rad = -1.16`**, CSS class). **`ELG-18`** (`DESI J085741.3+691048` / `AllWISE J085741.26+691048.5`)—misclassified as `GALAXY z = 1.1120 (zwarn = 4)`—is rescued as an extreme **`z_sys = 1.8999`** hyper-red (`W1 - W2 = +1.602`, `W2 - W3 = +3.257`) **four-trough `LoBAL` quasar** exhibiting synchronized `~10,000 km/s` broad absorption troughs across `Si IV` (`BI = 14,372 km/s`, `96.7%` peak depth), **`C IV` (`BI = 14,771 km/s`, `99.5%` saturated)**, `Al III` (`BI = 7,576 km/s`), and `Mg II` (`BI = 7,237 km/s`), placing it in the extreme upper tail of DESI/SDSS BAL outflow energetics.

All spectral flux arrays, emission/absorption fits, and offline verification plates are archived for 100% reproducible execution.

---

## 1. Introduction

The **Dark Energy Spectroscopic Instrument Data Release 1 (DESI DR1)** provides uniform `3,600–9,824 Å` (`R ~ 2,000–5,500`) spectroscopy across more than `1.64 million` quasars and millions of faint extragalactic targets (DESI Collaboration et al. 2025). Two scientifically rich extragalactic regimes sit near the blind spots of standard catalog pipelines:

1. **Wide-Separation (`5"–10"`) Lensless Quasar Twins (`ELG-10`, `ELG-12`):** Strong gravitational lensing by a massive galaxy typically produces `1"–3"` image separations, whereas cluster- or group-scale dark-matter halos (`M_vir ~ 10¹³–10¹⁴ M_☉`) can split background quasars by `5"–15"` (Inada et al. 2003; Napier et al. 2023). Equally rare are physical binary quasars (`40–80 kpc` projected separation) caught in synchronized dual-AGN triggering with near-identical spectra (`|Δv| < 100 km/s`) and coherent transverse `Lyα` forest absorption across `~70 kpc` (Hennawi et al. 2006; Findlay et al. 2018). Identifying wide pairs whose spectra match achromatically to `< 3%` across `5,000 Å` while the inter-image DECam DR10 gap shows zero optical lens (`SNR < 1`) directly isolates either an extraordinarily high mass-to-light ("dark") cluster lens / exotic compact lensing geometry or a benchmark dual-quasar probe of `z ~ 2.9` IGM coherence.
2. **Automated `Redrock` Template Failures (`ELG-14`, `ELG-18`):** Because automated PCA redshift fitters rely on standard unobscured blue quasar templates, quasars undergoing severe dust reddening (`E(B-V) > 0.3`) or extreme low-ionization broad absorption (`LoBAL` / `FeLoBAL` troughs erasing `> 70%–99%` of the rest-frame UV continuum) routinely trigger `zwarn = 4` (`LOW_DELTACHI2`) and get mislabeled as mid-redshift galaxies (Trump et al. 2006; Hall et al. 2002; Fawcett et al. 2023). Yet these exact "blowout-phase" quasars—compact steep-spectrum (`CSS`) young radio jets (`ELG-14`) and saturated `10,000–22,000 km/s` radiation-driven `LoBAL` winds (`ELG-18`)—represent the peak epoch of AGN feedback at Cosmic Noon (`z ~ 1.9–2.1`).

---

## 2. Verification Methodology

All four objects are independently verified offline via `verify_elg10.py`, `verify_elg12.py`, `verify_elg14.py`, and `verify_elg18.py` from frozen SPARCL `7,781`-pixel DESI DR1 spectral bundles and multi-survey photometry (`github.com/pharaouk/elg-discoveries`):

1. **Lensless Twin Spectral & Gap Forensics (`ELG-10`, `ELG-12`):** Both components are confirmed to originate from distinct `TARGETID` fibers (`same_sparcl_id = False`) at separations (`5.523"` and `9.114"`) vastly exceeding DESI's `1.5"` fiber diameter, ruling out fiber bleed. Flux vectors `F_A(λ)` and `F_B(λ)` are evaluated across `491` inverse-variance-weighted wavelength bins (`3,600–9,800 Å`) for raw Pearson correlation (`r_raw`), continuum-subtracted emission-line correlation (`r_lines`), blue (`< 5,500 Å`) vs. red (`> 6,500 Å`) median flux ratio (`R/B`), and—for `ELG-12`—rest-frame `Lyα` forest (`3,950–4,550 Å`) pixel-by-pixel coherence. Deep DECam DR10 inter-image cutouts verify zero foreground lensing galaxies down to `r ~ 24.5 AB`.
2. **Emission-Line Lock & Radio/MIR Forensics (`ELG-14`):** Multi-line Gaussian centroids across `Lyα 1216`, `N V 1240`, `Si IV 1397`, `C IV 1549`, `C III] 1909`, and `Mg II 2799` establish `z_true = 2.0704 ± 0.0037` (`> 34σ` combined line significance). Cross-matching `NVSS` (`1.4 GHz`) and `VLASS` (`3.0 GHz`, `0.295"` offset) yields the radio spectral index $\alpha_{\mathrm{rad}} = \ln(S_{3.0}/S_{1.4}) / \ln(3.0/1.4) = -1.16$.
3. **Balnicity Index (`BI`) & Absorption Index (`AI`) Integration (`ELG-18`):** Using the rest-frame power-law continuum ($\beta = -0.66$) anchored to line-free windows around $z_{\mathrm{sys}} = 1.8999$, we integrate the standard Weymann et al. (1991) balnicity index:
   $$\mathrm{BI} = \int_{3000}^{25000} \left[1 - \frac{f(v)}{0.9}\right] C(v)\,dv$$
   (where $C(v) = 1$ over contiguous troughs $\ge 2{,}000\,\mathrm{km\,s^{-1}}$ below $0.9\times$ continuum) independently across all four resonance transitions (`Si IV`, `C IV`, `Al III`, `Mg II`).

---

## 3. Master Summary & Individual Discoveries

| Target | DESI Designation & `TARGETID` | R.A., Decl. (deg) | Redshift (`z`) | Class | Key Verified Signature | Novelty Shield |
|---|---|---|---|---|---|---|
| **`ELG-10`** | `DESI J165842.6+310400` (`39628502659500192` / `...0152`) | `254.67751, +31.06672` | `1.59551 / 1.59475` (`Δv = 87.7 km/s`) | Lensless `5.52"` QSO twin (`47.0 kpc`) | `r_raw = 0.913`, `r_lines = 0.800`, `0` DECam lens galaxies; smooth `1.42 -> 2.01` ratio slope | `0/11` archives |
| **`ELG-12`** | `DESI J082037.6+020805` (`39627841184206937` / `...6991`) | `125.15672, +2.13475` | `2.88392 / 2.88437` (`Δv = 35.1 km/s`) | **Achromatic lensless `9.11"` QSO twin** (`72.0 kpc`) | **`F_A/F_B = 2.015`, `R/B = 0.973` (`2.77%` flat)**; `Lyα+NV r = 0.832`, `CIV r = 0.847`, **`Lyα` forest `r = 0.514`**; `gap SNR = 0.55` | `0/15` archives |
| **`ELG-14`** | `DESI J021903.3+121118` (`39628079307428090`) | `34.76376, +12.18840` | **`2.0704 ± 0.0037`** *(Redrock `1.6524`)* | Reddened CSS radio quasar (rescue) | `6` UV lines locked (`CIV 21.5σ`, `MgII 18.0σ`, `CIII] 14.8σ`); **`19.6 -> 8.09 mJy` (`α = -1.16`)**; `W1-W2 = +1.06`, `g-z = +2.30` | `0/10` archives |
| **`ELG-18`** | `DESI J085741.3+691048` (`39633483055762517`) | `134.42192, +69.18014` | **`1.8999`** *(Redrock `1.1120`)* | **Extreme 4-trough `LoBAL` quasar** (rescue) | **`BI_CIV = 14,771 km/s` (`99.5%` sat)**, `BI_SiIV = 14,372`, `BI_AlIII = 7,576`, `BI_MgII = 7,237`; **`W1-W2 = +1.602`** | `0/9` archives |

### 3.1 `ELG-10` & `ELG-12` — Wide-Separation Lensless Quasar Twins

- **`ELG-10` (`DESI J165842.6+310400`, Hercules):** Two quasars separated by `5.523"` (`47.0 kpc` at `z = 1.595`) with `Δz = 0.000759` (`Δv = 87.7 km/s`), zero foreground galaxies in DECam DR10, and `Gaia DR4` Component A parallax `-0.73 mas` (`RUWE = 0.991`). Across `7,781` pixels, `F_A` and `F_B` correlate at `r_raw = 0.913` and `r_lines = 0.800`, with a smooth chromatic ratio drift (`1.422` blue `< 5,500 Å` -> `2.006` red `> 6,500 Å`, median `1.826`), consistent with either differential reddening across an optically faint lens or a close physical dual quasar.
- **`ELG-12` (`DESI J082037.6+020805`, Hydra):** The sole survivor of an all-sky search across `1,647,483` DESI DR1 quasars enforcing `θ > 4"`, `|Δv| < 100 km/s`, dark inter-image DECam gap (`SNR < 1.5`), and `< 5%` achromaticity across `5,000 Å`. At `θ = 9.114"` (`72.0 kpc` at `z = 2.884`, `Δv = 35.1 km/s`), the inter-image DECam DR10 gap has `SNR = 0.55`, yet **`F_A/F_B = 2.015`** stays flat to **`2.77%` (`R/B = 0.973`)** from `3,600 Å` to `9,800 Å`, with strong `Lyα+N V` (`r = +0.832`), `C IV` (`r = +0.847`), and foreground **`Lyα` forest (`r = +0.514`)** cross-correlation. Both a high-`M/L` dark galaxy-group lens (`θ_E ~ 4.5"`, `M_lens ~ 5 × 10¹³ M_☉` if `z_lens > 1.2`) and an extraordinary `72 kpc` synchronized physical binary quasar remain viable—making `ELG-12` a prime target for deep near-IR imaging (`JWST NIRCam` / `Keck AO`) and multi-epoch reverberation time-delay monitoring (`Δt ~ months–years`).

![ELG-10 Verification Plate](figures/elg10_verification_plate.png)
![ELG-12 Verification Plate](figures/elg12_verification_plate.png)

### 3.2 `ELG-14` & `ELG-18` — Extreme Redrock-Failure Quasar Rescues at Cosmic Noon

- **`ELG-14` (`DESI J021903.3+121118`, Aries):** Misclassified by Redrock as `GALAXY z = 1.6524 (zwarn = 4)`, `ELG-14` exhibits six unambiguous UV emission lines locked to **`z_true = 2.0704 ± 0.0037`**: `Lyα` (`9.5σ`, `FWHM = 988 km/s`), `N V` (`7.4σ`), `Si IV` (`6.1σ`), **`C IV` (`21.5σ`, `1,039 km/s`)**, **`C III]` (`14.8σ`, `2,103 km/s`)**, and **`Mg II` (`18.0σ`, `3,740 km/s`)**. Its steep optical continuum (`g - z = +2.303`, `G = 20.26`), luminous hot-dust mid-IR colors (`W1 = 15.86`, `W2 = 14.80`, `W3 = 10.95`, `W4 = 8.52`; `W1 - W2 = +1.063`, `W2 - W3 = +3.845`), and compact steep-spectrum (`CSS`) radio emission (**`19.6 ± 0.7 mJy` NVSS `1.4 GHz` -> `8.09 ± 0.24 mJy` VLASS `3.0 GHz`**, `α_rad = -1.16`, compact within `0.30"`) identify a dusty, young jet-launching quasar caught during the obscured AGN blowout transition (Fawcett et al. 2023).
- **`ELG-18` (`DESI J085741.3+691048`, Ursa Major):** Misclassified by Redrock as `GALAXY z = 1.1120 (zwarn = 4)`, `ELG-18` is an extreme **`z_sys = 1.8999`** four-trough `LoBAL` quasar (`Gaia DR4 G = 20.57`, zero parallax `0.15 ± 0.51 mas`, zero PM `0.15 mas/yr`, `RUWE = 1.032`). Four synchronized `0–22,000 km/s` absorption troughs cut directly through the continuum (`v_deepest ≈ 6,000–10,600 km/s`): `Si IV` (`BI = 14,372 km/s`, `EW_rest = 67.9 Å`, `96.7%` depth), **`C IV` (`BI = 14,771 km/s`, `EW_rest = 74.9 Å`, `99.5%` saturated)**, `Al III` (`BI = 7,576 km/s`, `EW_rest = 55.8 Å`, `75.4%` depth), and `Mg II` (`BI = 7,237 km/s`, `EW_rest = 75.9 Å`, `70.2%` depth). Coupled with its extreme mid-IR torus color (**`W1 - W2 = +1.602`**, `W2 - W3 = +3.257`, `W3 = 11.29`, `W4 = 8.87`) and radio/X-ray silence (`VLASS = 0`, `LoTSS = 0`, `eRASS1 = 0`), `ELG-18` belongs to the rarest `< 0.05%` high-balnicity `LoBAL` blowout quasars, demonstrating that `zwarn = 4` DESI failures contain dramatic uncataloged AGN wind laboratories.

![ELG-14 Verification Plate](figures/elg14_verification_plate.png)
![ELG-18 Verification Plate](figures/elg18_verification_plate.png)

---

## 4. Follow-Up Priorities & Data Availability

- **For `ELG-12` (and `ELG-10`):** Deep near-infrared imaging (`Keck NIRC2 AO` or `JWST NIRCam F150W/F277W`, `~15 min`) immediately tests whether an optically invisible `z > 1.2` massive lensing galaxy or group core sits inside the `9.11"` dark gap (`gap SNR = 0.55`), while `2–3` epochs of `8m`-class optical spectroscopy (`VLT X-shooter` / `Keck LRIS`) test for coherent time-delayed variability vs. independent binary-quasar fluctuations and resolve `Lyα` forest absorption lines at `R > 6,000`.
- **For `ELG-14` & `ELG-18`:** Near-infrared spectroscopy (`Keck NIRES` / `Gemini GNIRS` `JHK` bands, `20–30 min`) accesses rest-frame `Hβ`, `[O III] 5007 Å`, and `Hα` to measure systemic black-hole masses (`M_BH`), Eddington ratios, and `[O III]` outflow velocities, while `VLBA` sub-arcsecond radio imaging of `ELG-14` resolves the compact steep-spectrum (`α = -1.16`) young radio jet.

All frozen DESI DR1 spectra, cutouts, and offline verification scripts are openly archived at `https://github.com/pharaouk/elg-discoveries`.

---

## References

- Dawes, C., Storfer, C., Huang, X., et al. 2022, ApJS, 267, 29
- DESI Collaboration, Abdul-Karim, M., et al. 2025, arXiv:2503.14745 (DESI DR1)
- Fawcett, V. A., Alexander, D. M., Brodzeller, A., et al. 2023, MNRAS, 525, 5575
- Findlay, J. R., Prochaska, J. X., Hennawi, J. F., et al. 2018, ApJS, 236, 44
- Hall, P. B., Anderson, S. F., Strauss, M. A., et al. 2002, ApJS, 141, 267
- He, Z., Er, X., Long, Q., et al. 2023, A&A, 672, A123
- Hennawi, J. F., Strauss, M. A., Oguri, M., et al. 2006, AJ, 131, 1
- Inada, N., Oguri, M., Pindor, B., et al. 2003, Nature, 426, 810
- Lemon, C., Auger, M. W., McMahon, R. G., et al. 2019, MNRAS, 483, 4242
- Lemon, C., Anguita, T., Auger-Williams, M. W., et al. 2023, MNRAS, 520, 3305
- Napier, K., Sharon, K., Dahle, H., et al. 2023, ApJ, 959, 134
- Trump, J. R., Hall, P. B., Reichard, T. A., et al. 2006, ApJS, 165, 1
- Weymann, R. J., Morris, S. L., Foltz, C. B., & Hewett, P. C. 1991, ApJ, 373, 23
