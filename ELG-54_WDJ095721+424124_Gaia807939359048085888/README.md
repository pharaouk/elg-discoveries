# ELG-54 (`WDJ095721.07+424124.64` / `Gaia DR3 807939359048085888`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Date:** 2026-12-14  
**Status:** Uncataloged `17.51σ` eccentric, optically thick `Ca II` gaseous planetary-debris disk orbiting a known hot `21,029 K` DA white dwarf (`DESI DR1 TARGETID 39633126514756589`; mid-IR dust excess unconstrained due to `7.06″` WISE blend)

## Offline Verification

```bash
python3 -I verify_elg54.py
# To regenerate figures/cutout.webp, figures/plate.webp, and the paper plate PNG:
python3 verify_elg54.py --plot --paper-png ../paper/figures/elg54_plate.png
```

## Summary of Audited Findings

- **Two-Night Raw DESI DR1 `Ca II` Gaseous Debris Disk (`17.51σ` Quadrature / `17.01σ` Equal-Weight):** Independently extracted from raw single-night `cframe-{b8,r8,z8}` exposures (`TILEID 23518`, `FIBER 4394`, `Δt = 11.963 d`):
  - **Night 1 (`2021-11-07`, `EXPID 00107867`, `1,076.66 s`):** `Ca II 8500.35 / 8544.44 / 8664.52 Å` = **`+6.20σ / +11.71σ / +7.21σ`** (`EW = 16.30 / 26.93 / 22.85 Å`, **`15.08σ` quad / `14.50σ` eq**), flux ratio `0.614 : 1.000 : 0.815`.
  - **Night 2 (`2021-11-19`, `EXPID 00109541`, `184.03 s` — `5.85×` shorter):** **`+5.09σ / +6.38σ / +4.82σ`** (`EW = 19.06 / 20.52 / 21.15 Å`, **`9.48σ` quad / `9.41σ` eq**), ratio `0.940 : 1.000 : 0.997`.
  - **Inverse-Variance Coadd:** **`+7.73σ / +13.19σ / +8.54σ`** (`EW = 17.87 / 24.60 / 21.87 Å`, `F = 20.85 ± 2.70 / 28.31 ± 2.15 / 24.23 ± 2.84 × 10⁻¹⁷ erg s⁻¹ cm⁻²`, **`17.51σ` quad / `17.01σ` eq**), optically thick ratio **`0.736 : 1.000 : 0.856`** (killing optically thin M-dwarf chromospheric `0.11 : 1.00 : 0.56`).
- **Impostor, Slit-Crosstalk, and Sky-Residual Elimination:**
  - Pure DA Balmer absorption (`Hβ = -11.51σ, EW = -13.13 Å`; `Hα = -4.73σ, EW = -5.65 Å`), flat `He I / He II`, clean blue SDSS DR18 photometry (`u = 19.379` to `z = 20.362`, `0` SDSS spectra), `12 d` radial-velocity stationarity (`Δv = +15.0 km/s`, `χ² = 131.91 / 146 px`, `χ²_red = 0.903`), and `7.57 yr` quiescent ZTF DR24 (`644 zg`, `813 zr`, `0 > 4σ` dips).
  - Adjacent slit fibers `FIBER 4393 (SKY)` (`-1.55σ` N1, `+0.11σ` N2) and `FIBER 4395 (TGT)` (pure absorption `-12.91σ` N1, `-6.23σ` N2), plus all `25` clean (`FIBERSTATUS == 0`) petal-8 `SKY` fibers (`Ca II` N1 `med = -0.21σ`, `std = 1.41σ`, `max = 3.46σ`; `Fe5170` `0 / 25 > 3σ`, `max = 1.34σ` N1 / `1.98σ` N2).
- **Eccentric Disk Kinematics & Precession Prediction:** Stacked profile shows a sharp red horn at **`+130 km/s`** (steep cliff near `+210 km/s`) and broad blue peak at **`-190 km/s`** (`Δv_pk = 320 km/s`, contiguous `> 2σ` core `[-230, +210] km/s`, `e_est ~ 0.19`), matching an eccentric Keplerian debris disk inside `R_Roche ≈ 1.18 R_☉` (`R_in = 0.46–0.84 R_☉`, `R_out = 0.87–1.59 R_☉` at `i = 25°–35°`, analogous to `SDSS J1228+1040`). Predicts measurable apsidal-precession velocity/asymmetry drift in `2027–2028` spectroscopy (`5–7 yr` after the Nov 2021 DESI epochs).
- **Secondary Tentative B-Band Metal Blend & Null Lines:** Blue-shifted emission at `5163–5173 Å` (`Fe II 5170.47 / Mg I 5168.76 Å`) appears on both nights (**`+4.59σ` coadd: `N1 = +4.30σ`, `N2 = +1.84σ`**, `0/25` clean SKY fibers `> 2.0σ`) and is flagged conservatively as a tentative metal blend. `Ca II K 3934.8 Å` (`N2 = -0.56σ`), `Fe II 5318.1 Å` (`N2 = -0.12σ`), `O I`, `Mg II`, and `Si II` are undetected.
- **Explicit WISE Mid-IR Blending Disclosure:** Unrelated background star **`Gaia DR3 807939565206515968`** (`7.06″` NW, `PA = 336.9°`, `G = 15.95`, `ϖ = 0.2861 ± 0.0365 mas`, `Δϖ = 4.6σ`, `ΔPM = 11.97 mas/yr`) is **`45.6×` brighter in W1 (`135.39 nMgy`) and `34.0×` brighter in W2 (`73.02 nMgy`)**, giving Legacy DR10 Tractor **`fracflux_w1 = 10.87`, `fracflux_w2 = 9.71`**. Mid-IR dust excess is **strictly unconstrained** pending sub-arcsecond AO `K`-band or `JWST/MIRI` imaging.

## Prior Credit

The plain `DA` white dwarf host `WDJ095721.07+424124.64` (`Gaia DR3 807939359048085888`) was previously cataloged by **Gentile Fusillo et al. (2021)** (`P_WD = 0.998`) and **Swan et al. (2026, MNRAS, `arXiv:2609.04314` / Warwick WD Database)** (`SpT = DA, Conf = 1.000, FluxCont = 0.000`, `T_eff = 21,029 ± 465 K`, `log g = 8.051 ± 0.116`, `d = 555 ± 48 pc`), where Section `7.8.6` noted that no targeted DR1 circumstellar-gas search was conducted and reported only three other systems (`WDJ1829+4537`, `WDJ0857-2245`, `WDJ2307-0002`). Zero prior reports of circumstellar `Ca II` emission or a planetary debris disk exist for `WDJ095721.07+424124.64`.

## Files

- `verify_elg54.py` — Pure-`numpy`/stdlib offline verifier (`python3 -I`) and `--plot` visual generator
- `elg54_bundle.json` — Frozen raw DESI DR1 single-night `cframe` spectra, adjacent & `25` clean petal-8 `SKY` fibers, Gaia DR3, SDSS DR18, Legacy DR10 Tractor, `1,457`-epoch ZTF DR24, and Swan+2026 parameters
- `elg54_legacy_dr10_cutout.jpg` — Raw unannotated `31.4″ × 31.4″` DECam Legacy DR10 RGB stamp
- `results.json` — Machine-readable verification ledger
- `figures/cutout.webp` — Annotated `31.4″` Legacy DR10 stamp flagging the `7.06″` NW WISE-blending star
- `figures/plate.webp` — 7-panel offline verification plate
