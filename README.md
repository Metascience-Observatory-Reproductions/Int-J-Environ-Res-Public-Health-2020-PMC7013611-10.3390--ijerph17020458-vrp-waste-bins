# Reproducing data in "A Chance-Constrained Vehicle Routing Problem for Wet Waste Collection and Transportation Considering Carbon Emissions" with a random number generator

**Summary**

- 85 cells of Table 6 equal the output of one MATLAB-default random stream (Mersenne Twister, seed 5489) at their printed precision: all 30 "Amount of Waste" values, 27 of 30 "X Coordinate" values and 28 of 30 "Y Coordinate" values.
- The recipe is `500 + 500*rand` rounded to two decimals and multiplied by 0.6 for the waste amounts, and `5*rand` for the coordinates, read from the stream in a fixed slot order.
- The paper presents Table 6 as case data: "The distribution data of a vehicle routing problem concerning waste collection and transportation, which is referred from [50], is used to verify the CCLCVRP model." It does not say the values were generated.
- The amounts feed the paper's own results: the 30 amounts sum to 13,427.772 kg, which Table 9 reports as 13,428 collected at WFL = 0, and Table 9's percentages and tightness follow from them.
- Five coordinate cells and the depot do not reproduce (see "Not explained").

## Paper

Hailin Wu, Fengming Tao, Qingqing Qiao, Mengjun Zhang. "A Chance-Constrained Vehicle Routing Problem for Wet Waste Collection and Transportation Considering Carbon Emissions." *International Journal of Environmental Research and Public Health* 2020, 17(2), 458. [doi:10.3390/ijerph17020458](https://doi.org/10.3390/ijerph17020458) · [Europe PMC](https://europepmc.org/article/PMC/PMC7013611).

## Table

Table 6, "Information about the Depot and Smart Waste Bins.", lists a depot and 30 smart waste bins with columns Point, X Coordinate, Y Coordinate and Amount of Waste. The text around it (section 5.2.1, Experimental Design) says:

- "The distribution data of a vehicle routing problem concerning waste collection and transportation, which is referred from [50], is used to verify the CCLCVRP model."
- "There are 30 smart waste bins to be collected. Considering that the study is aimed at wet waste, the waste amount in original data is processed by multiplied by 60%."
- "Detailed information is displayed in Table 6, including of the position and amount of waste."

Reference 50 is Zhang S., Ma H., Lei Y., Fu J., "Optimization of Municipal Solid Waste Collection and Transportation Routes Considering Residents' Satisfaction", *J. Syst. Manag.* 2019, 28, 545–551. The Abstract says "a case of waste collection and transportation is applied in the model for acquiring reliable conclusions"; the Conclusions say "Then a case data is used to validate the established model" and, as future work, "real data can be used to get some more realistic and reliable examples". The article has no data availability statement and no supplementary files, and nothing in it says these values were simulated or randomly generated.

## Finding

The table equals the output of this MATLAB code, run in a fresh session:

```matlab
rng('default')                           % Mersenne Twister, seed 5489
s = rand(8461,1);
orig   = round(500 + 500*s(2711:2740), 2);   % "original data", 2 decimals
amount = orig * 0.6;                         % "Amount of Waste", points 1-30
xs = 5 * s(8399:8429);                       % 31 draws -> "X Coordinate"
ys = 5 * s(8431:8461);                       % 31 draws -> "Y Coordinate"
% point p takes slot(p) of xs and ys, slot = [1 2 3 5:19 4 21:31]
```

- **Waste amounts.** One uniform draw on [500, 1000) per bin, in table order (points 1 to 30), rounded to two decimals and then multiplied by 0.6, as the paper says of the "original data". Each printed amount divided by 0.6 is a two-decimal number (30 of 30). Without the intermediate rounding to two decimals only 5 of 30 reproduce (`checks.py`, item 4).
- **Coordinates.** Uniform on [0, 5), printed to two decimals (trailing zeros dropped). X comes from one 31-draw block and Y from the next block of 31, 32 draws later. Points 1–3 take slots 1–3, point 19 takes slot 4, points 4–18 take slots 5–19, slot 20 is skipped, and points 20–30 take slots 21–31. This order was read off the table, not derived.

`python replay.py` regenerates the values with NumPy only, writes `compare.csv` and ends with:

```
85 of 85 claimed cells reproduced.
```

`octave --no-gui --quiet replay.m` (or MATLAB) ends with `85 of 85 claimed cells reproduced in MATLAB/Octave.`

## Published vs generated values

Table 6 with the paper's column names. "Generated" is the script's output rounded to the printed precision, in **bold** where it differs from the published value (the five cells not claimed); the depot has no generated counterpart. `compare.csv` has the unrounded values and the differences.

<table>
  <thead>
    <tr><th rowspan="2">Point</th><th colspan="2">X Coordinate</th><th colspan="2">Y Coordinate</th><th colspan="2">Amount of Waste</th></tr>
    <tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
  </thead>
  <tbody>
    <tr><td align="center">Depot</td><td align="right">2.3</td><td align="right">—</td><td align="right">2.12</td><td align="right">—</td><td align="right">—</td><td align="right">—</td></tr>
    <tr><td align="center">1</td><td align="right">0.98</td><td align="right">0.98</td><td align="right">0.08</td><td align="right">0.08</td><td align="right">376.122</td><td align="right">376.122</td></tr>
    <tr><td align="center">2</td><td align="right">3.6</td><td align="right">3.6</td><td align="right">1.05</td><td align="right">1.05</td><td align="right">339.786</td><td align="right">339.786</td></tr>
    <tr><td align="center">3</td><td align="right">3.35</td><td align="right">3.35</td><td align="right">2.68</td><td align="right">2.68</td><td align="right">463.5</td><td align="right">463.5</td></tr>
    <tr><td align="center">4</td><td align="right">1.92</td><td align="right">1.92</td><td align="right">4.27</td><td align="right">4.27</td><td align="right">548.34</td><td align="right">548.34</td></tr>
    <tr><td align="center">5</td><td align="right">2.46</td><td align="right">2.46</td><td align="right">4.55</td><td align="right">4.55</td><td align="right">551.1</td><td align="right">551.1</td></tr>
    <tr><td align="center">6</td><td align="right">3.87</td><td align="right">3.87</td><td align="right">1.67</td><td align="right">1.67</td><td align="right">550.002</td><td align="right">550.002</td></tr>
    <tr><td align="center">7</td><td align="right">0.74</td><td align="right">0.74</td><td align="right">2.35</td><td align="right">2.35</td><td align="right">361.116</td><td align="right">361.116</td></tr>
    <tr><td align="center">8</td><td align="right">2.43</td><td align="right">2.43</td><td align="right">0.01</td><td align="right">0.01</td><td align="right">463.326</td><td align="right">463.326</td></tr>
    <tr><td align="center">9</td><td align="right">0.36</td><td align="right">0.36</td><td align="right">1.55</td><td align="right">1.55</td><td align="right">562.482</td><td align="right">562.482</td></tr>
    <tr><td align="center">10</td><td align="right">3.94</td><td align="right">3.94</td><td align="right">2.43</td><td align="right">2.43</td><td align="right">336.3</td><td align="right">336.3</td></tr>
    <tr><td align="center">11</td><td align="right">1.97</td><td align="right">1.97</td><td align="right">1.31</td><td align="right">1.31</td><td align="right">556.908</td><td align="right">556.908</td></tr>
    <tr><td align="center">12</td><td align="right">1.18</td><td align="right">1.18</td><td align="right">3.42</td><td align="right">3.42</td><td align="right">569.934</td><td align="right">569.934</td></tr>
    <tr><td align="center">13</td><td align="right">0.4</td><td align="right">0.4</td><td align="right">4.56</td><td align="right">4.56</td><td align="right">365.358</td><td align="right">365.358</td></tr>
    <tr><td align="center">14</td><td align="right">0.4</td><td align="right">0.4</td><td align="right">2.85</td><td align="right">2.85</td><td align="right">323.094</td><td align="right">323.094</td></tr>
    <tr><td align="center">15</td><td align="right">4.64</td><td align="right">4.64</td><td align="right">1.33</td><td align="right">1.33</td><td align="right">442.266</td><td align="right">442.266</td></tr>
    <tr><td align="center">16</td><td align="right">1.02</td><td align="right">1.02</td><td align="right">4.64</td><td align="right">4.64</td><td align="right">550.506</td><td align="right">550.506</td></tr>
    <tr><td align="center">17</td><td align="right">4.78</td><td align="right">4.78</td><td align="right">0.32</td><td align="right">0.32</td><td align="right">440.82</td><td align="right">440.82</td></tr>
    <tr><td align="center">18</td><td align="right">1.7</td><td align="right">1.7</td><td align="right">3.13</td><td align="right">3.13</td><td align="right">424.128</td><td align="right">424.128</td></tr>
    <tr><td align="center">19</td><td align="right">0.3</td><td align="right">0.3</td><td align="right">0.54</td><td align="right">0.54</td><td align="right">450.822</td><td align="right">450.822</td></tr>
    <tr><td align="center">20</td><td align="right">1.72</td><td align="right">1.72</td><td align="right">2.58</td><td align="right">2.58</td><td align="right">337.632</td><td align="right">337.632</td></tr>
    <tr><td align="center">21</td><td align="right">3.02</td><td align="right"><b>0.32</b></td><td align="right">4.78</td><td align="right">4.78</td><td align="right">339.684</td><td align="right">339.684</td></tr>
    <tr><td align="center">22</td><td align="right">3.06</td><td align="right">3.06</td><td align="right">1.36</td><td align="right">1.36</td><td align="right">561.144</td><td align="right">561.144</td></tr>
    <tr><td align="center">23</td><td align="right">2.78</td><td align="right">2.78</td><td align="right">2.63</td><td align="right">2.63</td><td align="right">480.888</td><td align="right">480.888</td></tr>
    <tr><td align="center">24</td><td align="right">2.73</td><td align="right"><b>4.53</b></td><td align="right">3.56</td><td align="right"><b>4.56</b></td><td align="right">379.59</td><td align="right">379.59</td></tr>
    <tr><td align="center">25</td><td align="right">1.01</td><td align="right">1.01</td><td align="right">1.07</td><td align="right">1.07</td><td align="right">559.44</td><td align="right">559.44</td></tr>
    <tr><td align="center">26</td><td align="right">3.94</td><td align="right">3.94</td><td align="right">4.13</td><td align="right">4.13</td><td align="right">317.43</td><td align="right">317.43</td></tr>
    <tr><td align="center">27</td><td align="right">1.74</td><td align="right">1.74</td><td align="right">0.69</td><td align="right">0.69</td><td align="right">437.328</td><td align="right">437.328</td></tr>
    <tr><td align="center">28</td><td align="right">4.86</td><td align="right">4.86</td><td align="right">2.19</td><td align="right">2.19</td><td align="right">516.66</td><td align="right">516.66</td></tr>
    <tr><td align="center">29</td><td align="right">0.58</td><td align="right"><b>4.18</b></td><td align="right">3.88</td><td align="right"><b>4.38</b></td><td align="right">401.7</td><td align="right">401.7</td></tr>
    <tr><td align="center">30</td><td align="right">3.56</td><td align="right">3.56</td><td align="right">3.52</td><td align="right">3.52</td><td align="right">420.366</td><td align="right">420.366</td></tr>
  </tbody>
</table>

**Kit versus this replay.** The generated block table below ("Generator details") comes from the automatic screen's affine fits, which have no intermediate rounding step. It therefore lists 12 of 30 amounts as reproduced, and `rngdetect_replay_kit/replay.py` exits non-zero for that block. The top-level `replay.py` adds the rounding step and reproduces all 30; the coordinate blocks are the same cells in both.

## Supporting observations (`python checks.py`)

1. **The amounts are 0.6 × two-decimal numbers.** All 30 amounts divided by 0.6 are two-decimal numbers between 529.05 and 949.89 (the first are 626.87, 566.31, 772.50). This is what "multiplied by 60%" implies.
2. **The amounts are the ones the paper's results use.** They sum to 13,427.772 kg; Table 9 gives 13,428 total collected waste at WFL = 0, 100% of it. For all seven WFL rows, the percentage collected recomputed from TCW and the total is within 0.4 percentage points of the printed one, and tightness = TCW / (vehicles × 2000 kg) is within 0.5. The seven WFL = 0 routes cover bins 1–30 once each, with loads of at most 1,989.0 kg (capacity 2,000 kg).
3. **Only two decimals are printed for the coordinates, with a 0–5 range.** X runs 0.30–4.86 and Y 0.01–4.78. A coordinate cell has about a 1 in 500 chance of equalling a given slot's value by luck; 55 of 60 do.
4. **Table 2 is not from this stream.** Table 2, "Allocation of smart waste bins", illustrates the particle encoding of section 4.2 ("For example, there is a depot (number 0), 10 smart waste bins (number 1 to 10) and three vehicles (1 to 3)."). It has ten four-decimal values in the "randomly generated between 0–1" part. No run of ten draws in the first 30,000 of the seed-5489 (or seed-0) stream matches more than 1 of them.
5. **The unused slot holds (4.80, 4.74).** The skipped slot 20 of the two blocks gives X = 4.7998 and Y = 4.7414, which print as 4.80 and 4.74. The paper's depot is (2.3, 2.12), and no pair of draws 32 apart in the first 30,000 gives (2.3, 2.12).

## Not explained

- **Five coordinate cells.** Point 21 X (printed 3.02, slot gives 0.32), point 24 X (2.73, 4.53) and Y (3.56, 4.56), point 29 X (0.58, 4.18) and Y (3.88, 4.38). Four of the five printed values do not occur in either coordinate block; 3.56 occurs once, as the X draw of point 30. Possible explanations include edits to the source data or transcription slips; none is shown.
- **The depot,** (2.3, 2.12). It does not match the stream at the position the slot order suggests (see item 5) or anywhere that `checks.py` searched.
- **Slot order.** Why point 19 sits in slot 4 and slot 20 is skipped. Equally, what draw 8,429 (1.07, 0-based, between the blocks) and the 5,658 draws between the waste block and the coordinate blocks were used for, and the 2,710 draws before the waste block.
- **Other tables.** Tables 5, 8 and 9 are optimisation results (integers and percentages); no search of them against a generator was made here, other than the arithmetic in item 2.

## Open checks

- Obtain Zhang, Ma, Lei and Fu (2019), *J. Syst. Manag.* 28, 545–551 (reference 50), and compare its case data with Table 6. Whether that source contains these values, and how it obtained them, is not known.
- Ask the authors how the coordinates and waste amounts were obtained, and about the five coordinate cells and the depot.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper.

## Related reproductions

- [Int-J-Environ-Res-Public-Health-2020-PMC7400456-10.3390--ijerph17144963-waste-collection-routing](https://github.com/Metascience-Observatory-Reproductions/Int-J-Environ-Res-Public-Health-2020-PMC7400456-10.3390--ijerph17144963-waste-collection-routing): Wu H., Tao F., Yang B., "Optimization of Vehicle Routing for Waste Collection and Transportation", *Int. J. Environ. Res. Public Health* 2020, 17(14), 4963. Shared authors Hailin Wu and Fengming Tao (same affiliation, College of Mechanical Engineering and School of Management Science and Real Estate, Chongqing University). That paper's Table 9 uses the same stream, the same slot order, the same five coordinate cells, the 2-decimal amounts here divided by 0.6 (626.87, 566.31, ...), and (4.8, 4.74), the values of the slot skipped here, as its disposal center. It cites the same reference 50 as its data source. Checked against that repository's README and `table9.csv`.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as data or results exactly from a standard random-number generator with a well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that language), so you do not need to trust any detection tool: run them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every cell it reports as reproduced equals the published value, and any published cell that does not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output. It does not show how they got there. There can be innocent explanations, such as a placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The sections above state what the paper says about the values and what is still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 6, column 'Amount of Waste' | `np.random.seed(5489)`, then `299.99951222434595 + 300.00092393754636 * np.random.random_sample(2740)` | `rng('default')`, then `299.99951222434595 + 300.00092393754636 * rand(2740, 1)` | 2710–2739 | 12 of 30 |
| F1B2 | Table 6, column 'X Coordinate' | `np.random.seed(5489)`, then `0 + 5 * np.random.random_sample(8419)` | `rng('default')`, then `0 + 5 * rand(8419, 1)` | 8402–8418 | 16 of 16 |
| F1B3 | Table 6, column 'Y Coordinate' | `np.random.seed(5489)`, then `0 + 5 * np.random.random_sample(8449)` | `rng('default')`, then `0 + 5 * rand(8449, 1)` | 8434–8448 | 15 of 15 |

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
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `Int-J-Environ-Res-Public-Health-2020-PMC7013611-10.3390--ijerph17020458-vrp-waste-bins.csv` | Table 6 transcribed from the article XML |
| `replay.py` | regenerates the values with NumPy and compares every claimed cell; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave (Octave loads the state file) |
| `checks.py` | consistency checks and extra searches |
| `compare.csv` | published, generated (exact output) and diff (published − generated) per cell, written by `replay.py` |
| `sources/` | downloaded material; not committed (none was needed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding; Acknowledgments). "This research received no external funding." The Acknowledgments say: "The funding supports from the Natural Science Foundation Project of Chongqing (cstc2019jcyj-msxmX0100)."
