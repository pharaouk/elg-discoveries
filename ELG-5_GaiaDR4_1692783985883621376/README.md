# ELG-5 — `Gaia DR4 1692783985883621376`

> **[WITHDRAWN (2026-12-14) — BACKGROUND GALAXY CONTAMINATION FAVORED: LEGACY `REX/EXP` BLEND, `1.87″` GALEX UV, `W4` BROADENING & `3.55″` OFFSET]** — See [`## Audit Status & Corrections (2026-12-13)`](#audit-status--corrections-2026-12-13) below. No prior data or scripts were deleted.

---

## Audit Status & Corrections (2026-12-13)

- **Stability claim corrected:** The `0.44%` stability over `9.4 yr` (`514` NEOWISE-R epochs) measures the **`W1` stellar photosphere**, NOT the mid-IR excess itself (which is detected only in single-epoch 2010 `W3/W4`).
- **Dyson Atlas (`Sahin Torlakcik`) SkyDex follow-up:** Point-source `W3` fits give `2.42-2.70 +/- 0.18 mJy` (`> 4 sigma` above best-fit `1.28 mJy` star, but `< 3 sigma` above brightest allowed `2.11 mJy` star), while `W4` favors a **broader profile (`Delta chi^2 = 15.6`)** with a local maximum `11.1"` away. Caution is required before inferring a `180 K` component.
- **Nearby UV source & Legacy DR10 galaxy-blend flag (2026-12-13/14):** MAST GALEX lists a UV source **`1.87"` away** (`NUV = 19.82, FUV = 19.93`), and SPHEREx `3.3 um` PAH depth is not strongly constraining. **Ricardo Pinho (`@rpinho`, `technosignature-claims-scorecard-2026`, SkyDex follow-up, 2026-12-13)** rates `ELG-5` **`natural explanation LIKELY` (Group D: Legacy DR10 Tractor deblend `f_star = 0.00`, with non-PSF `r < 23` galaxies `REX` at `1.55″` and `EXP` at `2.08″`)**. Combined with Dyson Atlas `W4` broadening (`Δχ² = 15.6`, local max `11.1″`) and Hailey Collet's `3.55″` (`3.04″–5.91″`) `W4` centroid offset, background galaxy contamination is strongly favored — **`ELG-5` is downgraded to `status: withdrawn` (contaminated candidate) pending high-resolution mid-IR imaging.**
- **Independent centroid check:** Approximate circular-Gaussian fits relative to W1 give W3/W4 offsets `0.784"/3.548"`; the latter ranges from `3.039"` to `5.907"` across fit settings. This reinforces caution in interpreting the W4 measurement as emission from the star; it does not identify a particular contaminant.

See the [independent follow-up bundle](../paper/followups/2026-12-13_elg_ir/README.md).
