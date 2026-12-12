# Companion Research Manuscripts (`ELG-1` through `ELG-35`)

**Author:** Farouk Elghamry (`@pharaouk`)  
**Last Updated:** December 12, 2026  

This directory contains seven self-contained thematic research manuscripts (each provided in both Markdown `.md` and LaTeX `.tex` formats) together with all 32 offline-regenerated verification plates (covering 35 discoveries, including the batched `ELG-25 & ELG-26`, `ELG-30 & ELG-31`, and `ELG-34 & ELG-35` pairs) under [`figures/`](figures/).

| Paper | Files | Scope & Designations | Core Theme |
|---|---|---|---|
| **Paper I** | [`manuscript.md`](manuscript.md) · [`manuscript.tex`](manuscript.tex) | **`ELG-1` – `ELG-5`** (5 objects) | Multi-epoch NASA SPHEREx DR1, Gaia DR4, and DESI DR1 identification of co-moving/mature mid-infrared stellar excesses and PAH-poor passive warm-MIR ellipticals |
| **Paper II** | [`paper2_compact_object_binaries.md`](paper2_compact_object_binaries.md) · [`paper2_compact_object_binaries.tex`](paper2_compact_object_binaries.tex) | **`ELG-6` – `ELG-9`, `ELG-21` – `ELG-26`** (10 objects) | Ten uncataloged Gaia DR4 astrometric dark-companion systems spanning massive neutron stars (`1.63–1.94 M_☉`), extreme-eccentricity (`e = 0.823–0.858`) halo subdwarf Chandrasekhar-edge remnants (`1.25–1.34 M_☉`), wide degenerate WDs (`0.48–1.00 M_☉`), and directly imageable `< 25 pc` `JerkColour` substellar companions (`~50–65 M_Jup`) |
| **Paper III** | [`paper3_desi_extreme_quasars_lensless_twins.md`](paper3_desi_extreme_quasars_lensless_twins.md) · [`paper3_desi_extreme_quasars_lensless_twins.tex`](paper3_desi_extreme_quasars_lensless_twins.tex) | **`ELG-10`, `ELG-12`, `ELG-14`, `ELG-18`** (4 objects) | Wide-separation lensless achromatic DESI DR1 quasar twins (`5.52"` and `9.11"`) and Redrock-failure rescues of a dust-reddened `z = 2.0704` CSS radio quasar and an extreme `BI_CIV = 14,771 km/s` four-trough `LoBAL` quasar |
| **Paper IV** | [`paper4_unbound_hvs_and_eccentric_binaries.md`](paper4_unbound_hvs_and_eccentric_binaries.md) · [`paper4_unbound_hvs_and_eccentric_binaries.tex`](paper4_unbound_hvs_and_eccentric_binaries.tex) | **`ELG-11`, `ELG-13`, `ELG-15` – `ELG-17`, `ELG-19`, `ELG-20`** (7 objects) | Five Gaia DR4 unbound orphan hypervelocity stars (`565–711 km/s`) and two long-period detached K-dwarf eclipsing binaries (`P = 30.61 d` and `40.98 d`, `e = 0.673`) locked across 8 years of TESS and ZTF photometry |
| **Paper V** | [`paper5_massgap_black_hole_elg27.md`](paper5_massgap_black_hole_elg27.md) · [`paper5_massgap_black_hole_elg27.tex`](paper5_massgap_black_hole_elg27.tex) | **`ELG-27`** (standalone) | Unindexed `2.572 [2.196, 3.021] M_☉` lower-mass-gap black hole candidate orbiting a quiet Dorado G-dwarf (`P = 89.640 d`, `22.5` orbits), independently validated via raw `618`-CCD Gaia DR4 `EPOCH_ASTROMETRY` refit/jackknife (`Δχ² = +359.4`), `4.78σ` RVS velocity smearing (`0/150` controls), live `31`-ch SPHEREx DR1 bare SED, and TESS CVZ |
| **Paper VI** | [`paper6_sdb_ns_and_tov_heavy_ns.md`](paper6_sdb_ns_and_tov_heavy_ns.md) · [`paper6_sdb_ns_and_tov_heavy_ns.tex`](paper6_sdb_ns_and_tov_heavy_ns.tex) | **`ELG-28` – `ELG-31`** (4 objects) | Raw Gaia DR4 `EPOCH_ASTROMETRY`-validated discovery of a `123.2σ` hot subdwarf `sdB` + IR-dark `≥ 1.43 M_☉` Chandrasekhar-limit companion (`ELG-28` / `EC 21292-5934`, omitted from `nss_masses`), a `79.9 d` circular `2.06 M_☉` TOV-limit NS (`ELG-29`), and two wide `~1.87 M_☉` heavy NS binaries (`ELG-30 & ELG-31`) bracketing `e = 0.057` vs `e = 0.787` |
| **Paper VII** | [`paper7_ultramassive_wd_and_sdb_neutron_stars.md`](paper7_ultramassive_wd_and_sdb_neutron_stars.md) · [`paper7_ultramassive_wd_and_sdb_neutron_stars.tex`](paper7_ultramassive_wd_and_sdb_neutron_stars.tex) | **`ELG-32` – `ELG-35`** (4 objects) | Mining the `gaiadr4.nss_masses = NULL` degenerate blind spot: two brand-new Gaia DR4 ultra-massive white dwarf + neutron star binaries (`ELG-32`: `1.21 M_☉` ONe WD + `1.91 M_☉` heavy NS, `M_tot ≈ 3.11 M_☉`; `ELG-33`: `120.6 pc` `1.03 M_☉` WD + `1.56 M_☉` NS, `7.1` kicked orbits) and two hot subdwarf + neutron star binaries (`ELG-34 & ELG-35`, `1.51–1.63 M_☉`) |

## Compiling LaTeX Sources

Each `.tex` file uses standard TeX Live packages (`geometry`, `graphicx`, `amsmath`, `amssymb`, `booktabs`, `hyperref`, `natbib`) and references plates inside `figures/` relative to this directory:

```bash
cd paper
pdflatex manuscript.tex
pdflatex paper2_compact_object_binaries.tex
pdflatex paper3_desi_extreme_quasars_lensless_twins.tex
pdflatex paper4_unbound_hvs_and_eccentric_binaries.tex
pdflatex paper5_massgap_black_hole_elg27.tex
pdflatex paper6_sdb_ns_and_tov_heavy_ns.tex
pdflatex paper7_ultramassive_wd_and_sdb_neutron_stars.tex
```

All underlying tables, frozen public-archive JSON/CSV bundles, and standalone verification scripts reside in the corresponding top-level `ELG-1` through `ELG-35` folders of this repository.
