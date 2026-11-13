"""Consistency checks for Table 4 of Chintham et al., Cureus 17(5), 2025. Needs numpy and scipy.

Everything here is recomputed from numbers printed in the paper (Tables 1-5, abstract, text)
or from the NumPy stream used in replay.py.
"""
import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'PMC12144924-osteoporosis-awareness.csv', encoding='utf-8')))
Q = [r['Q. No.'] for r in rows]
cor = np.array([int(r['Correct Responses (n=200)']) for r in rows])
inc = np.array([int(r['Incorrect Responses (n=200)']) for r in rows])
pct = np.array([float(r['Correct Responses (%)']) for r in rows])
chi = np.array([float(r['Chi-square (X²)']) for r in rows])
pv = np.array([float(r['p-value']) for r in rows])

print('1. Stream bookkeeping (NumPy legacy RandomState, seed 42)')
print('   randint(low, high, 19) reproduces the 19 printed counts exactly for:')
hits = []
for lo in range(0, 120):
    for hi in range(150, 260):
        if list(np.random.RandomState(42).randint(lo, hi, 19)) == list(cor):
            hits.append((lo, hi))
print('   (low, high) =', hits, f'  [{len(hits)} of {120 * 110} (low, high) pairs tried]')
for lo, hi in hits:
    rs = np.random.RandomState(42)
    rs.randint(lo, hi, 19)
    words = rs.get_state()[2]
    nxt = rs.uniform(5, 25, 3)
    ref = np.random.RandomState(42).random_sample(13)[10:13] * 20 + 5
    print(f'   randint({lo}, {hi}, 19): {words} 32-bit words consumed; '
          f'next uniform(5, 25) draws equal double-stream positions 10-12: {np.array_equal(nxt, ref)}')
print('   replay.py uses randint(60, 180, 19), i.e. counts 60..179; the paper gives no range.')

print('\n2. Derived columns')
print('   Incorrect = 200 - Correct in all rows:', bool((cor + inc == 200).all()))
print('   Correct (%) = Correct / 2 in all rows:', bool((cor / 2 == pct).all()))
print(f'   Counts range {cor.min()}-{cor.max()}; chi-square {chi.min()}-{chi.max()}; '
      f'p-values {pv.min()}-{pv.max()} (all 19 below 0.05: {bool((pv < 0.05).all())})')

print('\n3. Table 2 (descriptive statistics of the 19 item-wise correct-response rates) from Table 4 percentages')
q = np.percentile(pct, [25, 50, 75])
print(f'   Count {len(pct)} (printed 19); mean {pct.mean():.2f} (printed 65.89); SD (n-1) {pct.std(ddof=1):.2f} (printed 17.27)')
print(f'   min {pct.min():.2f} (printed 31.00); max {pct.max():.2f} (printed 88.00)')
print(f'   Q1 {q[0]:.2f} (printed 57.75); median {q[1]:.2f} (printed 67.00); Q3 {q[2]:.2f} (printed 78.25)')
meths = [m for m in ('linear', 'lower', 'higher', 'midpoint', 'nearest', 'weibull', 'hazen', 'median_unbiased',
                     'normal_unbiased', 'inverted_cdf', 'averaged_inverted_cdf', 'closest_observation',
                     'interpolated_inverted_cdf')
         if np.allclose(np.percentile(pct, [25, 50, 75], method=m), [57.75, 67.0, 78.25])]
print('   NumPy percentile methods giving (57.75, 67.00, 78.25):', meths or 'none')

print('\n4. Table 4 chi-square against p-value')
print('   Spearman correlation of chi-square with p-value across the 19 items: '
      f'{stats.spearmanr(chi, pv)[0]:.2f} (a larger chi-square should go with a smaller p-value)')
for df in (1, 2, 3):
    agree = int(sum(abs(stats.chi2.sf(c, df) - p) <= 0.0005 + 1e-9 for c, p in zip(chi, pv)))
    print(f'   rows where the p-value of the printed chi-square with df={df} equals the printed p-value: {agree} of 19')
gof = np.array([stats.chisquare([a, 200 - a])[0] for a in cor])
print('   one-variable chi-square of (correct, incorrect) against 50:50, rows within 0.01 of the printed value:',
      int((abs(gof - chi) < 0.01).sum()), 'of 19')
print('   (Methods: chi-square tests relate awareness level to demographic variables; Table 4 reports one value per item.)')

print('\n5. Table 3 chi-square values recomputed from the printed counts (Pearson, no correction)')
T3 = {'Age': ([[49, 0], [72, 42], [12, 25]], 44.5),
      'Educational Status': ([[42, 0], [76, 0], [15, 52], [0, 15]], 147.7),
      'Occupation Status': ([[89, 0], [44, 67]], 80.7),
      'Socioeconomic Status': ([[97, 0], [36, 45], [0, 22]], 110.2),
      'Type of diet': ([[62, 0], [71, 67]], 45.26),
      'Family history of osteoporosis': ([[43, 0], [90, 67]], 25.5)}
for k, (t, printed) in T3.items():
    c, p, df, _ = stats.chi2_contingency(np.array(t), correction=False)
    yates = f"{stats.chi2_contingency(np.array(t), correction=True)[0]:.2f}" if np.array(t).shape == (2, 2) else 'n/a'
    dec = len(str(printed).split('.')[1])
    trunc = int(c * 10 ** dec) / 10 ** dec
    print(f'   {k}: computed {c:.4f} (printed {printed}); equals computed truncated to {dec} decimals: {trunc == printed}; '
          f'df={df}; p={p:.1e}; with Yates {yates}')

print('\n6. Values quoted in the text and abstract against Table 4')
txt = {'Q10 calcium-rich foods p': (pv[Q.index('10')], 0.004), 'Q9 vitamin D p': (pv[Q.index('9')], 0.009),
       'Q13 recommended calcium p': (pv[Q.index('13')], 0.041), 'Q14 soft drinks p': (pv[Q.index('14')], 0.016),
       'Q21 correct n (abstract 176)': (cor[Q.index('21')], 176), 'Q11 correct n (abstract 166)': (cor[Q.index('11')], 166),
       'Q10 correct n (abstract 74)': (cor[Q.index('10')], 74), 'Q14 correct n (abstract 80)': (cor[Q.index('14')], 80),
       'Q25 correct n (abstract 62)': (cor[Q.index('25')], 62)}
for k, (a, b) in txt.items():
    print(f'   {k}: Table 4 {a} vs text {b}: {a == b}')
T5 = [81, 55.5, 76, 37, 83, 65.5, 60, 40, 81, 71, 73, 67, 67, 73.5, 88, 79.5, 81.5, 41.5, 31]
print('   Table 5 percentages equal Table 4 percentages in all 19 rows:', list(pct) == T5)

print('\n7. Abstract and Table 1 against Table 4')
tot = cor.sum()
print(f'   Sum of correct counts {tot}; mean correct answers per respondent over the 19 items {tot / 200:.2f}; '
      'abstract and Discussion: overall mean awareness score 10.35 (SD 3.31)')
ub = 0.245 * 40 + 0.57 * 50 + 0.185 * 60
print(f'   Table 1 age bands (24.5% 31-40, 57% 41-50, 18.5% 51-55 and above) with everyone at the top of the band '
      f'and at most 60 (inclusion criterion): mean age at most {ub:.1f}; abstract reports 51.26 +/- 7.12')
