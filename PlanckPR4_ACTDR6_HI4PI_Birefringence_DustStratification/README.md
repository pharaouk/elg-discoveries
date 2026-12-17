# Brightness-Stratified Planck PR4 × ACT DR6.02 × 21 cm HI4PI Cosmic Birefringence Audit

Companion reproducibility archive for the SkyDex finding `planck-pr4-act-dr6-hi4pi-birefringence-dust-stratification` (paired with `GaiaDR4_CosmicDipole_ExtinctionLaw` and `CatWISE2020_GaiaDR4_DESI_CosmicDipole_Dissection`).

## Headline Results

1. **Analytic & 50-Mock Proof of a `6.2×–12.2×` Single-Mask Dust-Variance Trap:**
   - Because polarized Milky Way dust varies by $> 100\times$ from the Galactic plane to high latitudes, a single near-full-sky mask (`DP00_ALL`, $f_{\rm sky}^{\rm geom} = 0.850$) collapses to an effective dust mode fraction $f_{\rm sky,eff}^{\rm dust} = \langle w^2 P_{353}^2 \rangle^2 / \langle w^4 P_{353}^4 \rangle = 0.0695$ (`12.22×` analytic dust-variance inflation).
   - Across **50 exact `Nside=1024`** (`pw_1024 + R3.01` matched, `l = 51..991`) end-to-end 8-map anisotropic $P_{353}$ dust + Planck half-difference noise mocks (injected $\beta_{\rm true} = +0.300^\circ$), single-mask `DP00_ALL` is unbiased (`+0.296° ± 0.369°`) but **`2.50×` wider (`6.2×` larger variance)** than its naive Gaussian analytic error (`±0.148°`).
   - Disjoint **3-Zone brightness stratification** (`DP_Plane` 8% + `DP_HiNGC` 37% + `DP_HiSGC` 37%) recovers `3.05×` more effective dust modes (`0.2121`) and cuts true MC scatter by **`2.08×–2.18×`** (`4.31×–4.74×` in variance, to `±0.178°` null / `±0.170°` free $\gamma$; with a disclosed `-0.047° ± 0.025°` small-sample mock offset).
2. **Real Milky Way Plane-vs-Northern-Cap Dust-Parity Flip Confirmed Across Frequencies & 21 cm `HI4PI`:**
   - Allowing zone-dependent dust-$EB$ angles in the exact 8-map `Planck PR4` Spin-2 MASTER fit (`l = 51..1490`) improves $\chi^2$ by **`Δχ² = +19.24`** (`0/50` exact mocks exceed; `max = 7.78`) with `γ_HiNGC − γ_Plane = +1.422°` (`z_MC = +3.22σ`, `0/50`). Anchoring $\beta$ to `ACT DR6.02` (`0.215° ± 0.074°`, `Δχ² = +18.75`) yields `γ_Plane = -0.617° ± 0.246°`, `γ_HiNGC = +0.780° ± 0.244°`, `γ_HiSGC = +0.069° ± 0.213°`, and recovers ESA `353 GHz` hardware angles dead-center on `0°` (`α_353A = -0.015° ± 0.094°`, `α_353B = -0.024° ± 0.095°`).
   - A new antisymmetric `Planck × 21-cm HI4PI` cross-estimator ($\alpha_{\rm HI} \equiv 0$, canceling filament-shared intrinsic $EB$) independently confirms the flip across telescopes: `353×HI_A` rises from `-1.19° ± 0.41°` (`DP_Plane`) to `+1.61° ± 0.29°` (`DP_HiNGC`; `+2.78°`, **`0/200` correlated mocks, `+3.44σ`**), surviving separate `EBHIS` (`Dec > 0°`, `+3.31° ± 0.60°`), `GASS` (`Dec < 0°`, `HiNGC − HiSGC = +1.96° ± 0.58°`), `217×HI_A`, CO-free `143×353`, `10%` CO mask, ESA `GAL097/80`, and **dropping `353 GHz` completely (`Δχ² = +23.35`, `Δγ = +2.51°`)**.
   - On the `-Y` (`l ≈ 285°`, Loop I / Sco–Cen) hemisphere of our `14σ` Gaia DR4 dust extinction-law dipole, `Planck × HI4PI` undergoes a sharp odd-parity North–South flip (`NGC +2.87° ± 0.49°` vs `SGC -1.49° ± 0.44°` at `|b| ≥ 28°`).
3. **Final Joint `Planck PR4 + ACT DR6.02` Verdict (`~2.9σ–3.1σ`):**
   - Independent NASA LAMBDA `ACT DR6.02` verification recovers `β_stat = +0.2003° ± 0.0317°` (`+6.33σ` stat, `χ²/dof = 46.9/35`) in `EB [600..3000]` and `+0.3270° ± 0.1204°` (`+2.72σ`) in `TB [600..2000]`.
   - Both fixing the single-mask variance trap (`+0.227° ± 0.073°`, `+3.13σ`) and applying 3-Zone stratification (`+0.199°–0.208° ± 0.068°–0.069°`, `+2.87σ–3.04σ`; `~3.1σ` even adding back `+0.047°`) lower the headline `4.8σ` `Planck + ACT` claim (Eskilt 2026) to **`~2.9σ–3.1σ`** (while transparently noting `Planck PR4`'s high-$\ell$ `[201..1490]` rise to `+0.281°–0.379°`).

## Files & Quick Verification

```bash
python3 -I verify_planck_act_hi4pi_birefringence.py --json results.json
```

- `verify_planck_act_hi4pi_birefringence.py` — Pure-NumPy isolated offline verifier (`~2.3 s`).
- `planck_pr4_master_spectra_4reg.json` — Frozen exact Spin-2 MASTER binned cross-spectra (`l = 51..1490`, 8 `Planck PR4` HFI splits, `DP00_ALL`, `DP_Plane`, `DP_HiNGC`, `DP_HiSGC`).
- `act_dr6_and_hi4pi_tables.json` — Official `ACT DR6.02` `EB`/`TB` bandpowers, covariances, and verified audit tables.
- `mocks_50_nside1024_exact.json` — 50 exact `Nside=1024` end-to-end 8-map anisotropic dust + noise mock realizations.
- `results.json` — Exact JSON ledger reproduced by `verify_planck_act_hi4pi_birefringence.py`.
- `figure.webp` / `figure_hires.png` — 4-panel publication-grade summary plate.
