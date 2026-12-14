# ELG-1, ELG-4 and ELG-5 • Infrared follow-up

**ELG-4 has the strongest case for a compact cool excess. ELG-1 has the clearest variable near-infrared component. ELG-5 has the largest displacement at 22 μm.** All three leave room for natural explanations. The measurements do not establish an engineered source.

## ELG-4

The same Gaia ID, 1227155036451758208, appears in [Mizuki et al. 2024](https://arxiv.org/abs/2404.03907), VizieR J/AJ/167/275, record 622. They flagged the 12 μm excess (DebrisW3=1, DebrisW4=0). I ranked the 373 W3-flagged stars by FW3/FmodW3. ELG-4 ranks seventh at 8.454/3.004 = 2.814. The ranking is my calculation and measures relative brightness, independent of how rare a given explanation might be. The source row is in data/Mizuki_2024_ELG4.tsv. Their flux calibration differs slightly from the nominal zero points used here. The different studies use the same WISE sky observations.

The optical variability is real. Quality selection leaves 551 ZTF g and 753 r measurements. Each g measurement is paired with the closest r measurement within 0.2 day, then median magnitudes are taken in integer MJD bins. Over the resulting 288 nights, the g versus r slope is 1.22, with stronger dimming in the bluer band. Stellar activity or wavelength-dependent extinction could contribute. A simple opaque screen across an otherwise uniform star would give nearly equal changes. This test cannot rule out all obscuration.

The red-band median within 30 days of each NEOWISE visit correlates with W1 and W2 magnitudes (r = 0.79 and 0.72, 13 matches). This is a descriptive correlation with sparse time sampling. W1 and W2 are dominated by the star. At 183 K, even assigning the entire catalog W4 flux to the thermal component predicts only about 0.004 mJy in W2. The observed W2 range is 1.12 mJy. This compares a fixed-temperature model normalized to 2010 W4 with later W2 variability. There are no simultaneous later W4 data to constrain a changing temperature, luminosity or separate component. The calculation uses photon-weighted band averages and approximate WISE zero points.

## ELG-1 and ELG-5

The ELG-1 W2 range is 0.488 mag over 22 visits. Its W1-versus-W2 flux slope is 0.72. A blackbody fixed at 547 K varying in area against a constant star would give about 0.32. Temperature changes, multiple components or dust emissivity could all affect that comparison. The 12 μm measurement is better centered than the 22 μm one. See the [independent exposure fits](https://github.com/macrogrants/skydex/blob/main/findings/followups/elg-1-j155337/dyson-atlas-wise-photometry.md).

ELG-5 has a relatively large W4 offset. The [independent analysis](https://github.com/macrogrants/skydex/blob/main/findings/followups/elg-5-j120432/dyson-atlas-wise-photometry.md) prefers a broadened profile. The W1 stability describes the short-wavelength light.

## Reproduction and limits

Open observations.csv for the primary comparison. Run `python check.py` offline with Python 3.12, NumPy 2.x, pandas, SciPy and Astropy. This regenerates the position, photometry, ZTF and temperature comparisons. The separate ranking file was computed from the full VizieR table linked in sources.csv by filtering DebrisW3=1 and sorting FW3/FmodW3 in descending order. Preserve raw Gaia identifiers as text.

Positions come from circular Gaussian fits to unWISE images relative to W1 at 3.4 μm. The baseline fits use a constant sky inside 15 arcsec, with nominal widths of 6.1, 6.5 and 12 arcsec FWHM for W1, W3 and W4. The sensitivity table varies width, fit radius and sky. These are approximate centroids. Blends, non-Gaussian image profiles and background variation can move them. The spread across fits is not a formal confidence interval. The catalog signal-to-noise ratios describe total detected flux. No independent second epoch of 12 or 22 μm imaging is established here.

## Sources

- sources.csv records the original queries. Gaia DR3 comes from ESA/Gaia/DPAC via VizieR. AllWISE is from NASA/IPAC via VizieR. Image cutouts are credited to unWISE / NASA/JPL-Caltech / D. Lang (Perimeter Institute).
- The Zwicky Transient Facility light curves and WISE spectral responses come from NASA/IPAC IRSA. The ZTF data are from observations obtained with the Samuel Oschin Telescope at Palomar Observatory.
- Visit medians and model metadata come from [Farouk Elghamry's ELG repository](https://github.com/pharaouk/elg-discoveries), accessed 13 December 2026. The included ELG license applies to those derived tables. For ELG-4 the archive query returned an IPAC table, included as a CSV. Keeping 306 of 311 exposures with positive frame quality and grouping at gaps over 10 days reproduced all 22 W1 and W2 visit medians. For ELG-1 and ELG-5 the median tables were taken as published.

## Additional robustness checks (13 December 2026)

`python check_tabular.py` runs the catalog-row, optical, visit-median and thermal tests without Astropy. See `tabular_results.txt` for a recorded run. The exact catalog row has `recno=622`, `GaiaEDR3=1227155036451758208`, `DebrisW3=1`, `DebrisW4=0`, `FW3=8.454 ± 0.187 mJy`, and `FmodW3=3.004 ± 0.124 mJy`. The W4 flag is not a claim of zero W4 flux; it is not classified as a reliable W4 excess by that catalog's selection. The new analysis should therefore be described as a recovery and extension of the known W3 anomaly, not its original discovery. The derived rank table can be independently rebuilt from the complete VizieR query in sources.csv; only the target's original row and the derived ranking are bundled here.

For ELG-4, changing the nearest-time g/r pairing tolerance from 0.03 to 0.20 day yields 94–288 paired nights and ordinary least-squares slopes of 1.191–1.217. The Theil–Sen estimates are 1.197–1.215. Restricting each band to its most frequently sampled ZTF object identifier gives 286 nights, slope 1.219 (Theil–Sen 1.218). This is a robustness check, not an independent data set or a formal uncertainty interval; correlated stellar variability and survey calibration remain relevant. The two-band variation is chromatic, compatible with extinction or stellar activity, and not compelling evidence of opaque occultation.

For the fixed 183 K model, the W2/W4 ratio is computed with the tabulated WISE photon response. Using all 19.55 mJy of the W4 detection as a conservative normalization for the thermal component gives 0.00414 mJy in W2, versus 1.12483 mJy peak-to-peak in later visits (272 times larger). This is not an upper bound on arbitrary time-varying thermal models: the temperature, normalization and additional components could change after 2010. It is a consistency check on the specific cool component inferred from W3/W4. Likewise, the ELG-1 W1/W2 flux-variation slope is 0.717, compared with 0.319 for fixed-temperature 547 K area-only variability. The observations do not require engineering in either case.

The centroid-fit sensitivity ranges (relative to the fitted W1 position, not directly to the Gaia position) are:

| Target | W3 baseline (range), arcsec | W4 baseline (range), arcsec |
|---|---:|---:|
| ELG-1 | 0.106 (0.078–0.157) | 2.019 (1.783–2.733) |
| ELG-4 | 0.166 (0.164–0.186) | 0.377 (0.318–0.525) |
| ELG-5 | 0.784 (0.734–1.005) | 3.548 (3.039–5.907) |

These are model-sensitivity ranges from the earlier image-fit run, not statistical error bars. They support the existing independent W3 replication of ELG-1, the priority of ELG-4 for high-resolution imaging, and caution about ELG-5's W4 assignment. They do not establish common proper motion at 12–22 μm. The small-area catalog alignment calculation is also not a posterior contamination probability for a selected candidate; sub-beam, uncataloged or blended contaminants and the original search's trials must be considered.

The raw files and original image-fitting script are retained for reproduction; the tabular checks were rerun for this proposed correction. The analysis is AI-assisted and intended for independent review. No subjective probability of a technosignature is asserted in this contribution.

To independently rebuild the full-catalog rank, run `python rank_mizuki.py --download` (network required) or supply a previously downloaded full TSV as its positional argument. The target-only extract is insufficient to rebuild the complete ranking. The tabular test verifies the target record against the included derived rank table; it does not replace the full-catalog rebuild.
