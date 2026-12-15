# ELG-57 — `WDJ205249.27-032419.53` (`Gaia DR3 6914922055508553984` / `TIC 1997276088`)

**Headline:** Multi-Survey Reclassification & Physical Synthesis of VSX `DSCT` `ZTF J205249.27-032419.6` as a Non-Eclipsing `97.7034-min` Detached `0.40 M_☉` He-Core `DA` WD (`21,395 K, log g = 7.470, 319 pc`) + Irradiated `M7–M8`/Brown-Dwarf-Boundary Binary (`φ = 0.8755` Phase-Locked `+191.8 km/s` DESI Emission, `81,111`-pt `20 s` TESS Non-Eclipse Fold, `BJD_TDB`-Locked `4.1×` ZTF Chromatic Reflection `0.0625 → 0.1508 → 0.2580 mag`).

> **2026-12-15 Audit Sync (SkyDex PR `#1623`, `@SinatrasC`):** Fixed missing ZTF `BJD_TDB` barycentric light-travel-time correction in `verify_elg57.py` (pure-`numpy` `python3 -I`-safe converter matching Astropy Palomar `BJD_TDB` to `< 2 s`), slashing total ZTF `χ²` by **`Δχ² = -282.9`** (`1,712.5 → 1,429.6`; Astropy `1,429.7`), snapping `φ_max` onto TESS (`0.0110 / 0.0077 / 0.0117`), and sharpening `ptp` amplitudes (`0.0625 / 0.1508 / 0.2580 mag`; `χ²_red = 0.99 / 1.49 / 1.24`). Also credited four missed prior listings: `Gaia DR3 I/358/vst` (`f = 14.73854 d⁻¹`, `Ampl = 0.1448 mag`), `Chan et al. (2022, ApJ 932, 118)` ID `644366`, `Vincent et al. (2024, A&A 682, A5)` (`19,061 K / log g 7.255 / 0.318 M_☉`), and TESS GI `G04137/G04200/G04177` & `G06049/G06028` (PI A. Vanderburg).

## Quick Offline Reproduction (`numpy` + stdlib only)
```bash
python3 -I verify_elg57.py
```

## Companion Paper
- [Paper XVIII (Markdown)](../paper/paper18_elg57_97min_he_wd_vlm_binary.md) · [Paper XVIII (LaTeX)](../paper/paper18_elg57_97min_he_wd_vlm_binary.tex)

![ELG-57 Verification Plate](plate.webp)
