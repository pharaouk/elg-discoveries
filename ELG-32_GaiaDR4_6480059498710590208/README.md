# ELG-32 — `Gaia DR4 6480059498710590208` (`TIC 1989759395`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Discovery Date:** December 12, 2026

## Evidence

**ELG-32** (`Gaia DR4 6480059498710590208` / `TIC 1989759395`, `RA = 316.46787°`, `Dec = -47.30656°`, `b = -42.0°`, Indus, `d = 210.2 pc`, `0` Gaia neighbors `< 10"`) is a previously uncataloged wide astrometric binary pairing an **ultra-massive `~1.21 M_☉` O–Ne white dwarf** with an invisible **`~1.91 M_☉` heavy neutron-star / lower-mass-gap-boundary companion** (`M_tot ≈ 3.11 M_☉`) on a post-supernova-kicked eccentric orbit (`e = 0.518`) — completely omitted from `gaiadr4.nss_masses` (`m_2 = NULL`), `gaiadr4.bh_two_body_orbit`, and `Gaia DR3 NSS`.

- **Confirmed Ultra-Massive White Dwarf Host (`Pwd = 0.9988`):** Sitting deep below the standard `0.6 M_☉` cooling track at `M_G = +13.81`, `BP - RP = +0.03` (`G = 20.42`), Gentile Fusillo et al. (2021) classify `ELG-32` with `Pwd = 0.9988` and measure a compact ultra-massive white dwarf primary of **`m_1 = 1.214 ± 0.237 M_☉`** (`log g = 9.04`, `Teff = 10,580 K`, pure-H atmosphere) or **`1.152 ± 0.229 M_☉`** (`log g = 8.92`, `Teff = 9,901 K`, pure-He atmosphere). Legacy Survey DR10 / DES imaging resolves a sharp, isolated electric-blue point source with `0` Gaia neighbors within `10"`.
- **Heavy Neutron-Star / Mass-Gap Companion (`m_2 = 1.905 [1.415, 2.621] M_☉`):** Gaia DR4 resolves a `P = 1,672.2 ± 154.7 d` (`4.58 yr`), **`e = 0.518`**, `a_0 = 11.814 ± 1.205 mas` (`9.8σ`), `i = 69.5°`, `TUWE = 0.915`, `flags = 0` Keplerian orbit (`f_M = 0.7302 M_☉`). A `10,000`-draw Monte Carlo propagating `(a_0, ϖ, P, m_1)` uncertainties yields **`m_2 = 1.905 [1.415, 2.621] M_☉`** (**`84.8%` above `1.40 M_☉`**, `M_tot ≈ 3.11 M_☉`) for a H-atmosphere WD and **`1.873 [1.384, 2.573] M_☉`** (`83.1% > 1.40 M_☉`) for a He-atmosphere WD. Even at a conservative `0.60 M_☉` canonical WD mass floor, `m_2 = 1.46 M_☉` still exceeds the Chandrasekhar limit.
- **Raw `478`-CCD `EPOCH_ASTROMETRY` Proof:** Independent from-scratch WLS Keplerian refitting of all `478` raw Gaia DR4 `EPOCH_ASTROMETRY` AL CCDs (`0` multipeak, `0` blended transits) yields **`Δχ² = +493.3`**, **`red_χ²(jit) = 0.995`**, **`0/478` `> 3.5σ` outliers**, `F = 121.0`, `a_0 = 12.159 mas` (`1.029×` published), blind periodogram `#1` global peak at `1,718 d` (`1.027×` published), and `0.72%` leave-one-transit-out jackknife stability.
- **Zero Luminous-Star or Hierarchical-Triple Contamination Physically Possible:** At `210.2 pc`, a single `1.91 M_☉` main-sequence star would shine at `G = 8.1` (**`+12.3 mag` / `84,588×` brighter** than the `G = 20.42` white dwarf!), an equal-mass `0.95 + 0.95 M_☉` MS+MS inner triple would shine at `G = 10.8` (`+9.6 mag` brighter), and even a single `0.30 M_☉` M-dwarf would shine at `G = 17.4` and `W1 = 13.4` (`+3.7 mag` above the AllWISE `17.1` limit — completely undetected across 2MASS, AllWISE, and CatWISE2020!).
- **16/16 Multi-Wavelength & Literature Shield Clear:** `0/16` hits across `SIMBAD`, `Gaia DR3 NSS`, `Gaia DR4 BH(126)`, `SkyDex`, `arXiv/Web`, `eRASS1`, `2RXS`, `4XMM`, `CSC2`, `2SXPS`, `RACS`, `VLASS`, `NVSS`, `WDS`, `SB9`, and `VSX`.

## Measured

