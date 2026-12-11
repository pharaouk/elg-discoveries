# ELG-23 (`Gaia DR4 1300098832567037568`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Skydex Ledger:** `https://skydex.org/elg-23-j164930`  
**Discovery Class:** Extreme-eccentricity (e = 0.823) ancient halo subdwarf + dark 1.25 M_sun compact remnant (double MS & MS+MS triple excluded; May 2027 periastron whip)

## Offline Verification

```bash
python3 ELG-23_GaiaDR4_1300098832567037568/verify_elg23.py
```

### Package Contents
- `verify_elg23.py` — Standalone offline verification script (recomputes orbital mechanics, radial-velocity whip, and single-MS / MS+MS triple photometric + photocenter exclusion margins, and regenerates the 4-panel verification plate).
- `data/elg-23-j164930_bundle.json` — Frozen public Gaia DR4, Gaia DR3, 2MASS, AllWISE, and multi-wavelength catalog shield bundle.
- `assets/cutout.webp` — Pan-STARRS1 `gri` color cutout (`36"`, North up, East left).
- `figures/elg23_verification_plate.png` — 4-panel offline verification plate.
