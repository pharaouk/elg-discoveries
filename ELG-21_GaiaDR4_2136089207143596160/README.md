# ELG-21 (Gaia DR4 2136089207143596160)

> **[INDEPENDENTLY CONFIRMED CANDIDATE (PINHO: SURVIVES; MATHUR: TRUE, DARK AT 82 SIGMA)]** — See [`## Audit Status & Corrections (2026-12-13)`](#audit-status--corrections-2026-12-13) below. No prior data or scripts were deleted.

---

## Audit Status & Corrections (2026-12-13)

- **Independent confirmations:** Confirmed by **Ricardo Pinho** (`dr4-dark-companion-scorecard`: **`SURVIVES`**), **Varun Mathur** (`elg-claim-check`: **`TRUE`**, `M_2 = 0.48–0.49 M_sun`, dark at `82 sigma`), and **Stefan Berg (`@isbeorn`, GitHub Issue #1, 2026-12-14)**: `spurious_signal` `log10(FAP) = -78.50` (`-70.70` with K35 scan-angle harmonics), `0` blended transits, `76` clean DR4 transits (`MAD = 6.84 mmag`), and dust-free / radio-quiet bare M-dwarf across NASA SPHEREx DR1 (`0.75–4.99 μm`), 10-yr NEOWISE-R (`W1 − W2 = +0.118`), and VLASS 1.2 (`3σ < 0.352 mJy`).
- **2026-12-14 GALEX footprint fix & PS1 cool-WD limit (credit `@isbeorn`):** Live VizieR `II/335/galex_ais` confirms **`0` GUVcat sources within `300″` (`5′`)** at `b = +14.87°` (GALEX AIS coverage gap), so prior `GALEX > 21 mag` upper-limit wording is retracted. Independently, Pan-STARRS DR2 `g − r = 1.2825` shows zero blue excess relative to `67` matched field M dwarfs (`1.230 ± 0.033`), establishing **`T_eff,WD ≲ 6,000–6,500 K`** without GALEX. `13` TESS FFI sectors (`TIC 26878614`) cover the target for future spin-up checks.
- **DR4 parallax bias:** Applying `tentative_parallax_bias = -0.0514 mas` (`plx_corr = 5.351 mas`) changes `f_M` by `< 3%`, leaving `M_2 ~ 0.48 M_sun` unchanged.
