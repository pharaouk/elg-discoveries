# ELG-59 (`WDJ221208.34+183007.95` / `Gaia DR4 1777818394110147840`)

**DR4-recovered bloated 15.7 kK hot DA runaway WD (v_Gal,min=473 km/s; 0.60 M_sun +3.27σ disfavored; POSS-I & ZTF)**

- **Tier:** Tier A (`> 3.4σ` DR4 parallax verified)
- **Coordinates (ICRS J2017.5):** `RA = 333.034654°`, `Dec = +18.501573°` (`l = 78.27°`, `b = -30.23°`)
- **Gaia DR4 Astrometry:** `G = 19.666`, `BP − RP = -0.143`, `ϖ_corr = +1.0819 ± 0.2615 mas` (`4.14σ`), `pm = (-19.65, -130.79) = 132.25 mas/yr`, `RUWE = 0.976`
- **Raw `EPOCH_ASTROMETRY` (6-param (+c0 chromaticity AL offset)):** `692` AGIS AL obs / `80` transits (`0` mp/bl), `ϖ_fit = 1.1042 ± 0.2633 mas`, `χ²_ν = 0.980`, Jackknife `ϖ ∈ [1.0444, 1.1980] mas`
- **Dereddened SED (`E(B-V) = 0.0432`):** `T_BB = 15714 K`, `R_nom = 0.0229 R_☉` (`0.60 M_☉` WD at `d = 516 pc`: `+3.27σ`, `v_Gal,min = 223 km/s`)
- **Kinematics:** `v_Gal,min = 472.7 km/s` (`2σ ≥ 287.6 km/s`), `v_tan = 579.5 km/s`, `(U, V, W)_0 = [406.3, -29.3, -315.8] km/s`; WD-prior median `v_Gal,min = 435 km/s` (`P(>500) = 26.7%`)
- **Prior-Art Credit:** Cataloged in GF19 (Gaia DR2) as WDJ221208.34+183007.95 (P_WD = 0.9989, Gaia DR2 plx = 2.237 +/- 0.592 mas — 1.8σ higher than DR4); dropped to a 2-parameter solution (astrometric_params_solved = 3, no parallax/PM) in Gaia DR3 (source_id 1777818389814399872) and therefore absent from GF21 and all DR3 hypervelocity WD searches; recovered at 4.14σ parallax in Gaia DR4 (source_id 1777818394110147840). Zero prior runaway/hypervelocity reports.

## Offline Reproduction (`stdlib + numpy` only)
```bash
python3 -I verify_elg59.py
```
