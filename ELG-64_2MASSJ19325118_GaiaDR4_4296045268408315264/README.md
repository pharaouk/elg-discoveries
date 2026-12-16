# `ELG-64` — `2MASS J19325118+0817564` (`Gaia DR4 4296045268408315264` / `TIC 27713430`)

**Class:** ≥157-Day Strictly Achromatic Super-Eclipse of a Bare, Mature `2.4-Gyr` F5V Main-Sequence Star (`VVV-WIT-08` Main-Sequence Analog)  
**Coordinates (ICRS, J2017.5):** `RA = 293.21329175°`, `Dec = +8.29900461°` (`l = 45.081°`, `b = -5.305°`, Aquila)  
**Discovery Date:** 2026-12-16  
**SkyDex ID:** `elg-64-j193251`

---

## Headline Verified Summary

- **Sole main-sequence survivor across Gaia DR4:** Sweeping all 2 billion Gaia DR4 stars for thermodynamically eclipsing-binary-impossible (`ΔG > 0.7526 mag`) and long-duration achromatic blackouts (`G ≤ 17.5`, `trimmed_range ≥ 0.35`, `MAD ≤ 0.015`, `Abbe ≤ 0.35`, `ΔBP/ΔRP ∈ [0.75, 1.32]`, `ϖ/σ_ϖ ≥ 7`, `RUWE ≤ 1.35`, non-short-EB) isolates **`ELG-64` (`1 of 1`)** across the entire sky.
- **Two-tiered asymmetric `≥ 156.7-day` super-eclipse (`2014.72–2015.15`, `18` clean Gaia DR4 transits):**
  - **Outer gray shelf (`≥ 34.5 d`):** `+0.1471 ± 0.0031 mag` (`2014-09-21`) → `+0.2078 ± 0.0025 mag` (`2014-10-26`, slope `+0.00171 mag/d`).
  - **Steep opaque core plunge:** Steady `+0.055–0.064 mag/day` across Dec 4 (`+0.728 → +0.770 mag`), the 8-day gap, and Dec 12 (**`≥ +1.2131 ± 0.0048 mag` [`≥ 67.3%` blocked]**, `+0.461 mag` beyond the detached equal-color MS+MS EB limit) still descending into a 73-day Gaia scan gap; egress `+0.066 mag` on `2015-02-24` (`Day +156.5`), full recovery by `2015-03-12`.
- **Strict achromaticity (`55.6σ` from fine dust):** Across all `17` simultaneous eclipse transits: `d(BP − RP)/dG = +0.0142 ± 0.0084` (free-intercept `+0.0089 ± 0.0159`; bootstrap 95% CI `[-0.0060, +0.0356]`; deep 11 transits `+0.0135 ± 0.0102`) and `ΔBP/ΔRP = 1.0139 ± 0.0085` — ruling out ISM/fine Mie dust (`+0.48` / `1.85`) at **`55.6σ`** (`98.5σ` in `ΔBP/ΔRP`) and `1 μm` silicate dust (`+0.25`) at **`28.2σ`**.
- **Bare, mature, isolated `2.41 Gyr` F5V host:** `T_eff = 6,525 K`, `log g = 4.016`, `M_* = 1.40 M_☉`, `R_* = 1.94 R_☉`, `d_gspphot = 2,715 pc` (bias-corrected `2,735 pc`, `z = -251 pc`). `2MASS K_s = 14.057 ± 0.069` matches `GSP-Phot` (`14.062`) to `0.005 mag`; `(H − K_s)_0 = -0.024 ± 0.084`; `AllWISE W1 − W2 = -0.002 ± 0.081` (`W3 > 12.61` non-detection, noting the `5.84″` NE `G = 14.91, W1 = 12.468` neighbor wing); `EW(Hα) = +0.38 ± 0.23 nm`; `0` Hunt & Reffert (2023) open-cluster hits; `0/79` multipeak/blended transits; `AllSource SEA = 1` component; `RUWE = 1.066`; `0` prior-art hits across `Zenodo 24912343`, OpenAlex, SIMBAD, VSX, and SkyDex.
- **15.35-year flat baseline (`2,190` epochs):** `80` PS1 DR2 (`2009.47–2013.80`), `53` post-eclipse Gaia DR4 (`2015.19–2020.00`, `MAD = 0.0027 mag`), and `2,057` ZTF DR23 (`2018.24–2024.82`, `MAD = 0.014 mag`, `0` dips) exclude **`99.84%`** of periods `P < 10.1 yr` (`a ≳ 5.3 AU`), implying an opaque AU-scale occulter **`D_occ ≳ 1.0–1.4 AU`**.

## Offline Verification

```bash
python3 -I verify_elg64.py
```

Reads frozen `data_bundle.json` (`63 KB`) and regenerates `results.json` using pure NumPy. Pass `--make-plate` to regenerate `figures/figure.webp` and `figures/cutout.webp`.
