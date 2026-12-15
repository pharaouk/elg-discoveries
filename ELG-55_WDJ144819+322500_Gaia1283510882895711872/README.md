# ELG-55 — `WDJ144819.48+322500.97` (`Gaia DR3 1283510882895711872`)

**Headline:** 12.22-Year, 3-Epoch, 2-Telescope Double-Peaked `Ca II` Gaseous Planetary-Debris Disk (`12.59σ` comb EW / `13.61σ` clean quad; tentative `2.4–2.9σ` resolution-matched clean `8544 Å` profile-evolution hint, `+1.14σ` width-normalized symmetric) Around a Rare Helium-Atmosphere `DBA` White Dwarf (`T_eff = 19,802 ± 241 K`, `log g = 8.316`, `d = 431 ± 18 pc`, `M_WD ≈ 0.785 M_☉`).

> **2026-12-15 Audit Sync (SkyDex PR `#1622`, `@SinatrasC`):** Added pure-`numpy` resolution-matched (`σ_kern = 54 km/s`), strictly unmasked (`mask == 0`) `8544.44 Å` pure-shape tests (`χ² = 28.72/12`, `2.85σ` author sidebands; `26.35/12`, `2.59σ` wide sidebands [`24.55/12`, `2.38σ` in PR `#1622`]), width-normalized `C_norm` (`+3.04σ` author vs `+1.14σ` symmetric `v = 0` bins), and explicit SDSS 2010 `BRIGHTSKY` bit-23 pixel counts (`8500: 3/11`, `8544: 0/11`, `8664: 11/11`), downgrading the earlier unmasked/unnormalized `+3.62σ` precession claim to a tentative hint while confirming the core rare `DBA` 3-epoch gas-disk discovery.

## Quick Offline Reproduction (`numpy` + stdlib only)
```bash
python3 -I verify_elg55.py
```

## Companion Paper
- [Paper XVI (Markdown)](../paper/paper16_elg55_dba_precessing_gas_disk.md) · [Paper XVI (LaTeX)](../paper/paper16_elg55_dba_precessing_gas_disk.tex)

![ELG-55 Verification Plate](plate.webp)
