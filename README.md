# Elghamry Astronomical Discoveries (`ELG-1` through `ELG-5`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Release Date:** December 10, 2026  
**License:** MIT (verification scripts and derived tables; underlying survey data are public domain / public archive releases)

This repository provides **100% offline-reproducible verification scripts, frozen public archive tables, compressed cutouts, publication plates, and the companion research manuscript** for five previously unreported mid-infrared astronomical anomalies discovered across live **Gaia DR4**, **NASA SPHEREx DR1 (`0.75–5.01 μm`)**, **DESI DR1**, **SDSS DR18**, **AllWISE / 10-year NEOWISE-R**, **CatWISE2020**, **ZTF DR24**, **DECam Legacy DR10**, and **Pan-STARRS1**.

---

## Discovery Catalog (`ELG-1` – `ELG-5`)

| Designation | Sky Object & Coordinates (ICRS) | Class | Headline Verified Signature (2026-12-10) | Offline Verification |
|---|---|---|---|---|
| **[`Elghamry-1`](ELG-1_GaiaDR4_1382999264817481088/)** | `Gaia DR4 1382999264817481088` (`WISEA J155337.86+402844.9`) · `238.40762°, +40.47922°` | Co-moving variable warm-MIR M2V dwarf (`d = 171.8 pc`) | `547 K`, `f_IR = 4.59%`, `W3 = 25.5σ`, `W4 = 6.1σ`; **CatWISE2020 `>21σ` PM & NEOWISE `κ = 0.978`**; `ΔW2 = 0.488m` (`8.8×` 22 red controls); live `104`-ch `SPHEREx` (`F(W2)/F(W1) = 0.831`); flat ZTF (`MAD = 0.016m`); UV-dead (`2.61σ`), `v_tan = 55.4 km/s`, `0` DECam galaxies | `python3 ELG-1_GaiaDR4_1382999264817481088/verify_elg1.py` |
| **[`Elghamry-2`](ELG-2_SDSS_J141627+355511/)** | `SDSS J141627.18+355511.0` (`DESI J214.1133+35.9196`) · `214.11333°, +35.91965°` | Passive warm-MIR elliptical (`z = 0.06701`) | **1 of 2 survivors in `36,252` SDSS DR18 dead ellipticals (`0.0055%`)**; `W2-W3 = +2.85`, `γ_MIR ≈ 46–52%`, `W1-W2 = +0.266`; `2,114 s` `DESI DR1` proves `-9.6σ Hα` & `-8.0σ Hβ` abs, `0` AGN/E+A lines; `110`-ch `SPHEREx` confirms **zero `3.29 μm` PAH**; `NVSS = -0.53σ`, `NUV = 2.73σ` | `python3 ELG-2_SDSS_J141627+355511/verify_elg2.py` |
| **[`Elghamry-3`](ELG-3_SDSS_J115942+674249/)** | `SDSS J115942.61+674249.7` (`WISEA J115942.61+674249.7`) · `179.92737°, +67.71381°` | Giant passive warm-MIR elliptical (`z = 0.11456`) | **2 of 2 survivors in `36,252` SDSS DR18 dead ellipticals**; `1.1 × 10¹¹ M_☉` (`fracDeV = 1.00, C = 3.02, D_n4000 = 1.98, log sSFR = -12.37`); `W2-W3 = +2.39`, `γ_MIR ≈ 30%`, `W3 = 15.2σ`, `W4 = 6.6σ (8.7σ img)`; `NVSS = 1.08σ`; `116`-ch `SPHEREx` flat (no PAH bump); `9.95`-yr NEOWISE steady (`σ_W1 = 0.0093m`) | `python3 ELG-3_SDSS_J115942+674249/verify_elg3.py` |
| **[`Elghamry-4`](ELG-4_GaiaDR4_1227155036451758208/)** | `Gaia DR4 1227155036451758208` (`WISEA J141635.61+135935.0`) · `214.14846°, +13.99301°` | Cool-MIR K/M dwarf + correlated optical/IR wave (`d = 105.9 pc`) | `183 K`, `f_IR = 1.76%`, `W3 = 44.9σ`, `W4 = 17.8σ`, **`P_chance = 1 in 10.37M` (`0.5"`)**; `115`-ch `SPHEREx` pure `<5 μm` photosphere; `35%` multi-year ZTF wave (`1,470` pts) correlated with NEOWISE-R (`r = +0.81`); TESS `0.30%` flat (`0` flares); `0` DECam/PS1 galaxies | `python3 ELG-4_GaiaDR4_1227155036451758208/verify_elg4.py` |
| **[`Elghamry-5`](ELG-5_GaiaDR4_1692783985883621376/)** | `Gaia DR4 1692783985883621376` (`WISEA J120432.28+763304.8`) · `181.13412°, +76.55131°` | `~5-Gyr` steady cool-MIR M1V dwarf (`d = 133.6 pc`) | **`P_rot = 51.34 d` (~5 Gyr)**, `V = -36.7 km/s`, **`0.44%` W1 stability (`σ = 0.0048m`) across `514` NEOWISE-R epochs (`9.42 yr`)**; `180 K`, `f_IR = 1.18%`, `W3 = 24.3σ`, `W4 = 7.1σ`; `111`-ch `SPHEREx` confirms **zero hot dust & zero `3.3 μm` PAH (`-7.0σ`)**; `0` DECam/PS1 galaxies | `python3 ELG-5_GaiaDR4_1692783985883621376/verify_elg5.py` |

---

## Quickstart: Reproduce Every Number & Figure Offline (< 10 Seconds)

```bash
pip install -r requirements.txt

python3 ELG-1_GaiaDR4_1382999264817481088/verify_elg1.py
python3 ELG-2_SDSS_J141627+355511/verify_elg2.py
python3 ELG-3_SDSS_J115942+674249/verify_elg3.py
python3 ELG-4_GaiaDR4_1227155036451758208/verify_elg4.py
python3 ELG-5_GaiaDR4_1692783985883621376/verify_elg5.py
```

Every script reads only local frozen public-archive CSV/JSON files inside its own folder (plus `shared_controls/allwise_red_controls_neowise.csv`), prints a full verification ledger, and regenerates the 4-panel verification plate under `figures/`.

## Companion Paper & Telescope Follow-Up Proposals

- **Research Manuscript:** [`paper/manuscript.md`](paper/manuscript.md) and [`paper/manuscript.tex`](paper/manuscript.tex) — *"Multi-Epoch NASA SPHEREx DR1, Gaia DR4, and DESI DR1 Identification of Five Previously Unreported Mid-Infrared Stellar and Passive-Elliptical Anomalies (`Elghamry-1` through `Elghamry-5`)"* by **Farouk Elghamry**.
- **Follow-Up Proposals (JWST MIRI, Keck/VLT, ALMA, Chandra/VLA):** [`outreach/telescope_followup_proposals.md`](outreach/telescope_followup_proposals.md).

## Citation

If you use these catalogs, verification scripts, or follow-up target lists in your research, please cite:

```bibtex
@misc{elghamry2026_discoveries,
  author       = {Elghamry, Farouk},
  title        = {Multi-Epoch NASA SPHEREx DR1, Gaia DR4, and DESI DR1 Identification of Five Previously Unreported Mid-Infrared Stellar and Passive-Elliptical Anomalies (Elghamry-1 through Elghamry-5)},
  year         = {2026},
  month        = dec,
  howpublished = {GitHub repository and Skydex Astronomical Ledger},
  url          = {https://github.com/pharaouk/elghamry-discoveries}
}
```
