# Independent `d < 200 pc` Gaia DR4 Wide-Binary Gravity Follow-Up (`gaia-mond-wide-binaries`)

Independent `1.9×`-larger (`N = 2,973` Gold binaries vs `6,308` excised triple/non-gold pairs, drawn from `875,153` `d < 200 pc` `Gaia DR4` stars; overlapping Wolk's sky footprint inside `200 pc`) replication and systematics stress-test follow-up to Joshua Wolk's Dec 2, 2026 SkyDex finding [`gaia-mond-wide-binaries`](https://skydex.org/findings/gaia-mond-wide-binaries).

## Key Results (100% Offline Reproducible via `python3 -I verify_mond_followup.py`)
- **Cut-by-Cut Collapse:** Deep-MOND (`a_N < 0.4 a_0`) / Newton (`a_N >= 3 a_0`) median `v_tilde` ratio collapses from **`1.1222 ± 0.0515`** (`+2.37σ`, DR3-like baseline, `N = 9,305`) down to **`0.9990 ± 0.0677`** (`-0.01σ`, DR4 Gold, `N = 2,973`), while the **`6,308` excised triple/non-gold pairs alone** produce **`1.1741 ± 0.0664`** (`+2.62σ`; `α_grav = +0.660 ± 0.165`, `+4.88σ` above Newton).
- **Unbiased Silverman-KDE Binary-by-Binary `α_grav` Likelihood (Banik+2024):**
  - **QUMOND (`1.193×` EFE):** `α_grav = +0.020 ± 0.130` (**`-5.51σ`**, `Δln L = +15.19` at `a_N < a_0`, `N = 273`; **`-6.65σ`**, `Δln L = +22.02` at `a_N < 2 a_0`, `N = 433`).
  - **Conservative AQUAL (`1.140×` EFE):** `α_grav = +0.020 ± 0.190` (**`-4.15σ`**, `Δln L = +8.61` at `a_N < a_0`; **`-4.98σ`**, `Δln L = +12.34` at `a_N < 2 a_0`).
  - **Dropping `rv_error < 2 km/s` (`N = 3,522` Gold, `N = 341` at `a_N < a_0`):** Strengthens rejection to **`-5.96σ`** vs QUMOND / **`-4.42σ`** vs AQUAL.
  - **ESA `ap_xp.mass_flame` Independent Masses (`N = 2,948`):** **`-5.55σ`** vs QUMOND / **`-4.16σ`** vs AQUAL.
  - **No Flyby Cut (`v_tilde < 2.2`):** **`-5.51σ`** vs QUMOND; **6D Both-RV (`N = 202`):** **`-4.47σ`** QUMOND / **`-3.26σ`** AQUAL; **`sep >= 4″`:** **`-5.89σ`**.
  - **Shifted-Sky Null Control (`±1.5°` RA):** `0.19%` chance-alignment contamination (`1.0 / 519` at `s >= 5,000 AU`).
  - **Unclipped `p(a) ~ a^(-1.56)` `Hwang+2022` Eccentricity Stress (`α_e: 0.8 → 1.3`):** Rejects QUMOND at **`-4.55σ`** (`+4.44σ` direct, `Δln L = +9.85`) and conservative AQUAL at **`-3.24σ`** (`+3.09σ` direct, `Δln L = +4.76`); observed Gold `γ_vr = 39.1° → 49.1°` shows no radial steepening.

## Files
- `verify_mond_followup.py` — 100% offline pure-`numpy` (stdlib + `numpy` only, `python3 -I` safe) verifier.
- `dr4_200pc_9305_pairs.csv` — Frozen `9,305`-pair `d < 200 pc` `Gaia DR4` dataset (`< 450 KB`).
- `results.json` — Machine-readable verification ledger.
- `figure.webp` — 3-panel publication verification figure.
- `dr4-200pc-aqual-flame-eccentricity-audit.md` — SkyDex follow-up entry.
