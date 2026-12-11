# ELG-12 (`DESI J082037.6+020805`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 125.156723°`, `Dec = +2.134754°` (Hydra)  
**Class:** Uncataloged achromatic `9.114"` lensless `z = 2.884` quasar twin (`dv = 35.1 km/s`, `R/B = 0.973`)

## Summary
Single strict achromatic, visually lensless, ultra-tight quasar twin recovered across `1,647,483` unique DESI-DR1 quasars (`sep = 9.114"`, `72.0 kpc` projected, `z = 2.88392 / 2.88437`, `dv = 35.1 km/s`). DECam Legacy DR10 shows pitch-black inter-quasar sky (`gapSNR = 0.55`, zero visible foreground galaxy or cluster). `7,781`-pixel DESI-DR1 spectra reveal a flat optical flux ratio across `5,000 A` (`F_A/F_B = 2.015`, `R/B = 0.973`, flat to `2.7%`), matched broad lines (`Ly-alpha + N V r = +0.832`, `C IV r = +0.847`, global `r_lines = 0.763`), and correlated `Ly-alpha` forest absorption (`r = +0.514` across `61` bins). Completely uncataloged (`0` hits in Milliquas, all 4 strong-lens catalogs, VLASS/FIRST/NVSS/RACS, eRASS1/4XMM/2SXPS, OpenAlex, Zenodo, and arXiv).

## Offline Verification
```bash
python3 verify_elg12.py
```

![ELG-12 Verification Plate](figures/elg12_verification_plate.png)

---

## Reproducibility & Package Contents

- **Offline Verification Script:** [`verify_elg12.py`](verify_elg12.py) — recomputes all core diagnostics from frozen local archive data and regenerates the 4-panel verification plate.
- **Frozen Archive Bundle:** [`data/elg-12-j082037_bundle.json`](data/elg-12-j082037_bundle.json) (plus compact [`data/summary.json`](data/summary.json)).
- **Compressed Cutout:** [`assets/cutout.webp`](assets/cutout.webp).
- **Verification Plate:** [`figures/elg12_verification_plate.png`](figures/elg12_verification_plate.png).
- **Skydex Ledger Page:** [https://skydex.org/elg-12-j082037](https://skydex.org/elg-12-j082037)

```bash
python3 ELG-12_DESI_J082037+020805/verify_elg12.py
```
