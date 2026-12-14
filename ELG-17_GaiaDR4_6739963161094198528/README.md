# ELG-17 (Gaia DR4 6739963161094198528 · ESO `HVS40`)

> **[CANDIDATE — 6D ESO VLT/FORS2 `HVS40` ON INNER-GALAXY ESCAPE BOUNDARY (`v_GC = 570 km/s` vs `v_esc = 551–603 km/s`)]** — See [`## Audit Status & Corrections (2026-12-14)`](#audit-status--corrections-2026-12-14) below. No prior data or scripts were deleted.

---

## Audit Status & Corrections (2026-12-14 — Credit `@isbeorn`, GitHub Issue #1)

- **Existing ESO VLT/FORS2 spectrum (`HVS40`) & full 6D kinematics:** Public ESO archive spectrum `ADP.2025-07-04T11:21:13.601` (program `115.27XX.002`, target `HVS40_U1_1`, `2025-05-22`, `SNR = 75.4`, `R = 2,300`, `TOPOCENT`) already exists — retracting prior `"pending RV"` and `"uncataloged"` wording. Measuring `Hα` and metal absorption lines after Paranal barycentric correction (`+21.63 km/s`) gives **`RV_bary = -42.1 ± 5.0 km/s`** (independently verified at `-44.7 / -46.0 km/s` on `Hα` / `Ca I 6162`).
- **Inner-Galaxy escape speed (`R = 5.2–5.65 kpc`) places `ELG-17` right on the bound/unbound threshold:** Applying official Gaia DR4 `tentative_parallax_bias = -0.0537 mas` (`plx_corr = 0.3645 ± 0.0270 mas`, `d = 2.74 kpc`, `R_GC = 5.65 kpc`, `Z = -1.16 kpc`) with `RV_bary = -43 ± 5 km/s` gives full 6D Galactocentric speed **`v_GC = 570.0 [515.2, 634.9] km/s`** (`v_y = -566.4 km/s`, strongly retrograde). At inner-Galaxy `R = 5.2–5.65 kpc`, Milky Way escape speed is **`v_esc = 551–603 km/s`** (higher than Solar-circle `500–530 km/s`), yielding **`P(unbound) = 30%–63%`** depending on halo potential (superseding `79.6%` vs `525 km/s`). `ELG-17` is retained as a strong borderline-unbound retrograde HVS candidate (`2MASS AAA`, `AllWISE cc_flags = '0000'`).

## Audit Status & Corrections (2026-12-13)

- **Gaia DR4 parallax-bias correction applied (retains strong HVS candidacy):** Official Gaia DR4 `tentative_parallax_bias = -0.0537 mas` raises `plx_corr = 0.3645 +/- 0.0270 mas`, lowering `v_GC,min` from `711.5` to **`571.3 km/s`** (`P(> 525) = 79.6%`, `P(> 550) = 65.6%`; `P(unbound) ~ 41-66%` depending on Milky Way halo potential).
- **Headline revised:** Retracts `711 km/s guaranteed escaping` while retaining `ELG-17` as the **strongest surviving retrograde non-GC/non-LMC HVS candidate** pending a radial-velocity measurement.
