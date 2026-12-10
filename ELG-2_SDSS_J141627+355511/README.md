# Elghamry-2 (`ELG-2`) — `SDSS J141627.18+355511.0`

**Author:** Farouk Elghamry (`@pharaouk`)  
**Designation:** `Elghamry-2` (`ELG-2`) · `SDSS J141627.18+355511.0` · `DESI J214.1133+35.9196`  
**Coordinates (ICRS):** `RA = 214.11333°`, `Dec = +35.91965°`  
**Redshift:** `z = 0.06701` (`D_L ≈ 301 Mpc`, `log M* = 10.36`, `fracDeV = 0.966`, `C = 2.79`)

## Headline Verified Finding

**One of only two survivors across `36,252` SDSS DR18 passive elliptical galaxies (`0.0055%`)** combining a dead, emission-free old stellar population (`D_n4000 = 1.80`, `log sSFR = -12.04`) with a strong, steady `~46–52%` mid-infrared waste-heat excess (`W1-W2 = +0.266`, `W2-W3 = +2.850`, `W3 = 11.8σ`, `W4 = 4.0σ`). Deep `2,114 s` **DESI DR1 spectroscopy** proves deep Balmer absorption (`Hα = -9.6σ`, `Hβ = -8.0σ`), weak `Hδ` (ruling out a post-starburst E+A phase), and zero AGN/star-forming forbidden lines (`[O II]`, `[O III]`, `[N II]`, `[S II]`). Live `110`-channel **NASA SPHEREx DR1** confirms the absence of a `3.29 μm` starburst PAH feature, `NVSS = -0.53σ`, `GALEX NUV = 2.73σ`, and `22` visits of `NEOWISE-R` remain steady (`σ_W1 = 0.0194 mag`).

- **Primary astrophysical hypothesis:** Heavily buried / Compton-thick radio-quiet AGN torus or dust-enshrouded minor merger inside an otherwise quiescent elliptical.
- **Decisive follow-up test:** Hard X-ray (`Chandra`/`NuSTAR` `2–10 keV`) + `VLA` radio continuum + `JWST MIRI` mid-IR high-ionization lines (`[Ne V] 14.3/24.3 μm` vs. pure passive continuum).

## Verification Plate

![Elghamry-2 Verification Plate](figures/elg2_verification_plate.png)

## Reproduce Offline

```bash
python3 verify_elg2.py
```

Reads only the frozen public-archive files in `data/`, prints the full spectroscopic and photometric verification ledger, and regenerates `figures/elg2_verification_plate.png`.
