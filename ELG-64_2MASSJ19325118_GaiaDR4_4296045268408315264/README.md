# ELG-64 (`2MASS J19325118+0817564` / `Gaia DR4 4296045268408315264` / `TIC 27713430`)

**Sole All-Sky Gaia DR4 Main-Sequence Strictly Achromatic Super-Eclipse (`≥ 156.7 d`, `≥ 1.213 mag`, `WLS d(BP−RP)/dG = +0.0140 ± 0.0087`, `53.8σ` vs. Fine Dust, `100%` of `P < 11.08 yr` Excluded, Raw `624`-CCD `EpochAstrometry` VIM-Null & `M_2 < 0.22–0.71 M_☉` at `11–20 yr`)**

| Parameter | Value |
|---|---|
| **Designation** | `ELG-64` (`2MASS J19325118+0817564` / `Gaia DR4 4296045268408315264` / `TIC 27713430`) |
| **Coordinates (ICRS, J2017.5)** | `RA = 293.21329175°`, `Dec = +8.29900461°` (`l = 45.081°`, `b = -5.305°`) |
| **Host Star (`ap_xp` + `FLAME`)** | Bare mature **F5V**, `T_eff = 6,525 K`, `log g = 4.016`, `[M/H] = -0.15`, `M_* = 1.40 M_☉`, `R_* = 1.94 R_☉`, `L_* = 6.24 L_☉`, **`age = 2.41 [2.02–2.86] Gyr`** |
| **Distance & Extinction** | `d_gspphot = 2,715 pc` (bias-corrected `ϖ = 0.3657 ± 0.0246 mas` → `2,735 pc`, `z = -251 pc`); `A_V = 0.95` (`GSP-Phot`) / `0.91` (`StarHorse`) / `0.98` (`IRSA S&F`) |
| **Baseline Magnitudes** | `G_0 = 15.6761` (`57` post-eclipse transits: raw `MAD = 0.0018`, `σ_MAD = 0.0026 mag`), `BP_0 = 16.0761`, `RP_0 = 15.0853`, `K_s = 14.057 ± 0.069` (`-0.005 mag` vs. bare photosphere) |
| **Super-Eclipse (`2014.72–2015.15`)** | `18` clean Gaia DR4 transits (`+57` flat = `75` total), duration **`≥ 156.70 d`** (`< 172.63 d` to recovery), **`ΔG_max ≥ +1.2131 ± 0.0048 mag`** (`≥ 67.3%` blocked; `+0.461 mag` past the `0.753 mag` equal-color detached MS+MS EB ceiling) |
| **Achromaticity (`17` clean dip tr)** | Exact photon-error WLS **`d(BP − RP)/dG = +0.0140 ± 0.0062` formal / `± 0.0087` `rχ²`-scaled** (free-intercept `+0.0037 ± 0.0128`; OLS `ΔBP/ΔRP = 1.0148 ± 0.0085`; boot 95% CI `[0.9948, 1.0366]`) — rejects ISM dust at **`53.8σ` (`75.5σ` formal)** and `1 μm` dust at **`27.3σ`** |
| **Raw `EpochAstrometry` (`79` tr, `643` AL CCDs)** | `624` AGIS + `19` early Sep-21 AL CCDs (ARI Heidelberg DataLink): in-eclipse AL residual from post-eclipse orbit **`-0.0114 ± 0.0360 mas` (`rχ² = 1.027`)**, Wielen VIM **`Δχ² = 3.64` (`p = 0.16`, `3σ |D_VIM| < 0.40 mas`)**, `ipd_error_al` `2ψ` **`1.5%` post vs `30.7%` in-eclipse** (direct astrometric confirmation of flux drop), 7-param acceleration **`Δχ² = 0.81` (`p = 0.67`)** |
| **Companion Mass Bounds (`P = 11–30 yr`)** | Hill-sphere floor (`0.5 / 0.4 R_H`) vs. raw `EpochAstrometry` circular `3σ` ceiling: **`11.08 yr`: `66–135 M_Jup` to `< 0.22 M_☉`**; **`15 yr`: `26–52 M_Jup` to `< 0.36 M_☉`**; **`20 yr`: `11–21 M_Jup` to `< 0.71 M_☉`**; **`30 yr`: `< 2.55 M_☉`** (rules out `P = 11–18 yr` BH/NS/`0.6 M_☉` WD!) |
| **16.33-Year Flat Baseline** | `2,369` clean epochs (`76/80` PS1 DR2 + `57` Gaia DR4 + `2,236` `ZTF DR24` through `2025.80`, `0` dips `> 0.15 mag`) exclude **`100.0%` of `P < 11.08 yr`** (`P_min = 11.085 yr`); `D_occ ≳ 0.82–1.35 AU` (`M_2 ≪ M_*`) or `0.98–1.62 AU` (`1 M_☉`) |
| **Isolation & Prior Art** | `RUWE = 1.066`, `spurious_class = 0`, `0/79` multipeak/blended, `0` BP/RP contaminated/blended, `SEA = 1` component, `4–10×` same-DOY repeats flat `≤ 8.0 mmag`, `5.91″` NE neighbor (`G = 14.91, BP−RP = 1.36`) flat `≤ 3.9 mmag`, `0` H&R23 clusters; **`0` prior-art hits** across `Zenodo 24912343`, OpenAlex, SIMBAD, VSX, VizieR, ALeRCE, and SkyDex |

## Quick Verification

Run the standalone pure-NumPy offline verifier (requires only `numpy`, passes under `python3 -I`):

```bash
python3 -I verify_elg64.py
```

Passing `--make-plate` (requires `matplotlib` and `Pillow`) regenerates `figures/figure.webp`.

## Files
- `verify_elg64.py` — Standalone pure-NumPy offline verification (photometry, WLS achromaticity, raw 643-CCD `EpochAstrometry` VIM/acceleration/Keplerian ceilings, SED, 16.3-yr period exclusion, and plate generator)
- `data_bundle.json` — Frozen public archive data (`75` Gaia DR4 `EpochPhotometry` transits, `643` raw `EpochAstrometry` AL CCDs, `80` PS1 DR2 epochs, `2,236` `ZTF DR24` epochs through `2025.80`, `AllSource`/`SpuriousSignal`/`AllSourceRvs`, 2MASS, AllWISE)
- `results.json` — Complete verified output ledger
- `figures/cutout.webp` — Annotated `60″ × 60″` Pan-STARRS1 `gri` color cutout
- `figures/figure.webp` — 4-panel verification plate
