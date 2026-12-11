# ELG-25 & ELG-26 — Two `< 25 pc` Gaia DR4 `JerkColour` Dark-Companion M-Dwarfs (`batch_count: 2`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Skydex Ledger (Batched Catalog Page):** `https://skydex.org/elg-25-j103239`  
**Objects:**
- **`ELG-25` (`PM J10326-5255` / `Gaia DR4 5357217647259627648`):** `24.71 pc` (`80.6 ly`), `441.1σ` `JerkColour`, `ΔM_K = +0.054 mag`, `M_2 ~ 50 M_Jup` at `0.132"` (`3.25 AU`).
- **`ELG-26` (`SCR J0723-8015` / `Gaia DR4 5207997014358306816`):** `16.32 pc` (`53.2 ly`), `456.2σ` `JerkColour`, `ΔM_K = +0.269 mag`, `M_2 ~ 65 M_Jup` at `0.294"` (`4.79 AU`).

## Offline Verification

```bash
python3 ELG-25_26_Nearby_25pc_JerkColour_Companions/verify_elg25_26.py
```

### Package Contents
- `verify_elg25_26.py` — Standalone offline verification script (recomputes `JerkColour` kinematics, DR3→DR4 proper-motion lock, `M_K` single-star ridge check, validates `catalog.csv`, and regenerates the 4-panel plate).
- `data/elg-25-j103239_bundle.json` & `data/catalog.csv` — Frozen public Gaia DR4, Gaia DR3, 2MASS, and AllWISE catalog bundle.
- `assets/elg25_cutout.webp` & `assets/elg26_cutout.webp` — SkyMapper DR4 color cutouts.
- `figures/elg25_26_verification_plate.png` — 4-panel offline verification plate.
