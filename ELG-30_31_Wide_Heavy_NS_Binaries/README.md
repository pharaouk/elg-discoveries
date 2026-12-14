# ELG-30 & ELG-31 — Wide Raw-CCD-Verified `~1.87 M_☉` Heavy Neutron-Star Binaries

> **[CANDIDATES — REVISED (PRIOR ZENODO TABLES, DR4 BIAS, 3-SIGMA FLOORS & ELG-31 UNCLOSED ORBIT)]** — See [`## Audit Status & Corrections (2026-12-13)`](#audit-status--corrections-2026-12-13) below. No prior data or scripts were deleted.

---

## Audit Status & Corrections (2026-12-13)

- **`ELG-30` (`441882251351598336`):** Surviving dark-companion candidate (`M_2 ~ 1.88 M_sun` with DR4 `tentative_parallax_bias = -0.0592 mas`), but the `3 sigma` floor (`~0.82-1.32 M_sun`) leaves an ultra-massive WD or `WD+WD` pair open pending RV. Previously listed in **Fowdar (`24819951`, Dec 5, Tier D)**, **Stahl (`24883529`, Dec 6)**, **Srivastava (`24886963`, Dec 6)**, and **Sean Russell (`25017586`, Dec 9)**.
- **`ELG-30` 2026-12-14 archive & code fixes (credit `@isbeorn`, Issue #1):** Disclosed low Galactic latitude (`b = -4.99°`), AllWISE diffraction-spike contamination (`cc_flags = 'dd00'` in W1/W2, live IRSA Gator), and Gaia DR4 `SOLARLIKE` rotational variability (`P = 2.531 d`, `0.031 mag`, `score = 0.999`). Fixed `verify_elg30_31.py`'s `PM_MG` lookup table from values `0.27–1.34 mag` too bright to official **Pecaut & Mamajek (2022)** Gaia `M_G` values; under the corrected table, equal-mass `MS+MS` photocenter-dilution exclusion still holds cleanly (`f_M,obs / max(MS+MS) = 8.6×` for `ELG-30` and `5.4×` for `ELG-31`).
- **`ELG-31` (`6810010431261026432`):** Orbit is **unclosed** over the Gaia DR4 baseline (`P = 1,764-2,903 d`), lowering the `3 sigma` floor to **`0.57-0.90 M_sun`** (with `bias = -0.0558 mas`). Previously appeared as a table row in **Srivastava (`24886963`, 8,094-row raw SQL dump)** and **Sean Russell (`25017586`, 61-row FGK table)**.
