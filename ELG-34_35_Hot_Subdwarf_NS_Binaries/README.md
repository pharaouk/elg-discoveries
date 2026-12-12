# ELG-34 & ELG-35 — Two Gaia DR4 `nss_masses = NULL` Hot Subdwarfs (`sdB/sdO`) Orbiting `1.51–1.63 M_☉` Neutron Stars

**Author:** Farouk Elghamry (`@pharaouk`)  
**Discovery Date:** December 12, 2026

## Evidence

This homogeneous batch (`batch_count: 2`) presents two previously uncataloged wide (`P ≈ 3.3 yr`), low-eccentricity (`e = 0.035–0.105`) Gaia DR4 astrometric binaries hosting **stripped-core hot subdwarf (`sdB/sdO`) primaries** orbiting **dark, Chandrasekhar-exceeding (`1.51–1.63 M_☉`) neutron-star candidates** — both completely invisible to standard `gaiadr4.nss_masses` searches (`m_2 = NULL`), absent from `gaiadr4.bh_two_body_orbit` and `Gaia DR3 NSS`, and verified from scratch on raw Gaia DR4 `EPOCH_ASTROMETRY` AL CCDs plus optical-to-mid-IR Rayleigh-Jeans SEDs:

1. **`ELG-34` (`Gaia DR4 4128534564505282816` / `TIC 1288681646`, Ophiuchus, `RA = 257.31932°`, `Dec = -19.43352°`, `b = +12.1°`, `d = 967.7 pc`, `G = 14.83`, nearest Gaia neighbor `9.38"`):** A bright, isolated hot subdwarf (`M_G0 = +4.19`, dereddened `(BP - RP)_0 ≈ -0.29` with `A_G = 0.71`) executing a **`59.6σ`**, `P = 1,192.9 d` (`3.27 yr`), `e = 0.035`, `a_0 = 2.181 mas`, `TUWE = 0.880`, `flags = 0` orbit (`f_M = 0.881 M_☉`, `K_1 = 16.4 km/s`). For a canonical `0.47 ± 0.05 M_☉` `sdB` primary, `10,000`-draw Monte Carlo yields **`m_2 = 1.511 [1.404, 1.623] M_☉`** (**`85.0% > 1.40 M_☉`**). Raw `442`-CCD `EPOCH_ASTROMETRY` refitting gives **`Δχ² = +13,080.6`**, `red_χ²(jit, 3.5σ-clipped) = 0.936` (`1.537` unclipped with `2/442` outliers), `F = 2,015.6`, blind `#1` = `1,188.1 d` (`0.996×`), split-half `+1,152 / +4,738`, `JK = 0.35%`, `0` multipeak/blended. Thirteen-band photometry (`PS1 g=14.81 -> y=15.36`, `2MASS J=14.89, K_s=15.22`, `AllWISE W1=15.07, W2=15.64`, **`G - W1 = -0.24`**) falls monotonically as a bare Rayleigh-Jeans photosphere, excluding a single `1.51 M_☉` MS star by **`+3.55 mag` (`26.3×`)** and an equal-mass MS+MS inner triple by **`+2.13 mag` (`7.1×`)** in `K`-band.
2. **`ELG-35` (`Gaia DR4 5342704677904582912` / `TIC 930320976`, Centaurus, `RA = 173.11278°`, `Dec = -57.65021°`, `b = +3.6°`, `d = 2,038.7 pc`, `G = 16.55`, `BP - RP = +0.01`):** A hot subdwarf (`M_G = +5.01`) executing a **`26.5σ`**, `P = 1,207.4 d` (`3.31 yr`), `e = 0.105`, `a_0 = 1.082 mas`, `TUWE = 1.010`, `flags = 0` orbit (`f_M = 0.983 M_☉`, `K_1 = 8.1 km/s`), yielding **`m_2 = 1.625 [1.370, 1.945] M_☉`** (**`80.6% > 1.40 M_☉`**). Raw `879`-CCD refitting gives **`Δχ² = +1,997.9`**, `red_χ²(jit, clipped) = 1.002` (`1.059` unclipped, `1/879` outlier), `F = 455.5`, blind `#1` = `1,208.9 d` (`1.001×`), split-half `+578 / +370`, `JK = 0.49%`, `0` blended (`1` multipeak). Live `17`-channel **`NASA SPHEREx DR1` (`0.74–4.8 μm`)** falls smoothly from `2.36 mJy` to `0.30 mJy` (ruling out any luminous MS/giant companion), while `DECaPS DR2` resolves a faint red field star `~1.8"` SW that enters the `4"` 2MASS/SPHEREx beam (explaining `2MASS K_s = 15.75` yet still cleanly excluded from Gaia's `0.1"` astrometric window); even at observed `K_s = 15.75`, a single `1.63 M_☉` MS star adds **`+2.74 mag` (`12.5×`)** and an MS+MS inner triple adds **`+1.44 mag` (`3.8×`)** in `K`-band.

Both systems clear **`0 / 16` archives** (`SIMBAD`, `Gaia DR3 NSS`, `Gaia DR4 BH(126)`, `SkyDex`, `arXiv/Web`, `eRASS1`, `2RXS`, `4XMM`, `CSC2`, `2SXPS`, `RACS`, `VLASS`, `NVSS`, `WDS`, `SB9`, `VSX`).

## Measured

- **`ELG-34` (`4128534564505282816` / `TIC 1288681646`):** `RA = 257.31932°`, `Dec = -19.43352°`, `ϖ = 1.0334 mas` (`d = 967.7 pc`), `G = 14.83`, `BP - RP = +0.07`, `P = 1,192.9 d`, `e = 0.035`, `a_0 = 2.181 mas` (`59.6σ`), `TUWE = 0.880`, `f_M = 0.881 M_☉`, `m_2 = 1.511 [1.404, 1.623] M_☉`, raw `442` CCDs `Δχ² = +13,080.6`, `red_χ²(clip) = 0.936`, `PS1 g=14.81 -> y=15.36`, `2MASS K_s=15.22`, `AllWISE W1=15.07, W2=15.64`.
- **`ELG-35` (`5342704677904582912` / `TIC 930320976`):** `RA = 173.11278°`, `Dec = -57.65021°`, `ϖ = 0.4905 mas` (`d = 2,038.7 pc`), `G = 16.55`, `BP - RP = +0.01`, `P = 1,207.4 d`, `e = 0.105`, `a_0 = 1.082 mas` (`26.5σ`), `TUWE = 1.010`, `f_M = 0.983 M_☉`, `m_2 = 1.625 [1.370, 1.945] M_☉`, raw `879` CCDs `Δχ² = +1,997.9`, `red_χ²(clip) = 1.002`, `2MASS J=16.40, K_s=15.75`, live `17`-ch `SPHEREx DR1` (`2.36 -> 0.30 mJy`).

## Inferred

- **Emerging Population of Wide `sdB/sdO` + Neutron Star Binaries:** Together with `ELG-28` (`EC 21292-5934`, `P = 1,339 d`, `e = 0.110`, `m_2 ≥ 1.43 M_☉`), `ELG-34` (`P = 1,193 d`, `e = 0.035`, `1.51 M_☉`) and `ELG-35` (`P = 1,207 d`, `e = 0.105`, `1.63 M_☉`) reveal a tight cluster of **`P ≈ 1,200–1,340 d`, low-eccentricity (`e = 0.035–0.110`), IR-dark `1.43–1.63 M_☉` neutron-star companions around stripped hot subdwarfs** — the exact stable Roche-lobe-overflow stripping channel missed by `gaiadr4.nss_masses`.

## Confidence

Very high for both raw-CCD astrometric orbits (`59.6σ` and `26.5σ`, `#1` blind peaks at `1.00×`, strong split-half persistence, `0.35%` & `0.49%` jackknives) and strong for ruling out luminous single-MS and MS+MS triple companions (`26×/7.1×` and `12.5×/3.8×` in `K`-band); candidate-level for spectroscopic confirmation of `sdB/sdO` primary masses (`0.47 ± 0.05 M_☉`) and distinguishing single neutron stars from tight dark WD+WD inner pairs.

## Left out

Classification optical spectroscopy confirming `sdB/sdO` `Teff`/`log g` and radial-velocity curves (`K_1 = 16.4` and `8.1 km/s`), high-resolution AO imaging of `ELG-35`'s `~1.8"` SW field neighbor, and radio-pulsar timing (`GBT`/`MeerKAT`) are not yet available in public archives.

## Similar known objects

Directly expands `ELG-28` (`EC 21292-5934`) into a coherent trio of wide (`~3.3–3.7 yr`), low-eccentricity hot-subdwarf + dark-Chandrasekhar-companion binaries missed by `gaiadr4.nss_masses`, complementing wide main-sequence `Gaia NS1–NS21` binaries (El-Badry et al. 2024).

## What would change this

1. **Optical Classification & Multi-Epoch RV Spectroscopy (`VLT/UVES`, `Magellan/MIKE`, `SALT`, `Keck`):** Confirms `sdB/sdO` atmospheric parameters (`log g ≈ 5.5–6.0`, `Teff ≈ 25,000–35,000 K`) and tracks `K_1 = 16.4 km/s` (`ELG-34`, periastron `2027-05-04`) and `8.1 km/s` (`ELG-35`, RV max `2027-01-10`, periastron `2027-07-16`).
2. **Deep Radio-Pulsar Timing (`GBT`/`MeerKAT`):** Detecting a recycled radio pulsar directly confirms stable-RLOF `sdB + NS` formation.

## Notes

Both raw-CCD refits (`442` and `879` CCDs), clipped/unclipped residual checks, blind periodograms, split-halves, jackknives, `10,000`-draw `m_2` posteriors, 13-band / `SPHEREx DR1` SEDs, and the 6-panel batch plate reproduce 100% offline via `python3 verify_elg34_35.py`.

## Offline Reproduction

```bash
python3 verify_elg34_35.py
```
