# EXP-0022 · Atlas III B · Complexity distributions and observed drops

| Field | Plan |
|---|---|
| Date | 2026-12-27 |
| Target | [RQ-10](../../RESEARCH_QUESTIONS.md) and [H-0016](../../hypotheses/H-0016-U-positive-density.md) |
| Inputs | [EXP-0011](../EXP-0011-unstable-density-4e9/) at `55a658676d225ed96fc865cfdc28e9222249f496` |
| Budget | Medium. Reuse the requested 4 billion table via the documented builder. Approximately 4 GB file, under 9 GiB total memory including file, one machine. No larger table. |

## Analysis plan

The table itself is regenerated outside Git. Before using it require 4,000,000,001 bytes and SHA-256
`3e0f0db5b2445b1fcbb583f04d367bf02a378c47ab745464f1b711fa78c37284` (R-0303).
The full recurrence check and independent reconstruction belong to EXP-0011 and PR #33.
A small unpruned implementation will cross-check the new analysis.

1. On complete windows compare the histograms of C(n) and C(3^h n) − 3h. Determine how much
   of the actual drop count is *forced* by the two marginal distributions, without pairing.
   Split by divisibility by 3. Check bounds against actual pairs and vary the horizon.
2. Quantify how much of the observed relative-defect dependence follows from these histograms.
   Compare exact aggregate constraints with conditional frequencies. Look for failure of
   extrapolation across sizes or across steps.
3. Investigate a separate construction. Test any new structural conditions and small counterexamples
   independently of the distributional measurements.

This is exploratory work. The historical block fractions and H-0016 are already known.
The incomplete block 30 cannot test the pending predictions for full blocks 30–33.
A zero cumulative drop at horizon h is right-censored. All asymptotic statements require proofs.

## Execution and reproduction

**COMPUTATIONALLY VERIFIED** for the finite counts below. The slope outside
the tested windows is unknown. Original analysis at
`d0af8241c6a12c4be379f73b560302af9a00ed98`, raw costs and histories added at
`08f781f2ef91fc1d31a6b61d714d891a8f356b9d`. Use the latter version for the
following commands. The source of the two table generators is pinned separately.
The original question and exploratory plan above precede these runs.

From the repository root, Linux x86-64, Bash, GCC/G++ with C++17, Python 3.10+
with assertions enabled. Use a fresh scratch directory outside Git. If the
verified binary is already available, pass it directly as the first argument
of `run.sh`. The two regeneration options below can be used separately.

```bash
set -eu
B=$(mktemp -d)
E=experiments/EXP-0022-atlas3-density
gcc -O3 -march=native -Wall -o "$B/ctab" algorithms/c/complexity_table.c
"$B/ctab" 4000000000 "$B/cost.bin"
bash "$E/run.sh" "$B/cost.bin" "$B/out"
```

Independent regeneration using the second implementation from PR #33
(allow another 4 GB disk if retaining both files).

```bash
set -eu
B=$(mktemp -d)
E=experiments/EXP-0022-atlas3-density
git fetch origin refs/pull/33/head
git show 63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35:research/atlas2-independent-audit/table.cpp > "$B/table.cpp"
g++ -O3 -march=native "$B/table.cpp" -o "$B/table"
"$B/table" 4000000000 "$B/independent.bin"
bash "$E/run.sh" "$B/independent.bin" "$B/out"
python3 -m pytest -q tests/test_atlas3_density.py
```

The single-threaded runs used an Intel Xeon Platinum 8573C, Linux Debian 13,
about 9.7 GiB available memory, GCC/G++ 14.2 and Python 3.12.16. We ran the two
builders in separate workspaces. The first run took 632.595 s wall
(623.010 + 8.393 s CPU), maximum cost 72, FNV-1a `73cc3b9d669c40b1`.
The second took 233.013 s (223.753 + 8.769 s CPU) with a built-in
unpruned cross-check through 20,000. Both regenerated the exact R-0303 digest
above, including index 0. For the exhaustive recurrence audit of the original
binary see EXP-0011. The original analysis reproduced all three initial CSVs
byte for byte in the two runs (26.016 and 42.182 s). The extended script with
the additional raw scan and fourth CSV took 45.141 s (42.654 + 2.382 s CPU)
on the second binary. It compares all four CSVs with the tracked versions.

| Local intermediate | Bytes | SHA-256 |
|---|---:|---|
| cells.csv | 813068 | `6e21117fd437fd86ba97bff190231dae3ad42cd14397d695da43d66b65a4ae2e` |
| raw.csv | 69411 | `4ac29cb8bb1e766637833342386b7e006818363d1a9b1e1aacaed49d51871515` |

## Reading the results

Use block `b` for the half-open interval from 2^b to 2^(b+1), truncated to
3^h n ≤ 4,000,000,000. The flag `coprime` is 1 for 3 ∤ n, 0 for 3 ∣ n, and 2
for the pooled population before bounding. We never compare distinct horizons
as a time series unless all are complete. Let D_h = C(n)+3h−C(3^h n).

