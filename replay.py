"""Regenerate Table 4 of Chintham et al., Cureus 17(5), 2025 (doi 10.7759/cureus.83722).

One NumPy program, seeded once, drawn in order, reproduces three columns of Table 4:

    rs = np.random.RandomState(42)            # np.random.seed(42)
    correct = rs.randint(60, 180, 19)         # 'Correct Responses (n=200)'
    chi2    = rs.uniform(5, 25, 19)           # 'Chi-square (X2)'
    p       = rs.uniform(0.001, 0.05, 19)     # 'p-value'

Two more columns follow from the counts: 'Incorrect Responses' = 200 - correct and
'Correct Responses (%)' = correct * 100 / 200.

Each published cell is compared with the generator's exact output: counts must be equal, chi-square
must equal the generated value rounded to 2 decimals, p-value rounded to 3 decimals.
Writes compare.csv; exits non-zero on any mismatch.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'PMC12144924-osteoporosis-awareness.csv', encoding='utf-8')))
n = len(rows)  # 19 items (Q7-Q25)

rs = np.random.RandomState(42)
correct = rs.randint(60, 180, n)
chi2 = rs.uniform(5, 25, n)
p = rs.uniform(0.001, 0.05, n)
incorrect = 200 - correct
pct = correct * 100 / 200

C_COR, C_INC, C_PCT = 'Correct Responses (n=200)', 'Incorrect Responses (n=200)', 'Correct Responses (%)'
C_CHI, C_P = 'Chi-square (X²)', 'p-value'
cols = [  # column, generated values, decimals printed (None = integer count), generated directly or derived
    (C_COR, correct, None, 'generated'),
    (C_CHI, chi2, 2, 'generated'),
    (C_P, p, 3, 'generated'),
    (C_INC, incorrect, None, 'derived'),
    (C_PCT, pct, 1, 'derived'),
]


def fmt_diff(d):
    return '0' if d == 0 else f'{d:.2e}'


out, ok = [], {'generated': [0, 0], 'derived': [0, 0]}
for i, r in enumerate(rows):
    rec = {'Q. No.': r['Q. No.'], 'Knowledge Area': r['Knowledge Area']}
    for name, gen, dec, kind in cols:
        pub = float(r[name])
        g = gen[i]
        if dec is None:
            good = pub == g
            d = pub - float(g)
        else:
            good = abs(pub - g) <= 0.5 * 10 ** -dec + 1e-9 if kind == 'generated' else pub == g
            d = pub - float(g)
        ok[kind][0] += bool(good)
        ok[kind][1] += 1
        rec[f'{name}_published'] = r[name]
        rec[f'{name}_generated'] = repr(float(g)) if dec is not None else str(int(g))
        rec[f'{name}_diff'] = fmt_diff(d)
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]), lineterminator='\n')
    w.writeheader()
    w.writerows(out)

g_ok, g_n = ok['generated']
d_ok, d_n = ok['derived']
print(f'Generated columns (Correct Responses, Chi-square, p-value): {g_ok} of {g_n} cells reproduced')
print(f'Derived columns (Incorrect Responses, Correct Responses %): {d_ok} of {d_n} cells reproduced')
print(f'{g_ok + d_ok} of {g_n + d_n} cells reproduced.')
sys.exit(0 if (g_ok, d_ok) == (g_n, d_n) else 1)
