"""Reproduce the ELG-1, ELG-4 and ELG-5 infrared checks from the included data."""
import json
import pandas as pd
from scipy.stats import linregress, theilslopes
from pathlib import Path
from functools import lru_cache
import csv
import io
import tarfile
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parent
FWHM = {1: 6.1, 2: 6.4, 3: 6.5, 4: 12.0}


@lru_cache(maxsize=80)
def pixels(path, ra, dec, band):
    """Get east and north in arcsec and unWISE counts as three [height,width] arrays."""
    with tarfile.open(ROOT / path) as tar:
        # Some targets have overlapping tiles. Choose a single largest available patch.
        files = [f for f in tar.getmembers() if f"w{band}-img-m.fits" in f.name]
        chosen = max(files, key=lambda f: f.size)
        with fits.open(io.BytesIO(tar.extractfile(chosen).read())) as hdus:
            image = hdus[0].data.astype(float)
            wcs = WCS(hdus[0].header).celestial
            y, x = np.indices(image.shape)
            a, d = wcs.pixel_to_world_values(x, y)
    return (a - ra) * 3600 * np.cos(np.radians(dec)), (d - dec) * 3600, image


def center(source, band, radius=15, plane=False, scale=1.0):
    """Return fitted east/north arcsec [2] relative to AllWISE, with sky marginalized."""
    _, path, ra, dec, _ = source
    east, north, image = pixels(path, ra, dec, band)
    mask = (np.hypot(east, north) < radius) & np.isfinite(image)
    x, y, z = east[mask], north[mask], image[mask]
    sigma = FWHM[band] * scale / np.sqrt(8 * np.log(2))
    sky = np.median(z)

    def residual(p):
        """Return unweighted model minus data [number of fitted pixels]."""
        amp, dx, dy, level, *slope = p
        sky_model = level + (x * slope[0] + y * slope[1] if plane else 0)
        return sky_model + amp * np.exp(-((x-dx)**2 + (y-dy)**2)/(2*sigma**2)) - z

    start = [max(z.max()-sky, 1e-6), 0., 0., sky] + [0.] * (2 * plane)
    lower = [0, -radius, -radius, -np.inf] + [-np.inf] * (2 * plane)
    upper = [np.inf, radius, radius, np.inf] + [np.inf] * (2 * plane)
    result = least_squares(residual, start, bounds=(lower, upper), x_scale="jac")
    if not result.success:
        raise RuntimeError(f"Fit failed for {source[0]} W{band}: {result.message}")
    return result.x[1:3]


def compare(source, band, radius=15, plane=False, scale=1.0):
    """Compute one band's relative position and radial offset from the W1 fit."""
    dx, dy = center(source, band, radius, plane, scale) - center(source, 1, radius, plane, scale)
    return dict(AllWISE=source[0], W3_snr=source[-1], band="W"+str(band),
                radius_arcsec=radius, background="plane" if plane else "constant",
                FWHM_scale=scale, east_arcsec=round(dx, 4), north_arcsec=round(dy, 4),
                radial_offset_arcsec=round(np.hypot(dx, dy), 4))


def save(name, rows):
    """Save the measured comparisons, preserving four decimals for reproducibility."""
    with (ROOT / name).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def get_target(i):
    """Cross-check AllWISE photometry and return the closest catalog entry."""
    text=(ROOT/f"data/aw{i}.tsv").read_text().splitlines()
    rows=list(csv.DictReader([l for l in text if l.strip() and not l.startswith("#")],delimiter="\t"))[2:]
    w=min(rows,key=lambda r:float(r["_r"]))
    meta=json.loads((ROOT/f"data/meta{i}.json").read_text())
    assert w["AllWISE"] == meta["allwise"]["designation"]
    for j in range(1,5):
        assert float(w[f"W{j}mag"]) == meta["allwise"][f"w{j}mpro"]
    return w


def band_flux(temp, band):
    """Compute relative band-averaged Fν using the published WISE photon response."""
    lam, response=np.loadtxt(ROOT/f"data/band{band}.txt",usecols=(0,1),unpack=True)
    # The common physical normalization cancels in colors. A photon counter
    # measures a signal proportional to integral(F_nu * R * dλ / λ).
    weight=response/lam
    spectrum=lam**-3 / np.expm1(14387.7688/(lam*temp))
    return np.trapezoid(weight*spectrum,lam)/np.trapezoid(weight,lam)


