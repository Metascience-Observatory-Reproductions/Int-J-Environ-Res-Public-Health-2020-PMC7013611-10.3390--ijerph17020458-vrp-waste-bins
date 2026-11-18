# Reproducing data in "A Chance-Constrained Vehicle Routing Problem for Wet Waste Collection and Transportation Considering Carbon Emissions" with a random number generator

**Summary**

- 115 published cells equal the output of MATLAB random streams at their printed precision. **Table 6** (85 cells; default stream, seed 5489): all 30 "Amount of Waste", 27 of 30 "X Coordinate" and 28 of 30 "Y Coordinate" values. **Table 2** (30 cells; legacy `rand('seed',10)`): the vehicle numbers and ten "random 0–1" values of a particle-encoding example, and the order derived from them.
- Recipe for Table 6: `500 + 500*rand` rounded to two decimals and multiplied by 0.6 for the amounts, and `5*rand` for the coordinates, read in a fixed slot order.
- The paper presents Table 6 as case data: "The distribution data of a vehicle routing problem concerning waste collection and transportation, which is referred from [50], is used to verify the CCLCVRP model." It does not say the values were generated. Table 2 is a worked example whose values are "randomly generated between 0–1", so its match is expected.
- The amounts feed the paper's results: they sum to 13,427.772 kg; Table 9 reports 13,428 collected at WFL = 0.
- Five Table 6 coordinate cells and the depot do not reproduce (see "Not explained").

## Paper

