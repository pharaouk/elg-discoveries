# ELG-53 (`TIC 367881745 B` / `Gaia DR4 4299153381592403712`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Date:** 2026-12-14 (Updated 2026-12-15)  
**Status:** High-confidence 5D bound wide hierarchical tertiary candidate (`18,575 AU = 0.090 pc`) to the known Gaia DR4 `~2.2–2.4 M_☉` dark-companion red giant binary `TIC 367881745` (`Gaia DR4 4299153377290229248`)

> **2026-12-15 Audit Sync (SkyDex PRs `#1637` & `#1639`, `@tjayasinghe`):** (1) Independently verified DR3→DR4 PM snap (`0.00922 mas/yr`, correlated `χ² = 0.087`), `51 / 7,077` field density, PS1 colors, and giant `γ = +39.57 km/s` (`+40.38` clean); (2) DataLink releases `24` epoch RVS spectra (`22` clean) for Comp B (`all_source_rvs` invalid; visit sign tests `p = 0.188–0.250`, foreground `5.58″` neighbor peaks at `+34 km/s`), requiring repeated spatially resolved ground spectra within the nominal **`|ΔRV| ≤ 0.654 km/s`** binding budget; (3) `run_kick_mc` constrains **inner-binary center-of-mass recoil `w`** (`< 0.68 / 1.04 / 1.57 / 2.29 km/s`), mapping for zero mass loss via `w = (2.29/3.54) v_kick` to **remnant-only natal kick `v_kick < 1.04 / 1.61 / 2.42 / 3.53 km/s`** (symmetric `0.805 M_☉` ejection gives `2.14 km/s` Blaauw recoil requiring pre-event `a < 5,590 AU`); and (4) Gaia RVS moving-line search (`p = 0.479`) has only `6.9%` (`8.1%` clean) known-orbit recovery for a `1.5%` G-band `5,000 K` K dwarf, confirming `ONe WD + K` remains viable pending multi-epoch high-S/N ground spectroscopy.

## Offline Verification

```bash
python3 -I verify_elg53.py
# To regenerate the 6-panel verification plate:
python3 verify_elg53.py --make-plate figures/plate.webp --cutout figures/cutout.webp
```

## Summary of Audited Findings

- **Uncataloged Wide Tertiary (`TIC 367881745 B` = `Gaia DR4 4299153381592403712`):** `7.173″` NNE (`PA = 27.6°`) = **`18,575 AU` (`0.090 pc`)** at bias-corrected `d = 2,589 ± 77 pc` (`Δϖ = 0.47σ`, `RUWE = 0.990`). Zero hits across all 6 Gaia DR4 multiple/pair tables, `El-Badry+2021`, `SIMBAD`, `OpenAlex`, `Zenodo`, Dec 2026 arXiv compact-object papers, and SkyDex.
- **114.6× DR3 → DR4 PM Snap & Non-Post-Hoc 5D Odds:** Unmodeled DR3 orbital reflex dragged Host A by `1.012 mas/yr` (`ΔPM_DR3 = 1.0561 mas/yr`); subtracting the DR4 orbit snaps the pair onto **`ΔPM_DR4 = 0.0092 mas/yr` (`χ²_PM = 0.056`, `Δv_tan = 0.11 km/s < v_esc = 0.66 km/s`)**. Across `7,077` surrounding Gaia DR4 field stars (`0.5°`, `G <= 17.0`; `51` within `ΔPM <= 1.0 & |Δϖ| <= 2σ`, `0` within `0.15 mas/yr`), non-post-hoc odds are **`P_1 = 2.37 × 10⁻⁶` (`1.94 × 10⁻⁴` after `× 82` trials)** at projected `v_esc = 0.0541 mas/yr` and **`8.10 × 10⁻⁶` (`6.64 × 10⁻⁴` after `× 82` trials)** in a `0.10 mas/yr` `2σ` PM box (`0` open cluster overdensity across `1.5°`). Awaiting Comp B RV (`+39 to +41 km/s` expected, matching `γ = +40.2 ± 0.8 km/s` at `P = 1,880 d`) for 6D confirmation.
- **Clean Pan-STARRS1 PSF Photometry & `5.58″` Neighbor Disclosure:** Discloses foreground star `Gaia DR4 4299153381592404352` (`G = 15.77`, `5.58″` NE of Comp B), which contaminates `49` BP and `75/75` (`100%`) RP Gaia transits on Comp B. Clean PS1 DR2 PSF (`93` detections: `g = 16.958, r = 16.506, i = 16.347` → `(g-r)_0 = +0.323, M_r0 = +4.114`) confirms a coeval `~1.05–1.12 M_☉` F9V–G0V dwarf (`~5–8 Gyr`), pulling Host A (`[Fe/H] ≈ +0.16`, `L_1 = 36.9 L_☉`) toward `M_1 ≈ 1.15–1.25 M_☉` and `12×12` covariance-MC `M_2 = 2.21–2.29 [1.89, 2.69] M_☉` (`2.40 M_☉` at ESA `1.403 M_☉`).
- **True Joint Linear-Prior Period Refinement:** Putting Comp B's PM prior inside the linear design matrix (`1.432×` scaled 33 RVs, `σ_orb = 0.035 mas/yr`) yields `P = 1,880 d` (`1σ: 1,840–1,940 d`, `γ = +40.21 ± 0.80 km/s`, `a_0/a_1 = 0.999`, `2028-08-15` RV `~41.7 km/s`) on the clipped `75` AL transits (`1,900 d` at `σ_orb = 0.021`), while unclipped `76` AL gives `1,800 d` and does not kill `1,720 d` (`1.85σ`).
- **Direct Raw `GALEX` UV Limit & Companion Taxonomy:** Host A `3σ` `NUV > 21.40 AB` (`r = 6″`) & `FUV > 22.12 AB` (`4` cnt) plus `L_1 = 36.9 L_☉` astrometric dilution rules out single MS (`14.6 AB`) and equal-mass `MS + MS` pairs (`max f_M = 0.580 M_☉`, `NUV ≤ 19.7 AB`), while zero-kick `ONe WD + K-dwarf` (`1.15–1.30 + 0.85–0.90 M_☉`, `f_L = 1.1–1.5%`, `NUV ~ 25–26 AB`) and `DWD` survive alongside a low-kick heavy NS / lower-mass-gap BH (prior-marginalized kick ceiling `~1.5–2.5 km/s` for `a_init = 3–12 kAU`, `< 0.68 km/s` strictly in-situ circular).

## Prior Credit

The inner binary `TIC 367881745` (`Gaia DR4 4299153377290229248`) was published by ESA Gaia DR4 (`nss_two_body_orbit` / `nss_masses`), listed in Srivastava (`Zenodo 24886963`, Dec 6, 2026) and Shahaf et al. (`arXiv:2612.15890`, Dec 9, 2026), and characterized with blind epoch-astrometry/RV refits by Rohan Bhatt (`SkyDex tic-367881745`, Dec 12, 2026).

## Files

- `verify_elg53.py` — Offline verification & plate generator
- `results.json` — Frozen public archive data bundle
- `figures/cutout.webp`, `figures/cutout.png` — Clean `45″ × 45″` Pan-STARRS1 `gri` stamp centered on Comp B
- `figures/plate.webp` — 6-panel verification plate
