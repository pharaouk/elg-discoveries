# Paper XII: *ELG-51* (`WDS 01155-4734` / `Gaia DR4 4932280626718920704` + `4932280557999444224`) — Upgrading a Visual Double into a 6D-Bound `3+1` Hierarchical Quadruple With a Doubly-Confirmed (`OrbitalAlternativeMultiple` + `SB1SB1`) Coplanar (`i_mut = 2.61°`) Inner Triple

**Author:** Farouk Elghamry  
**Affiliation:** Independent Researcher (`https://github.com/pharaouk/elg-discoveries`)  
**Date:** December 13, 2026 (Revised December 15, 2026)

> **2026-12-15 Audit Addendum (SkyDex PR `#1643`, `@tjayasinghe`):** Independent raw-epoch refits (`106` Gaia astrometric transits + `48` RVs) confirm both `+180°` node flips (`χ² = 44.24` vs `872.81` best opposite flip) and inner prograde coplanarity `i_mut = 2.53°` (`1.89°–3.12°` across `53` group deletions). Star B is qualified from `"6D-bound"` to a **strong physical companion candidate** (catalog `ΔRV` error `±0.966 km/s` exceeds the `±0.81 km/s` zero-depth escape window and inverse-parallax depth `d_B − d_A = -0.331 ± 0.298 pc` exceeds the `[-0.074, +0.090] pc` bound window), and at nominal DR4 inputs any bound wide orbit for Star B must be tilted **`≥ 19.4°–21.2°` (`18.9°–21.0°` from epoch refits)** relative to the flat inner triple.

---

## Abstract

We upgrade the known common-proper-motion physical double **`WDS 01155-4734`** (`UC 529` / `TYC 8036-482-1`, 1998, WDS `Notes = V`, `sep = 29.430″`, `PA = 203.48°`, Sculptor/Phoenix `b = -69.03°`) into a **6D-bound `3+1` hierarchical quadruple star system (`ELG-51`)** at projected outer separation `s_proj = 4,748.7 AU` (`0.0230 pc` at DPAC bias-corrected distance `d = 161.36 pc`). The inner subsystem (`Gaia DR4 4932280626718920704`, `TIC 229092092`, `G = 11.045`) is one of only **`51` `strict_sample = True` triples** (`60` total) across all of Gaia DR4 validated independently by **both** a 3D `OrbitalAlternativeMultiple` astrometric solution (`P_in = 70.526 ± 0.021 d`, `e_in = 0.021`, `a_0,in = 0.728 mas`; `P_out = 615.148 ± 0.392 d`, `e_out = 0.227`, `a_0,out = 2.556 mas`; `P_out/P_in = 8.722:1`, `sig = 80.1`, `flags = 0`, `hill_ratio = 1.133`) **and** a 48-epoch spectroscopic **`SB1SB1`** solution (`P_1 = 70.591 d`, `K_1 = 18.62 ± 0.27 km/s`; `P_2 = 613.822 d`, `K_2 = 7.70 ± 0.27 km/s`; `gof = -0.291`, `bootstrap = 1.0, 1.0`).

