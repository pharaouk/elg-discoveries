# ELG-34 & ELG-35 — Two Gaia DR4 `nss_masses = NULL` Hot Subdwarf Dark-Companion Candidates (`TIC 100922047` & `TIC 451947059`)

> **[CANDIDATES — REVISED (2026-12-13/14: PRIOR PRIORITY SEAN RUSSELL DEC 9; BIAS-CORR `m_2 = 1.36` & `1.32 M_☉`; TIC / 2MASS / SIMBAD FIXES)]** — See [`## Audit Status & Corrections (2026-12-14)`](#audit-status--corrections-2026-12-14) below. No prior data or scripts were deleted.

---

## Audit Status & Corrections (2026-12-14 — Credit `@isbeorn`, GitHub Issue #1)

- **`ELG-34` catalog fixes:** Corrected TIC identifier from `TIC 1288681646` (a `G = 20.78` neighbor `4.61″` away) to **`TIC 100922047`** (`0.15″`, `T = 14.88`). Confirmed in SIMBAD (`HS?`, `2` refs: **Geier et al. 2019** `J/A+A/621/A38` and **Culpan et al. 2022** `J/A+A/662/A40`), with two closer Gaia neighbors at **`4.62″` (`G = 20.78`) and `8.70″` (`G = 20.85`)** (superseding `"closest 9.38″"`), and **`VHS DR5 Ks = 14.836`** (`0.38 mag` brighter than 2MASS `15.217`, reducing the `K`-band contrast margin while still excluding a `1.36 M_☉` MS companion).
- **`ELG-35` catalog & 2MASS `Ks` upper-limit fixes:** Corrected TIC identifier from `TIC 930320976` (a `G = 20.38` neighbor `1.78″` away) to **`TIC 451947059`** (`0.13″`, `T = 16.67`), and updated closest Gaia neighbor to `1.78″`. Live IRSA Gator 2MASS confirms **`Ks = 15.754` has `ph_qual = 'BUU'`, `rd_flg = '200'`** — a strict **upper limit**, NOT a detection. Prior `Ks`-band detection phrasing is retracted (companion exclusion rests on the `17`-channel SPHEREx DR1 `0.74–4.8 μm` SED, 2MASS `J = 16.396`, and the `Ks > 15.754` upper limit).

## Audit Status & Corrections (2026-12-13)

- **Prior discovery credited:** `ELG-34` was reported 3 days earlier as Rank #2 Gold Discovery in **Sean Russell (`Zenodo 25017589` AS-040 & `25017586` AS-014, Dec 9)**; `ELG-35` was listed in **Sean Russell (`Zenodo 25017586`, `dr4_sdb_20_clean_dark_compact.csv`, Dec 9)**.
- **DR4 parallax-bias mass revisions:** Applying live DR4 `tentative_parallax_bias` lowers both masses below the Chandrasekhar limit: **`ELG-34`** (`bias = -0.0556 mas`, `d = 918.3 pc`): `m_2 = 1.513 -> 1.362 M_sun` (`3 sigma` floor `< 1.32 M_sun`); **`ELG-35`** (`bias = -0.0549 mas`, `d = 1,833.5 pc`): `m_2 = 1.631 -> 1.316 M_sun` (`3 sigma` floor `0.71-1.05 M_sun`), and `ELG-35`'s host is a photometric hot-subdwarf candidate (spectroscopically unclassified). Retracts `'neutron star'` headline in favor of massive-WD / NS-boundary dark-companion candidates.
