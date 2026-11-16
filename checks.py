"""Consistency checks for Table 6 of Wu et al. 2020 (Int J Environ Res Public Health 17(2), 458).
Checks 1-3 need no generator; 4-7 use NumPy's seed-5489 stream only to look for further matches."""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(next(HERE.glob('*-vrp-waste-bins.csv')), encoding='utf-8')))
pts = rows[1:]
W = np.array([float(r['Amount of Waste']) for r in pts])
X = np.array([float(r['X Coordinate']) for r in pts])
Y = np.array([float(r['Y Coordinate']) for r in pts])

print('1. Amount of Waste = 0.6 x a two-decimal number')
orig = W / 0.6
dev = np.abs(orig - np.round(orig, 2))
print(f'   Amount/0.6 is a two-decimal number (within 1e-6) for {int((dev < 1e-6).sum())} of 30 points;'
      f' range {orig.min():.2f} to {orig.max():.2f}')
print(f'   sum of Amount of Waste = {W.sum():.3f} (Table 9, WFL = 0: TCW 13,428)')
print(f'   all 30 values end in a multiple of 0.006 at 3 decimals: '
      f'{bool(np.all(np.abs(np.round(W / 0.006) * 0.006 - W) < 1e-6))}')

print('\n2. Table 9 summaries recomputed from the Table 6 amounts (capacity 2000 kg, as stated in 5.2.1)')
w = {i + 1: v for i, v in enumerate(W)}
routes = [(11, 3, 29, 4), (23, 26, 9, 5), (20, 17, 18, 14, 8), (12, 24, 25, 30), (7, 28, 10, 6),
          (16, 22, 15, 2), (27, 19, 21, 1, 13)]
loads = [sum(w[i] for i in r) for r in routes]
print(f'   WFL = 0 routes: {sum(len(r) for r in routes)} bins, all distinct 1-30: '
      f'{sorted(sum(routes, ())) == list(range(1, 31))}; route loads '
      f'{", ".join(f"{x:.1f}" for x in loads)} kg (max {max(loads):.1f} <= 2000)')
t9 = {'0.9': (5010, 3, 350, 37, 83, 0.06983), '0.8': (6007, 4, 460, 45, 75, 0.07659),
      '0.75': (7385, 5, 583, 55, 74, 0.07889), '0.7': (9550, 5, 632, 71, 96, 0.06618),
      '0.65': (9952, 6, 728, 74, 83, 0.07312), '0.6': (11434, 6, 776, 85, 95, 0.06791),
      '0': (13428, 7, 945, 100, 96, 0.07035)}
print('   WFL   TCW   N   TCWp(paper/calc)  T(paper/calc)  UC(paper/calc)')
for k, (tcw, N, C, p, t, uc) in t9.items():
    print(f'   {k:>4} {tcw:>6} {N:>2}   {p:>3}% / {100 * tcw / 13428:5.1f}%   {t:>3}% / {100 * tcw / (N * 2000):5.1f}%'
          f'   {uc:.5f} / {C / tcw:.5f}')

print('\n3. Printed precision')
print('   X and Y have at most 2 decimals; min/max X %.2f/%.2f, Y %.2f/%.2f (all within 0-5): %s'
      % (X.min(), X.max(), Y.min(), Y.max(), bool(max(X.max(), Y.max()) < 5 and min(X.min(), Y.min()) >= 0)))

s = np.random.RandomState(5489).random_sample(30000)

print('   chance a given cell equals its slot value by luck: 0.01/5 = 1 in 500')

print('\n4. How well does "300 + 300u" (waste without the intermediate rounding) do?')
u = s[2710:2740]
a = np.round(0.6 * (500 + 500 * u), 3)
b = np.round(np.round(500 + 500 * u, 2) * 0.6, 3)
print(f'   0.6*(500+500u) rounded to 3 decimals: {int((np.abs(a - W) < 1e-9).sum())} of 30 equal the printed value')
print(f'   round(500+500u, 2)*0.6 rounded to 3 decimals: {int((np.abs(b - W) < 1e-9).sum())} of 30')

