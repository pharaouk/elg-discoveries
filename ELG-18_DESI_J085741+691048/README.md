# ELG-18 (DESI J085741.3+691048)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 134.421919°`, `Dec = +69.180141°`

## Overview

**ELG-18 (`DESI J085741.3+691048`)** is an uncataloged, hyper-extreme `z_sys = 1.900` Low-Ionization Broad Absorption Line (`LoBAL`) quasar in Ursa Major (`RA = 134.42192°`, `Dec = +69.18014°`). Because four massive relativistic outflow troughs obliterate `70%–99.5%` of its UV continuum across `~15,000–20,000 km/s`, automated DESI Redrock template fitting catastrophically failed (`GALAXY z = 1.1120`, `zwarn = 4`).

## Observational Evidence

- **Four Synchronized Relativistic Outflow Troughs (`z_sys = 1.900`):** Power-law continuum fitting (`β_λ = -0.660`) and red emission-wall alignment (`Si IV 1397`, `C IV 1549`, `Al III 1857`, `Mg II 2799`) lock `z_sys = 1.900` and reveal extreme Weymann Balnicity Indices (`BI`) across all four ionization states:
  - **`Si IV 1397`:** `λ_min = 3924.8 Å`, deepest at `9,300 km/s`, `96.7%` absorbed, `EW_rest = 67.9 Å`, **`BI = 14,372 km/s`**.
  - **`C IV 1549`:** `λ_min = 4333.2 Å`, deepest at `10,600 km/s`, **`99.5%` black-bottom saturation**, `EW_rest = 74.9 Å`, **`BI = 14,771 km/s`**.
  - **`Al III 1857`:** `λ_min = 5278.4 Å`, deepest at `6,000 km/s`, `75.4%` absorbed, `EW_rest = 55.8 Å`, **`BI = 7,576 km/s`**.
  - **`Mg II 2799`:** `λ_min = 7858.8 Å`, deepest at `9,500 km/s`, `70.2%` absorbed, `EW_rest = 75.9 Å`, **`BI = 7,237 km/s`**.
- **Hyper-Red Mid-IR AGN Torus & Extragalactic Astrometry:** `AllWISE J085741.26+691048.5` exhibits an extreme AGN torus color **`W1 - W2 = +1.602`** (`W1 = 16.147 ± 0.051`, `W2 = 14.545 ± 0.046`, `W3 = 11.288 ± 0.150`, `W2 - W3 = +3.257`, `W4 = 8.873`). `Gaia DR4 1118196831458034944` confirms an extragalactic point source (`G = 20.567`, `ϖ = 0.15 ± 0.51 mas`, `PM = 0.147 mas/yr`, `RUWE = 1.032`).
- **Radio & X-Ray Quietness:** `0` detections in VLASS (`3 GHz`), LoTSS DR2 (`144 MHz`), eRASS1, and 4XMM-DR13, consistent with Compton-thick / heavily X-ray-absorbed LoBAL wind launching.

## Physical Interpretation & Recommended Follow-Up

With `BI(C IV) = 14,771 km/s`, `BI(Mg II) = 7,237 km/s`, `99.5%` black-bottom saturation, and `W1 - W2 = +1.602`, **ELG-18** belongs to the rarest ~0.1% high-kinetic-power `LoBAL` quasar blowout population driving galaxy-scale AGN feedback at `z ~ 2`. Near-IR spectroscopy (`H/K` bands for `[O III] 5007` and `Hβ` systemic redshift + black-hole mass) and repeat optical spectroscopy (to measure BAL trough acceleration/variability) are strongly warranted.

## Novelty & Literature Audit

Zero prior hits in Milliquas v8 (`VII/294`), SDSS DR16Q (`VII/289`), SDSS DR16 photometry, VLASS, LoTSS DR2, eRASS1, 4XMM, OpenAlex, arXiv, Zenodo, web search, and SkyDex.

**Author:** Farouk Elghamry (`@pharaouk`)

## Offline Verification
```bash
python3 verify_elg18.py
```

![ELG-18 Verification Plate](figures/elg18_verification_plate.png)

---

## Reproducibility & Package Contents

- **Offline Verification Script:** [`verify_elg18.py`](verify_elg18.py) — recomputes all core diagnostics from frozen local archive data and regenerates the 4-panel verification plate.
- **Frozen Archive Bundle:** [`data/elg-18-j085741_bundle.json`](data/elg-18-j085741_bundle.json) (plus compact [`data/summary.json`](data/summary.json)).
- **Compressed Cutout:** [`assets/cutout.webp`](assets/cutout.webp).
- **Verification Plate:** [`figures/elg18_verification_plate.png`](figures/elg18_verification_plate.png).
- **Skydex Ledger Page:** [https://skydex.org/elg-18-j085741](https://skydex.org/elg-18-j085741)

```bash
python3 ELG-18_DESI_J085741+691048/verify_elg18.py
```
