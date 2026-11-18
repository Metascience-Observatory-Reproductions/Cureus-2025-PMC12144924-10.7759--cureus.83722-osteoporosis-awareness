# Reproducing data in "Exploring Women’s Knowledge of Nutrition and Bone Health: A Preventive Focus on Osteoporosis" with a random number generator

**Summary**

- Three columns of Table 4 (19 questionnaire items, Q7 to Q25) are reproduced cell for cell by one seeded NumPy program: the correct-response counts, the Chi-square values and the p-values (57 of 57 cells). The other two columns, incorrect responses and correct-response percentages, follow from the counts (38 of 38 cells).
- The recipe is `np.random.seed(42)`, then `randint(60, 180, 19)`, `uniform(5, 25, 19)` and `uniform(0.001, 0.05, 19)`, drawn in that order from a single stream.
- The paper presents Table 4 as the result of a survey of 200 women. It does not say the values were simulated.
- The Table 2 summary (mean 65.89, SD 17.27, minimum, maximum, Q1) is computed from the Table 4 percentages, and the text, abstract and Table 5 quote them. The printed Chi-square and p-value columns are not related to each other or to the counts.

## Paper

Silpa Chintham, Malathi S, Panneerselvam Periasamy, Sivakumar Gopalakrishnan. "Exploring Women’s Knowledge of Nutrition and Bone Health: A Preventive Focus on Osteoporosis". *Cureus* 17(5): e83722, 2025.
DOI: [10.7759/cureus.83722](https://doi.org/10.7759/cureus.83722). Europe PMC: [PMC12144924](https://europepmc.org/article/PMC/PMC12144924).

## Table

Table 4, caption: "Analysis of Individual Questionnaire Items on Awareness of Dietary Factors for Osteoporosis". Columns: Q. No., Knowledge Area, Correct Responses (n=200), Incorrect Responses (n=200), Correct Responses (%), Chi-square (X²), p-value; 19 rows.

What the paper says about it:

- Methods (Study design and setting): the study "utilized a cross-sectional research design"; the final sample "comprised 200 women, selected using a non-probability convenient sampling technique".
- Methods (Data sources and variables): "Data collection involved face-to-face interviews using a structured questionnaire tailored for this study, comprising 25 multiple-choice questions focused on dietary factors affecting osteoporosis."
- Results: "Table 4 presents the frequency distribution of correct and incorrect responses for each of the 19 key awareness questions included in the structured questionnaire".
- Methods (Statistical analysis): "Chi-square tests were employed to assess these relationships". The paper contains no data availability statement and no mention of simulated, synthetic or randomly generated values. The only use of "random" is a recommendation for "larger, randomly selected samples" (Limitations).

Category from the earlier table-screen review: presented as measured data or reported results; no disclosure found.

## Finding

```python
import numpy as np
np.random.seed(42)
correct = np.random.randint(60, 180, 19)       # Correct Responses (n=200)
chi2    = np.random.uniform(5, 25, 19)         # Chi-square (X²), printed to 2 decimals
p       = np.random.uniform(0.001, 0.05, 19)   # p-value, printed to 3 decimals
incorrect = 200 - correct                      # Incorrect Responses (n=200)
percent   = correct * 100 / 200                # Correct Responses (%)
```

- Ranges: the counts lie between 62 and 176 (the generator's range is 60 to 179), the Chi-square values between 5.41 and 24.4 (range 5 to 25) and the p-values between 0.003 and 0.048 (range 0.001 to 0.05). Every printed p-value is below 0.05.
- Stream positions: the 19 counts use the first 20 32-bit words of the stream. The Chi-square values are the next 19 uniform doubles (double positions 10 to 28) and the p-values the 19 after them (29 to 47). One program drew all three columns, in table order, with no reseeding.
- Derived columns: incorrect responses and percentages are exact functions of the printed counts (200 minus the count, and the count divided by two).
- The paper does not say the values were simulated.

The screen reported only the Chi-square and p-value columns, and its Chi-square block starts at Q8 (position 11); Q7's 5.41 (position 10) is the same stream and also reproduces. The counts were found by this reproduction: they are `randint` draws, which the detector's index does not contain (the saved screen of the count columns in `screen/` is clean).

Run `python replay.py`; it prints

```
Generated columns (Correct Responses, Chi-square, p-value): 57 of 57 cells reproduced
Derived columns (Incorrect Responses, Correct Responses %): 38 of 38 cells reproduced
95 of 95 cells reproduced.
```

## Published vs generated values

Generated values are rounded as printed. The exact generator output and the differences are in `compare.csv`.

<table>
<tr><th rowspan="2">Q. No.</th><th rowspan="2">Knowledge Area</th><th colspan="2">Correct Responses (n=200)</th><th colspan="2">Incorrect Responses (n=200)</th><th colspan="2">Correct Responses (%)</th><th colspan="2">Chi-square (X²)</th><th colspan="2">p-value</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>7</td><td>Relation of osteoporosis</td><td>162</td><td>162</td><td>38</td><td>38</td><td>81</td><td>81.0</td><td>5.41</td><td>5.41</td><td>0.003</td><td>0.003</td></tr>
<tr><td>8</td><td>Essential mineral for bone</td><td>111</td><td>111</td><td>89</td><td>89</td><td>55.5</td><td>55.5</td><td>24.4</td><td>24.40</td><td>0.031</td><td>0.031</td></tr>
<tr><td>9</td><td>Role of Vitamin D</td><td>152</td><td>152</td><td>48</td><td>48</td><td>76</td><td>76.0</td><td>21.65</td><td>21.65</td><td>0.009</td><td>0.009</td></tr>
<tr><td>10</td><td>Calcium-rich food</td><td>74</td><td>74</td><td>126</td><td>126</td><td>37</td><td>37.0</td><td>9.25</td><td>9.25</td><td>0.004</td><td>0.004</td></tr>
<tr><td>11</td><td>Sunlight as Vitamin D source</td><td>166</td><td>166</td><td>34</td><td>34</td><td>83</td><td>83.0</td><td>8.64</td><td>8.64</td><td>0.047</td><td>0.047</td></tr>
<tr><td>12</td><td>High-risk group for osteoporosis</td><td>131</td><td>131</td><td>69</td><td>69</td><td>65.5</td><td>65.5</td><td>8.67</td><td>8.67</td><td>0.048</td><td>0.048</td></tr>
<tr><td>13</td><td>Recommended calcium intake</td><td>120</td><td>120</td><td>80</td><td>80</td><td>60</td><td>60.0</td><td>11.08</td><td>11.08</td><td>0.041</td><td>0.041</td></tr>
<tr><td>14</td><td>Effect of soft drinks</td><td>80</td><td>80</td><td>120</td><td>120</td><td>40</td><td>40.0</td><td>15.5</td><td>15.50</td><td>0.016</td><td>0.016</td></tr>
<tr><td>15</td><td>Most beneficial dairy product</td><td>162</td><td>162</td><td>38</td><td>38</td><td>81</td><td>81.0</td><td>13.64</td><td>13.64</td><td>0.006</td><td>0.006</td></tr>
<tr><td>16</td><td>Consequences of calcium deficiency</td><td>142</td><td>142</td><td>58</td><td>58</td><td>71</td><td>71.0</td><td>10.82</td><td>10.82</td><td>0.035</td><td>0.035</td></tr>
<tr><td>17</td><td>Calcium-rich leafy greens</td><td>146</td><td>146</td><td>54</td><td>54</td><td>73</td><td>73.0</td><td>17.24</td><td>17.24</td><td>0.023</td><td>0.023</td></tr>
<tr><td>18</td><td>Source of Vitamin K2</td><td>134</td><td>134</td><td>66</td><td>66</td><td>67</td><td>67.0</td><td>7.79</td><td>7.79</td><td>0.007</td><td>0.007</td></tr>
<tr><td>19</td><td>Effect of high caffeine intake</td><td>134</td><td>134</td><td>66</td><td>66</td><td>67</td><td>67.0</td><td>10.84</td><td>10.84</td><td>0.025</td><td>0.025</td></tr>
<tr><td>20</td><td>Calcium supplements with Vitamin D</td><td>147</td><td>147</td><td>53</td><td>53</td><td>73.5</td><td>73.5</td><td>12.33</td><td>12.33</td><td>0.003</td><td>0.003</td></tr>
<tr><td>21</td><td>Critical age group for bone health</td><td>176</td><td>176</td><td>24</td><td>24</td><td>88</td><td>88.0</td><td>14.12</td><td>14.12</td><td>0.046</td><td>0.046</td></tr>
<tr><td>22</td><td>Calcium-rich nuts</td><td>159</td><td>159</td><td>41</td><td>41</td><td>79.5</td><td>79.5</td><td>20.7</td><td>20.70</td><td>0.014</td><td>0.014</td></tr>
<tr><td>23</td><td>Importance of calcium in postmenopausal women</td><td>163</td><td>163</td><td>37</td><td>37</td><td>81.5</td><td>81.5</td><td>8.99</td><td>8.99</td><td>0.033</td><td>0.033</td></tr>
<tr><td>24</td><td>Awareness of foods preventing osteoporosis</td><td>83</td><td>83</td><td>117</td><td>117</td><td>41.5</td><td>41.5</td><td>15.28</td><td>15.28</td><td>0.016</td><td>0.016</td></tr>
<tr><td>25</td><td>Received health education on bone health</td><td>62</td><td>62</td><td>138</td><td>138</td><td>31</td><td>31.0</td><td>16.85</td><td>16.85</td><td>0.026</td><td>0.026</td></tr>
</table>

## Supporting observations

`python checks.py` prints the numbers behind each item.

1. **Upper bound not in the paper.** Counts from `randint(60, h, 19)` with h from 177 to 181 are identical, and each consumes 20 words, so the Chi-square and p-value positions do not depend on that choice. `replay.py` uses 180. No lower bound other than 60 reproduces the counts (13,200 (low, high) pairs tried).
2. **Table 2 is computed from these percentages.** From the 19 Table 4 percentages: mean 65.89 and SD 17.27 (n−1), minimum 31, maximum 88 and Q1 57.75 equal the printed Table 2 values. The Results state: "The average correct response rate for all 19 awareness items was 65.89% (SD = 17.27%)".
3. **The text and abstract quote the table.** The p-values 0.004, 0.009, 0.041 and 0.016 in the Results and Discussion are the Table 4 values for Q10, Q9, Q13 and Q14. The abstract's 176, 166, 74, 80 and 62 are the Table 4 counts for Q21, Q11, Q10, Q14 and Q25. Table 5 repeats the 19 percentages.
4. **Chi-square and p-value do not belong together.** Across the 19 items their rank correlation is −0.05. For none of the 19 rows does the p-value of the printed Chi-square (df = 1, 2 or 3) equal the printed p-value; e.g. 24.4 would give p near 1e-6, not 0.031. A one-variable test of each item's counts against 50:50 gives other values (for Q7, 76.88), none within 0.01 of the printed Chi-square.
5. **Table 3 is different.** The six Chi-square values in Table 3 can be recomputed from its own counts: five equal the Pearson value truncated to the printed decimals (44.53, 147.74, 80.78, 110.22, 45.27). They are not generated by this stream.

## Not explained

- **Table 2 median and Q3.** Computed from the Table 4 percentages: median 71.00 and Q3 80.25; printed 67.00 and 78.25. No NumPy percentile method gives the printed set.
- **Table 3, family history.** Printed Chi-square 25.5; Pearson from the printed counts 27.59 (Yates correction 25.71). Printed p-values are 0.001 where the recomputed ones are far smaller.
- **Mean awareness score.** The abstract and Discussion give "10.35 ± 3.31" per respondent. The Table 4 counts sum to 2,504, which is 12.52 correct answers per respondent over the 19 items.
- **Mean age.** The abstract gives 51.26 ± 7.12 years. With the Table 1 age bands and an inclusion age of at most 60, the mean cannot exceed 49.4.
- **What Chi-square and p-value represent.** The Methods describe tests of awareness level against demographic variables; Table 4 has one value per item, and the paper does not say how they were obtained.

## Open checks

- Whether the authors hold item-level survey data (the paper gives no data availability statement).
- Whether the Table 4 counts, Chi-square values and p-values are placeholders left in from a draft.
- Whether the values were used elsewhere in the paper beyond observation 3.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 4, column 'p-value' | `np.random.seed(42)`, then `0.001 + 0.049 * np.random.random_sample(48)` | `rng(42)`, then `0.001 + 0.049 * rand(48, 1)` | 29–47 | 19 of 19 |
| F1B2 | Table 4, column 'Chi-square (X²)' | `np.random.seed(42)`, then `5 + 20 * np.random.random_sample(29)` | `rng(42)`, then `5 + 20 * rand(29, 1)` | 11–28 | 18 of 18 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `PMC12144924-osteoporosis-awareness.csv` | Table 4 as published, with the paper's column names |
| `replay.py` | NumPy replay of the recipe; writes `compare.csv`; exits non-zero on any mismatch |
| `compare.csv` | published, generated (exact) and difference for every cell |
| `checks.py` | consistency checks that need no generator beyond the stream bookkeeping in item 1 |
| `screen/` | saved `rngdetect screen` output for the count columns (no hit) |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Disclosures). "All authors have declared that no financial support was received from any organization for the submitted work."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
