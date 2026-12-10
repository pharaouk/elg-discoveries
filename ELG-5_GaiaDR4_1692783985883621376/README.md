# Elghamry-5 (`ELG-5`) — `Gaia DR4 1692783985883621376`

**Author:** Farouk Elghamry (`@pharaouk`)  
**Designation:** `Elghamry-5` (`ELG-5`) · `Gaia DR4 1692783985883621376` · `WISEA J120432.28+763304.8`  
**Coordinates (ICRS, J2016.0):** `RA = 181.134115°`, `Dec = +76.551309°` (`l = 126.48°`, `b = +40.25°`)  
**Distance:** `133.61 ± 0.24 pc` (`ϖ = 7.485 ± 0.013 mas`, `RUWE = 1.066`)

## Headline Verified Finding

A gyrochronologically ancient (`P_rot = 51.34 d` → `~5 Gyr`), kinematically mature (`V = -36.7 km/s`, `RV = -27.91 km/s`) M1V dwarf (`Teff = 3,633 K`, `d = 133.6 pc`) exhibiting a strong, hyper-steady `180 K` mid-infrared excess (`f_IR = 1.18%`, `W3 = 24.3σ`, `W4 = 7.1σ`) alongside **`0.44%` W1 flux stability (`σ_W1 = 0.0048 mag`) across `514` NEOWISE-R epochs (`9.42 yr`)**. Live `111`-channel **NASA SPHEREx DR1 (`0.75–5.01 μm`)** confirms a pure photosphere with zero hot dust and strongly rejects a `3.3 μm` starburst PAH contaminant (`-7.0σ`), with zero background galaxies in `DECam DR10` or `Pan-STARRS1`.

- **Primary astrophysical hypothesis:** Rare extreme `~5-Gyr` collisional debris disk (giant-impact or delayed planetesimal-belt stirring around a mature M dwarf) or a compact obscured background submillimeter galaxy within `<0.5"`.
- **Decisive follow-up test:** `JWST MIRI` `5–28 μm` spectroscopy (resolving `180 K` dust mineralogy vs. high-`z` galaxy PAH lines) and `NOEMA` `1.3 mm` interferometry (northern circumpolar target at `Dec = +76.6°`).

## Verification Plate

![Elghamry-5 Verification Plate](figures/elg5_verification_plate.png)

## Reproduce Offline

```bash
python3 verify_elg5.py
```

Reads only the frozen public-archive files in `data/`, prints the full verification ledger, and regenerates `figures/elg5_verification_plate.png`.