Hailin Wu, Fengming Tao, Qingqing Qiao, Mengjun Zhang. "A Chance-Constrained Vehicle Routing Problem for Wet Waste Collection and Transportation Considering Carbon Emissions." *International Journal of Environmental Research and Public Health* 2020, 17(2), 458. [doi:10.3390/ijerph17020458](https://doi.org/10.3390/ijerph17020458) · [Europe PMC](https://europepmc.org/article/PMC/PMC7013611).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 6, "Information about the Depot and Smart Waste Bins.", lists a depot and 30 smart waste bins (Point, X Coordinate, Y Coordinate, Amount of Waste). Section 5.2.1 (Experimental Design) says:

- "The distribution data of a vehicle routing problem concerning waste collection and transportation, which is referred from [50], is used to verify the CCLCVRP model."
- "There are 30 smart waste bins to be collected. Considering that the study is aimed at wet waste, the waste amount in original data is processed by multiplied by 60%."

Reference 50 is Zhang S., Ma H., Lei Y., Fu J., *J. Syst. Manag.* 2019, 28, 545–551. The Conclusions say "Then a case data is used to validate the established model" and, as future work, "real data can be used to get some more realistic and reliable examples". The article has no data availability statement or supplement, and nothing in it says these values were simulated.

**Table 2**, "Allocation of smart waste bins.", illustrates the particle encoding of the PSO algorithm (section 4.2). The text says each vehicle number "is randomly selected from the natural number of 1 to V", "Part 3 has B particles(randomly generated between 0–1)", and "For example, there is a depot (number 0), 10 smart waste bins (number 1 to 10) and three vehicles (1 to 3)." Its four unlabelled rows are called Part 1 (vehicle), Part 2 (bin number), Part 3 (random value) and Part 4 (order) here; `table2_particle_encoding.csv` transcribes it.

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

% Table 2, in a separate session with MATLAB's legacy generator
rand('seed', 10); s = rand(222,1);
part1 = ceil(3 * s(203:212));            % vehicle (1-3) of each of the 10 bins
part3 = round(s(213:222), 4);            % "randomly generated between 0-1"
[~, part4] = sort(part3);                % bins in ascending order of part 3 (derived)
```

- **Waste amounts.** One uniform draw on [500, 1000) per bin, in table order, rounded to two decimals and then multiplied by 0.6, as the paper says of the "original data". Each printed amount divided by 0.6 is a two-decimal number (30 of 30).
- **Coordinates.** Uniform on [0, 5), two decimals. X comes from one 31-draw block and Y from the next, 32 draws later. Points 1–3 take slots 1–3, point 19 takes slot 4, points 4–18 take slots 5–19, slot 20 is skipped, points 20–30 take slots 21–31. This order was read off the table, not derived.
- **Table 2.** Draws 202–211 of the legacy generator give Part 1 as `ceil(3u)`; the next ten (212–221) give Part 3 at four decimals; Part 4 is the bins sorted by Part 3. The blocks are adjacent: one program drew them in order, after 202 earlier draws. NumPy cannot reproduce MATLAB's legacy generator, so `replay.py` reads these 20 draws from `matlab_v4_rand_seed10_draws202-221.txt`, exported from MATLAB. The screen found only Part 3; Part 1 was found here.

`python replay.py` regenerates the values with NumPy only, writes `compare.csv` and ends with:

```
115 of 115 claimed cells reproduced.
```

`octave --no-gui --quiet replay.m` (or MATLAB) ends with `115 of 115 claimed cells reproduced in MATLAB/Octave.` Octave cannot run MATLAB's legacy generator, so it reads the data file for Table 2; the `rand('seed',10)` branch of `replay.m` has not been run in MATLAB here.

## Published vs generated values

**Table 6.** "Generated" is rounded as printed, in **bold** where it differs from the published value (the five cells not claimed). Shown: the depot, points 1–4 and 21, 24, 29, 30; the other 22 rows, unrounded values and differences are in `compare.csv`.

<table>
  <thead>
    <tr><th rowspan="2">Point</th><th colspan="2">X Coordinate</th><th colspan="2">Y Coordinate</th><th colspan="2">Amount of Waste</th></tr>
    <tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
  </thead>
  <tbody>
    <tr><td>Depot</td><td>2.3</td><td>—</td><td>2.12</td><td>—</td><td>—</td><td>—</td></tr>
    <tr><td>1</td><td>0.98</td><td>0.98</td><td>0.08</td><td>0.08</td><td>376.122</td><td>376.122</td></tr>
    <tr><td>2</td><td>3.6</td><td>3.6</td><td>1.05</td><td>1.05</td><td>339.786</td><td>339.786</td></tr>
    <tr><td>3</td><td>3.35</td><td>3.35</td><td>2.68</td><td>2.68</td><td>463.5</td><td>463.5</td></tr>
    <tr><td>4</td><td>1.92</td><td>1.92</td><td>4.27</td><td>4.27</td><td>548.34</td><td>548.34</td></tr>
    <tr><td>21</td><td>3.02</td><td><b>0.32</b></td><td>4.78</td><td>4.78</td><td>339.684</td><td>339.684</td></tr>
    <tr><td>24</td><td>2.73</td><td><b>4.53</b></td><td>3.56</td><td><b>4.56</b></td><td>379.59</td><td>379.59</td></tr>
    <tr><td>29</td><td>0.58</td><td><b>4.18</b></td><td>3.88</td><td><b>4.38</b></td><td>401.7</td><td>401.7</td></tr>
    <tr><td>30</td><td>3.56</td><td>3.56</td><td>3.52</td><td>3.52</td><td>420.366</td><td>420.366</td></tr>
  </tbody>
</table>

**Table 2** (all bins; Part 2 is just 1–10). Part 4 is derived from the generated Part 3.

<table>
  <thead>
    <tr><th rowspan="2">Bin</th><th colspan="2">Part 1 (vehicle)</th><th colspan="2">Part 3 (random 0-1)</th><th colspan="2">Part 4 (visiting order)</th></tr>
    <tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>3</td><td>3</td><td>0.7358</td><td>0.7358</td><td>5</td><td>5</td></tr>
    <tr><td>2</td><td>2</td><td>2</td><td>0.4398</td><td>0.4398</td><td>6</td><td>6</td></tr>
    <tr><td>3</td><td>1</td><td>1</td><td>0.6832</td><td>0.6832</td><td>9</td><td>9</td></tr>
    <tr><td>4</td><td>1</td><td>1</td><td>0.3605</td><td>0.3605</td><td>4</td><td>4</td></tr>
    <tr><td>5</td><td>2</td><td>2</td><td>0.0735</td><td>0.0735</td><td>8</td><td>8</td></tr>
    <tr><td>6</td><td>3</td><td>3</td><td>0.0884</td><td>0.0884</td><td>2</td><td>2</td></tr>
    <tr><td>7</td><td>2</td><td>2</td><td>0.9307</td><td>0.9307</td><td>3</td><td>3</td></tr>
    <tr><td>8</td><td>3</td><td>3</td><td>0.3978</td><td>0.3978</td><td>1</td><td>1</td></tr>
    <tr><td>9</td><td>1</td><td>1</td><td>0.3530</td><td>0.3530</td><td>10</td><td>10</td></tr>
    <tr><td>10</td><td>1</td><td>1</td><td>0.7460</td><td>0.7460</td><td>7</td><td>7</td></tr>
  </tbody>
</table>

**Kit versus this replay.** The "Generator details" table below comes from the screen's affine fits, which have no intermediate rounding step, so it lists 12 of 30 amounts and `rngdetect_replay_kit/replay.py` exits non-zero for that block. The top-level `replay.py` adds the rounding and reproduces all 30.

## Supporting observations (`python checks.py`)

1. **The amounts are 0.6 × two-decimal numbers.** All 30 divided by 0.6 are two-decimal numbers between 529.05 and 949.89 (the first: 626.87, 566.31, 772.50), as "multiplied by 60%" implies.
2. **The amounts are the ones the results use.** They sum to 13,427.772 kg; Table 9 gives 13,428 collected at WFL = 0. For all seven WFL rows, percentage collected and tightness recomputed from TCW are within 0.5 percentage points of the printed ones. The seven WFL = 0 routes cover bins 1–30 once each, with loads of at most 1,989.0 kg (capacity 2,000 kg).
3. **Coordinates.** A cell has about a 1 in 500 chance of equalling a given slot's value by luck; 55 of 60 do.
4. **Table 2 is not from the seed-5489 stream.** No run of ten draws in its first 30,000 matches more than 1 of the ten Part 3 values (same for seed 0).
5. **The unused slot holds (4.80, 4.74).** Skipped slot 20 gives X = 4.7998 and Y = 4.7414. The paper's depot is (2.3, 2.12); no pair of draws 32 apart in the first 30,000 gives it.
6. **Table 2 is internally consistent.** Part 4 is exactly Part 3's argsort (bin 5 has the smallest value, 0.0735). The text's sub-paths (0-4-10-3-9-0, 0-7-2-5-0, 0-8-6-1-0) follow from Parts 1 and 4 when Part 4 is read as each bin's order number. A specific Part 1 sequence has chance 3⁻¹⁰ = 1.7e-05.

## Not explained

- **Five coordinate cells.** Point 21 X (printed 3.02, slot gives 0.32), 24 X (2.73, 4.53) and Y (3.56, 4.56), 29 X (0.58, 4.18) and Y (3.88, 4.38). Four of the five printed values occur in neither coordinate block; 3.56 occurs once, as point 30's X draw. Edits to the source data or transcription slips are possible; none is shown.
- **The depot,** (2.3, 2.12): not at the position the slot order suggests (item 5) or anywhere `checks.py` searched.
- **Slot order.** Why point 19 sits in slot 4 and slot 20 is skipped, and what the 2,710 draws before the waste block, the 5,658 between it and the coordinates, and draw 8,429 were used for.
- **Table 2 stream.** The 202 draws before position 202, and what they were used for. Only draws 202–221 are in the repository.
- **Other tables.** Tables 5, 8 and 9 are optimisation results; no generator search was made on them, only the arithmetic in item 2.

## Open checks

- Obtain Zhang, Ma, Lei and Fu (2019), *J. Syst. Manag.* 28, 545–551 (reference 50), and compare its case data with Table 6; whether it contains these values is not known.
- Run `replay.m` in MATLAB (not available here) to confirm the Table 2 draws.
- Ask the authors how the coordinates and amounts were obtained, and about the five cells and the depot.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-14).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper.

## Related reproductions

- [Int-J-Environ-Res-Public-Health-2020-PMC7400456-10.3390--ijerph17144963-waste-collection-routing](https://github.com/Metascience-Observatory-Reproductions/Int-J-Environ-Res-Public-Health-2020-PMC7400456-10.3390--ijerph17144963-waste-collection-routing): Wu H., Tao F., Yang B., "Optimization of Vehicle Routing for Waste Collection and Transportation", *Int. J. Environ. Res. Public Health* 2020, 17(14), 4963. Shared authors Hailin Wu and Fengming Tao (Chongqing University). Its Table 9 uses the same stream, slot order, five coordinate cells and amounts (÷ 0.6), and (4.8, 4.74), the skipped slot's values, as its disposal center. It cites the same reference 50. Checked against that repository's README and `table9.csv`.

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
| F1B1 | Table 2, row 'row 3' | `matlab_v4:uniform`, seed 10, value = `0 + 1 * draw` | — | 212–221 | 10 of 10 |
| F2B1 | Table 6, column 'Amount of Waste' | `np.random.seed(5489)`, then `299.99951222434595 + 300.00092393754636 * np.random.random_sample(2740)` | `rng('default')`, then `299.99951222434595 + 300.00092393754636 * rand(2740, 1)` | 2710–2739 | 12 of 30 |
| F2B2 | Table 6, column 'X Coordinate' | `np.random.seed(5489)`, then `0 + 5 * np.random.random_sample(8419)` | `rng('default')`, then `0 + 5 * rand(8419, 1)` | 8402–8418 | 16 of 16 |
| F2B3 | Table 6, column 'Y Coordinate' | `np.random.seed(5489)`, then `0 + 5 * np.random.random_sample(8449)` | `rng('default')`, then `0 + 5 * rand(8449, 1)` | 8434–8448 | 15 of 15 |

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
| `README.md` | this write-up |
| `Int-J-Environ-Res-Public-Health-2020-PMC7013611-10.3390--ijerph17020458-vrp-waste-bins.csv` | Table 6 transcribed from the article XML |
| `table2_particle_encoding.csv` | Table 2 transcribed from the article XML |
| `matlab_v4_rand_seed10_draws202-221.txt` | draws 202–221 of MATLAB's `rand('seed',10)` (exported from MATLAB), read by `replay.py` and Octave |
| `replay.py` | regenerates the values with NumPy and compares every claimed cell; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipes in MATLAB / GNU Octave (Octave loads the state file, and the Table 2 draws from the text file) |
| `checks.py` | consistency checks and extra searches |
| `compare.csv` | published, generated (exact) and diff per cell, written by `replay.py` |
| `sources/` | downloaded material; not committed (none) |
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
