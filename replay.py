"""Regenerate Tables 6 and 2 of Wu et al. (Int J Environ Res Public Health 2020, 17(2), 458).

Table 6: NumPy's legacy Mersenne Twister (np.random.RandomState, seed 5489 = MATLAB's default
stream). Table 2: MATLAB's legacy v4 generator, rand('seed', 10), which NumPy cannot produce; its
draws 202-221 are read from matlab_v4_rand_seed10_draws202-221.txt (exported from MATLAB itself).

Recipe (MATLAB-style, 0-based stream positions):
    rng('default'); s = rand(8461,1);
    amount = round(500 + 500*s(2711:2740), 2) * 0.6      % Amount of Waste, points 1-30
    xs     = 5 * s(8399:8429);                           % X Coordinate, 31 draws
    ys     = 5 * s(8431:8461);                           % Y Coordinate, 31 draws
Coordinates are then assigned to points through the observed slot order SLOT below.

Table 2 recipe (MATLAB, legacy generator):
    rand('seed', 10); s = rand(222,1);
    part1 = ceil(3 * s(203:212));            % vehicle of each of 10 bins (V = 3)
    part3 = round(s(213:222), 4);            % "randomly generated between 0-1", 4 decimals
    [~, order] = sort(part3); part4 = order      % bin numbers by ascending part3; derived, not drawn

Writes compare.csv (published, generated = exact output before print rounding, diff = published
- generated) and exits non-zero unless every claimed cell equals the generated value rounded to
the printed precision. The five coordinate cells and the depot listed in NOT_CLAIMED are shown
in compare.csv but are not counted as reproduced.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CSV = next(HERE.glob('*-vrp-waste-bins.csv'))

SEED = 5489
WASTE_START, X_START, Y_START = 2710, 8398, 8430      # 0-based stream positions
N_PTS, N_SLOTS = 30, 31

# point p (1..30) -> slot (0-based) within the 31-draw X block and Y block. Points 1-3 take
# slots 0-2, point 19 takes slot 3, points 4-18 take slots 4-18, slot 19 is unused, and
# points 20-30 take slots 20-30. Observed from the table, not derived.
SLOT = [0, 1, 2] + list(range(4, 19)) + [3] + list(range(20, 31))
assert len(SLOT) == N_PTS

# cells whose printed value is not the generated value of their slot (see README, "Not explained")
NOT_CLAIMED = {('X Coordinate', 21), ('X Coordinate', 24), ('X Coordinate', 29),
               ('Y Coordinate', 24), ('Y Coordinate', 29)}

s = np.random.RandomState(SEED).random_sample(Y_START + N_SLOTS)
orig = np.round(500 + 500 * s[WASTE_START:WASTE_START + N_PTS], 2)   # "original data", 2 decimals
amount = orig * 0.6                                                    # "multiplied by 60%"
xs = 5 * s[X_START:X_START + N_SLOTS]
ys = 5 * s[Y_START:Y_START + N_SLOTS]

GEN = {'Amount of Waste': (amount, list(range(N_PTS)), 3),
       'X Coordinate': (xs, SLOT, 2),
       'Y Coordinate': (ys, SLOT, 2)}

pub = list(csv.DictReader(open(CSV, encoding='utf-8')))
rows, tally = [], {c: [0, 0, 0] for c in GEN}   # reproduced, claimed, not claimed and not reproduced
for p in range(0, N_PTS + 1):
    r = pub[p]
    out = {'Table': 'Table 6', 'Point': r['Point']}
    for col, (arr, slot, dp) in GEN.items():
        cell = r[col]
        if cell == '':
            out[f'{col}_published'] = out[f'{col}_generated'] = out[f'{col}_diff'] = ''
            continue
        v = float(cell)
        if p == 0:                                  # depot: no generated candidate
            out[f'{col}_published'], out[f'{col}_generated'], out[f'{col}_diff'] = cell, '', ''
            tally[col][2] += 1
            continue
        g = float(arr[slot[p - 1]])
        d = v - g
        out[f'{col}_published'] = cell
        out[f'{col}_generated'] = repr(g)
        out[f'{col}_diff'] = '0' if d == 0 else f'{d:.2e}'
        match = abs(round(g, dp) - v) < 1e-9
        if (col, p) in NOT_CLAIMED:
            assert not match, (col, p)
            tally[col][2] += 1
        else:
            tally[col][1] += 1
            tally[col][0] += match
            if not match:
                print(f'MISMATCH {col} point {p}: published {cell}, generated {g!r}')
    rows.append(out)

# ---- Table 2: allocation of 10 smart waste bins (particle encoding example) ----------------
T2CSV = HERE / 'table2_particle_encoding.csv'
T2_FILE = HERE / 'matlab_v4_rand_seed10_draws202-221.txt'    # draws 202-221 (0-based) of rand('seed',10)
d = np.loadtxt(T2_FILE, ndmin=1)
assert d.size == 20
u1, u3 = d[:10], d[10:]
t2pub = list(csv.DictReader(open(T2CSV, encoding='utf-8')))
order = np.argsort(u3, kind='stable') + 1                        # bin numbers, smallest draw first
T2 = [('Part 1 (vehicle)', np.ceil(3 * u1), 0),                  # ceil(V * rand), V = 3 vehicles
      ('Part 3 (random 0-1)', u3, 4),
      ('Part 4 (visiting order)', order.astype(float), 0)]        # derived from part 3
t2tally = {c: [0, 0] for c, _, _ in T2}
for b in range(10):
    r = t2pub[b]
    out = {'Table': 'Table 2', 'Point': r['Bin']}
    for col, arr, dp in T2:
        v = float(r[col])
        g = float(arr[b])
        dd = v - g
        out[f'{col}_published'] = r[col]
        out[f'{col}_generated'] = repr(g)
        out[f'{col}_diff'] = '0' if dd == 0 else f'{dd:.2e}'
        match = abs(round(g, dp) - v) < 1e-9
        t2tally[col][1] += 1
        t2tally[col][0] += match
        if not match:
            print(f'MISMATCH Table 2 {col} bin {b + 1}: published {r[col]}, generated {g!r}')
    rows.append(out)

cols = []
for r_ in rows:
    cols += [k for k in r_ if k not in cols]
with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, cols, restval='')
    w.writeheader()
    w.writerows(rows)

ok = n = 0
for col, (k_ok, k_n, k_other) in tally.items():
    extra = f'; {k_other} cell(s) printed but not generated by the slot (not counted)' if k_other else ''
    print(f'{col}: {k_ok} of {k_n} claimed cells reproduced{extra}')
    ok += k_ok
    n += k_n
for col, (k_ok, k_n) in t2tally.items():
    note = ' (derived: bins sorted by Part 3)' if col.startswith('Part 4') else ''
    print(f'Table 2 {col}: {k_ok} of {k_n} cells reproduced{note}')
    ok += k_ok
    n += k_n
print(f'\n{ok} of {n} claimed cells reproduced.')
sys.exit(0 if ok == n else 1)
