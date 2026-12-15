# Paper VIII: *ELG-36* (*Gaia-BH7 B*) — A Wide `12,000 AU` Candidate Hierarchical Tertiary Around the Confirmed `14.30 M_☉` Dormant Black Hole *Gaia-BH7* and Low-Kick Direct-Collapse Constraints

> **2026-12-13 Revision Note (Paper VIII, ELG-36 / Gaia-BH7 B — SURVIVES AS STRONG RV TARGET):** Updated to incorporate the independent live Gaia DR4 + Pan-STARRS1 DR2 audit by **Joshua Wolk (`@WoshuaJolk`, SkyDex PR `#973`)** and our hostile re-audit: (1) honest 26-BH `100,000 AU` look-elsewhere yields `1 in 1,454` on `Gaia-BH7` (`≤ 100k AU`) and `1 in 149` (`0.67%`) across the 25 clean non-`BH14` BHs within `12k AU` (`37.4%` to `100k AU`), superseding the earlier understated `26×` local-cone global odds (`1 in 7,790`); (2) allowing free pre-collapse `a_init` relaxes the natal-kick ceiling from `< 1.59 km/s` (`a_init ~ r_now`) to **`< 3.57–5.15 km/s` (`90%` CL)**; (3) the `1,416`-star 3D sightline dust wall (`A_G = 0.618`) + PS1 stack `g = 20.890` refute Gaia `ap_xp`'s dust-stripped `1,099 pc` fit (`A_G = 0.090`) and give empirical `d_phot = 1,949–2,244 pc` (correlated foreground shift `1.42 mag = ~2.8–5.7σ`, superseding the over-counted 7-band independent `14.1σ`).

**Author:** Farouk Elghamry  
**Affiliation:** Independent Researcher (`https://github.com/pharaouk/elg-discoveries`)  
**Date:** December 12, 2026 (Revised December 13, 2026)

---