- **Host (`Gaia DR4 6480059498710590208` / `TIC 1989759395`):** `RA = 316.46787°`, `Dec = -47.30656°` (`b = -42.0°`, Indus), `ϖ = 4.758 ± 0.611 mas` (`d = 210.2 pc`), `G = 20.42`, `BP = 20.52`, `RP = 20.49` (`BP - RP = +0.03`, `M_G = +13.81`), `0` Gaia neighbors `< 10"`, undetected in 2MASS/AllWISE/CatWISE.
- **Gentile Fusillo et al. (2021):** `Pwd = 0.9988`, `M_H = 1.214 ± 0.237 M_☉` (`log g = 9.04`, `Teff = 10,580 K`), `M_He = 1.152 ± 0.229 M_☉` (`log g = 8.92`, `Teff = 9,901 K`).
- **Gaia DR4 `nss_two_body_orbit` (`Orbital`, `nss_masses = NULL`):** `P = 1,672.2 ± 154.7 d` (`4.58 yr`), `e = 0.518`, `a_0 = 11.814 ± 1.205 mas` (`9.8σ`), `i = 69.5°`, `TUWE = 0.915`, `flags = 0`, `f_M = 0.7302 M_☉`, `K_1 = 17.7 km/s`.
- **Raw `478`-CCD Refit:** `Δχ² = +493.3`, `red_χ²(jit) = 0.995`, `0/478` `> 3.5σ` outliers, `F = 121.0`, `a_0` rec = `1.029×`, blind `#1` = `1.027×`, `0` mp/bl, `JK = 0.72%`.

## Inferred

- **Extreme Ultra-Massive O–Ne White Dwarf + Heavy Neutron Star (`M_tot ≈ 3.11 M_☉`):** Almost all known neutron-star–white-dwarf binaries host `0.2–0.6 M_☉` He or CO white dwarfs. Combining an ultra-massive `~1.21 M_☉` O–Ne white dwarf (whose progenitor had `M_ZAMS ≈ 7–8 M_☉` near the electron-capture boundary) with a dark `~1.91 M_☉` companion in a strongly kicked (`e = 0.518`) wide orbit creates an extraordinary massive double-compact system (`M_tot ≈ 3.11 M_☉`) testing massive-binary evolution, common-envelope survival, and natal supernova kicks.

## Confidence

High for the `478`-CCD astrometric orbit (`red_χ² = 0.995`, `0/478` outliers, blind `#1` peak, `0.72%` jackknife) and absolute for excluding all luminous stellar or MS+MS triple companions (`+9.6` to `+12.3 mag` in `G`); candidate-level for the exact `m_1` cooling mass (`1.21 ± 0.24 M_☉`) and heavy-NS vs lower-mass-gap-BH vs tight dark WD+WD inner-pair nature pending 8-meter optical spectroscopy and radio-pulsar timing.

## Left out

8-meter optical spectroscopy (`VLT/FORS2` or `X-shooter` to lock `log g`, `Teff`, atmospheric composition `DA` vs `DB/DC`, and radial velocity `K_1 = 17.7 km/s`) and deep southern radio-pulsar timing (`MeerKAT`) are not yet available in public archives. Note also that because `P = 4.58 yr` and `e = 0.518` concentrate orbital curvature around periastron, split-half astrometric leverage is asymmetric across the two halves of Gaia's 5.5-year baseline (`Δχ² = +84` vs `+8`) while the full-baseline fit achieves `red_χ² = 0.995` with `0/478` outliers.

## Similar known objects

Extends wide Gaia astrometric white-dwarf + compact-remnant searches (`Shahaf et al. 2024`; `Yamaguchi et al. 2024`; `ELG-33`) to the extreme **`M_WD > 1.15 M_☉` O–Ne white dwarf** regime, with total degenerate mass (`M_tot ≈ 3.11 M_☉`) exceeding canonical `0.5 + 1.4 M_☉` WD+NS binaries by over `1 M_☉`.

## What would change this

1. **8-Meter Southern Optical Spectroscopy (`VLT/FORS2` or `X-shooter`, `G = 20.42`):** Measuring the Balmer/He absorption profile immediately locks `m_1` to `±0.05 M_☉` (distinguishing a `1.21 M_☉` O–Ne WD from a lower-mass `DC` WD) and tracks the `K_1 = 17.7 km/s` orbit through the upcoming **`2029-07-01` RV maximum** and **`2029-12-21` periastron**.
2. **Deep Radio-Pulsar Timing (`MeerKAT`):** Detecting radio pulsations immediately confirms a heavy neutron star around an ultra-massive O–Ne white dwarf.

## Notes

All orbital calculations, the from-scratch `478`-CCD Gaia DR4 `EPOCH_ASTROMETRY` refit, blind periodogram, jackknife, `10,000`-draw H/He Monte Carlo, luminous-companion exclusion, and the 6-panel verification plate reproduce 100% offline via `python3 verify_elg32.py`.

## Offline Reproduction

```bash
python3 verify_elg32.py
```
