# ELG-37 (`Gaia DR4 1485978179549964288` + Host `1485978183845369856`)

> **[CANDIDATE — 2026-12-13 HOSTILE AUDIT POLISH]** — Real wide halo triple + real `3.6°` DR3→DR4 orbital reflex confirmation + dark `1.85 M_☉` inner companion (`NS` vs zero-kick dark `WD+WD` pair vs ultra-massive `WD`). Wide tertiary `ELG-37` (`1485978179549964288`) has `0` prior hits anywhere; inner host row credited to Sean Russell (`Zenodo 25017586`, Dec 9, 2026).

---

## Summary & Revisions (2026-12-13)

- **Honest `236`-Target Look-Elsewhere Odds:** Across `43,845` surrounding stars (`3.0°`), `0` match `≤ 0.0813 mas/yr` and `2` match `≤ 0.30 mas/yr` (`0 / 50,000` shifted cones `≤ 0.50`, `0` comoving `< 120″`), giving unextrapolated local `1 in 2.29M` (`≤ 5.05″`; local extrapolated `1 in 46.2M`). Applying an honest `236`-target look-elsewhere penalty across all `236` clean Gaia DR4 dark-remnant candidates gives PM-only **`1 in 9,699` (`1.03 × 10⁻⁴`)** at `≤ 5.05″` (`1.45%` across full `60″` cones at high-latitude density, before adding `1.21σ` parallax, `0.9σ` GSP-Phot distance, halo `u - g` CMD, and the `3.6°` DR3→DR4 reflex lock).
- **Dark Companion Nature (`NS` vs Zero-Kick `WD+WD` vs Ultra-Massive `WD`):** Diagonal DPAC bias-corrected MC gives `m_2 = 1.852 [1.391, 2.573] M_☉` (matching ESA `nss_masses` `1.831 [1.458, 2.393] M_☉`; `f_M,obs = 0.928 M_☉`). Incorporating the negative **`r(a_0, P) = -0.641`** orbital correlation (`12×12` covariance, credit `@isbeorn` Issue #1, 2026-12-14) widens the posterior to **`m_2 = 1.850 [1.344, 2.654] M_☉`** with a **`2σ` lower floor of `1.005 M_☉`** (keeping a single ultra-massive WD fully viable alongside a low-kick NS or zero-kick dark `WD+WD` pair). Both single `1-MS` (`+3.97m`, `39×` brighter) and solar or metal-poor `[Fe/H] = -1.3` halo `MS+MS` pairs (`max f_M,pred ≤ 0.165 M_☉`) remain decisively excluded. A **zero-kick dark `WD + WD` inner pair (`~0.9 + 0.9 M_☉`, `2+1+1` halo quadruple)** is highlighted directly alongside a low-kick single halo NS or single ultra-massive WD.
- **Independent Positive Reflex Confirmation (`2026-12-14`, Credit `@isbeorn` Issue #1):** Gaia DR4 5-parameter `all_source_astrometry` independently matches the predicted Northward orbital reflex flip to **`2.7°`** (corroborating our `3.6°` DR3→DR4 reflex lock).
- **Free-`a_init` Natal-Kick Bounds:** If the companion is a single neutron star, free pre-collapse `a_init ∈ [500, 20k]` to `[50, 50k] AU` yields **`v_kick < 1.99–3.17 km/s` (`90%` CL) / `< 2.76–4.95 km/s` (`95%` CL)** (vs fixed-`a_init ~ r_now` `< 0.96 / 1.13 km/s`; `ELG-36` `[50, 50k]` `< 5.15 km/s`; `V404 Cygni` `[50, 50k]` `< 6.14 km/s`), whereas a dark `WD+WD` pair requires zero SN kick.
- **Prior-Art Verified Live:** `0` hits for `ELG-37` across `El-Badry+2021`, `Tian+2020`, `WDS`, `Tokovinin MSC`, `SIMBAD`, `OpenAlex`, `arXiv`, `Zenodo`, and `SkyDex`; inner host row credited to Sean Russell (`Zenodo 25017586`).

## Reproduce Offline

```bash
python3 ELG-37_GaiaDR4_1485978179549964288/verify_elg37.py
```
