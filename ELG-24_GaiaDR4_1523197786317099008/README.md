# ELG-24 (`Gaia DR4 1523197786317099008`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Skydex Ledger:** `https://skydex.org/elg-24-j130950`  
**Discovery Class:** Zero-jitter North Galactic Pole metal-poor K-subdwarf + dark 1.34 M_sun Chandrasekhar-edge compact remnant (e = 0.858, q = 2.32 double kill-test)

## Offline Verification

```bash
python3 ELG-24_GaiaDR4_1523197786317099008/verify_elg24.py
```

### Package Contents
- `verify_elg24.py` — Standalone offline verification script (recomputes orbital mechanics, radial-velocity whip, and single-MS / MS+MS triple photometric + photocenter exclusion margins, and regenerates the 4-panel verification plate).
- `data/elg-24-j130950_bundle.json` — Frozen public Gaia DR4, Gaia DR3, 2MASS, AllWISE, and multi-wavelength catalog shield bundle.
- `assets/cutout.webp` — Pan-STARRS1 `gri` color cutout (`36"`, North up, East left).
- `figures/elg24_verification_plate.png` — 4-panel offline verification plate.
