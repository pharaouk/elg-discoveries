# ELG-61 — `OGLE-2016-BLG-0016` (`Gaia DR4 4062279819226739072`)

**Class:** Uncataloged Astrometric-Microlensing Isolated Dark Compact-Object / Stellar-Mass Black-Hole Candidate  
**Sky Coordinates (ICRS, J2017.5):** `RA = 269.912118°`, `Dec = -29.409989°` (`l = 1.1493°`, `b = -2.8777°`, Galactic Bulge)  
**Source Star:** Isolated Bulge red-clump giant (`G = 17.827`, `BP - RP = 2.422`, `RUWE = 1.024`, `AEN = 0`, `ipd_frac_odd_win = 0`, `0` Gaia neighbors `< 1.85″`, DR4 bias-corrected `ϖ_corr = +0.105 ± 0.085 mas`, `ap_xp D_S = 8.95 [8.50, 9.38] kpc`, independently corroborated via `VVV DR2` `K_s = 13.634, J - K_s = 1.081 → A_Ks = 0.24–0.31, A_V = 2.4–3.1, D_RC ≈ 8.0–9.7 kpc`); disclosed bright neighbors: `OGLE-BLG-LPV-163651` (`Gaia DR4 4062279814877398272`, `4.02″` NE, `PA = 28.9°`, `G = 14.47`, `I_c = 13.087`, `K_s = 9.810`), plus `6.34″` (`G = 16.80`) and `6.46″` (`G = 16.22`); `phot_g_scanangle_sig24 = 5.062`, `astro_scanangle_sig35 = 4.828` (`ampl35 = 3.54 mas`, `f2 = 3.34`)  
**Status:** `candidate` (Hostile-audited `5.73σ` transit / `4.80σ` daily / `4.12σ` `2–7ψ` / `4.17σ` LODO dark relativistic deflection; `20,000`-trial non-Gaussian daily permutation null `p = 1.5 × 10⁻⁴` [`p_global = 0.0154`]; `3ψ+5ψ`-cleaned `M_best = 5.0 M_☉`, `2σ ≥ 1.11 M_☉`, `3σ ≥ 0.65 M_☉`, no upper bound)

## Headline Verified Findings (2026-12-15 Hostile-Audited v3)

1. **Prior Art (`0` Astrometric-Lens Hits):** Alerted photometrically by OGLE-IV EWS as `OGLE-2016-BLG-0016` (`14,464` raw epochs, `1,479` nights, 5-yr pre-event 10-day std = `0.0080 mag`, `t_0 = 2457379.59 HJD = 2015.976`, `ΔI = 0.132 mag`; winter-gap photometry alone is degenerate across `f_s ∈ [0.10, 1.00]` within `Δχ² ≤ 0.35`), independently confirmed by Gaia DR4 `G` (`75` epochs, `10.27σ`: `7/7` in-event match OGLE PSPL `≤ 0.0177 mag`, `0/68` out-of-event `< -0.05 mag`). Absent from ESA `gaiadr4.vari_microlensing`, `bh_two_body_orbit`, `nss_two_body_orbit`, Wyrzykowski+2026 (`arXiv:2612.04044`), Lam+2026 (`arXiv:2612.06217`), Sharma (2026, `Zenodo 25110907`, excluded by `phot_g_scanangle_sig24 < 5.0` at `5.062`), Andrews+2026, SIMBAD, OpenAlex, and SkyDex.
2. **Transit-Level, Daily-Collapsed, `2–7ψ` Harmonics & LODO Jackknife (`strict_no_b49`):**
   - **Transit-level (`N = 71`, `619` clean CCDs):** **`θ_E = 3.593 ± 0.627 mas` (`5.73σ`, `rχ² = 1.501`, `ΔBIC_ast,r = +25.56`, `PA_ast = 241.6°`)**; unfiltered `5.43σ`; `6-param (+c0)` `5.61σ`.
   - **Daily-collapsed (`N_day = 32`):** **`θ_E = 3.574 ± 0.744 mas` (`4.80σ`, `ΔBIC_r = +16.97`)**; **Daily + ALL-8 (`2–5ψ`)**: **`3.341 ± 0.816 mas` (`4.10σ`)**.
   - **Higher-Order Scan-Angle Harmonics (`2ψ–7ψ`) & Blind `t_0`:** `2–5ψ` (`8p`): **`4.54σ`**; `2–6ψ` (`10p`): **`3.96σ`**; **`2–7ψ` (`12p`)**: **`3.57 ± 0.87 mas` (`4.12σ`, `rχ² = 1.17`)**. Subtracting out-of-event `3ψ + 5ψ` (`Δχ²_out = +9.3`) yields a cleaned held-out `|τ| ≤ 3.5` drop of `45.5 → 3.8` (`Δχ² = +41.7`, `θ_E = 3.07 mas`), eliminates the raw blind-`t_0` shift (`Δχ²/r = +0.84`, `< 1σ`), and boosts GR vs Static VIM Blend to **`ΔBIC_LvBl = +12.07`** (`Joint = 3.58σ`; **Daily `+9.98`, `Joint = 3.26σ`**).
   - **Leave-One-DAY-Out (LODO) Jackknife:** Even dropping **both transits of the sole negative post-peak day (`2016.27`, `t = 2289.46`)**, the signal holds at **`4.17σ` (`ΔBIC_r = +13.73`, `GR+3,5ψ vs VIM = +9.63`)** at transit level and **`3.58σ` (`ΔBIC_r = +9.39`, `GR+3,5ψ vs VIM = +7.44`)** daily-collapsed.
