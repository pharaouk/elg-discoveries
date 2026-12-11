# ELG-14 (DESI J021903.3+121118)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 34.763762°`, `Dec = +12.188402°`

## Overview

**ELG-14 (`DESI J021903.3+121118`)** is an uncataloged dust-reddened, radio-loud compact steep-spectrum (CSS) quasar at **`z = 2.0704 ± 0.0037`** recovered from DESI-DR1 spectra flagged with redshift-fitting failure (`zwarn = 4`). Standard automated template fitting misclassified this bright optical/radio point source as a `z = 1.6524` `GALAXY` because heavy rest-frame UV dust extinction (`β_λ = +1.23`, SDSS `g - z = +2.30`) suppresses its blue continuum.

## Observational Evidence

- **Six Locked Emission Lines (`>34σ` Combined):** `Lyα 1216` (`3737.3 Å`, `9.5σ`, `FWHM = 988 km/s`), `N V 1240` (`3817.1 Å`, `7.4σ`, `1406 km/s`), `Si IV 1397` (`4288.7 Å`, `6.1σ`), `C IV 1549` (`4767.5 Å`, `21.5σ`, `1039 km/s`), `C III] 1909` (`5859.7 Å`, `14.8σ`, `2103 km/s`), and broad `Mg II 2799` (`8593.0 Å`, `18.0σ`, `3740 km/s`), yielding `z = 2.0704 ± 0.0037`.
- **Compact Steep-Spectrum Radio Source:** Exact sub-arcsecond match (`0.295"`) to `VLASS1QLCIR J021903.31+121118.4` (`F_tot = 8.09 ± 0.24 mJy` at `3.0 GHz`, compact deconvolved size `1.28" × 0.34"`) and `NVSS 021903+121118` (`19.6 ± 0.7 mJy` at `1.4 GHz`), giving a steep spectral index `α_rad = -1.16` and rest-frame `L_1.4GHz ~ 6.5 × 10^26 W/Hz`.
- **Mid-IR Dust Torus & Astrometry:** `AllWISE J021903.28+121118.0` (`0.259"`): `W1 = 15.860`, `W2 = 14.797` (`W1 - W2 = +1.063`), `W3 = 10.952` (`W2 - W3 = +3.845`), `W4 = 8.519`. `Gaia DR4 72968951738565376`: `G = 20.257`, `RUWE = 0.987`, `PM = 0.35 mas/yr` (point-like extragalactic nucleus).

## Physical Interpretation & Recommended Follow-Up

The combination of strong steep-spectrum compact radio emission (`α = -1.16`), luminous warm torus (`W2 - W3 = +3.85`), heavily reddened optical continuum (`β_λ = +1.23`), and narrow rest-UV emission lines paired with broad `Mg II` (`3,740 km/s`) identifies **ELG-14** as a textbook young, dust-enshrouded "blowout-phase" radio-loud CSS quasar at cosmic noon. Near-IR spectroscopy (`Hβ/[O III]/Hα` in `H/K` bands) and high-resolution radio imaging (VLBA/e-MERLIN) will measure its jet size and obscured bolometric luminosity.

## Novelty & Literature Audit

Zero prior classification or publications in Milliquas v8 (`VII/294`), Roma-BZCAT v5 (`VII/274`), Fermi 4FGL-DR4, WISE Blazar Catalog, eRASS1, 2RXS, 4XMM, OpenAlex, arXiv, Zenodo, web search, and SkyDex.

**Author:** Farouk Elghamry (`@pharaouk`)

## Offline Verification
```bash
python3 verify_elg14.py
```

![ELG-14 Verification Plate](figures/elg14_verification_plate.png)

---

## Reproducibility & Package Contents

- **Offline Verification Script:** [`verify_elg14.py`](verify_elg14.py) — recomputes all core diagnostics from frozen local archive data and regenerates the 4-panel verification plate.
- **Frozen Archive Bundle:** [`data/elg-14-j021903_bundle.json`](data/elg-14-j021903_bundle.json) (plus compact [`data/summary.json`](data/summary.json)).
- **Compressed Cutout:** [`assets/cutout.webp`](assets/cutout.webp).
- **Verification Plate:** [`figures/elg14_verification_plate.png`](figures/elg14_verification_plate.png).
- **Skydex Ledger Page:** [https://skydex.org/elg-14-j021903](https://skydex.org/elg-14-j021903)

```bash
python3 ELG-14_DESI_J021903+121118/verify_elg14.py
```
