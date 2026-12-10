# Elghamry-1 (`ELG-1`) — `Gaia DR4 1382999264817481088`

**Author:** Farouk Elghamry (`@pharaouk`)  
**Designation:** `Elghamry-1` (`ELG-1`) · `Gaia DR4 1382999264817481088` · `WISEA J155337.86+402844.9`  
**Coordinates (ICRS, J2016.0):** `RA = 238.407615°`, `Dec = +40.479216°` (`l = 64.59°`, `b = +50.36°`)  
**Distance:** `171.79 ± 0.71 pc` (`ϖ = 5.821 ± 0.024 mas`, `RUWE = 1.012`)

## Headline Verified Finding

A kinematically mature (`v_tan = 55.4 km/s`), UV-faint (`GALEX NUV = 2.61σ`), radio-silent (`NVSS = -1.24σ`) M2V dwarf (`Teff = 3,481 K`) exhibiting a bright `547 K` mid-infrared excess (`f_IR = 4.59%`, `W3 = 25.5σ`, `W4 = 6.1σ`) that is **astrometrically co-moving with the star** (`CatWISE2020 >21σ` proper motion; `10.43`-yr `NEOWISE-R` co-moving factor `κ = 0.978`), shows a **`ΔW2 = 0.488 mag` secular/quasi-periodic mid-IR surge (`σ_W2 = 0.1248 mag`, `8.8×` the `0.0141 mag` median of 22 all-sky red control stars)** while optical ZTF `zr` remains flat (`MAD = 0.0160 mag`), and displays a live `104`-channel **NASA SPHEREx DR1 (`0.75–5.01 μm`)** rising excess (`F(W2)/F(W1) = 0.831`). Zero background galaxies appear in `DECam Legacy DR10` (`P_chance = 1 in 820,000` within `0.5"`).

- **Primary astrophysical hypothesis:** Episodic inner-zone (`~0.08–0.15 AU`) giant-impact / extreme debris-disk dust condensation and evolution around an older field M dwarf.
- **Decisive follow-up test:** JWST MIRI `5–28 μm` spectroscopy (silicate features at `9.7/18 μm` vs. smooth thermal continuum) and Keck/LRS optical spectroscopy (`Hα`, `Li I 6708 Å`).

## Verification Plate

![Elghamry-1 Verification Plate](figures/elg1_verification_plate.png)

## Reproduce Offline

```bash
python3 verify_elg1.py
```

Reads only the frozen public-archive files in `data/` and `../shared_controls/allwise_red_controls_neowise.csv`, prints the full statistical ledger, and regenerates `figures/elg1_verification_plate.png`.