3. **20,000-Trial Non-Gaussian Daily Permutation Null, DR3 Excursion & Controls:**
   - **20,000-trial daily residual-shuffle permutation null** (using `ELG-61`'s own crowded out-of-event residuals): **`3 / 20,000` (`p = 1.5 × 10⁻⁴`, `p99 = +5.98`, `103`-trial look-elsewhere `p_global = 0.0154`)**.
   - **Gaia DR3 → Post-Event `pmDec` Excursion:** Published DR3 (`-6.668 ± 0.096`) vs post-event (`-6.094 ± 0.102 mas/yr`) = **`4.12σ`** (survives dropping `2017.09` outliers at `3.35σ` and `+3,5ψ` at `2.96σ`; snaps to `0.34σ` after `-GR` [`χ²: 85.5 → 56.1`], while `-VIM` gives `1.52σ` [`58.4`]). Proves a real `2015.98` astrometric excursion while full-baseline `GR+3,5ψ vs VIM` (`+12.07`, Daily `+9.98`, LODO `+9.63`) distinguishes GR from VIM.
   - Beats `7p`/`9p`/Keplerians (`+12.5` to `+26.4`), `ELG-61` self-baseline null (`max ΔBIC_r = -2.01`), and `15` brighter Bulge controls (`G_med = 16.94`, `0/15 > +5`, `med = -2.84`).
4. **True Gaia `G`-Band MS Audit & `3ψ+5ψ`-Cleaned Free-`f_s` Coupled Mass Profile:**
   - Under true **Gaia `G`-band `plx_G`** + `G/I/K_s`, **`0` MS stars (`0.08–10 M_☉`) survive at nominal `θ_E(f_s)` across all `f_s ∈ [0.10, 1.00]`** (at `-2σ` `θ_E = 2.34 mas`, a `0.08 M_☉` M8V survives).
   - Along the **`3ψ+5ψ`-cleaned 10-day red-noise coupled profile**: **`M_best = 5.0 M_☉`** (`D_L = 2.68 kpc`, physical lens kinematics `(v_l, v_b) = (+143, -145) km/s`, no upper mass bound with `M = 15 M_☉` `Δχ² = 0.22`; **`2σ ≥ 1.11 M_☉`, `3σ ≥ 0.65 M_☉`**; optimistic daily `2σ ≥ 2.87, 3σ ≥ 1.66 M_☉`). Every MS star **`≥ 0.80 M_☉` is excluded at `≥ 5.2σ` by `G/I/K_s + plx_G`**, while `0.60–0.70 M_☉` K/M dwarfs (`K_s = 15.8–16.4`) are disfavored at **`2.85–3.13σ`** by the coupled profile and NS/massive dark WDs remain allowed at `1.5–2.2σ`.
5. **Immediate 2027 Direct-Imaging Follow-Up:** Lens-source separation reaches **`237 ± 41 mas`** (`f_s = 1.0`, or up to `~336 mas` if `f_s = 0.5`) at `2027.0` along `PA ≈ 242°` — 5–15 min of `VLT/ERIS`, `Keck/NIRC2`, or `HST/WFC3` will decisively rule out or detect any `0.60–0.70 M_☉` K/M dwarf (`ΔK_s ≈ 2.2–2.8 mag`) or `< 0.5″` static blend.

## Offline Reproduction (Zero Network, Pure Stdlib + NumPy)

```bash
python3 -I ELG-61_OGLE2016BLG0016_GaiaDR4_4062279819226739072/verify_elg61.py
```

## Files
- `verify_elg61.py` — 100% offline pure-NumPy verification script (`python3 -I`).
- `elg61_bundle.json` — Frozen primary-source archive bundle (`138 KB`).
- `results.json` — Machine-readable verification ledger.
- `cutout.webp`, `elg61_decaps2_cutout.jpg` — DECaPS2 `60″` optical cutout.
- `plate.webp` — 6-panel hostile-audited proof plate.
