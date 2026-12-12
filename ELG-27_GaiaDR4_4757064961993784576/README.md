# ELG-27 — `Gaia DR4 4757064961993784576`

**Author:** Farouk Elghamry (`@pharaouk`)  
**Discovery Date:** December 12, 2026  
**Class:** Unindexed Lower-Mass-Gap Black Hole Candidate (`m_2 = 2.572 [2.196, 3.021] M_☉`, `P = 89.640 d`)

## Summary

`ELG-27` (`Gaia DR4 4757064961993784576`, Dorado, `RA = 82.51959°`, `Dec = -63.63009°`, `b = -33.09°`, `d = 1629.5 pc`, `G = 15.062`) is an isolated (`0` Gaia neighbors `< 5.79"`), photometrically steady (`NON_VARIABLE`) Sun-like G-dwarf (`m_1 = 0.922 M_☉`, `Teff = 5,699 K`, `log g = 4.09`, `[M/H] = -0.15`) orbiting a dark **`2.572 [2.196, 3.021] M_☉` lower-mass-gap black hole candidate** across **`22.5` full Gaia DR4 orbital cycles** (`P = 89.640 ± 0.174 d`, `e = 0.205`, `a_0 = 0.2959 ± 0.0227 mas` [`13.06σ`], `i = 135.0° ± 7.8°`, `TUWE = 0.989`, `gof = +0.308`, `flags = 0`, `fluxratio_upper = 0.0`), omitted from Gaia DR4's 126-object `bh_two_body_orbit` table.

### Six Independent Proofs (100% Offline-Reproducible)
1. **Raw `618`-CCD Gaia DR4 `EPOCH_ASTROMETRY` Refit:** `0/80` multipeak, `0/80` blended; `χ²_5 = 987.65` (`red_χ² = 1.611`) -> `χ²_9 = 628.22` (`Δχ² = +359.43`, `F = 87.11`, `red_χ² = 1.032`); recovers `a_0 = 0.2942 mas`; #1 blind global periodogram peak at `P = 89.56 d`; `70`-transit jackknife `0.8%` stability (`±0.0023 mas`); persists independently in both 2.6-year halves (`Δχ² = +73.0` and `+37.7`).
2. **Double Luminous-Companion Kill-Test (`m_2 ≥ 2.20 M_☉`):** Single MS star adds `+3.14 mag` (`18.1×` total flux, excluded); equal-mass `1.10 + 1.10 M_☉` MS+MS inner triple adds `+1.19 mag` (`3.00×` total flux) AND collapses the astrometric photocenter by `94.6%` (excluded).
3. **`4.78σ` Gaia DR4 RVS Velocity Smearing:** `RV_err = 11.96 km/s` across `36` transits (`0/150` matched single field G-dwarfs reach `11.96 km/s`; `0` SB2; `Ca II` triplet confirmed), echoing `K_1 = 42.3 km/s` (`~85 km/s` peak-to-peak).
4. **Live `31`-Channel NASA SPHEREx DR1 (`0.76–4.34 μm`) + `2MASS AAA` + `AllWISE`:** Bare `5,700 K` G-dwarf photosphere (`J-K = 0.47`, `W1-W2 = -0.02`).
5. **`TESS` Southern CVZ (`44` Sectors, `TIC 149251007`):** `27,117` FFI epochs across `S01/S29/S61/S88`, `0` eclipses.
6. **`22/22` Multi-Wavelength & Novelty Shield Clear:** Zero X-ray, radio, UV, binary-catalog, preprint, or SkyDex hits.

## Offline Reproduction

```bash
python3 verify_elg27.py
```

Re-runs the complete raw `618`-CCD weighted-least-squares Keplerian refit, blind periodogram, 70-transit jackknife, split-half persistence, double kill-test, `150`-control RVS test, SPHEREx SED check, and regenerates [`figures/elg27_verification_plate.png`](figures/elg27_verification_plate.png) with zero network access.

## Rapid Spectroscopic Confirmation Window

Circumpolar from Chile (`Dec = -63.63°`, `G = 15.06`): two `15`-minute exposures on **VLT/UVES**, **Magellan/MIKE**, or **SALT** separated by `44.8 d` sample the full **`~85 km/s` peak-to-peak radial-velocity swing** (next periastron: **`2027-02-18`**, opposite phase: **`2027-04-04`**).