print('\n5. Depot (2.3, 2.12): any pair of draws 32 apart (the X-to-Y block distance) in the first 29,968 draws?')
r = np.round(5 * s, 2)
hits = [i for i in range(len(s) - 32) if abs(r[i] - 2.3) < 1e-9 and abs(r[i + 32] - 2.12) < 1e-9]
print(f'   X=2.3: {int((np.abs(r - 2.3) < 1e-9).sum())} positions; Y=2.12: {int((np.abs(r - 2.12) < 1e-9).sum())} positions; '
      f'pairs 32 apart: {hits}')

print('\n6. The five coordinate cells that differ from their slot: does the printed value appear in either coordinate block?')
SLOT = [0, 1, 2] + list(range(4, 19)) + [3] + list(range(20, 31))
bx = np.round(5 * s[8398:8429], 2)
by = np.round(5 * s[8430:8461], 2)
for col, arr, start, blk, p in [('X', X, 8398, bx, 21), ('X', X, 8398, bx, 24), ('X', X, 8398, bx, 29),
                                ('Y', Y, 8430, by, 24), ('Y', Y, 8430, by, 29)]:
    v = arr[p - 1]
    inx = [8398 + i for i in range(31) if abs(bx[i] - v) < 1e-9]
    iny = [8430 + i for i in range(31) if abs(by[i] - v) < 1e-9]
    print(f'   point {p} {col}: printed {v:.2f}, slot value {blk[SLOT[p - 1]]:.2f} (draw {start + SLOT[p - 1]}); '
          f'printed value found in the X block at {inx}, in the Y block at {iny}')

print('\n7. Table 2 (worked example of the particle encoding of section 4.2): not from the seed-5489 stream')
T2 = list(csv.DictReader(open(HERE / 'table2_particle_encoding.csv', encoding='utf-8')))
t2 = np.array([float(r['Part 3 (random 0-1)']) for r in T2])
for seed in (5489, 0):
    ss = np.random.RandomState(seed).random_sample(30000)
    r4 = np.round(ss, 4)
    best = max(sum(abs(r4[i + k] - t2[k]) < 1e-9 for k in range(10)) for i in range(len(ss) - 10))
    print(f'   seed {seed}, first 30,000 draws: best run of 10 consecutive draws matches {best} of 10 values')

print('\n8. The unused slot and the neighbouring draws')
print(f'   unused slot 20 of the blocks (draws 8417 and 8449, 0-based): X {5 * s[8417]:.4f} -> {5 * s[8417]:.2f}, '
      f'Y {5 * s[8449]:.4f} -> {5 * s[8449]:.2f}; printed depot: ({rows[0]["X Coordinate"]}, {rows[0]["Y Coordinate"]})')
print(f'   draws 8397 and 8429 (the neighbours of the X block): {5 * s[8397]:.2f} and {5 * s[8429]:.2f}; '
      f'draw 8461, after the Y block: {5 * s[8461]:.2f}')
print('   first five "original" amounts (Amount/0.6): ' + ', '.join(f'{v:.2f}' for v in orig[:5]))
print('\n9. Table 2 is internally consistent; the text sub-paths follow from it')
v = [int(r['Part 1 (vehicle)']) for r in T2]
p4 = [int(r['Part 4 (visiting order)']) for r in T2]
print(f'   Part 4 = bins sorted by ascending Part 3: {list(np.argsort(t2, kind="stable") + 1) == p4}')
print('   (Part 4 is the argsort of Part 3: its first entry, bin 5, has the smallest value, 0.0735)')
# The text's sub-paths come out when Part 4 is read as the order number of each bin instead
paths = {k: sorted((b for b in range(1, 11) if v[b - 1] == k), key=lambda b: p4[b - 1]) for k in (1, 2, 3)}
print('   sub-paths when Part 4 is read as each bin\'s order number: ' + '; '.join(f'{k}: 0-' + '-'.join(map(str, b)) + '-0' for k, b in paths.items()))
print('   text: sub-path1 0-4-10-3-9-0, sub-path 2 0-7-2-5-0, sub-path 3 0-8-6-1-0; equal: '
      f'{paths == {1: [4, 10, 3, 9], 2: [7, 2, 5], 3: [8, 6, 1]}}')
print('   Part 1 is a vehicle number 1-3 for each of 10 bins: chance of one specific sequence = 3**-10 = '
      f'{3.0 ** -10:.2e}; Part 3 is ten 4-decimal values: chance of one specific set = 1e-40')
