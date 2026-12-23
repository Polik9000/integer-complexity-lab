# EXP-0011 · Censored density of unstable numbers: data to 4·10⁸ and a pre-registered test to 4·10⁹

- **ID:** EXP-0011 · **Task:** loop T0001 (Atlas II, track A) · **Hypothesis:** [H-0005](../../hypotheses/H-0005-unstable-fraction-grows.md)
- **Status:** plan and predictions registered **before** the 4·10⁹ run (this commit); results appended below after the run.
- **Cost class:** cheap/medium. Pilot at 4·10⁸: build 37 s, check 45 s, statistics < 10 s, RSS ≤ 0.9 GB.
  Extrapolated for 4·10⁹: build ≈ 8–12 min, check ≈ 10–15 min, statistics ≈ 3 min, peak RSS ≈ 4.6 GB, disk 4.0 GB
  (not committed). Inside the loop's operating budget (STATE.md, Rozpočet: one run ≤ 4 CPU-h and ≤ 8 GB).

## Question

The block fraction of numbers with an observed drop at a **fixed** horizon H grows steadily with the size of the number
through 4·10⁸ (T0001, below). Does the growth continue over three more doublings, or does it level off near 6 %?
This is a test of a finite trend only. Neither outcome says anything about the natural density (see "Not shown").

## Definitions

C(n) integer complexity, L_j(n) = C(3^j n) − 3j, d_j = L_{j−1} − L_j, block b = [2^b, 2^{b+1}).
For a horizon H a number n with 3^H n ≤ N is *observed unstable at H* if d_j(n) > 0 for some j ≤ H.
p_H(b) = share of observed unstable numbers among 3 ∤ n in block b (only complete blocks with 2^{b+1} − 1 ≤ N/3^H).
Hazard h_j(b) = share with first drop at exactly j among 3 ∤ n in block b with no drop before j.
*Inherited* first drop at f: some tight product n = xy (C(n) = C(x) + C(y), 1 < x ≤ y) has a factor with a drop by step f.
*Certified stable at H*: no drop through j and δ(3^j n) < δ(107) for some j ≤ H (Altman, Integers 18 (2018) A45, Thm 9(2)).

## Method and commands

```bash
experiments/EXP-0011-unstable-density-4e9/run.sh /path/to/workdir     # N=4000000000 by default
```

1. `algorithms/c/complexity_table.c` builds C(1..N) (the program used for EXP-0001 and Atlas A).
2. `verify_table.c` (adapted from Atlas A `compact.c`, commit 70d0c62) checks the full recurrence: no cheaper product, no
   cheaper sum (Selfridge excludes the rest), some tight root, n ≤ 3^{C(n)/3}. By strong induction a passing table **is**
   C(1..N). Negative controls on the 10⁷ table: lowering C(1439) or raising it by 2 is rejected.
3. `research/atlas2/T0001-density-base/{density,inherit,kdelta,thm9check}.c` compute the statistics.
At N = 4·10⁸ the table has SHA-256 `939a78d3ddf819c042cbbb386b7f46f1dd4177639947d5708e9f41e42ef7bc6f`
(= Atlas A and EXP-0001), and `verify_table` accepts it.

## Data at 4·10⁸ (already measured, T0001) — the training range

| b | 14 | 16 | 18 | 20 | 22 | 23 | 24 | 25 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p_1(b) % | 3.81 | 4.07 | 4.51 | 4.93 | 5.27 | 5.43 | 5.57 | 5.71 |
| p_2(b) % | 4.31 | 4.64 | 5.28 | 5.89 | 6.40 | 6.63 | 6.85 | – |
| h_2(b) % | 0.52 | 0.59 | 0.81 | 1.02 | 1.19 | 1.27 | 1.36 | – |

Last increments of p_1: 0.154, 0.140, 0.140 percentage points per doubling.

## Pre-registered predictions for 4·10⁹ (new blocks only)

| ID | Prediction (3 ∤ n) | Alternative it is meant to separate |
|---|---|---|
| P1 | p_1(b) strictly increasing for b = 25, 26, 27, 28, 29 | levelling off |
| P2 | p_1(29) ∈ [6.05 %, 6.45 %] | saturation (< 6.05 %) or acceleration (> 6.45 %) |
| P3 | p_2(b) strictly increasing for b = 24..27 and p_2(27) ∈ [7.30 %, 7.75 %] | as above, horizon 2 |
| P4 | h_2(b) strictly increasing for b = 24..27 and h_2(27) ≥ 1.50 % | later drops stop gaining |
| P5 | inherited share of first drops at f = 1 increases from b = 26 to b = 29 and lies in [52.3 %, 54.0 %] at b = 29 | multiplicative inheritance not growing |
| P6 | certified-stable share (H = 1) < 0.05 % in every block b ≥ 26 | – (checks that the upper bound stays trivial) |

Scoring: each prediction passes or fails as written; no re-binning, no change of thresholds after the run.
Values above 4·10⁸ come from one builder plus the independent recurrence check (step 2).

## Not shown (whatever the outcome)

- No statement about natural, lower, upper or logarithmic density: a finite block fraction is not a density.
- p_H(b) is a **lower** bound for the true block fraction of unstable numbers (right censoring at H); the upper bound
  1 − (certified stable share) is almost trivial for b ≥ 20.
- No causal claim about inheritance; "inherited" uses only observed drops and tight products.

## Results

(to be appended after the run)
