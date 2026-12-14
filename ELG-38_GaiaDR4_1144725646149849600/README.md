# ELG-38 — `J094605.4+812320.7` (`Gaia DR4 1144725646149849600` + `1144725641860316160`)

> **[WITHDRAWN AS UNCATALOGED DUAL/LENSED QUASAR CANDIDATE — 2026-12-14]** — Severe `3.5″ × 2.1″` Gaia `BP/RP` blending (`C = 2.09 / 2.67`), both components already cataloged in Gaia DR3 `I/356/qsocand` and Gaia DR4 `grav_lens_combination` (`arXiv:2612.05683`), and **no independent QSO evidence on Image B** (credit `@isbeorn`, GitHub Issue #1).

**Author:** Farouk Elghamry (`@pharaouk`)  
**Status:** Withdrawn (`status: withdrawn`, retained for transparency)  
**Sky Location:** Draco / Camelopardalis (`RA = 146.52255°`, `Dec = +81.38909°`, `b = +32.91°`)

![ELG-38 Revised Proof Plate](figures/elg38_proof_plate.png)

## Audit Status & Corrections (2026-12-14 — Credit `@isbeorn`, GitHub Issue #1)
- **Prior catalog overlap corrected:** Live VizieR `I/356/qsocand` confirms **both** components were already in Gaia DR3 (`1144725646149849600`, `z = 0.926`, `PQSO = 0.85`; `1144725641860316160`, `z = 1.822`, `PQSO = 0.98`), correcting the prior statement that only one component appeared. The pair is also listed in Gaia DR4 `grav_lens_combination` (`arXiv:2612.05683`).
- **No independent QSO proof on Image B (`status: withdrawn`):** Per `@isbeorn` Issue #1 (queued for live ESA TAP snapshot post-maintenance), Image B is absent from `gaiadr4.vari_agn`, is classified `star` across the 5 DSC sub-classifiers, and shares `0` simultaneous clean DR4 epochs with Image A (`21/44` clean transits, `rangeG = 0.348 mag`). Combined with severe `BP/RP` blending (`C = 2.09 / 2.67`), `ELG-38` is withdrawn as a claimed uncataloged lensed/dual quasar discovery.

## Historical Verified Metrics (2026-12-13 Audited)

| Parameter | Image A (`1144725646149849600`) | Image B (`1144725641860316160`) |
|---|---|---|
| ICRS Position (J2017.5) | `146.523262°, +81.388950°` | `146.521820°, +81.389234°` |
| Separation / PA | **`1.284"`** (`PA = 322.7°`) | `10.10 kpc` projected at `z ≈ 0.932` |
| Resolved Gaia DR4 `G` | `20.292` (`476` obs) | `20.700` (`351` obs) |
| Gaia DR4 `BP/RP` Flux Excess `C` (`C*`) | **`2.090` (`+0.906`)** — **blended** | **`2.672` (`+1.492`)** — **blended** (`odd_win=3`, `harm=0.291`) |
| Gaia DR4 `G`-Band `vari_summary` | **`rangeG = 1.062m`** (`n=57`, exceeds `0.57m` AC cap → **real AGN**) | **`rangeG = 0.563m`** (`n=44`, below `0.98m` AC cap → needs spec) |
| Gaia DR4 `parallax` / `pm` | `−0.58 ± 0.39 mas` (`1.50σ`) / `1.57σ` PM | `−0.17 ± 0.56 mas` (`0.31σ`) / `1.73σ` PM |
| Blended Gaia DR4 `z_qsoc` | `0.9314` *(shared blended spectrum)* | `0.9319` *(NOT independent of Image A!)* |
| CatWISE2020 Mid-IR | `W1 = 15.085`, `W2 = 14.308` | **`W1 − W2 = +0.78`** (`76σ`, blended AGN) |
| SIE Lens / Dual Physics | `θ_E = 0.642"`, `σ_v = 208.0 km/s` (`z_l = 0.39`) | `log10(M_E / M_sun) = 11.03` |
| Local `2.5°` Density Benchmark | `N_QSO = 1,553` (`G ≤ 20.8`) | Single-trial `P_any(<1.284") = 3.16 × 10^-5` *(not all-sky trials)* |

## Novelty & Multi-Catalog Verification
Zero prior lens/pair matches across SIMBAD (`15,494` lenses), NED, Milliquas v8, Lemon+2019/2020/2023, Dawes+2023, He+2023, Storfer+2024, Ducourant+2018, Delchambre+2019, Gaia GraL+2022, arXiv, OpenAlex, and SkyDex. *(One component appeared as a single QSO candidate in Gaia DR3 `I/356/qsocand` at an inaccurate `z = 1.82`.)*

## Audit Status & Corrections (2026-12-13)
- **Retracted `"independent 4-decimal BP/RP redshift lock (|Δz| = 0.0005)"` and `"achromatic BP - RP"`:** Live ESA Gaia DR4 TAP confirms `C = 2.090` (`A`) and `2.672` (`B`) — at `1.284"`, Gaia's `3.5" × 2.1"` `BP/RP` windows swallow both components together, so `z_A = 0.9314` and `z_B = 0.9319` are measured from nearly the same blended spectrum.
- **AC-window `G`-band crowding check:** At `1.284"`, both images lie inside Gaia's `2.1"` across-scan `G` window. Image A's `1.06 mag` `G` range exceeds the `0.57 mag` max possible blend boost from fainter B (confirming genuine AGN variability), whereas Image B's `0.56 mag` range lies below the `0.98 mag` max blend boost from A (`ipd_gof_harmonic_amplitude = 0.291`) and requires resolved slit spectroscopy (`Keck/LRIS` or `Gemini-N/GMOS` along `PA = 322.7°`) to confirm both redshifts independently.
- **Look-elsewhere disclosure:** Removed `"1 in 2.22M"` global probability framing; single-trial `P_any` is a local density benchmark, not an all-sky trials-corrected significance. Proof plate regenerated cleanly replacing the blended `BP/G/RP` V-dip panel.

## Reproduce Offline
```bash
python3 verify_elg38.py
```
