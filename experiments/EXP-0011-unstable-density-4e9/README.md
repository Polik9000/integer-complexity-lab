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

## Results (run of 2026-12-23, appended after the run; predictions untouched)

Code at `754a04d` (tooling fix before the run; predictions from `54457d8`, scoring script `b14c887`).
Environment: Intel Xeon @ 2.30 GHz (4 vCPU, one used), 15 GB RAM, Ubuntu 24.04, gcc 13.3.0, Python 3.13.18.

| Step | CPU s | Wall s | Peak RSS | Output |
|---|---:|---:|---:|---|
| build `complexity_table.c` | 540.3 | 543.0 | 3.73 GiB | `cost.bin`, 4,000,000,001 B, max C = 72, SHA-256 `3e0f0db5b2445b1fcbb583f04d367bf02a378c47ab745464f1b711fa78c37284` (not committed) |
| `verify_table.c` | 638.5 | 640.4 | 4.19 GiB | `{"verified":true,"tight_products":18159810484,"tight_sums":1660442998}` |
| `density.c` | 18.0 | 18.2 | 3.73 GiB | `density.jsonl`, 0 monotonicity violations |
| `inherit.c` | 100.2 | 100.4 | 5.12 GiB | `inherit.jsonl` |
| `kdelta.c`, `thm9check.c` | < 30 | | | `kd4.jsonl`; Thm 9 check: 65,182,821 observed unstable n ≤ N/3, 556,413 with δ < δ(107), 0 violations |

Total ≈ 22 CPU-min. The values in all blocks b ≤ 25 coincide with the 4·10⁸ run.

**Score (`score.py`): all six predictions pass.**

| ID | Result | Values |
|---|---|---|
| P1 | PASS | p_1(25..29) = 5.705, 5.837, 5.966, 6.087, 6.202 % |
| P2 | PASS | p_1(29) = 6.202 % ∈ [6.05, 6.45] |
| P3 | PASS | p_2(24..27) = 6.846, 7.056, 7.256, 7.452 % |
| P4 | PASS | h_2(24..27) = 1.357, 1.433, 1.507, 1.580 % |
| P5 | PASS | inherited share at f = 1, b = 26..29: 51.60, 51.96, 52.27, 52.55 % |
| P6 | PASS | certified stable share, b = 26..29: 0.0208, 0.0111, 0.0061, 0.0027 % |

Further numbers (3 ∤ n): p_3(26) = 7.87 %, p_5(22) = 7.04 %; hazards rise strictly for j = 1 (b = 12..29), j = 2
(16..27), j = 3 (16..26), j = 4 (14..24), e.g. h_3: 0.449 % (b = 20) → 0.659 % (b = 26), h_4: 0.076 % → 0.132 % (b = 24);
for j = 5, 6 the counts are too small to say more (corrected after review T0001, O1). The increments of p_1 shrink slowly:
0.140, 0.132, 0.129, 0.121, 0.115 percentage points per doubling for b = 24→25, …, 28→29.

By-product: the least n with first observed drop at step 7 and 8 are 249,779 and 217,697 (first drop at 6: 38,249,
as in Atlas C). 3^8·217697 has an expression with 63 = C(217697) + 23 ones (strict parser); with C(3^7·217697) = 61
from this table, K(217697) ≥ 8.

## Conclusions

| Conclusion | Status |
|---|---|
| The 4·10⁹ table equals C(1..4·10⁹) (builder + independent full recurrence check) | `COMPUTATIONALLY VERIFIED` |
| All block counts above (finite statements) | `COMPUTATIONALLY VERIFIED` |
| P1–P6 hold; the fixed-horizon share keeps rising through b = 29 while its increments shrink | `OBSERVATION` (H-0005) |
| K(217697) ≥ 8 (a drop exactly at step 8) | `COMPUTATIONALLY VERIFIED` |
| Altman A45 Thm 9(1)–(3) not contradicted for n ≤ 4·10⁹/3 | `COMPUTATIONALLY VERIFIED` (consistency only) |

**Not shown:** see above; in particular the passing predictions say nothing about the limit. A decelerating
increase is compatible both with a finite limit and with unbounded slow growth. (Corrected after review T0001, O4: an
earlier sentence quoted one extrapolation model, which does not belong in a summary.)
