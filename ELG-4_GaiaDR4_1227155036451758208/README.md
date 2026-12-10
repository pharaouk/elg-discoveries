# Elghamry-4 (`ELG-4`) — `Gaia DR4 1227155036451758208`

**Author:** Farouk Elghamry (`@pharaouk`)  
**Designation:** `Elghamry-4` (`ELG-4`) · `Gaia DR4 1227155036451758208` · `WISEA J141635.61+135935.0` · `ZTF18abdinfj`  
**Coordinates (ICRS, J2016.0):** `RA = 214.148460°`, `Dec = +13.993006°` (`l = 3.71°`, `b = +66.19°`)  
**Distance:** `105.86 ± 0.11 pc` (`ϖ = 9.446 ± 0.010 mas`, `RUWE = 0.981`)

## Headline Verified Finding

A nearby (`105.9 pc`), astrometrically clean (`RUWE = 0.981`) late-K/early-M dwarf (`Teff ≈ 4,190 K`, `G = 13.41`) hosting a high-significance `183 K` mid-infrared excess (`f_IR = 1.76%`, `W3 = 44.9σ`, `W4 = 17.8σ`) with an extremely low background-galaxy alignment probability (`P_chance = 1 in 10.37M` within `0.5"`, zero background galaxies in `DECam DR10` and `Pan-STARRS1`) and `NEOWISE-R` co-moving factor `κ = 0.921`. Live `115`-channel **NASA SPHEREx DR1** follows a clean stellar photosphere below `5 μm` (ruling out hot dust), while `1,470` ZTF epochs (`ZTF18abdinfj`) trace a slow `~35%` multi-year optical modulation correlated (`r = +0.81`) with `NEOWISE-R` (`TESS` remains `0.30%` flat with zero flares).

- **Primary astrophysical hypothesis:** Massive cold-to-warm (`~183 K`) outer-belt debris disk or dusty binary/circumstellar occulting structure around a nearby K/M dwarf with long-term magnetic or circumstellar optical modulation.
- **Decisive follow-up test:** `ALMA` Band 6/7 sub-mm continuum (spatial resolution of cold dust vs. point-source emission) and `JWST MIRI` `5–28 μm` spectroscopy.

## Verification Plate

![Elghamry-4 Verification Plate](figures/elg4_verification_plate.png)

## Reproduce Offline

```bash
python3 verify_elg4.py
```

Reads only the frozen public-archive files in `data/`, prints the full verification ledger, and regenerates `figures/elg4_verification_plate.png`.
