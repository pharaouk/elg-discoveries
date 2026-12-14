# ELG-1 — `Gaia DR4 1382999264817481088`

> **[CANDIDATE (INDEPENDENTLY REPLICATED AT 12 um — WARM DEBRIS DISK)]** — See [`## Audit Status & Corrections (2026-12-13)`](#audit-status--corrections-2026-12-13) below. No prior data or scripts were deleted.

---

## Audit Status & Corrections (2026-12-13)

- **Independent 12 um replication & scorecard confirmation:** Sahin Torlakcik (`Dyson Atlas`, SkyDex follow-up) independently fitted the WISE PSF at Gaia DR4 `1382999264817481088` and confirmed a compact `12 um` (`W3`) excess on-star (`2.77 +/- 0.19` and `2.70 +/- 0.19 mJy` vs `0.51-0.73 mJy` stellar photosphere; `12/20` fits `> 3 sigma` even with an extended background component; M8 Position `-2.13` / Morphology `-1.33` raise no alert). **Ricardo Pinho (`@rpinho`, `technosignature-claims-scorecard-2026`, SkyDex follow-up, 2026-12-13)** likewise rates `ELG-1` **`UNEXPLAINED by contamination` (Group E1, on-star `χ = 38`, no `W3` neighbor within `7″`)**.
- **W4 centroid & physical interpretation:** Live unWISE FITS images measure `W3` (`47 sigma`) at `0.05"-0.12"` and `W4` at `0.97"-1.45"` (vs `2.7"` in AllWISE), and Dyson Atlas notes `W4` extended-component competition (`3.09 / 6.83 mJy`). A `~550-600 K` warm debris disk / post-collision dust cloud is the natural leading reading (not a Dyson sphere).
- **SPHEREx 3.3 um PAH depth caveat:** Even if all `22 um` flux came from star-forming dust, the expected `3.3 um` PAH feature would sit only `~1.2 sigma` above SPHEREx DR1 noise, so the PAH non-detection is not strongly constraining by itself.
- **Independent centroid and color-variability checks:** Approximate circular-Gaussian unWISE fits relative to W1 give `0.106"` in W3 and `2.019"` in W4 (sensitivity ranges `0.078–0.157"` and `1.783–2.733"`, respectively). The W1-versus-W2 flux-variation slope across the 22 archived visits is `0.717`; a fixed 547 K blackbody varying only in emitting area against a constant star predicts `0.319` from WISE photon-response averages. Temperature changes, additional components or non-blackbody dust can affect this comparison. W3 remains the more securely centered excess; W1/W2 co-motion does not by itself establish W3/W4 co-motion.

See the [independent follow-up bundle](../paper/followups/2026-12-13_elg_ir/README.md).
