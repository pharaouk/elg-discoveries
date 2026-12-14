# ELG-5 — `Gaia DR4 1692783985883621376`

> **[CANDIDATE (REVISED — W1 PHOTOSPHERE STABILITY ONLY; W4 BROADENING & 1.87" GALEX SOURCE)]** — See [`## Audit Status & Corrections (2026-12-13)`](#audit-status--corrections-2026-12-13) below. No prior data or scripts were deleted.

---

## Audit Status & Corrections (2026-12-13)

- **Stability claim corrected:** The `0.44%` stability over `9.4 yr` (`514` NEOWISE-R epochs) measures the **`W1` stellar photosphere**, NOT the mid-IR excess itself (which is detected only in single-epoch 2010 `W3/W4`).
- **Dyson Atlas (`Sahin Torlakcik`) SkyDex follow-up:** Point-source `W3` fits give `2.42-2.70 +/- 0.18 mJy` (`> 4 sigma` above best-fit `1.28 mJy` star, but `< 3 sigma` above brightest allowed `2.11 mJy` star), while `W4` favors a **broader profile (`Delta chi^2 = 15.6`)** with a local maximum `11.1"` away. Caution is required before inferring a `180 K` component.
- **Nearby UV source:** MAST GALEX lists a UV source **`1.87"` away** (`NUV = 19.82, FUV = 19.93`), and SPHEREx `3.3 um` PAH depth is not strongly constraining.
- **Independent centroid check:** Approximate circular-Gaussian fits relative to W1 give W3/W4 offsets `0.784"/3.548"`; the latter ranges from `3.039"` to `5.907"` across fit settings. This reinforces caution in interpreting the W4 measurement as emission from the star; it does not identify a particular contaminant.

See the [independent follow-up bundle](../paper/followups/2026-12-13_elg_ir/README.md).
