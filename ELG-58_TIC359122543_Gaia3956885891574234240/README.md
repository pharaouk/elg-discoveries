# ELG-58 — `Gaia DR3 3956885891574234240` (`TIC 359122543` / `2MASS 12582818+2402385`)

**Headline:** Uncataloged, Nearby (`139.1 ± 2.4 pc`), Triple-Proof `7.096-hr` Detached `M4.5V` (`0.182 M_☉`) + Ultra-Cool (`~5,500–6,500 K`), Massive (`M_2 ≥ 0.641 ± 0.018 M_☉`; ellipsoidal `~0.69–1.09 M_☉`) White Dwarf Post-Common-Envelope Binary (`+5.57σ` zero-free-phase ZTF + TESScut FFI ellipsoidal distortion, pure `SB1`, real `sky-z` OH airglow lock `< 1 km/s`).

## Quick Offline Reproduction (`numpy` + stdlib only)
```bash
python3 -I verify_elg58.py
```

## Key Verified Numbers (`results.json`)
- **Primary (`M4.5V`, single-MS seated `0.00 mag` CMD excess):** `d = 139.09 ± 2.35 pc` (`ϖ = 7.1901 ± 0.1217 mas`, `RUWE = 1.030`, `0` Gaia stars `< 10″`), `M_G = +12.01`, `M_Ks = +7.970 ± 0.050`, `M_1 = 0.1823 ± 0.0070 M_☉`, `R_1 = 0.2132 ± 0.0076 R_☉`, `R_1 / R_L1 = 0.440 ± 0.015` (detached).
- **Joint DESI DR1 (5 nights, 5 fibers) + ZTF DR23 (`N = 1,689`) Orbit:** `P_orb = 0.29567850 ± 0.00000230 d` (`7.096284 ± 0.000055 hr`, ZTF Baluev `FAP = 3.98 × 10⁻¹⁰`), `K_1 = 233.12 ± 2.82 km/s` (`ΔRV = 443.03 km/s`), `γ = +6.97 km/s`, `T_0 = 59344.987526 MJD`, `RMS = 2.50 km/s`; all aliases crushed (`2P Δχ² = +158.0`, `f+1 +367.2`, `f-1 +16,243.7`, `P/2 +27,238.6`).
- **Raw `cframe` Pixels & Real OH Sky Lock:** `Na I z-CCF = +446 km/s`, `Hα r-CCF = +444 km/s`, pure `SB1` (`sb2 Δχ² = 0.0, α = 0.00`), flux constancy `Fz = 0.989–1.016`, real `sky-z` OH lock `< 1.0 km/s` nights 1–4 (`-4.25 km/s` Earth barycentric projection drift at `+22 d`).
- **Companion Mass Floor & Double Kill:** `f(M) = 0.3883 ± 0.0139 M_☉` → **`M_2 ≥ 0.6406 ± 0.0176 M_☉`** (`3σ` floor `0.588 M_☉`, `q ≥ 3.51×`); single `0.64 M_☉` K6V ruled out by `+4.71 mag` (`77×`); hidden `M+M` triple impossible (`P_in,max = 1.51 hr < P_touch = 1.78 hr < P_Roche = 2.70 hr`).
- **`+5.57σ` Zero-Free-Phase Ellipsoidal & Steady Blue Excess:** Joint ZTF (`+3.36σ`) + TESScut FFI S23+S49 (`+4.63σ`, `N = 5,412` total) gives **`a2_cos = +0.0063 ± 0.0011 mag (+5.57σ)`**, `a2_sin = +0.29σ`, conjunction eclipse null (`-1.55σ`), mapping to `i ≈ 52°–75°` (`M_2 ≈ 0.69–1.09 M_☉`). `SDSS u - g = +1.494` (`~+1.0 mag` `u`-excess → `M_g,ex = +15.53, M_u,ex = +15.89, (u-g)_ex = +0.36`) + steady 5-night `b`-arm `F_3737` (`6.1%` scatter, zero flare correlation) match an ultra-cool `T_eff ≈ 5,500–6,500 K` (`~3–6 Gyr`), GALEX-invisible WD.

## Companion Paper
- [Paper XIX (Markdown)](../paper/paper19_elg58_m45v_ultracool_wd_pceb.md) · [Paper XIX (LaTeX)](../paper/paper19_elg58_m45v_ultracool_wd_pceb.tex)

![ELG-58 Verification Plate](plate.webp)
