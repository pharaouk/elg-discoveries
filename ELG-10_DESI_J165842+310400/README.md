# ELG-10 (`DESI J165842.6+310400`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Coordinates (ICRS):** `RA = 254.677508°`, `Dec = +31.066716°` (Hercules)  
**Class:** Uncataloged `5.523"` lensless identical-redshift quasar pair (`z = 1.5955 / 1.5948`)

## Summary
Uncataloged wide-separation (`5.523"`, `47.0 kpc` projected) identical-redshift quasar pair at `z = 1.59551 / 1.59475` (`|dz| = 0.00076`, `dv = 88 km/s`) showing empty inter-quasar DECam Legacy DR10 sky (`0` detected foreground lens galaxies) and strong `7,781`-pixel DESI-DR1 optical spectral matching (`r_raw = 0.913`, continuum-subtracted broad emission-line correlation `r_lines = 0.800` across `C IV`, `C III]`, and `Mg II`, with smooth chromatic flux-ratio slope `F_A/F_B = 1.42 -> 2.01`). Component A (`SDSS J165842.81+310359.8`, `Gaia DR4 1309963547811264000`) was previously cataloged only as a single quasar; Component B (`DESI 39628502659500152`) was never cataloged as a twin companion. Consistent with either an uncataloged dark/faint-lens wide gravitational lens or a `47 kpc` binary SMBH dual quasar.

## Offline Verification
```bash
python3 verify_elg10.py
```

![ELG-10 Verification Plate](figures/elg10_verification_plate.png)

---

## Reproducibility & Package Contents

- **Offline Verification Script:** [`verify_elg10.py`](verify_elg10.py) — recomputes all core diagnostics from frozen local archive data and regenerates the 4-panel verification plate.
- **Frozen Archive Bundle:** [`data/elg-10-j165842_bundle.json`](data/elg-10-j165842_bundle.json) (plus compact [`data/summary.json`](data/summary.json)).
- **Compressed Cutout:** [`assets/cutout.webp`](assets/cutout.webp).
- **Verification Plate:** [`figures/elg10_verification_plate.png`](figures/elg10_verification_plate.png).
- **Skydex Ledger Page:** [https://skydex.org/elg-10-j165842](https://skydex.org/elg-10-j165842)

```bash
python3 ELG-10_DESI_J165842+310400/verify_elg10.py
```
