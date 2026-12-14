"""Rebuild the W3-excess ranking from the complete Mizuki et al. VizieR table.

Download the full TSV using the URL in sources.csv or pass --download to
retrieve it. All Gaia identifiers are read as text, without float conversion.
"""
import argparse
import csv
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
SOURCE_ID = '1227155036451758208'


def rank_rows(stream):
    """Return (Gaia ID, observed/model W3 ratio) sorted by decreasing ratio."""
    rows = csv.DictReader((line for line in stream if line.strip() and not line.startswith('#')), delimiter='\t')
    ranked = []
    for row in rows:
        if row.get('DebrisW3', '').strip() != '1':
            continue
        sid = row['GaiaEDR3'].strip()
        observed, model = float(row['FW3']), float(row['FmodW3'])
        if not sid.isdecimal() or model <= 0:
            raise ValueError(f'Unexpected W3-flagged row: {row}')
        ranked.append((sid, observed/model))
    return sorted(ranked, key=lambda entry: entry[1], reverse=True)


def main():
    """Read or download the source table, validate and write the ranked CSV."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('table', nargs='?', type=Path, help='Full VizieR TSV')
    parser.add_argument('--download', action='store_true', help='Fetch full table using the recorded query')
    parser.add_argument('--output', type=Path, default=Path('Mizuki_W3_rank_rebuilt.csv'))
    args = parser.parse_args()
    if bool(args.table) == args.download:
        parser.error('Provide a local table or --download, not both')
    if args.download:
        with (ROOT/'sources.csv').open() as stream:
            url = next(row['url'] for row in csv.DictReader(stream) if row['file']=='Mizuki_W3_rank.csv')
        with urlopen(url, timeout=120) as response:
            ranked = rank_rows(response.read().decode('utf-8').splitlines())
    else:
        with args.table.open() as stream:
            ranked = rank_rows(stream)
    assert len(ranked) == 373, f'Expected the complete 373-source W3 sample, got {len(ranked)}'
    assert len({sid for sid, _ in ranked}) == len(ranked), 'Duplicate Gaia IDs'
    assert ranked[6][0] == SOURCE_ID
    with args.output.open('w', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(['rank', 'Gaia EDR3 source', 'W3_observed_to_photosphere'])
        writer.writerows((i, f'Gaia EDR3 {sid}', f'{ratio:.7f}') for i, (sid, ratio) in enumerate(ranked, 1))
    print(f'ELG-4 rank: 7/{len(ranked)}, observed/model ratio {ranked[6][1]:.6f}')


if __name__ == '__main__':
    main()
