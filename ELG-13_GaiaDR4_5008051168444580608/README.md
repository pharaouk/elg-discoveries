# ELG-13 (`Gaia DR4 5008051168444580608`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 22.949690°`, `Dec = -41.100450°` (`b = -73.75°`, Phoenix)  
**Class:** Uncataloged nearby (`241.7 pc`, `G = 12.77`) `P = 30.60925 d` `K1V + K1V` twin eclipsing binary locked across 8 years of TESS (`2018-2026`)

## Summary
Bright (`G = 12.77`), completely isolated (`0` Gaia DR4 neighbors brighter than `G = 20.6` within `44"`, `RUWE = 1.018`, dust-free `W1-W3 = +0.002`) detached `K1V + K1V` twin eclipsing binary at `241.7 pc` (`M_G = +5.86`, `dBP/dRP = 1.066`, `skew_G = +10.99`, `RV_err = 0.84 km/s` across `78` RVS transits consistent with equal-mass SB2 line cancellation). Combining TESS Sectors 2 (2018), 69 (2023), and 107 (2026) locks `P = 30.609250 d` over `2,923 days` (`95.5` orbits) with `7-minute` primary O-C stability (`0.00, -0.12, 0.00 hr`) and measures a constant secondary offset `+1.69 hr` (2018) and `+1.70 hr` (2026) (`phi_sec = 0.50230`, `e cos omega = +0.0036 +/- 0.0001`). Verified `0` hits across Prsa+2022, IJspeert+2021, Howard+2022, Green+2023, Gaia DR4 EB, VSX, ASAS-SN, VLASS, RACS, eRASS1, OpenAlex, Zenodo, and arXiv.

## Offline Verification
```bash
python3 verify_elg13.py
```

![ELG-13 Verification Plate](figures/elg13_verification_plate.png)

---

## Reproducibility & Package Contents

- **Offline Verification Script:** [`verify_elg13.py`](verify_elg13.py) — recomputes all core diagnostics from frozen local archive data and regenerates the 4-panel verification plate.
- **Frozen Archive Bundle:** [`data/elg-13-j013147_bundle.json`](data/elg-13-j013147_bundle.json) (plus compact [`data/summary.json`](data/summary.json)).
- **Compressed Cutout:** [`assets/cutout.webp`](assets/cutout.webp).
- **Verification Plate:** [`figures/elg13_verification_plate.png`](figures/elg13_verification_plate.png).
- **Skydex Ledger Page:** [https://skydex.org/elg-13-j013147](https://skydex.org/elg-13-j013147)

```bash
python3 ELG-13_GaiaDR4_5008051168444580608/verify_elg13.py
```
