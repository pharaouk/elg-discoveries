# ELG-60 (`WDJ041232.53-140732.72` / `Gaia DR4 3176610210722924160`)

**Prograde high-W (v_Gal,min=546 km/s, 2σ>=381) DECam+ZTF-verified 9.5 kK hyper-runaway WD (DR2/3/4 consistent <0.7σ)**

- **Tier:** Tier A (`> 3.4σ` DR4 parallax verified)
- **Coordinates (ICRS J2017.5):** `RA = 63.136290°`, `Dec = -14.125174°` (`l = 207.92°`, `b = -41.52°`)
- **Gaia DR4 Astrometry:** `G = 20.305`, `BP − RP = +0.717`, `ϖ_corr = +1.7287 ± 0.5043 mas` (`3.43σ`), `pm = (+145.41, +119.28) = 188.08 mas/yr`, `RUWE = 0.990`
- **Raw `EPOCH_ASTROMETRY` (5-param linear):** `443` AGIS AL obs / `50` transits (`0` mp/bl), `ϖ_fit = 1.6950 ± 0.5033 mas`, `χ²_ν = 1.010`, Jackknife `ϖ ∈ [1.4512, 2.0763] mas`
- **Dereddened SED (`E(B-V) = 0.0384`):** `T_BB = 9539 K`, `R_nom = 0.0186 R_☉` (`0.60 M_☉` WD at `d = 392 pc`: `+1.63σ`, `v_Gal,min = 400 km/s`)
- **Kinematics:** `v_Gal,min = 545.9 km/s` (`2σ ≥ 380.7 km/s`), `v_tan = 515.7 km/s`, `(U, V, W)_0 = [-344.4, 212.2, 379.4] km/s`; WD-prior median `v_Gal,min = 542 km/s` (`P(>500) = 67.6%`)
- **Prior-Art Credit:** Cataloged in GF19 as high-probability white dwarf WDJ041232.53-140732.72 (P_WD = 0.9822, TeffH = 9,882 K, log g = 7.97, Mass = 0.582 M_sun) and GF21 (P_WD = 0.644), with zero prior runaway or hypervelocity reports. Gaia DR4's noisy faint-end RP (BP-RP = +0.72) led ap_class to label it OUTLIER, whereas calibrated DECam LS10 g,r,i,z photometry (SNR 76-296, E(B-V) = 0.0384) definitively confirms a clean 9.54 kK white dwarf.

## Offline Reproduction (`stdlib + numpy` only)
```bash
python3 -I verify_elg60.py
```
