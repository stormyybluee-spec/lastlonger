"""Compute dated warning signals for the 2008 case file from official public files.

Usage: python3 -I compute_signals.py <records_dir> [--json out.json]

Reads (all official publishers, fetched 27 December 2026):
  fhfa_hpi_po_us_and_census.txt   FHFA purchase-only house price index, quarterly
  cboe_VIX_History.csv            Cboe VIX daily history
  fed_chargeoff_delallsa.htm      Federal Reserve delinquency rates, all banks, seasonally adjusted
  ust_yields_2005..2008.csv       US Treasury daily par yield curve

Important: these are today's files, so revised data. Phase 4 must redo the tests
on data as it was known at the time (vintage data). Thresholds below were set
before looking at the results and are simple on purpose.
"""
import csv, datetime as dt, html, json, re, sys
from pathlib import Path

rec = Path(sys.argv[1])
out = {}

# A. House prices: FHFA purchase-only index, United States, seasonally adjusted
rows = []
with open(rec / 'fhfa_hpi_po_us_and_census.txt', encoding='utf-8') as f:
    rd = csv.DictReader(f, delimiter='\t')
    for r in rd:
        if r['division'].upper() in ('USA', 'US', 'USA_OR_CENSUS', 'UNITED STATES'):
            rows.append((int(r['year']), int(r['qtr']), float(r['index_po_seasonally_adjusted'])))
divs = None
if not rows:
    with open(rec / 'fhfa_hpi_po_us_and_census.txt', encoding='utf-8') as f:
        divs = sorted({r['division'] for r in csv.DictReader(f, delimiter='\t')})
    raise SystemExit(f'no US rows, divisions: {divs}')
rows.sort()
idx = {(y, q): v for y, q, v in rows}
yoy = {}
for (y, q), v in idx.items():
    if (y - 1, q) in idx:
        yoy[(y, q)] = 100 * (v / idx[(y - 1, q)] - 1)
boom = {k: g for k, g in yoy.items() if 2000 <= k[0] <= 2008}
peak_g = max(boom, key=boom.get)
level_peak = max((k for k in idx if 2000 <= k[0] <= 2009), key=lambda k: idx[k])
first_neg = min(k for k, g in yoy.items() if k > peak_g and g < 0)
first_10 = min((k for k, g in yoy.items() if k[0] >= 2000 and g >= 10), default=None)
trough_after = min((k for k in idx if k > level_peak and k[0] <= 2013), key=lambda k: idx[k])
out['house_prices'] = {
    'first_quarter_yoy_at_or_above_10pct': first_10, 'yoy_at_first_10': round(yoy[first_10], 2) if first_10 else None,
    'peak_yoy_quarter': peak_g, 'peak_yoy_pct': round(boom[peak_g], 2),
    'level_peak_quarter': level_peak, 'first_negative_yoy_quarter': first_neg, 'yoy_then': round(yoy[first_neg], 2),
    'trough_quarter': trough_after, 'peak_to_trough_pct': round(100 * (idx[trough_after] / idx[level_peak] - 1), 1),
}

