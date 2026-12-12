# ELG-29 — `Gaia DR4 5486406346493956096`

**Author:** Farouk Elghamry (`@pharaouk`)  
**Discovery Date:** December 12, 2026


## Evidence

**ELG-29** (`Gaia DR4 5486406346493956096`, `TIC 340138617`, `RA = 113.31938°`, `Dec = -56.91704°`, `b = -17.1°`, Carina, `d = 777.9 pc`) is an isolated (`0` Gaia neighbors `< 7.23"`) nearby cool K-dwarf (`G = 16.57`, `M_G0 = +6.28`, `m_1 = 0.708 M_☉`) completing **`25.1` full orbital cycles** over Gaia DR4 in a **razor-tight, nearly circular `P = 79.93 ± 0.14 d` (`e = 0.016`)** orbit (`TUWE = 0.885`, `gof = +0.25`, `flags = 0`, `fluxratio_upper = 0.0`) around an optically and multi-wavelength dark **`m_2 = 2.061 [1.758, 2.41] M_☉` (`q = 2.91`, `f_M = 1.308 M_☉`) companion sitting right on the neutron-star TOV maximum-mass / lower-mass-gap floor**.

- **Raw `637`-CCD `EPOCH_ASTROMETRY` Proof:** Direct from-scratch refitting of all `637` raw Gaia DR4 AL CCD centroids (`0/80` multipeak, `0/80` blended) drops `χ²` by **`Δχ² = +266.5` (`F = 73.7`, `red_χ² = 0.904`)**, recovers `a_0 = 0.4981 mas` vs published `0.5105 mas`, recovers **`P = 79.9 d` as the #1 global blind periodogram peak** over `20–300 d`, holds `1.13%` jackknife stability, and persists with nearly identical strength in both independent 2.6-year halves (`Half 1 = +108.8`, `Half 2 = +124.2`).
- **Crushing Double Luminous-Companion Kill-Test (`M_G0 = +6.28`):** Even at the strict 16th-percentile lower mass (`m_2,lo = 1.758 M_☉`), a single MS companion would brighten the system by **`+4.79 mag` (`82.4×` total flux)**, and an equal-mass `0.88 + 0.88 M_☉` MS+MS inner triple would brighten it by **`+2.25 mag` (`7.97×` flux)** while collapsing the astrometric photocenter by **`77.3%`** — both decisively obliterated prior to spectroscopy.
- **Bare K-Dwarf IR SED & `22/22` Shield Clear:** `2MASS J07331665-5655014` (`J = 14.552, K = 13.720`) and `AllWISE J073316.65-565501.2` (`W1 = 13.719, W2 = 13.729`, `W1 - W2 = -0.010`) track a bare K-dwarf photosphere with `0` detections across `eRASS1`, `2RXS`, `4XMM`, `CSC2`, `RACS`, `VLASS`, `NVSS`, `GALEX`, `Gaia DR4 BH (126)`, `Gaia DR3 NSS`, `SIMBAD`, `OpenAlex`, `Zenodo`, `arXiv`, `Web`, and live `SkyDex`.

## Measured

- **Gaia DR4 (`5486406346493956096`):** `RA = 113.31938°`, `Dec = -56.91704°`, `ϖ = 1.2855 ± 0.0394 mas` (`32.6σ`, `d = 777.9 pc`), `G = 16.573`, `BP - RP = 1.627`, `M_G0 = +6.28`, `Teff = 4,734 K`, `m_1 = 0.708 M_☉`, closest Gaia neighbor `7.23"` (`G = 20.98`).
- **Gaia DR4 Orbit & Masses:** `P = 79.927 ± 0.117 d`, `e = 0.016`, `a_0 = 0.5105 ± 0.0396 mas` (`12.9σ`), `TUWE = 0.885`, `gof = +0.25`, `jitter = 0.033 mas`, `flags = 0`; `m_2 = 2.061 [1.758, 2.406] M_☉`, `q = 2.91`, `f_M = 1.308 M_☉`, `fluxratio_upper = 0.0`, `K_1 = 38.1 km/s`.
- **Raw `637`-CCD Refit:** `Δχ² = +266.5` (`F = 73.7`, `red_χ² = 0.904`), #1 blind peak `79.9 d`, `0/80` mp/bl, `JK = 1.13%`, `H1 = +108.8`, `H2 = +124.2`.

## Inferred

- **Circular Short-Period TOV-Limit Neutron Star / Mass-Gap Floor:** Combining `m_2 = 2.06 [1.76, 2.41] M_☉` with an ultra-circular (`e = 0.016`) `79.9 d` orbit around an unevolved `0.71 M_☉` K-dwarf makes `ELG-29` an exceptional benchmark for both the neutron-star equation-of-state maximum mass (`M_TOV ≈ 2.1–2.2 M_☉`) and low-kick / post-common-envelope circularization physics (paralleling `ELG-27` at `89.6 d, 2.57 M_☉` and `ELG-6` at `67.4 d, 1.94 M_☉`).

## Confidence

High for the `79.93 d` circular orbit (`25.1` Gaia DR4 cycles, raw `637`-CCD `red_χ² = 0.904`, #1 blind peak, balanced split-half persistence) and for ruling out both single-MS (`82×`) and MS+MS triple (`8×` + `77%` collapse) stellar companions; candidate-level between a maximal-mass (`~2.06 M_☉`) neutron star, a low-mass black hole (`> 2.2 M_☉`), or a tight dark double-WD/DNS pair pending two-epoch radial-velocity confirmation.

## Left out

High-resolution southern optical spectroscopy (`VLT/UVES`, `Magellan/MIKE`, `SALT`) and deep southern radio-pulsar timing (`MeerKAT`) are not yet available in public archives.

## Similar known objects

Sits directly at the upper mass edge of Gaia's astrometric neutron-star binaries (`Gaia NS1–NS21`, El-Badry et al. 2024, max `~1.9 M_☉`) and bridges directly to the `2.57 M_☉` lower-mass-gap black hole candidate `ELG-27` (`P = 89.6 d`), with a significantly fainter K-dwarf primary (`M_G0 = +6.28`) that eliminates stellar triple contamination by `> 2.2 mag`.

## What would change this

1. **Two-Epoch Southern Spectroscopy (`VLT/UVES` / `Magellan/MIKE`):** Just two `20`-minute exposures spaced by **`40.0 d`** (`2027-02-11` and `2027-03-23`) sample the full **`~76 km/s` peak-to-peak radial-velocity swing** (`K_1 = 38.1 km/s`) and lock `m_2` dynamically; a flat RV curve (`ΔRV < 5 km/s`) would falsify the companion.
2. **Radio-Pulsar Timing (`MeerKAT`):** A pulsed detection directly proves a recycled heavy neutron star right near the TOV limit.

## Notes

All orbital mechanics, the raw `637`-CCD Gaia DR4 `EPOCH_ASTROMETRY` refit, blind `1,000`-period scan, jackknife, split-half check, double MS/triple kill-test, and the 6-panel verification plate reproduce 100% offline via `python3 findings/code/elg-29-j073317/verify_elg29.py`.

## Offline Reproduction

```bash
python3 verify_elg29.py
```
