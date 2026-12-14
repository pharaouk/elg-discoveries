# ELG-46 through ELG-50 — Five 7-Band Roman Space Telescope (`PID 1020`) Optically Dark & Balmer-Break Dusty Extragalactic Sources (STScI L4 `#1258`, `#196`, `#682`, `#1224`, `#1136`)

> **[REVISED & PIXEL-SCALE CORRECTED — 2026-12-14]** — All 5 sources are **real Roman Space Telescope `PID 1020` detections already cataloged in STScI's Dec 8, 2026 public L4 catalogs (`r01020_p_*_cat.parquet`, IDs `#1258`, `#196`, `#682`, `#1224`, `#1136`)**, so prior `"previously uncataloged"` wording is retracted. Following an independent audit by **Stefan Berg (`@isbeorn`, GitHub Issue #1)**, we fixed a **`2×` linear (`4.00×` / `1.505 mag` flux) pixel-scale bug** in `verify_elg46_50.py` (`0.11″/px → 0.055″/px` official L3 skycells), switched to empirical correlated-pixel sky-aperture SNRs at true `r = 0.31″` (`5.64 px`), removed `ELG-47`'s `z ~ 9.8` secondary fit and `ELG-49`'s `F087` `3σ` / `"0.4″ merger"` claims, and corrected survey-footprint notes.

**Author:** Farouk Elghamry (`@pharaouk`)  
**Batch Count:** 5 (each carrying its own unique sequential designation `ELG-46`–`ELG-50`)  
**Instrument / Program:** Nancy Grace Roman Space Telescope WFI · `PID 1020` (`F062, F087, F106, F129, F158, F184, F213`; L3 skycells `5000 × 5000` at `0.055″/px`)

![ELG-46 to ELG-50 Reclassified Proof Plate](figures/elg46_50_proof_plate.png)

## Audited True-Scale Photometry (`0.055″/px`, `r = 0.31″ = 5.64 px`, Empirical Sky-Aperture SNR) & STScI L4 Catalog Matches (2026-12-14)

| ID | STScI L4 ID & Kron `F213` | ICRS (RA, Dec) | `F062` | `F087` | `F106` | `F129` | `F158` | `F184` | `F213` | Audited Classification (2026-12-14) |
|---|---|---|---|---|---|---|---|---|---|---|
| **ELG-46** | `#1258` (`23.94`, ext.) | `304.26510, -29.64896` | `null` | `null` | `null` | `26.93` (4.0σ) | `25.48` (10.3σ) | `24.93` (9.5σ) | `24.44` (9.4σ) | **Optically dark `z ~ 2–3` dusty Balmer-break galaxy** (`L2` WFI18 dither locked) |
| **ELG-47** | `#196` (`22.97`, ext.) | `155.34210, +19.69061` | `null` | `null` | `null` | `25.40` (3.8σ) | `24.58` (11.7σ) | `24.14` (15.6σ) | `23.97` (8.7σ) | **Extended optically dark `z ~ 2–3` dusty galaxy** (`F158−F213 = +0.61`; `z ~ 9.8` secondary fit eliminated) |
| **ELG-48** | `#682` (`22.63`, pt.) | `304.70289, -29.68558` | `26.53` (6.1σ) | `25.92` (6.8σ) | `25.55` (14.8σ) | `25.10` (14.6σ) | `24.77` (15.6σ) | `23.62` (56.6σ) | `22.92` (82.8σ) | **Compact `z ~ 3.9` Balmer-break galaxy / obscured AGN** (V-LRD rejected; `0` CatWISE/VHS) |
| **ELG-49** | `#1224` (`23.44`, ext.) | `304.72282, -29.73603` | `null` | `null` (2.5σ) | `null` | `26.03` (5.6σ) | `25.08` (18.2σ) | `24.46` (39.0σ) | `23.97` (23.9σ) | **Optically dark extended `z ~ 2–3` dusty galaxy** (single STScI L4 source; prior `F087` `3σ` & `0.4″` merger claims retracted) |
| **ELG-50** | `#1136` (`23.57`, pt.) | `304.81134, -29.66000` | `null` | `null` | `null` | `26.42` (3.5σ) | `25.24` (14.0σ) | `24.43` (10.4σ) | `23.69` (18.3σ) | **Compact heavily reddened `z ~ 2–3` dusty galaxy / red AGN** (V-LRD rejected) |

