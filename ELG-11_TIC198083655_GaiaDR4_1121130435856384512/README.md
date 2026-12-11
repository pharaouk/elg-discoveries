# ELG-11 (`TIC 198083655` / `Gaia DR4 1121130435856384512`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 141.561936°`, `Dec = +73.539783°` (`b = +36.51°`, Ursa Major)  
**Class:** Uncataloged ultra-eccentric (`e = 0.673`, `P = 40.98223 d`) detached `K4V + K4V` twin eclipsing binary

## Summary
Uncataloged dust-free (`W1-W3 = -0.17`), ultra-eccentric (`e = 0.6734`, `omega = 128.4 deg`) detached `K4V + K4V` twin eclipsing binary at `608.5 pc` (`G = 14.87`, `M_G = +5.95`, `RUWE = 0.952`). Locked across **7 TESS sectors (2019-2024: S14, S20, S40, S47, S53, S60, S74)**, **3 ZTF negative-difference eclipses**, and **Gaia DR4** (`dBP/dRP = 1.015`, `skew_G = +8.07`, `RV_err = 6.22 km/s` across `46` transits). Primary (periastron) eclipses last `3.17 hr` (`51.6%` deep); secondary (apastron) eclipses occur at `phi_sec = 0.1996` (`+8.18 d`) and last **`10.25 hr` (`3.23x` wider)** with a flat totality bottom and `1-3 minute` linear timing residuals across `902 days`. Empty TESS sectors S20, S47, and S53 all fall cleanly inside the `32.8 d` apastron gap. Verified `0` hits across Villanova live TESS EB, Prsa+2022, IJspeert+2021, Howard+2022, Green+2023, Gaia DR3/DR4 EB, VSX, Chen+2020 ZTF, ASAS-SN, OpenAlex, Zenodo, and arXiv.

## Offline Verification
```bash
python3 verify_elg11.py
```

![ELG-11 Verification Plate](figures/elg11_verification_plate.png)

---

## Reproducibility & Package Contents

- **Offline Verification Script:** [`verify_elg11.py`](verify_elg11.py) — recomputes all core diagnostics from frozen local archive data and regenerates the 4-panel verification plate.
- **Frozen Archive Bundle:** [`data/elg-11-j092614_bundle.json`](data/elg-11-j092614_bundle.json) (plus compact [`data/summary.json`](data/summary.json)).
- **Compressed Cutout:** [`assets/cutout.webp`](assets/cutout.webp).
- **Verification Plate:** [`figures/elg11_verification_plate.png`](figures/elg11_verification_plate.png).
- **Skydex Ledger Page:** [https://skydex.org/elg-11-j092614](https://skydex.org/elg-11-j092614)

```bash
python3 ELG-11_TIC198083655_GaiaDR4_1121130435856384512/verify_elg11.py
```