* [windows.csv](windows.csv) covers h = 1,…,6 where available. `n` counts
  individuals. `hit` counts D_h > 0, `first` counts D_h > 0 with D_(h−1) = 0,
  `at_risk` counts D_(h−1) = 0, and `amount` sums D_h. `low` and `high` are
  sharp marginal bounds on hits in the model of
  [DISTRIBUTIONS §1–2](../../research/atlas3-density/DISTRIBUTIONS.md).
  The script matches all 30 archived EXP-0021 first-step blocks, including
  every archived integer bin and its count of hits.
* [relative.csv](relative.csv) uses complete blocks b ≥ 18, h ≤ 3 and 3 ∤ n.
  The source level is k = floor(20δ(n)). The endpoints in `edges.py` give
  the first j with floor(3^(j/60)) ≥ n by exact integer comparisons, so
  k = 20C(n)−j, even at powers of 3. The destination level is k−20D_h.
  Subtract the nearest integer to the mean source level (half up).
  Columns `start20,end20` give half-open bins in those centred integer units
  from −80 through 85, omitting empty bins. Divide endpoints by 20 for z.
  `flux` sums the upper-tail differences in the bin across residue classes.
  All 50 adjacent comparisons in the selected high range of §2 are separated
  even at the sharp extremes. The range was chosen after seeing data.
* [histories.csv](histories.csv) uses only complete blocks. `raw` refers to
  the integer cost levels C(3^i n)−3i, `fine` to the defect grid. Suffixes
  `end` and `all` give minima using the endpoint histograms and every time
  histogram respectively. `max` is the common maximum. See §4 for the
  proof and example rows.
* [family.csv](family.csv) tests all binary ternary masks containing 0 with
  W = max(1, floor(L/4)), ceil(L/2), L and minimum gaps 1 or 3 **within
  the tail**. We stop at L = 14 so the full largest family fits even after
  tripling. For H = 3^L + sum of r marked powers and N = 107H,
  `sharp` counts C(N) = 3L+r+16, `tight` counts C(N) = 16+C(H), and
  `first` counts C(3N) < C(N)+3. Each condition implies the next.

| L | W | gap | masks | sharp | tight | first |
|---:|---:|---:|---:|---:|---:|---:|
| 14 | 3 | 1 | 4 | 4 | 4 | 4 |
| 14 | 7 | 1 | 64 | 38 | 39 | 39 |
| 14 | 14 | 1 | 8192 | 482 | 2287 | 2519 |
| 14 | 14 | 3 | 88 | 72 | 78 | 78 |

**OBSERVATION.** Crowded masks can have far fewer sharp products than first
drops. This finite comparison supplies neither a threshold for the asymptotic
theorem nor evidence that a particular positive fraction persists. The data
alone do not label a number with D_h = 0 as stable. No extrapolation to
H-0016, no new test of its pre-registered full blocks, and no claim of
mathematical priority are intended.

## Follow-up · first drops at steps 1 to 5

**COMPUTATIONALLY VERIFIED** for the finite columns. The version for this
addition is the commit introducing `profiles.py`, obtained from the root with
`git log -1 --format=%H --diff-filter=A -- experiments/EXP-0022-atlas3-density/profiles.py`.
Use this revision of `run.sh` to include a fifth CSV. It took 52.851 s
(47.771 + 4.910 s CPU) on the second table, with all earlier outputs unchanged.
The additional standalone command from this directory is
`python3 profiles.py "$B/independent.bin" > "$B/profiles.csv"` (0.476 s).

The seeds were selected after inspection for a first drop at h, one for
each h from 1 through 5. For each, test all binary masks containing 0
with the same W choices as in the family scan and no further gap
restriction. Stop separately for each seed when the largest h-shifted
multiple in the full W = L family no longer fits. In [profiles.csv](profiles.csv)
`before` and `after` are normalized seed costs at 0 and h. We check that
the intervening normalized costs equal the initial one. For the multiples,
`first_at_h` requires only a first drop at h, `same_prefix` also requires the
same drop size and `exact_costs` requires every one of the h+1 columns in
[PATTERNS (28)](../../research/atlas3-density/PATTERNS.md).
Here are the last full-width rows.

| a | h | L = W | masks | first at h | same prefix | exact costs |
|---:|---:|---:|---:|---:|---:|---:|
| 107 | 1 | 14 | 8192 | 2519 | 2489 | 478 |
| 3019 | 2 | 10 | 512 | 31 | 30 | 11 |
| 1787 | 3 | 9 | 256 | 23 | 23 | 10 |
| 14513 | 4 | 7 | 64 | 7 | 7 | 6 |
| 3643 | 5 | 7 | 64 | 5 | 5 | 3 |

In particular the 482 sharp products at (107,14,14) in the earlier scan
include four that miss exact equality in the next column. These finite
full-width tests are outside the asymptotic spacing regime. Selection
does not certify condition (27) for the delayed seeds or determine
whether any additional drop occurs after h.