def optical():
    """Compare nightly ZTF colors, then match red-band medians to NEOWISE visits."""
    def good(b):
        """Apply light-curve quality cuts before nearest-time matching."""
        z=pd.read_csv(ROOT/f"data/ztf4_{b}.csv")
        z=z[(z.catflags==0)&(z.magerr<.1)&(z.chi<3)&(abs(z.sharp)<.2)]
        return z.sort_values("mjd")[["mjd","mag"]]
    g,r=good("g"),good("r")
    pairs=pd.merge_asof(g,r,on="mjd",tolerance=.2,direction="nearest",suffixes=("_g","_r")).dropna()
    nightly=pairs.groupby(np.floor(pairs.mjd)).median().reset_index(drop=True)
    nightly.to_csv(ROOT/"ELG4_optical_pairs.csv",index=False)
    print("Good g, r rows and paired nights:",len(g),len(r),len(nightly))
    print("g vs r slope, least squares and Theil-Sen:",linregress(nightly.mag_r,nightly.mag_g).slope,
          theilslopes(nightly.mag_g,nightly.mag_r).slope)
    v=pd.read_csv(ROOT/"data/nw4.csv")
    raw=pd.read_csv(ROOT/"data/ELG4_NEOWISE.csv")
    raw=raw.loc[raw.qual_frame>0].sort_values("mjd")
    # Consecutive scans within each visit are separated by much less than ten days.
    visits=raw.groupby((raw.mjd.diff()>10).cumsum())[["w1mpro","w2mpro"]].median()
    np.testing.assert_allclose(visits.to_numpy(),v[["w1_med","w2_med"]].to_numpy(),rtol=0,atol=1e-8)
    print("Verified",len(visits),"ELG-4 visits from",len(raw),"quality-selected exposures")
    v["red"]= [r.mag[abs(r.mjd-m)<=30].median() for m in v.mjd]
    matched=v[["mjd","red","w1_med","w2_med"]].dropna()
    matched.to_csv(ROOT/"ELG4_paired_visits.csv",index=False)
    print("Matched visits:",len(matched), "correlations:",matched.corr().loc["red",["w1_med","w2_med"]].to_dict())
    return np.ptp(171790*10**(-.4*v.w2_med.to_numpy()))


def main():
    """Write offsets, observed fluxes and the ELG-4 cool-component check."""
    baseline,checks,summary=[],[],[]
    for i in (1,4,5):
        w=get_target(i)
        s=(w["AllWISE"],f"data/img{i}.tgz",float(w["RAJ2000"]),float(w["DEJ2000"]),float(w["snr3"]))
        row={"object":f"ELG-{i}","AllWISE":s[0]}
        for b,zp in enumerate((309540,171790,31674,8363),1):
            row[f"W{b}_mJy"]=round(zp*10**(-.4*float(w[f"W{b}mag"])),5)
            row[f"W{b}_SNR"]=float(w[f"snr{b}"])
        for b in (3,4):
            fit=compare(s,b)
            baseline.append(fit)
            row[f"W{b}_vs_W1_arcsec"]=fit["radial_offset_arcsec"]
            for rad in (12,15,19,22):
                for plane in (False,True):
                    for scale in (.9,1.,1.1):
                        checks.append(compare(s,b,rad,plane,scale))
        summary.append(row)
    save("observations.csv",summary)
    save("baseline.csv",baseline)
    save("sensitivity.csv",checks)
    span=optical()
    save("ELG4_thermal_test.csv", [dict(temperature_K=t,measured_W2_span_mJy=span,
        W2_estimate_if_all_W4_thermal_mJy=summary[1]["W4_mJy"]*band_flux(t,2)/band_flux(t,4))
        for t in (180,183,186,190,195,200)])
    data=pd.read_csv(ROOT/"data/nw1.csv")
    ratio=linregress(171790*10**(-.4*data.w2_med),309540*10**(-.4*data.w1_med))
    print("ELG-1 W2 range in magnitudes:",np.ptp(data.w2_med.to_numpy()))
    print("ELG-1 slope W1 vs W2 in flux, and fixed 547 K ratio:",ratio.slope,band_flux(547,1)/band_flux(547,2))


if __name__=="__main__":
    main()
