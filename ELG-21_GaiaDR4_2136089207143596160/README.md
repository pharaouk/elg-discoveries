# ELG-21 (Gaia DR4 2136089207143596160)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 293.35286°`, `Dec = 51.59949°`

## Overview

**ELG-21 (`Gaia DR4 2136089207143596160`)** is a nearby (`188.7 pc`), newly resolved Gaia DR4 astrometric binary inside the Kepler field (`RA = 293.35286°`, `Dec = +51.59949°`) in which a tiny, metal-poor **`0.196 ± 0.004 M_☉` M-dwarf** (`M_G = +10.83`, `Teff = 3,488 K`, `log g = 5.00`, `[M/H] = -0.59`) orbits an unseen **`0.484 ± 0.011 M_☉` dark degenerate remnant** every `3.67 years` on a remarkably circular (`e = 0.050 ± 0.012`), **`143.6σ`** orbit (`gof = -0.044`).

## Observational Evidence

- **Ultra-Clean Gaia DR4 Astrometric Solution:** Unresolved in Gaia DR3 (`RUWE = 3.47`, `ϖ = 4.88 ± 0.20 mas`), Gaia DR4 locks the full orbital solution (`solution_type = Orbital`, `P = 1,341.52 ± 3.84 d`, `e = 0.0502 ± 0.0123`, `significance = 143.62σ`, `gof = -0.044`, `ϖ = 5.2992 ± 0.0433 mas` = `122.4σ`, `d = 188.7 pc`).
- **Dark-Remnant Mass-Luminosity Proof:** Gaia DR4 `nss_masses` determines `M_1 = 0.196 [0.192–0.200] M_☉` and `M_2 = 0.484 [0.474–0.495] M_☉` (`fluxratio_upper = 0.0`). A main-sequence star of `0.484 M_☉` would be **`~44×` brighter** than the observed `0.196 M_☉` M-dwarf — 100% excluded by the `M_G = +10.83` luminosity and `143.6σ` photocenter orbit.
- **UV-Dark & Photometrically Quiet:** Completely undetected in GALEX AIS (`FUV/NUV > 21 mag`), constraining any white dwarf companion to an **ultra-cool, old (`T_eff < 6,000 K`) He-core or low-mass CO white dwarf**. `7.6 years` of ZTF DR23 monitoring (`1,974` epochs: `zr σ = 0.0195 mag`, `zg σ = 0.0604 mag`) shows no eclipses or mass transfer. Pan-STARRS1 confirms an isolated red point source (`0` Gaia neighbors `< 9"`).

## Physical Interpretation & Recommended Follow-Up

Long-period (`~1,340 d`), nearly circular (`e = 0.050`) `WD + M-dwarf` binaries with `M_WD ~ 0.48 M_☉` (right near the He-core / low-mass CO white-dwarf boundary) are rare fossil benchmarks of stable non-conservative mass transfer or wide-orbit common-envelope evolution. Deep UV imaging (HST/UVOT) or high-contrast near-IR imaging at `~13 mas` maximum elongation will directly measure the remnant's cooling age.

## Novelty & Literature Audit

Zero prior publications or binary/compact-object classifications in OpenAlex, arXiv, Zenodo, and SkyDex (SIMBAD contains only a generic `Gaia DR3 Em*` listing).

**Author:** Farouk Elghamry (`@pharaouk`)

## Offline Verification
```bash
python3 verify_elg21.py
```

![ELG-21 Verification Plate](figures/elg21_verification_plate.png)

---

## Reproducibility & Package Contents

- **Offline Verification Script:** [`verify_elg21.py`](verify_elg21.py) — recomputes all core diagnostics from frozen local archive data and regenerates the 4-panel verification plate.
- **Frozen Archive Bundle:** [`data/elg-21-j193325_bundle.json`](data/elg-21-j193325_bundle.json) (plus compact [`data/summary.json`](data/summary.json)).
- **Compressed Cutout:** [`assets/cutout.webp`](assets/cutout.webp).
- **Verification Plate:** [`figures/elg21_verification_plate.png`](figures/elg21_verification_plate.png).
- **Skydex Ledger Page:** [https://skydex.org/elg-21-j193325](https://skydex.org/elg-21-j193325)

```bash
python3 ELG-21_GaiaDR4_2136089207143596160/verify_elg21.py
```
