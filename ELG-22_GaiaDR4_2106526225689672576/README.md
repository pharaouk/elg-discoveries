# ELG-22 (Gaia DR4 2106526225689672576 · `KIC 9392583`)

> **[WITHDRAWN AS DARK-REMNANT CANDIDATE (2026-12-14) — ACTIVE KEPLER TRIPLE `KIC 9392583` FAVORED]** — See [`## Audit Status & Corrections (2026-12-14)`](#audit-status--corrections-2026-12-14) below. No prior data or scripts were deleted.

---

## Audit Status & Corrections (2026-12-14 — Credit `@isbeorn`, GitHub Issue #1)

- **Missed Kepler activity & binarity literature (`KIC 9392583`, 7 SIMBAD refs):** Live SIMBAD (`2MASS J19035888+4557328`, `7` references) and VizieR confirm this target is `KIC 9392583`, with Kepler `Q1–Q17` rapid rotation **`P_rot = 1.755 ± 0.004 d` (`R_per = 1,751.6 ppm`, McQuillan et al. 2014; `P_rot = 1.73 ± 0.12 d`, Santos et al. 2021)**, flares (**`4` in Yang & Liu 2019**; `136` in Gao et al. 2019), and binary flag `flBin = 2` (Mathur et al. 2023).
- **Gaia DR4 validation & luminous inner-binary fit:** Issue #1 reports Gaia DR4 `nss_orbital_alternative_validation_criteria_k1_a0` flags `white_dwarf_candidate = False`, `p_dark = 0.139`, and `c_bright = 0.427` (queued for live ESA TAP snapshot post-maintenance). Independently, a **`0.63 + 0.63 M_☉` active close inner binary** (`l = 0.058–0.064` in `G`) yields `a_0,pred = 1.554 mas` vs `a_0,obs = 1.478 mas` (within `~1.6σ`), explaining both the Kepler rapid rotation/flaring and the `1,362.6 d` astrometric wobble without requiring a dark remnant. **Withdrawn as a dark-remnant discovery (`status: withdrawn`).**

## Historical Audit Notes (2026-12-13)

- **Independent scorecard & caveat:** **Ricardo Pinho** (`dr4-dark-companion-scorecard`) rates `ELG-22` as **`UNDECIDED (Class II)`** because a tight inner pair of ordinary M-dwarfs (`~0.50 + 0.50 M_sun`) is not yet excluded by astrometry/SED alone; **Varun Mathur** notes measured `K_1 = 11.7 +/- 4.9 km/s` vs `16.9 km/s` predicted.
- **DR4 parallax bias:** Applying `tentative_parallax_bias = -0.0572 mas` (`plx_corr = 1.045 mas`) scales `f_M` by `0.845`; spectroscopic RV + NIR line-profile follow-up remains decisive.
