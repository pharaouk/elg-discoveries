# CatWISE2020 × Gaia DR4 × DESI DR1 Cosmic Dipole Dissection

Companion reproducibility archive for the SkyDex finding `catwise-gaia-dr4-desi-dipole-dissection` (paired with `GaiaDR4_CosmicDipole_ExtinctionLaw`, SkyDex PR `#1969`).

## Headline Results

1. **Obscured Type-2 super-horizon dipole hypothesis falsified:** Live `DESI DR1` spectroscopy (`195,966` streamed spectra; `638` clean `ZWARN == 0` CatWISE matches, `0.0%` stars) confirms `CatWISE \ Gaia` is `51.6%` QSO + `48.4%` GALAXY at `med_z = 0.896`, yet `CatWISE \ Gaia PURE_VARI_AGN` (`N = 561,971`, exact Ellis–Baldwin `D_CMB = 0.00859`) sits dead-on $\Lambda$CDM (`+0.00856 ± 0.00254`, `1.00× CMB`, `-0.01σ` at `Nside=64`; `+0.00876 ± 0.00282`, `1.02×`, `+0.06σ` at `Nside=16`).
2. **Secrest's `4.2σ` CatWISE2020 excess collapses to $\Lambda$CDM (`0.73×–1.02× CMB`, all `< 1.0σ`) outside the mid-latitude Milky Way / dust belt:**
   - Polar caps `|b| ≥ 50°` (`N = 621,271`): `1D = +0.00893 ± 0.00203` (`1.27×`, `+0.93σ`), `3D = +0.00970 ± 0.00311` (`1.38×`, `+0.86σ`).
   - Clean dust `Planck EBV < 0.025` (`N = 605,874`): `1D = +0.00684 ± 0.00236` (`0.97×`, `-0.08σ`), `3D = +0.00715 ± 0.00349` (`1.02×`, `+0.03σ`) vs dusty `Planck EBV ≥ 0.025` (`2.18×`, `+4.20σ`).
   - Clean 21-cm `HI4PI < 0.020` (`N = 431,182`): `1D = +0.00575 ± 0.00308` (`0.82×`, `-0.42σ`).
   - Faint `68%` of CatWISE `W1 ∈ [15.6, 16.4)` at `|b| ≥ 50°` (`N = 421,795`): `1D = +0.00523 ± 0.00240` (`0.73×`, `-0.82σ`), `3D = +0.00640 ± 0.00367` (`0.89×`, `-0.22σ`).
   - Exact CMB-pole antipodal pair `NGC [225°, 270°)` vs `SGC [45°, 90°)` (matched `|elat| = 11.7°`, `w1cov = 146`): `|b| ≥ 50°` gives `+0.00711 ± 0.00381` (`1.01×`, `+0.03σ`) vs `30° ≤ |b| < 50°` at `+0.02078 ± 0.00388` (`2.95×`, `+3.56σ`).
3. **Two physical Milky Way systematics caught:**
   - Within 16 fixed Galactic sectors (zero dipole degeneracy), `CatWISE` density drops with `Gaia DR4` `G < 14` bright stars (`-6.8σ` ALL, `-7.4σ` faint; `-6.2σ` at fixed `|b|`) from unmasked `WISE` `ab_flags`/`cc_flags` halos, whereas `Gaia DR4` (`0.1″` PSF) on the same pixels gives `-0.2σ` (`Nside=16` contrast `-6.2σ`).
   - `CatWISE` falls steeply with zero-CIB 21-cm `HI4PI` gas (`-5.8σ` all-sky, `-4.8σ` Anti-CMB SGC hemisphere; `-6.8σ`/`-5.6σ` at `Nside=16`), carving a `-2.03% ± 0.40%` (`-3.8σ` vs Gaia) hole in `SGC [45°, 90°)` directly on the Anti-CMB pole.
4. **Honest zero-LEE calibration of the `2–3σ` intermediate-$z$ (`z ≈ 0.5–1.5`) residual:** Removing `W1 < 14.5` (`36.1%` local `z < 0.3` galaxies, `D_clus,1D = 0.0050`), both `CatWISE W1 ∈ [14.5, 15.6)` (`med_z = 0.91`, `D_clus,1D = 0.00074`, `2.55×`, `+2.74σ` at `|b| ≥ 50°`) and pure `Gaia DR4` (`DESI`-verified `94.4%` true `z ∈ [0.5, 1.5)`, `+2.97σ` step over `z ≥ 1.5` at `|b| ≥ 50°`) show a consistent `2.1–2.5σ` zero-LEE decline with `W1`/`z`, flagging a clean, testable target for Euclid, SPHEREx, and full-sky DESI.

## Files & Quick Verification

```bash
python3 -I verify_catwise_gaia_desi_dipole.py --json results.json
```

- `verify_catwise_gaia_desi_dipole.py` — Pure-NumPy isolated offline verifier (`< 0.5 s`).
- `cells_nside16_catwise_gaia.csv` — `1,591` `Nside=16` exposure-weighted extragalactic sky cells.
- `desi_dr1_catwise_matches.csv` — `638` live `DESI DR1` clean (`ZWARN == 0`) spectroscopic matches.
- `results.json` — Exact JSON output reproduced by `verify_catwise_gaia_desi_dipole.py`.
- `figure.webp` / `figure_hires.png` — 4-panel crucible summary figure.