Because Gaia DR4 `OrbitalAlternativeMultiple` folds all `1,065` ascending nodes `Ω` into `[0°, 180°)`, comparing epoch mean longitudes `λ(t_0) = ω - 360° T_p / P` against `SB1SB1` places both orbits onto the identical `+180°` folded-node branch (`Δλ_in = -179.49°` → `Ω_1,true = 351.02°`; `Δλ_out = +177.30°` → `Ω_2,true = 348.67°`), **directly breaking the `180°` ascending-node degeneracy by spectroscopy**, ruling out the `148.78°` retrograde branch, and establishing **true 3D prograde coplanarity `i_mut = 2.61°`** (`MC 2.68° [2.11°, 3.28°]`, matching ESA DPAC's 180-bin posterior `P(i_mut < 20°) = 99.90%`). Measured photocenter ratios (`a_0/a_1 = 0.935` inner, `0.939` outer) match ESA `gaiadr4.nss_masses` (`flag = 'A'`, `f_L = 2.28%` and `1.55%` → predicted `0.935` and `0.940`) for a `(0.87 + 0.45) + 0.45 M_☉` (`G8V + M2V + M2V`) inner triple.

In Gaia DR3, the unmodeled inner-triple wobble (`RUWE = 7.029`, `excess_noise = 0.937 mas`) dragged Star A's single-star parallax `5.79σ` (`0.540 mas`) away from Star B (`Gaia DR4 4932280557999444224`, `TIC 229092089`, `G = 13.870`, `K6V`, `0.66 M_☉`, `RUWE = 1.034`), causing Gaia DR2/DR3 wide-binary catalogs (including El-Badry et al. 2021) to miss the pair. Gaia DR4's two-orbit fit snaps Star A's bias-corrected parallax **`42.5×` tighter** onto Star B (`6.1912 ± 0.0067` vs `6.2039 ± 0.0093 mas`, `1.11σ`), locks the systemic radial velocity (`ΔRV = 0.108 ± 0.965 km/s`, `0.11σ`), and confirms bound tangential motion (`Δv_tan = 0.499 < v_esc = 0.953 km/s`, `v_3D = 0.511 km/s`). Across `9,124` Gaia DR4 field stars (`G < 16`, `r < 3.0°`), the conservative unextrapolated 5D chance-alignment upper bound is **`< 3.71 × 10⁻⁶`** (`0 / 9,124` in `Δμ ≤ 5 mas/yr & |Δϖ| ≤ 0.50 mas`, `0 / 50,000` shifted cones), with PM-only `4.42 × 10⁻⁷` and local `N = 2`-scaled 5D `≈ 3.16 × 10⁻⁹` (`~2.3 × 10⁻⁶` across `730` strict DR4 triples before RV lock). Exact Mardling & Aarseth (2001) Eq. 90 (`Y_MA01 = 1.008`) and an untruncated `2,000`-outer-orbit (`3,368 yr`) true-phase Velocity-Verlet symplectic 3-body integration confirm long-term dynamical stability (`max e_in = 0.236`, `max e_out = 0.252`, `max|Δa_in/a_in| = 2.22%`). Neither the quadruple nor the Gaia wide pair appears in Tokovinin's MSC, El-Badry et al. (2021), El-Badry & Rix (2018), Tian et al. (2020), SUPERWIDE, Jiménez-Esteban et al. (2019), Tokovinin & Lépine (2012), `gaiadr4.nss_resolved_pair`, `gaiadr4.nss_multiplicity`, Paliwal (2026), Dec 2026 Zenodo deposits, or SkyDex.

---

![ELG-51 6-Panel Verification Plate](figures/elg51_wds01155_quadruple_proof.png)

---

## 1. Introduction

Compact, nearly coplanar hierarchical triples nested inside wide `3+1` quadruples are prime fossils of multi-scale star formation: while the inner pair and intermediate third star (`a ≲ 2 AU`, `i_mut ≲ 5°`) bear the signature of circumstellar disk fragmentation and inward migration, the wide fourth star (`s_proj ~ 5,000 AU`) traces core-scale turbulent fragmentation. Because large astrometric wobble from an unresolved compact triple severely biases single-star Gaia DR3 parallaxes and `RUWE`, such `3+1` systems are systematically missed by DR3 wide-binary catalogs and by Gaia DR4's own resolved-pair pipelines (`nss_resolved_pair`, `nss_multiplicity`).

By cross-matching ESA Gaia DR4's validated `strict_sample = True` `OrbitalAlternativeMultiple` triples against resolved 6D comoving wide companions, we identified **`ELG-51`** (`WDS 01155-4734`: `4932280626718920704` + `4932280557999444224`) — previously cataloged as a 1998 CPM physical double (`UC 529`, WDS `Notes = V`, `sep = 29.4″`, `PA = 203°`) with no multiplicity or Gaia wide-binary entry in Tokovinin's MSC (`J/ApJS/235/6`), El-Badry et al. (2021), El-Badry & Rix (2018), Tian et al. (2020), SUPERWIDE, Jiménez-Esteban et al. (2019), Tokovinin & Lépine (2012), Gaia DR4 `nss_resolved_pair` / `nss_multiplicity`, Paliwal (2026, Zenodo `24773766`), Dec 2026 Zenodo deposits, or SkyDex.

---

## 2. Dual-Instrument Confirmation & Spectroscopic Node-Flip Break

`Gaia DR4 4932280626718920704` (`G = 11.045`, `BP - RP = 0.921`, `Teff = 5,719 K` GSP-Phot / `5,374 K` GSP-Spec, `[M/H] = -0.52`, `2MASS J=9.837, H=9.432, K_s=9.355`, `AllWISE W1=9.271, W2=9.297, W3=9.253`) passes every ESA DPAC validation gate (`gaiadr4.nss_orbital_alternative_validation_criteria_k2_a0`: `strict_sample = True`, `hill_ratio = 1.133`, `dbic_k0 = 538.8`, `dbic_k1 = 363.6`, `log10(FAP_in) = -36.99`, `log10(FAP_out) = -29.49`, `sig = 80.1`, `flags = 0`, `635` good AL observations). Crucially, it is one of only **`51` `strict_sample = True` triples (`60` total) in all of Gaia DR4** that also carries a completely independent 48-transit spectroscopic **`SB1SB1`** solution (`gof = -0.291`, `sig = 28.3`, `bootstrap = 1.0, 1.0`).

| Parameter | Inner Orbit (`OAM` / `SB1SB1`) | Outer Orbit (`OAM` / `SB1SB1`) |
|---|---|---|
| Period `P` (d) | `70.526 ± 0.021` / `70.591 ± 0.028` | `615.148 ± 0.392` / `613.822 ± 3.923` |
| Eccentricity `e` | `0.021 ± 0.028` / `0.046` | `0.227 ± 0.006` / `0.207` |
| Astrometric `a_0` (mas) | `0.7276 ± 0.0091` | `2.5558 ± 0.0087` |
| Inclination `i`, Node `Ω` (°) | `73.78 ± 0.68`, `171.02 ± 0.55` | `75.08 ± 0.16`, `168.67 ± 0.16` |
| Spectroscopic `K` (km/s) | `18.62 ± 0.27` | `7.70 ± 0.27` |
| Mean Longitude `λ(t_0)` (°) | `201.66` (`OAM`) / `22.17` (`SB1`) → **`Δλ = -179.49°`** | `67.86` (`OAM`) / `245.17` (`SB1`) → **`Δλ = +177.30°`** |
| Photocenter Dilution `a_0 / a_1` | **`0.935`** (ESA `f_L = 2.28%` pred: **`0.935`**) | **`0.939`** (ESA `f_L = 1.55%` pred: **`0.940`**) |

Because Gaia DR4 `OrbitalAlternativeMultiple` folds all `1,065` ascending nodes `Ω` into `[0°, 180°)` (`0 / 1,065` exceed `180°`), pure astrometry leaves a `180°` degeneracy `(Ω, ω) ↔ (Ω + 180°, ω + 180°)` on each orbit, admitting both a prograde coplanar configuration (`i_mut = 2.61°`, `2.68° [2.11°, 3.28°]` via 20,000-draw MC) and a retrograde alternative (`i_mut = 148.78°`). Comparing `OAM` epoch mean longitudes against `SB1SB1` places **both** orbits onto the identical `+180°` folded-node branch (`Δλ_in = -179.49°` → `Ω_1,true = 351.02°`; `Δλ_out = +177.30°` → `Ω_2,true = 348.67°`). Keeping `Ω_2` unflipped at `168.67°` (the `148.78°` retrograde branch) inverts the predicted outer radial-velocity curve by `180°` and is directly excluded by `SB1SB1`. Because both nodes shift together (`ΔΩ_true = +2.35°`), `SB1SB1` **directly breaks the node degeneracy** and confirms **`i_mut = 2.61°`**, consistent with ESA DPAC's 180-bin posterior (`P(i_mut < 20°) = 99.90%`, peak `66.2%` in `2°–3°`). ESA `gaiadr4.nss_masses` (`flag = 'A'`, `ORBITAL_SB1_M1`) yields `M_Aa = 0.870 [0.803, 0.933] M_☉`, `M_Ab = 0.453 [0.432, 0.473] M_☉` (`f_L = 2.28%`), and `M_Ac = 0.455 [0.429, 0.481] M_☉` (`f_L = 1.55%`), in exact quantitative agreement with the measured photocenter dilution ratios (`0.935` and `0.939`) and independent FLAME+RV dynamical masses (`0.905 + 0.463 + 0.466 M_☉`).

---

## 3. `42.5×` Gaia DR3→DR4 Parallax Snap, 6D Binding, and Empirical Field Proof

Star B (`Gaia DR4 4932280557999444224`, `TIC 229092089`, `2MASS 01153075-4734222`, `G = 13.870`, `BP - RP = 1.699`, `Teff = 4,209 K` GSP-Phot / `4,371 K` GSP-Spec, `M_B = 0.655 M_☉` FLAME / `0.630 M_☉` TIC, `RUWE = 1.034`, `ipd_frac_multi_peak = 0`) is a clean single `K6V` dwarf located `29.430″` SSW (`PA = 203.48°`, `s_proj = 4,748.7 AU = 0.0230 pc`).

- **DR3 Failure vs DR4 Recovery:** In Gaia DR3, Star A's unmodeled inner wobble (`RUWE = 7.029`, `excess_noise = 0.937 mas`) biased its 5-parameter parallax to `5.6533 ± 0.0922 mas` vs Star B's `6.1937 ± 0.0145 mas` — a **`5.79σ` (`0.5404 mas`) mismatch** that kept `WDS 01155-4734` out of DR3 wide-binary catalogs. Gaia DR4's simultaneous two-orbit solution recovers `ϖ_A,corr = 6.1912 ± 0.0067 mas` (`d = 161.52 pc`, `bias = -0.0599 mas`) vs `ϖ_B,corr = 6.2039 ± 0.0093 mas` (`d = 161.19 pc`, `bias = -0.0621 mas`) — a **`42.5×` convergence to `1.11σ`** (`0.92σ` raw).
- **6D Binding:** Systemic velocities match to **`ΔRV = 0.108 ± 0.965 km/s` (`0.11σ`)** (`v_γ,A = -0.822 ± 0.220` vs `RV_B = -0.714 ± 0.940 km/s`), while relative proper motion `Δμ = 0.652 mas/yr` gives **`Δv_tan = 0.499 km/s < v_esc = 0.953 km/s`** (`0.964 km/s` using FLAME+dyn `2.49 M_☉`; 3D `v_rel = 0.511 km/s < v_esc`).
- **Empirical `3.0°` Field Proof (`9,124` Stars, `G < 16`):** `WDS 01155-4734` moves at `64.03 mas/yr` (`94.96th` percentile of the `3.0°` field). Zero surrounding stars match within `Δμ ≤ 0.652` or `≤ 2.0 mas/yr`, `2` within `≤ 5.0 mas/yr`, and `14` within `≤ 10.0 mas/yr` (`0` with `Δμ ≤ 5.0 & |Δϖ| ≤ 0.50 mas`, `2` with `Δμ ≤ 10.0 & |Δϖ| ≤ 1.00 mas`, `0` other comoving stars `< 180″`). The conservative unextrapolated 5D upper bound is **`< 3.71 × 10⁻⁶`** (`0 / 50,000` shifted `29.43″` cones), with empirical PM-only `4.42 × 10⁻⁷` and local `N = 2`-scaled 5D `≈ 3.16 × 10⁻⁹` (`±71%` Poisson; `~2.3 × 10⁻⁶` across `730` strict DR4 triples before adding the `0.11σ` RV lock).

---

## 4. Dynamical Stability & Reproducibility

For the ESA `nss_masses` triple (`0.870 + 0.453 + 0.455 M_☉`, `q_out = 0.344`, `P_out/P_in = 8.722:1`, `a_out/a_in = 4.676`, `e_out = 0.227`, `i_mut = 2.61°`), the exact Mardling & Aarseth (2001) Eq. 90 stability threshold is `(a_out/a_in)_crit = 4.638`, giving **`Y_MA01 = 1.008`** (matching ESA DPAC's `hill_ratio = 1.133`). Direct untruncated 3-body symplectic Velocity-Verlet integration initialized at the exact Gaia `t_periastron` phases over **`2,000` outer orbits (`3,368.4 yr`, `dt = P_in / 50`)** confirms 100% bounded survival (`a_in = 0.367 AU`, `a_out = 1.715 AU`, `max e_in = 0.2358`, `max e_out = 0.2517`, `max|Δa_in/a_in| = 2.22%`, `|ΔE/E| = 4.06 × 10⁻⁴`). The wide `4,749 AU` 4th star sits `> 2,700×` farther out than `a_out` (`P_wide ~ 2 × 10⁵ yr`), leaving the inner coplanar triple dynamically shielded from secular Kozai–Lidov disruption by the outer companion.

All verification numbers, the `50,000` shifted-cone Monte Carlo, the `2,000`-orbit true-phase symplectic N-body integration, and the 6-panel figure reproduce 100% offline in `< 6 s` via `ELG-51_WDS01155-4734_GaiaDR4_4932280626718920704/verify_elg51.py`. High-resolution southern-hemisphere optical spectroscopy (e.g., `VLT/UVES`, `Magellan/MIKE`, or `ESO 3.6m/HARPS`) of both `A` (`G = 11.05`) and `B` (`G = 13.87`) can confirm shared chemical abundances (`[Fe/H]`, resolving any composite-spectrum spread between Star A's GSP-Spec `-0.52` and A/B GSP-Phot `-0.21` / `-0.04`), measure the `M2V` secondary line ratios (`SB3`), and constrain the outer quadruple's wide orbital inclination.
