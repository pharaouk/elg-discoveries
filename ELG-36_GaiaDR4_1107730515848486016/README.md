# ELG-36 (`Gaia-BH7 B` · `Gaia DR4 1107730515848486016` · `TIC 705158429`)

> **[CANDIDATE — 2026-12-13 HOSTILE AUDIT & PR #973 REVISION]** — Incorporates the independent live 26-BH look-elsewhere, 1,416-star 3D sightline dust wall, and Pan-STARRS1 DR2 stack `g`-band audit by **Joshua Wolk (`@WoshuaJolk`, SkyDex PR `#973`)** plus free-`a_init` natal-kick modeling. No prior data or scripts were deleted.

---

## Summary & Revisions (2026-12-13)

- **3D Correlated Astrometry Holds:** `χ²_2D(PM) = 1.655` (`p = 0.437`), `Δμ = 0.1124 mas/yr` (`0.1105` conditional; `Δv_tan = 1.13 ± 0.87 < v_esc = 1.54 km/s`), `Δϖ_corr = +2.17σ` (`0.910 ± 0.201` vs `0.472 ± 0.021 mas`; DR3→DR4 PM converged `0.424 → 0.112 mas/yr` while noisy parallax shifted `+1.05σ → +2.17σ`), and full 3D correlated `χ²_3D = 6.162` (`p = 0.104`).
- **Honest 26-BH Look-Elsewhere Odds (Credit `@WoshuaJolk` PR `#973` & `@isbeorn` Issue `#1`):** Local `5.66″` cone odds are `1 in 202,544` (`0 / 50,000` shifted cones, `0` other comoving stars `< 120″`), while honest `100,000 AU` search-area accounting across all 26 confirmed DR4 BHs (`19,444×` area) gives **`1 in 1,454`** on `Gaia-BH7` alone (`≤ 100k AU`), **`1 in 149` (`0.67%`)** across the 25 clean non-`BH14` BHs within `12k AU` (`37.4%` to `100k AU`; `1 in 25` incl. `BH14`), and **continuous 2D look-elsewhere `1 in 948` (`3.07σ`)** across the `26` `CL = 1` BHs (`1 in 196` across all `126` `bh_two_body_orbit` rows, per `@isbeorn` Issue #1).
- **3D Dust Wall + PS1 Stack `g`-Band Refute `ap_xp` (`1,099 pc`):** `1,416` Gaia DR4 stars within `0.5°` prove sightline extinction saturates at `A_G = 0.618` by `900 pc`, refuting `ELG-36`'s dust-stripped `ap_xp` fit (`1,099 pc`, `A_G = 0.090`). PS1 DR2 stack `g = 20.890 ± 0.049` gives `(g-r)_0 = +1.16` (K5V) and empirical NGP CMD **`d_phot = 1,949–2,244 pc`** (correlated foreground shift `1.42 mag = ~2.8–5.7σ` for `±0.50–0.25 mag` MS spread, superseding the over-counted 7-band independent `14.1σ`).
- **Free-`a_init` Natal-Kick Bounds & Symmetric Blaauw Recoil:** Free pre-collapse `a_init ∈ [500, 20k]` to `[50, 50k] AU` yields **`v_kick < 3.57–5.15 km/s` (`90%` CL) / `< 4.92–7.64 km/s` (`95%` CL)** (vs `V404 Cygni` `< 6.14 / 8.49 km/s` on `[50, 50k] AU`; fixed `a_init ~ r_now` gives `< 1.59 km/s`). Incorporating `@tjayasinghe` (SkyDex PRs `#1631` & `#1633`, `2026-12-15`): (1) instantaneous symmetric ejection of `ΔM = 2.985 M_☉` from `a_before = 5.857 AU` reproduces `e_in = 0.194` with `0.616 km/s` Blaauw recoil retaining `70.2%` of circular `11,981 AU` tertiaries (hard net inner-binary recoil cutoffs `2.73 km/s` at `11,981 AU` and `5.46 km/s` at `3,000 AU`); (2) `70` raw Gaia DR4 epoch RVS spectra of `Gaia-BH7` (`44` visit groups) yield no secure systemic `γ` (`p = 0.218`, rising to `0.740` on `56` non-deblended transits); and (3) confirming 6D binding requires **`|ΔRV| ≤ 1.052 km/s`** (not `≤ 3 km/s`, which would require `> 60.77 M_☉`), necessitating multi-epoch RVs on `Gaia-BH7` (past `K_1 = 39.25 km/s`) + combined `σ(ΔRV) < 0.54 km/s` and Gaia DR5 astrometry.

## Reproduce Offline

```bash
python3 ELG-36_GaiaDR4_1107730515848486016/verify_elg36.py
```