## Audit Status & Corrections (2026-12-14 — Credit `@isbeorn` Issue #1)
- **Fixed L3 pixel-scale bug (`4.00×` / `1.505 mag` flux error):** Official Roman `PID 1020` L3 skycell ASDF headers (`wcsinfo`) have `5000 × 5000` pixels at **`0.0550″/px`** (`1.5278 × 10⁻⁵ deg/px`), not the native `0.11″/px` WFI detector scale. The prior `rad = 2.8 px` aperture measured `r = 0.154″` (not `0.31″`), inflated fluxes by `4.00×` (`1.505 mag`), biased `F158 − F213` blue, and overstated uncorrelated-pixel SNRs by `~2–4×`. Fixing the scale in `verify_elg46_50.py` (`rad = 5.64 px`, empirical sky-aperture RMS) removes `ELG-47`'s remaining `z ~ 9.8` secondary fit, drops `ELG-49`'s `F087` to `2.5σ` noise, and retracts `ELG-49`'s `"0.4″ double-nucleus merger"` claim (the sub-PSF shoulder sits at `~0.2″`, and STScI L4 catalogs `#1224` as a single extended source).
- **Retracted `"previously uncataloged"` (STScI Dec 8 L4 catalog matches):** All 5 sources match STScI's public Dec 8 `PID 1020` L4 parquet catalogs (`s3://stpubdata/roman/public/1020/L4/r01020_p_*_cat.parquet`) within `0.001″–0.018″`: `#1258` (`ELG-46`), `#196` (`ELG-47`), `#682` (`ELG-48`), `#1224` (`ELG-49`), and `#1136` (`ELG-50`). They are retained as archival Roman multi-band candidate characterizations rather than uncataloged discoveries.
- **Survey footprint corrections:** `DES DR2` covers neither Field A (`l = 12.9°, b = -30.9°`) nor Field B (`Dec = +19.7°`); public `eRASS1-DE` (`180° < l < 360°`) does not cover Field A (`l = 12.9°`); and `VHS DR5` (`Dec < 0°`) does not cover Field B (`Dec = +19.7°`). Prior non-detection claims from those non-covering surveys are retracted.

## Historical Audit Notes (2026-12-13)
- **Retracted `z ~ 10.3` LBG (`ELG-46`) and `Δχ² = +18.1` LBG (`ELG-47`):** Our original SED grid allowed an unphysically red UV slope (`β = +0.5`) on the `z ~ 10` LBG template while omitting realistic Balmer breaks (`D4000`) from the dusty galaxy grid. Re-fitting with a strictly physical `D4000 ≤ 4.0` Balmer-break + Calzetti dust grid shows:
  - **`ELG-46`** (`β_obs = +0.87`, `M_UV = -23.2` if `z=10`) rejects a physical blue `z = 7–13` LBG (`β ≤ -1.2`) at `χ² = 36.80` (`> 5σ`), while `z = 2.05–2.65` dusty Balmer-break fits cleanly (`χ² = 4.38`).
  - **`ELG-47`** (`β_obs = -0.46`, `r_50 = 0.351"`, `M_UV = -23.9` = `8× GN-z11` if `z = 9.8` with `0` NED clusters `< 60"`) is fit by a `z = 1.90–2.40` dusty Balmer-break galaxy (`χ² = 7.37`, beating blue `β ≤ -1.2` `z ~ 10` LBG `8.45`), while a red-sloped (`β = -0.4`) `z ~ 9.8` dropout (`χ² = 1.86`) is retained strictly as a low-prior secondary alternative pending NIR spectroscopy.
- **Retracted V-shaped `Little Red Dot` (`LRD`) labels on `ELG-48` & `ELG-50`:** Our own bundled V-shaped LRD fit had `χ² = 170.6` (`ELG-48`, monotonically red `F062`–`F158`) and `χ² = 75.1` (`ELG-50`, zero UV detection). Both are cleanly modeled as compact `z ~ 3.95` Balmer-break (`ELG-48`, `χ² = 7.41`) and heavily dust-obscured `z ~ 2.2` (`ELG-50`, `χ² = 4.52`) galaxies / obscured AGN.
- **Independent novelty & realness checks:** Verified `0` matches in the Dec 12, 2026 Zenodo `Roman Breaker Monitor` (`25126106`, `2,931` PID 1020 dropouts; nearest rows `7.74"` / `47.5"` away) and `0` CatWISE/AllWISE/VHS counterparts for `ELG-48`. `ELG-46` is confirmed across two `307 s` `L2` `WFI18` dithers shifted by `1,911` pixels (`+11.22σ` & `+10.02σ`, `dq_bad = 0`); `ELG-47`–`ELG-50` are verified by `0.017"–0.023"` multi-band centroid lock across `4–7` filters pending `L2` single-dither extraction.

## Reproduce Offline (Direct From Bundled Roman Raw-Pixel Stamps)
```bash
python3 verify_elg46_50.py
```
