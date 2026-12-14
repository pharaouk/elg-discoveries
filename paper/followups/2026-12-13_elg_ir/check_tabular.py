"""Reproduce the catalog match, optical color slope, and WISE thermal checks.

Run from any directory with Python 3.10+, NumPy, pandas and SciPy. The full
unWISE image fits are separately implemented in check.py (requires Astropy).
"""
from pathlib import Path
import csv
import numpy as np
import pandas as pd
from scipy.integrate import trapezoid
from scipy.stats import linregress, theilslopes

ROOT = Path(__file__).resolve().parent
SOURCE = '1227155036451758208'


def good(band, dominant_only=False):
    """Return quality-selected ZTF epochs [n rows, 2 columns: MJD, mag]."""
    z = pd.read_csv(ROOT / f'data/ztf4_{band}.csv', dtype={'oid': str})
    z = z[(z.catflags == 0) & (z.magerr < .1) & (z.chi < 3) & (z.sharp.abs() < .2)]
    if dominant_only:
        z = z[z.oid == z.oid.value_counts().idxmax()]
    return z.sort_values('mjd')[['mjd', 'mag']]


def slope(tolerance, dominant_only=False):
    """Pair g/r measurements, bin by integer g MJD, and return count and slopes."""
    pairs = pd.merge_asof(good('g', dominant_only), good('r', dominant_only),
                          on='mjd', tolerance=tolerance, direction='nearest',
                          suffixes=('_g', '_r')).dropna()
    nights = pairs.groupby(np.floor(pairs.mjd)).median()
    return len(nights), linregress(nights.mag_r, nights.mag_g).slope, theilslopes(nights.mag_g, nights.mag_r).slope


def band_flux(temp, band):
    """Return relative photon-response-weighted blackbody F_nu in a WISE band."""
    lam, resp = np.loadtxt(ROOT / f'data/band{band}.txt', usecols=(0, 1), unpack=True)
    weight = resp / lam
    spec = lam**-3 / np.expm1(14387.7688 / (lam * temp))
    return trapezoid(weight * spec, lam) / trapezoid(weight, lam)


def catalog():
    """Check the exact EDR3 identifier, flags, observed/model W3 ratio and rank."""
    with (ROOT / 'data/Mizuki_2024_ELG4.tsv').open() as f:
        rows = list(csv.DictReader((l for l in f if l.strip() and not l.startswith('#')), delimiter='\t'))
    row, = [r for r in rows if r.get('GaiaEDR3', '').strip() == SOURCE]
    assert row['DebrisW3'].strip() == '1' and row['DebrisW4'].strip() == '0'
    ratio = float(row['FW3']) / float(row['FmodW3'])
    rank = pd.read_csv(ROOT / 'Mizuki_W3_rank.csv')
    assert len(rank) == 373 and rank.W3_observed_to_photosphere.is_monotonic_decreasing
    match = rank[rank['Gaia EDR3 source'] == f'Gaia EDR3 {SOURCE}'].iloc[0]
    assert int(match['rank']) == 7 and abs(match.W3_observed_to_photosphere - ratio) < 1e-6
    print(f'Mizuki et al. record {row["recno"].strip()}: W3 ratio {ratio:.6f}, rank 7/373 (derived table)')


def main():
    """Recompute published tabular results and verify robustness checks."""
    catalog()
    print('Quality-selected g/r:', len(good('g')), len(good('r')))
    for window in (.03, .05, .1, .2):
        n, ols, robust = slope(window)
        print(f'Window {window:.2f} d: {n} nights, OLS {ols:.4f}, Theil-Sen {robust:.4f}')
    n, ols, robust = slope(.2, True)
    print(f'Dominant OID only: {n} nights, OLS {ols:.4f}, Theil-Sen {robust:.4f}')
    assert n == 286 and ols > 1.15 and robust > 1.15
    raw = pd.read_csv(ROOT / 'data/ELG4_NEOWISE.csv')
    selected = raw[raw.qual_frame > 0].sort_values('mjd')
    visits = selected.groupby((selected.mjd.diff() > 10).cumsum())[['w1mpro','w2mpro']].median()
    v = pd.read_csv(ROOT / 'data/nw4.csv')
    np.testing.assert_allclose(visits.to_numpy(), v[['w1_med','w2_med']].to_numpy(), atol=1e-8, rtol=0)
    red = good('r')
    v['red'] = [red.mag[abs(red.mjd-m) <= 30].median() for m in v.mjd]
    matched = v[['red','w1_med','w2_med']].dropna()
    print(f'NEOWISE: {len(selected)}/{len(raw)} exposures, {len(visits)} visits, {len(matched)} optical matches')
    print('Pearson r:', matched.corr().loc['red', ['w1_med','w2_med']].to_dict())
    span = np.ptp(171790 * 10**(-.4*v.w2_med.to_numpy()))
    w4 = 8363 * 10**(-.4 * 6.578)
    thermal = w4 * band_flux(183, 2) / band_flux(183, 4)
    print(f'ELG-4 W2 span {span:.5f} mJy, 183 K thermal W2 {thermal:.6f} mJy, ratio {span/thermal:.1f}')
    assert span/thermal > 250
    nw1 = pd.read_csv(ROOT / 'data/nw1.csv')
    slope1 = linregress(171790*10**(-.4*nw1.w2_med), 309540*10**(-.4*nw1.w1_med)).slope
    print(f'ELG-1 W1/W2 flux-variation slope {slope1:.4f}, fixed 547 K ratio {band_flux(547,1)/band_flux(547,2):.4f}')


if __name__ == '__main__':
    main()
