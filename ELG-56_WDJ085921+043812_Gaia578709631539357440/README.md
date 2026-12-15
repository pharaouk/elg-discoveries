# ELG-56 — `WDJ085921.91+043812.35` (`Gaia DR3 578709631539357440`)

**Headline:** Spectroscopically Confirmed Independent Recovery of a Turning-On `2003–2010 → 2022–2025` Broad Optically Thick `Ca II` Gaseous Planetary-Debris Disk Around the `263 pc` Metal-Polluted **`DAZ`** White Dwarf `WDJ085921.91+043812.35` (`2003/2010` SDSS flat → `2022` DESI `+9.27σ` → prior `2025` VLT/X-SHOOTER `+72.4σ`, `180°` red→blue precession flip, `Mg II 4481 -6.70σ`, deep symmetric `Hα` core; `3.32″` WISE galaxy blend disclosed).

> **2026-12-15 Audit Sync (SkyDex PR `#1620`, `@SinatrasC`; live-verified in ESO ObsCore):** Six prior public ESO Phase 3 VLT/X-SHOOTER spectra explicitly targeting `WDJ085921.91+043812.35` on `2025-04-23/24` (`ESO 115.28GM.001`, 20 months prior) confirm the `Ca II` disk at `+72.4σ` (`EW = +20.54 ± 0.28 Å`), reveal a `180°` red→blue flip (`BLUE/RED = 0.69 → 1.93`, `P_prec ~ 6–10 yr`), detect photospheric `Mg II 4481` (`-6.70σ`, `DA → DAZ`), `Ca II K` (`+5.79σ`), and `Fe II 5169` (`+5.07σ`), and show a deep symmetric NLTE `Hα` core (`min = 0.397`), refuting persistent `Hα` emission/Zeeman/companion from our single-exposure 2022 DESI spectrum. Also credits the missed `2003-01-31` SDSS spectrum (`1190-52670-0632`, flat `-1.31σ`, `Hα min = 0.462`, 14 SIMBAD refs). Reclassified to `claim_type: refinement` (`status: confirmed`).

## Quick Offline Reproduction (`numpy` + stdlib only)
```bash
python3 -I verify_elg56.py
```

## Companion Paper
- [Paper XVII (Markdown)](../paper/paper17_elg56_transient_turnon_gas_disk.md) · [Paper XVII (LaTeX)](../paper/paper17_elg56_transient_turnon_gas_disk.tex)

![ELG-56 Verification Plate](plate.webp)
