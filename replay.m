% Regenerate Tables 6 and 2 of Wu et al., Int J Environ Res Public Health 2020, 17(2), 458.
% Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave loads the same state from mt19937_seed5489_state.txt; the first two draws are
% then 0.8147 and 0.9058.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
s = rand(8461, 1);

r2 = @(v) round(v * 100) / 100;
amount = r2(500 + 500 * s(2711:2740)) * 0.6;   % Amount of Waste, points 1-30 ("multiplied by 60%")
xs = 5 * s(8399:8429);                         % X Coordinate, 31 draws
ys = 5 * s(8431:8461);                         % Y Coordinate, 31 draws

% point p -> slot (1-based) in the X and Y blocks (observed, not derived; slot 20 is unused)
slot = [1 2 3, 5:19, 4, 21:31];

P = dlmread('Int-J-Environ-Res-Public-Health-2020-PMC7013611-10.3390--ijerph17020458-vrp-waste-bins.csv', ',', 2, 1);
% P columns: X, Y, Amount (points 1-30; depot row skipped)
okX = true(30, 1); okY = true(30, 1);
okX([21 24 29]) = false;   % printed X differs from the slot's value (see README)
okY([24 29]) = false;      % printed Y differs from the slot's value
gx = xs(slot); gy = ys(slot);
kA = round(1000 * amount) == round(1000 * P(:, 3));
kX = round(100 * gx) == round(100 * P(:, 1));
kY = round(100 * gy) == round(100 * P(:, 2));
fprintf('Amount of Waste: %d of %d claimed cells reproduced\n', nnz(kA), 30);
fprintf('X Coordinate: %d of %d claimed cells reproduced\n', nnz(kX & okX), nnz(okX));
fprintf('Y Coordinate: %d of %d claimed cells reproduced\n', nnz(kY & okY), nnz(okY));
fprintf('not claimed, and indeed different: X %d of 3, Y %d of 2\n', nnz(~kX([21 24 29])), nnz(~kY([24 29])));
ok = nnz(kA) + nnz(kX & okX) + nnz(kY & okY);
n = 30 + nnz(okX) + nnz(okY);

% ---- Table 2 (allocation of 10 smart waste bins) --------------------------------------------
% MATLAB's legacy v4 generator: rand('seed', 10). It switches rand to legacy mode, so it comes
% last. Octave's rand('seed', ...) is a different generator, so Octave reads draws 202-221
% (0-based) exported from MATLAB itself.
if exist('OCTAVE_VERSION', 'builtin')
  d = load('matlab_v4_rand_seed10_draws202-221.txt');
else
  rand('seed', 10);
  d = rand(222, 1);
  d = d(203:222);
end
part1 = ceil(3 * d(1:10));            % vehicle of each bin (V = 3)
part3 = round(d(11:20) * 1e4) / 1e4;  % "randomly generated between 0-1"
[~, part4] = sort(d(11:20));          % bins by ascending part 3 (derived, not drawn)
T = dlmread('table2_particle_encoding.csv', ',', 1, 1);   % columns: Part 1, Part 2, Part 3, Part 4
k1 = part1 == T(:, 1);
k3 = abs(part3 - T(:, 3)) < 1e-9;
k4 = part4 == T(:, 4);
fprintf('Table 2 Part 1 (vehicle): %d of 10 reproduced\n', nnz(k1));
fprintf('Table 2 Part 3 (random 0-1): %d of 10 reproduced\n', nnz(k3));
fprintf('Table 2 Part 4 (visiting order): %d of 10 reproduced (derived)\n', nnz(k4));
ok = ok + nnz(k1) + nnz(k3) + nnz(k4);
n = n + 30;
fprintf('\n%d of %d claimed cells reproduced in MATLAB/Octave.\n', ok, n);