# B. VIX: calm before the storm, and the first jumps
vix = []
with open(rec / 'cboe_VIX_History.csv', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        d = dt.datetime.strptime(r['DATE'], '%m/%d/%Y').date()
        vix.append((d, float(r['CLOSE'])))
def window(a, b):
    return [(d, v) for d, v in vix if a <= d <= b]
calm = window(dt.date(2006, 1, 1), dt.date(2007, 2, 26))
low = min(calm, key=lambda x: x[1])
first20 = next((d, v) for d, v in vix if d >= dt.date(2007, 1, 1) and v >= 20)
first30 = next((d, v) for d, v in vix if d >= dt.date(2007, 1, 1) and v >= 30)
out['vix'] = {
    'days_2006_to_26feb2007': len(calm), 'days_below_12': sum(1 for _, v in calm if v < 12),
    'lowest_close': [low[0].isoformat(), low[1]],
    'first_close_at_or_above_20_in_2007': [first20[0].isoformat(), first20[1]],
    'first_close_at_or_above_30_after_2006': [first30[0].isoformat(), first30[1]],
    'max_2008': max(window(dt.date(2008, 1, 1), dt.date(2008, 12, 31)), key=lambda x: x[1]),
}
out['vix']['max_2008'] = [out['vix']['max_2008'][0].isoformat(), out['vix']['max_2008'][1]]

# C. Bank residential mortgage delinquency (Federal Reserve, all banks, SA)
h = open(rec / 'fed_chargeoff_delallsa.htm', encoding='utf-8', errors='ignore').read()
dq = {}
for r in re.findall(r'<tr[^>]*>(.*?)</tr>', h, re.S):
    cells = [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', c))).strip() for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', r, re.S)]
    m = re.match(r'(\d{4}):(\d)$', cells[0]) if cells else None
    if m and len(cells) >= 3 and re.match(r'^\d+(\.\d+)?$', cells[2]):
        dq[(int(m.group(1)), int(m.group(2)))] = float(cells[2])  # column order: all real estate, residential, ...
pre = {k: v for k, v in dq.items() if (2003, 1) <= k <= (2006, 4)}
tr = min(pre, key=pre.get)
cross = min(k for k, v in dq.items() if k > tr and v >= pre[tr] + 0.5)
out['bank_residential_delinquency'] = {
    'trough_quarter': tr, 'trough_pct': pre[tr], 'first_quarter_trough_plus_0_5pp': cross, 'level_then': dq[cross],
    '2007q2': dq[(2007, 2)], '2008q4': dq[(2008, 4)], 'peak': max(dq.items(), key=lambda kv: kv[1]),
}

# D. Yield curve: 10-year minus 3-month Treasury
yc = []
for y in (2005, 2006, 2007, 2008):
    with open(rec / f'ust_yields_{y}.csv', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            try:
                d = dt.datetime.strptime(r['Date'], '%m/%d/%Y').date()
                yc.append((d, float(r['10 Yr']) - float(r['3 Mo'])))
            except (ValueError, KeyError):
                pass
yc.sort()
inv = [(d, s) for d, s in yc if s < 0]
# first date that starts a run of at least 10 inverted trading days
run_start = None
for i, (d, s) in enumerate(yc):
    if s < 0 and all(x[1] < 0 for x in yc[i:i + 10]):
        run_start = (d, s); break
last_inv = max(d for d, s in inv if d.year <= 2007)
out['yield_curve_10y_3m'] = {
    'first_inverted_day': [inv[0][0].isoformat(), round(inv[0][1], 2)],
    'first_10_day_inversion_starts': [run_start[0].isoformat(), round(run_start[1], 2)] if run_start else None,
    'inverted_days_2006_2007': sum(1 for d, s in inv if d.year in (2006, 2007)),
    'deepest': [min(inv, key=lambda x: x[1])[0].isoformat(), round(min(inv, key=lambda x: x[1])[1], 2)],
    'last_inverted_day_2007': last_inv.isoformat(),
}

def tojson(o):
    if isinstance(o, tuple): return '%dQ%d' % o if len(o) == 2 and o[1] <= 4 and o[0] > 1900 else list(o)
    return o
def walk(o):
    if isinstance(o, dict): return {k: walk(v) for k, v in o.items()}
    if isinstance(o, list): return [walk(v) for v in o]
    if isinstance(o, tuple):
        if len(o) == 2 and isinstance(o[0], tuple): return [tojson(o[0]), o[1]]
        return tojson(o)
    return o
res = walk(out)
print(json.dumps(res, indent=1))
if '--json' in sys.argv:
    Path(sys.argv[sys.argv.index('--json') + 1]).write_text(json.dumps(res, indent=1) + '\n', encoding='utf-8')
