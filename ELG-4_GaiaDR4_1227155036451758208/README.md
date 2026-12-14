# ELG-4 — `Gaia DR4 1227155036451758208`

> **[CANDIDATE (EXCESS REPRODUCED — WARM DUST CANDIDATE; PRIOR OPTICAL VARIABLE CHEN+2020; PRIOR W3 EXCESS MIZUKI+2024)]** — See [`## Audit Status & Corrections (2026-12-13)`](#audit-status--corrections-2026-12-13) below. No prior data or scripts were deleted.

---

## Audit Status & Corrections (2026-12-13)

- **Mid-IR excess independently reproduced:** External audits reproduced `T ~ 195 K`, `f_IR ~ 1.80%`, and a centered `W4` centroid (`0.22"` from the star); **Ricardo Pinho (`@rpinho`, `technosignature-claims-scorecard-2026`, SkyDex follow-up, 2026-12-13)** rates `ELG-4` **`UNEXPLAINED by contamination` (Group E1, on-star `χ = 36`, no `W3` neighbor within `7″`)**. A warm circumstellar debris disk is the leading natural interpretation.
- **Prior optical variable catalog:** Previously cataloged as an optical variable star (`ZTFJ141635.63+135934.8`, `P ~ 1.00 d`) in **Chen et al. (2020, ApJS 249, 18)**.
- **SPHEREx PAH caveat:** Expected `3.3 um` PAH flux at SPHEREx depth is only `~1.6 sigma`, so PAH non-detection alone does not rule out dusty origins.
- **Prior mid-IR catalog (novelty correction):** [Mizuki et al. (2024, AJ 167, 275)](https://arxiv.org/abs/2404.03907), [VizieR J/AJ/167/275](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/AJ/167/275), record 622, has the exact Gaia EDR3 ID `1227155036451758208`, `DebrisW3=1`, `DebrisW4=0`, `FW3=8.454 ± 0.187 mJy`, and `FmodW3=3.004 ± 0.124 mJy`. The W3 observed/model ratio is 2.814; it ranks seventh among the 373 W3-flagged sources in a derived ranking. ELG-4 is a recovery and extension of the known W3 excess, rather than its first report. W4's zero flag does not mean zero W4 flux.
- **Chromatic optical variability:** Quality cuts leave 551 g and 753 r observations. Nearest-time pairs within 0.2 d, binned by integer MJD, yield 288 nights with `Δg/Δr = 1.217` (OLS; Theil–Sen 1.215). Tighter pairing windows and dominant-object-ID-only tests retain slopes above 1.19. Dimming is greater in blue; wavelength-dependent extinction or stellar activity remain natural explanations. The color result is not compelling evidence for an opaque screen.
- **Thermal interpretation of the correlation:** Red optical magnitudes correlate with W1/W2 at `r=0.791/0.719` across 13 matched visits (±30 d). A fixed 183 K blackbody normalized even to the entire 2010 W4 detection predicts only `0.00414 mJy` in W2, versus a later peak-to-peak W2 span of `1.125 mJy` (272× larger). This correlation does not establish changing cool-component emission; later W3/W4 measurements are unavailable. Temperature or extra components could change.
- **Centroid cross-check:** Circular-Gaussian fits to unWISE cutouts yield W3/W4 offsets of `0.166"/0.377"` relative to fitted W1, stable over the tested widths, sky models and apertures (ranges `0.164–0.186"/0.318–0.525"`). This supports high-resolution follow-up but is not a W3/W4 co-motion measurement and cannot exclude sub-beam blends.

The [independent follow-up bundle](../paper/followups/2026-12-13_elg_ir/README.md) includes the exact prior catalog record, derived ranking, quality-filtered optical checks, archive queries and scripts.