> **2026-12-14 Audit Addendum (Paper VIII, credit `@isbeorn` Issue #1):** Alongside `@WoshuaJolk` PR #973 (`1 in 1,454` on BH7 / `1 in 149` across 25 clean BHs within `12k AU`), `@isbeorn` Issue #1 independently computes continuous 2D look-elsewhere odds of **`1 in 948` (`3.07 sigma`)** across the `26` `CL = 1` BHs (`1 in 196` across all `126` BH rows), and free-`a_init` natal-kick bounds `< 3.62 / 4.91 km/s` (`90/95%` CL), agreeing closely with our updated `< 3.57-5.15 / < 4.92-7.64 km/s` range.
>
> **2026-12-15 Audit Addendum (SkyDex PRs `#1631` & `#1633`, `@tjayasinghe`):** (1) Replaced the `|ΔRV| ≤ 3 km/s` confirmation criterion (a true `3 km/s` offset at `11,981 AU` requires `> 60.77 M_☉`) with the exact nominal negative-energy budget **`|ΔRV| ≤ 1.052 km/s`** at `r = s` (`16.07 M_☉`, `v_t = 1.128 km/s`, vanishing at `r/s = 1.87`), requiring multi-epoch `Gaia-BH7` RVs past `K_1 = 39.25 km/s` and combined `σ(ΔRV) < 0.54 km/s`; (2) `70` raw Gaia DR4 epoch RVS spectra of `Gaia-BH7` (`44` visit groups) yield no secure systemic `γ` (`p = 0.218`, rising to `0.740` on `56` non-deblended transits); and (3) instantaneous symmetric mass loss (`ΔM = 2.985 M_☉` from `a_before = 5.857 AU`) reproduces `e_in = 0.194` with `0.616 km/s` Blaauw recoil retaining `70.2%` of circular `11,981 AU` tertiaries (hard net inner-binary recoil cutoffs `2.73 km/s` at `11,981 AU` and `5.46 km/s` at `3,000 AU`).

## Abstract

Wide hierarchical triples containing stellar-mass black holes act as fragile gravitational seismographs for black-hole natal kicks, directly testing silent direct-collapse formation. Sweeping all `26` confirmed (`confidence_level = 1`) Gaia DR4 dormant black holes out to `100,000 AU`, we identify **`ELG-36`** (`Gaia-BH7 B`, `Gaia DR4 1107730515848486016` / `TIC 705158429`), a cleanly resolved `G = 19.60` (`PS1 stack g = 20.890 ± 0.049`, `r = 19.570`) `K5V` (`~0.66 M_☉`) candidate wide comoving tertiary located **`5.656″` due North (`PA = 354.5°`, `11,981 AU` projected at zero-point-corrected `d = 2,118.1 pc`, `3.4×` wider than `V404 Cygni`)** of the confirmed `14.305 M_☉` dormant black hole `Gaia-BH7` (`1107730481491145216`, `b = +21.79°`, `P_in = 1,821.13 d`, `e_in = 0.194`). Omitted from `gaiadr4.nss_resolved_pair`, `El-Badry+2021`, `SIMBAD`, `arXiv`, `OpenAlex`, and `SkyDex`, `ELG-36` shows clean unblended single-star Gaia DR4 astrometry (`RUWE = 1.0098`, `gof_al = +0.47`, `1,115` good AL CCDs, `54` visibility periods, `blended = 0`) and passes full 3D correlated astrometry (`χ²_2D(PM) = 1.655, p = 0.437`; `Δμ = 0.1124 mas/yr`, `Δv_tan = 1.13 ± 0.87 < v_esc = 1.54 km/s`; `χ²_3D(ϖ, μ) = 6.162, p = 0.104`, with a `+2.17σ` upward parallax offset).

Incorporating the independent live audit by Joshua Wolk (`@WoshuaJolk`, PR `#973`): while the local `5.66″` cone rate is `1 in 202,544` (`0 / 50,000` shifted cones, `0` other comoving stars `< 120″`), honest `100,000 AU` search-area accounting across all 26 BHs (`19,444×` area) gives **`1 in 1,454`** on `Gaia-BH7` (`≤ 100k AU`) and **`1 in 149` (`0.67%`)** globally across the 25 clean non-`BH14` BHs within `12k AU` (`37.4%` to `100k AU`; `1 in 25` within `12k AU` incl. Galactic-plane `BH14`). Although Gaia DR4 `ap_xp` places `ELG-36` at `1,099 pc` with `A_G = 0.090`, `1,416` sightline stars within `0.5°` prove dust already saturates at **`A_G = 0.618` by `900 pc`**, refuting `ap_xp`'s dust-stripped fit; dereddened Gaia + PS1 DR2 stack (`g = 20.890`, `(g-r)_0 = +1.16`) photometry matches an empirical NGP Gaia CMD at **`d_phot = 1,949–2,244 pc`** (correlated foreground shift `1.42 mag = ~2.8–5.7σ`). A `100,000`-trial isotropic natal-kick Monte Carlo with free pre-collapse `a_init` yields **`v_kick < 3.57 km/s` (`90%` CL, `[500, 20k] AU`)** to **`< 5.15 km/s` (`[50, 50k] AU`; `95%` CL `< 4.92–7.64 km/s`)** — comparable to or tighter than `V404 Cygni` (`< 6.14 km/s` on `[50, 50k] AU`, and `< 1.59 km/s` only if `a_init ~ r_now` without widening).

---

![ELG-36 6-Panel Verification Plate](figures/elg36_verification_plate.png)

---

## 1. All-Sky 26-BH Sweep & 3D Correlated Astrometry

Across all `26` `confidence_level = 1` dormant black holes in `gaiadr4.bh_two_body_orbit` swept to `100,000 AU`, `Gaia-BH7` (`1107730481491145216`, `M_BH = 14.305 M_☉`, `M_1 = 1.108 M_☉`, `d = 2,118.1 pc`) is the sole clean system hosting a compact bound tertiary candidate: **`ELG-36`** (`1107730515848486016`) at `5.656″` (`PA = 354.5°`, `11,981 AU`). Using the full `(ϖ, μ_α*, μ_δ)` Gaia DR4 covariance matrices gives `χ²_2D(PM) = 1.655` (`p = 0.437`), `Δμ = 0.1124 mas/yr` (`0.1105` conditional on `Gaia-BH7`'s parallax), `Δv_tan = 1.13 ± 0.87 km/s < v_esc = 1.54 km/s`, and `χ²_3D = 6.162` (`p = 0.104`). Between DR3 and DR4, `ELG-36`'s proper motion converged sharply onto `Gaia-BH7` (`Δμ = 0.424 → 0.112 mas/yr`), while its noisy `G = 19.6` parallax shifted modestly further upward (`0.759 ± 0.273` [`+1.05σ`] → `0.861 ± 0.201` raw / `0.910` bias-corr [`+2.17σ`]).

---

## 2. Honest 26-BH Look-Elsewhere, 3D Sightline Dust Wall & PS1 Stack CMD

| Metric | Value | Notes |
|---|---|---|
| Local `5.66″` cone (`1°` field, `N = 22,140`) | `1 in 135k` (PM) / `1 in 203k` (PM+Plx+CMD) | `0 / 50,000` shifted cones; `0` other comoving `< 120″` |
| `Gaia-BH7` alone (`≤ 100,000 AU`, `47.2″`) | **`1 in 1,454`** (`λ = 6.88 × 10⁻⁴`) | Honest search-area rate (PR `#973`) |
| `25` clean non-`BH14` BHs (`≤ 12k AU` / `≤ 100k AU`) | **`1 in 149` (`0.67%`)** / `37.4%` | `1 in 25` (`4.0%`) `≤ 12k AU` incl. Galactic-plane `BH14` |
| `1,416`-star `0.5°` 3D dust wall (`d ≥ 900 pc`) | **`A_G = 0.618`**, `E(BP-RP) = 0.311` | Refutes `ELG-36` `ap_xp` artifact (`1,099 pc`, `A_G = 0.090`) |
| PS1 DR2 stack `g` & empirical NGP CMD distance | `g = 20.890 ± 0.049`, **`d_phot = 1,949–2,244 pc`** | `(g-r)_0 = +1.16` (K5V); correlated `1.42m` shift = `2.8–5.7σ` |

---

## 3. Free-`a_init` Natal-Kick Constraints & Follow-Up

Running `100,000`-trial isotropic kick Monte Carlos allowing log-uniform pre-collapse `a_init` (with `e_0 ∈ [0, 0.7]`, checking surviving bound orbits observed near `11,981 AU`) yields **`v_kick < 3.57 km/s` (`90%` CL) / `< 4.92 km/s` (`95%` CL)** for `a_init ∈ [500, 20,000] AU` and **`< 5.15 km/s` (`90%` CL) / `< 7.64 km/s` (`95%` CL)** for `a_init ∈ [50, 50,000] AU` (vs **`V404 Cygni` `< 6.14 / 8.49 km/s`** on `[50, 50,000] AU`; fixed `a_init ~ r_now` gives `< 1.59 km/s`). The quadrupole Kozai–Lidov timescale is `t_EKL ≈ 1.0 × 10³ Gyr ≫ t_Hubble`. A single `20–30`-minute optical spectrum (`R ≥ 3,000`) of `ELG-36` (`r = 19.57`) on `Keck/DEIMOS`, `Gemini-N/GMOS`, `GTC/OSIRIS+`, or `LBT/MODS` measuring RV to `±3 km/s` and `[Fe/H]` will decisively confirm or refute 6D binding. All statistics and the 6-panel figure reproduce 100% offline via `ELG-36_GaiaDR4_1107730515848486016/verify_elg36.py`.
