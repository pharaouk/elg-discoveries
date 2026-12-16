# ELG-64 (`2MASS J19325118+0817564` / `Gaia DR4 4296045268408315264` / `TIC 27713430`)

**Sole All-Sky Gaia DR4 Main-Sequence Strictly Achromatic Super-Eclipse (`≥ 156.7 d`, `≥ 1.213 mag`, `WLS d(BP−RP)/dG = +0.0140 ± 0.0087`, `53.8σ` vs. Fine Dust, `100%` of `P < 11.08 yr` Excluded)**

| Parameter | Value |
|---|---|
| **Designation** | `ELG-64` (`2MASS J19325118+0817564` / `Gaia DR4 4296045268408315264` / `TIC 27713430`) |
| **Coordinates (ICRS, J2017.5)** | `RA = 293.21329175°`, `Dec = +8.29900461°` (`l = 45.081°`, `b = -5.305°`) |
| **Host Star (`ap_xp` + `FLAME`)** | Bare mature **F5V**, `T_eff = 6,525 K`, `log g = 4.016`, `[M/H] = -0.15`, `M_* = 1.40 M_☉`, `R_* = 1.94 R_☉`, `L_* = 6.24 L_☉`, **`age = 2.41 [2.02–2.86] Gyr`** |
| **Distance & Extinction** | `d_gspphot = 2,715 pc` (bias-corrected `ϖ = 0.3657 ± 0.0246 mas` → `2,735 pc`, `z = -251 pc`); `A_V = 0.95` (`GSP-Phot`) / `0.91` (`StarHorse`) / `0.98` (`IRSA S&F`) |
| **Baseline Magnitudes** | `G_0 = 15.6761` (`57` post-eclipse transits: raw `MAD = 0.0018`, `σ_MAD = 0.0026 mag`), `BP_0 = 16.0761`, `RP_0 = 15.0853`, `K_s = 14.057 ± 0.069` (`-0.005 mag` vs. bare photosphere) |
| **Super-Eclipse (`2014.72–2015.15`)** | `18` clean Gaia DR4 transits (`+57` flat = `75` total), duration **`≥ 156.70 d`** (`< 172.63 d` to recovery), **`ΔG_max ≥ +1.2131 ± 0.0048 mag`** (`≥ 67.3%` blocked; `+0.461 mag` past the `0.753 mag` equal-color detached MS+MS EB ceiling) |
| **Achromaticity (`17` clean dip tr)** | Exact photon-error WLS **`d(BP − RP)/dG = +0.0140 ± 0.0062` formal / `± 0.0087` `rχ²`-scaled** (free-intercept `+0.0037 ± 0.0128`; OLS `ΔBP/ΔRP = 1.0148 ± 0.0085`; boot 95% CI `[0.9948, 1.0366]`) — rejects ISM dust at **`53.8σ` (`75.5σ` formal)** and `1 μm` dust at **`27.3σ`** |
| **Forensics & Isolation** | `RUWE = 1.066`, `spurious_class = 0`, `0/79` multipeak/blended, `0` BP/RP contaminated/blended, `SEA = 1` component, `0` NSS entries, `SpuriousSignal` scan-angle S/N `1.72` (`G`) / `0.99` (astro), `4–10×` same-DOY repeats flat `≤ 8.0 mmag`, `5.91″` NE neighbor (`G = 14.91, BP−RP = 1.36`) flat `≤ 3.9 mmag` across `19` in-window transits, `EW(Hα) = +0.38 ± 0.23 nm`, `AllSourceRvs` `fraction_emission_lines = 0.0`, `0` H&R23 cluster matches |
| **16.33-Year Flat Baseline** | `2,369` clean epochs (`76/80` PS1 DR2 + `57` Gaia DR4 + `2,236` `ZTF DR24` through `2025.80`, `0` dips `> 0.15 mag`) exclude **`100.0%` of `P < 11.08 yr`** (`P_min = 11.085 yr`) |
| **Occulter Scale (`P = 11.08–50 yr`)** | `v_⊥ ≥ 0.52 km/s`, **`D_occ ≳ 0.82–1.35 AU`** (`M_2 ≪ M_*`) or **`0.98–1.62 AU`** (`1.0 M_☉` dark companion); Hill-sphere `M_2 ≳ 66.2 M_Jup` (`0.5 R_Hill`) / `135.1 M_Jup` (`0.4 R_Hill`) at `11.08 yr` (`10.9 / 21.3 M_Jup` at `20 yr`) |
| **Prior Art** | **`0` hits** (`Zenodo 24912343` ZIP/CSV, Zenodo, OpenAlex, SIMBAD, VSX, VizieR variable/spec catalogs, ALeRCE, SkyDex) |

## Quick Verification

Run the standalone pure-NumPy offline verifier (requires only `numpy`, passes under `python3 -I`):

```bash
python3 -I verify_elg64.py
```

Passing `--make-plate` (requires `matplotlib` and `Pillow`) regenerates `figures/figure.webp`.

## Files
- `verify_elg64.py` — Standalone pure-NumPy offline verification & plate generator
- `data_bundle.json` — Frozen public archive data (75 Gaia DR4 transits with exact flux errors & `VariEpochFlags`, 80 PS1 DR2 epochs, 2,236 `ZTF DR24` epochs through `2025.80`, `AllSource`/`SpuriousSignal`/`AllSourceRvs`, 2MASS, AllWISE)
- `results.json` — Complete verified output ledger
- `figures/cutout.webp` — Annotated `60″ × 60″` Pan-STARRS1 `gri` color cutout
- `figures/figure.webp` — 4-panel verification plate
