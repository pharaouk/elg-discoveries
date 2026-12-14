# ELG-39 through ELG-45 — Gaia DR4 `grav_lens_combination` Matched-Redshift Quasar Pairs (3 Surviving Candidates: `ELG-39`, `ELG-41`, `ELG-43`; 4 Withdrawn/Prior: `ELG-40`, `ELG-42`, `ELG-44`, `ELG-45`)

> **[2026-12-14 MAJOR AUDIT REVISION — Credit `@isbeorn`, GitHub Issue #1]** — All 7 pairs appear in Gaia DR4 `grav_lens_combination` (`arXiv:2612.05683`) and **all `14/14` components were already in Gaia DR3 `I/356/qsocand`**, so prior `"uncataloged"` wording is retracted. Live **DESI DR1 `redrock` FITS** and **Gaia DR3** verification **falsifies `ELG-42` as a gravitational lens (`Δv = 1,365.9 ± 84.3 km/s`, `16.21σ`)**, confirms **`ELG-45` was already spectroscopically observed in DESI DR1 (both components)**, confirms **`ELG-44` sits `52.0″` from blinding `G = 7.12` star `6256480479287760256`**, and withdraws **`ELG-40`** (`100%` BP/RP contamination on A, star flags on B). **`ELG-39`, `ELG-41` (`r = -0.72` anti-correlated AGN var; CatWISE fixed), and `ELG-43` (live eROSITA `1eRASS J115804.6-350554` at `3.56″`!) survive as clean `grav_lens_combination` follow-up candidates.**

**Author:** Farouk Elghamry (`@pharaouk`)  
**Batch Count:** 7 (3 surviving candidates `ELG-39`, `ELG-41`, `ELG-43`; 3 withdrawn `ELG-40`, `ELG-42`, `ELG-44`; 1 prior DESI DR1 pair `ELG-45`)

![ELG-39 to ELG-45 Audited Proof Plate](figures/elg39_45_proof_plate.png)

## Audited Catalog Summary (2026-12-14)

| ID | Status (2026-12-14) | Designation | Sep | `z_qsoc` (A, B) | Audited Proof & Notes |
|---|---|---|---:|---|---|
| **ELG-39** | **SURVIVES (Candidate)** | `J221149.2-290858.8` | `5.16″` | `2.6339, 2.6342` | Cleanest unblended pair (`C = 1.28, 1.32`); in Gaia DR3 `I/356/qsocand` (`z = 2.648, 2.629`) & DR4 `grav_lens_combination`. |
| **ELG-40** | **WITHDRAWN (Artifact)** | `J000416.5-262831.0` | `2.41″` | `1.7848, 1.8039` | Issue #1: `100%` BP/RP contamination on A (`65/65, 69/69`); B flagged `star`/`STAR_K`/`OUTLIER` (`P(z)=0.277`), loses `32/45` transits, no separate CatWISE. |
| **ELG-41** | **SURVIVES (Candidate)** | `J234558.2-090806.7` | `2.59″` | `1.9356, 1.9252` | **CatWISE fixed:** `004321` is blended midpoint (`0.11″`); `017664` is `4.60″` from B (retract `"dual resolved CatWISE"`). **Positive:** DR4 confirms anti-correlated AGN variability (`r = -0.72`). |
| **ELG-42** | **WITHDRAWN (Lens Falsified `16.2σ`)** | `J034227.9-060615.3` | `2.67″` | `1.5290, 1.5170` | **Live DESI DR1 `redrock-main-dark-23054.fits`:** A (`39627640885218385`, `z = 1.521113 ± 0.000623`) vs B (`39627640885218368`, `z = 1.509652 ± 0.000333`) → **`Δv = +1,365.9 ± 84.3 km/s` (`16.21σ`)** kills lens (known DESI DR1 dual QSO; A also GraL `catalogue_id = 1`). |
| **ELG-43** | **SURVIVES (Top Candidate + X-ray!)** | `J115804.7-350550.8` | `2.74″` | `0.8047, 0.7825` | **Live eROSITA eRASS1 bonus:** `1eRASS J115804.6-350554` at `3.559″` (`4.87 × 10⁻¹⁴ erg/s/cm²`), plus coherent DR4 AGN variability (`0.70 / 0.82 mag`) on both images! |
| **ELG-44** | **WITHDRAWN (Stray Light)** | `J151416.6-185702.7` | `3.06″` | `1.7456, 1.7692` | **Live Gaia DR3:** blinding `G = 7.122` star `6256480479287760256` sits `52.015″` away; Issue #1 confirms `100%` BP/RP contamination (`63/67`, `52/56` w/ negative transits), invalidating XP redshifts. |
| **ELG-45** | **PRIOR DESI DR1 PAIR (Not Novel)** | `J133615.1+030823.4` | `3.15″` | `0.9452, 0.9329` | **Live DESI DR1 `redrock-main-dark-26375.fits`:** BOTH components already confirmed in DESI DR1 — A (`39627866664600277`, `z = 0.948584 ± 0.000070`) & B (`39627866664600284`, `z = 0.948363 ± 0.000210`, `Δv = +34.0 ± 34.1 km/s`). |

## Audit Status & Corrections (2026-12-14 — Credit `@isbeorn`, GitHub Issue #1)
- **Prior catalog overlap (`arXiv:2612.05683` & Gaia DR3 `I/356/qsocand`):** All 7 pairs appear in Gaia DR4 `grav_lens_combination` (`arXiv:2612.05683`, Dec 3, 2026) and live VizieR `I/356/qsocand` confirms **all `14/14` components** were already listed in Gaia DR3 (with matching DR3 redshifts on `ELG-39`, `ELG-40`, and `ELG-42`, correcting our prior `"one component"` statement).
- **DESI DR1 primary-source checks:** Direct download of public DESI DR1 `redrock-main-dark-23054.fits` and `redrock-main-dark-26375.fits` independently verifies both `ELG-42` (`16.21σ` non-lens) and `ELG-45` (both spectra already public).
- **Remaining DR4-only table verification:** ESA Gaia Archive (`gea.esac.esa.int`) is under maintenance on 2026-12-14; we accept and document `@isbeorn`'s DR4 `all_source_photometry`/`vari_agn`/`grav_lens_combination`/`grav_lens_input_list` catches transparently and will archive exact live table snapshots once ESA TAP resumes.

## Historical Audit Notes (2026-12-13)
- **Look-elsewhere context:** `P_z` values (`1.42e-6` to `6.68e-6`) are **single-trial local `2.5°` density benchmarks**, NOT all-sky trials-corrected significances (across `~2.3–3.1M` Gaia DR4 quasars all-sky, `0.5 × N × P_z` predicts `~2–10` random pairs at `|Δz| ≤ 0.02`, dropping to `~0.15` for `ELG-39`'s `|Δz| = 0.0003` and `~0.5–1` for the `AGN`-variable subset).
- **Prior single-object listings:** In each pair, one component appeared as a single QSO candidate in Gaia DR3 `I/356/qsocand` (mostly with discordant DR3 redshifts); **`ELG-45` Image A is also in `Milliquas v8`**. Zero pairs appear in any published lens/dual catalog (`Lemon+19/20/23`, `Dawes+23`, `He+23`, `Storfer+24`, `Ducourant+18`, `Delchambre+19`, `Gaia GraL+22`, `Chen+22`, SIMBAD, NED, SkyDex).
- **Cleaned CatWISE & figure artifacts:** Removed unrelated offset neighbor stars (`6.4"` `+0.34` on `ELG-42`, `7.9"` `+-0.33` typo on `ELG-44`), cropped the bottom cutout edge bar on `ELG-44`, noted `ELG-40` B is reddened (not blue-violet), and added MAST PS1 DR2 + Gaia `C` + unblended `G`-variability verification.

## Reproduce Offline
```bash
python3 verify_elg39_45.py
```
