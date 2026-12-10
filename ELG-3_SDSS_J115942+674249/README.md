# Elghamry-3 (`ELG-3`) — `SDSS J115942.61+674249.7`

**Author:** Farouk Elghamry (`@pharaouk`)  
**Designation:** `Elghamry-3` (`ELG-3`) · `SDSS J115942.61+674249.7` · `WISEA J115942.61+674249.7`  
**Coordinates (ICRS):** `RA = 179.92737°`, `Dec = +67.71381°`  
**Redshift:** `z = 0.11456` (`D_L ≈ 533 Mpc`, `log M* = 11.05` / `1.1 × 10¹¹ M_☉`, `fracDeV = 1.00`, `C = 3.02`)

## Headline Verified Finding

**Second of only two survivors across `36,252` SDSS DR18 passive elliptical galaxies (`0.0055%`)**: an ultra-quiescent `1.1 × 10¹¹ M_☉` giant de Vaucouleurs elliptical (`D_n4000 = 1.98`, `log sSFR = -12.37`, `Hα EW = -0.81 Å` pure absorption) emitting a strong, steady `~30%` mid-infrared excess (`W1-W2 = +0.188`, `W2-W3 = +2.393`, `W3 = 15.2σ`, `W4 = 6.6σ` catalog / `8.7σ` image photometry). Radio-quiet (`NVSS = 1.08σ`), steady over `9.95 yr` (`488` `NEOWISE-R` epochs, `σ_W1 = 0.0093 mag`), and confirmed flat with no starburst PAH peak in live `116`-channel **NASA SPHEREx DR1 (`0.75–5.01 μm`)**.

- **Primary astrophysical hypothesis:** Heavily obscured radio-quiet AGN torus or residual cool/warm interstellar dust in a giant passive elliptical.
- **Decisive follow-up test:** `Chandra` X-ray imaging (`0.5–8 keV`), `VLA` `3–6 GHz` continuum, and `JWST MIRI` spectroscopy (`[Ne V]`, `9.7 μm` silicate absorption, and `11.3 μm` PAH diagnostics).

## Verification Plate

![Elghamry-3 Verification Plate](figures/elg3_verification_plate.png)

## Reproduce Offline

```bash
python3 verify_elg3.py
```

Reads only the frozen public-archive files in `data/`, prints the full spectroscopic and photometric verification ledger, and regenerates `figures/elg3_verification_plate.png`.
