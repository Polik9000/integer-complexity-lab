# EXP-0008: certified ‖2^k − 1‖ for k ≥ 62 (RQ-2, RQ-9)

| Field | Value |
|-------|-------|
| ID | EXP-0008 |
| Date | 2026-12-10 |
| Question | RQ-2 (exact ‖2^k − 1‖ beyond k = 61), RQ-9 (A(k) = ‖2^k − 1‖ − 2k) |
| Cost class | **medium**, budget approved by the lead's prompt: ≤ 6 CPU-h in total, ≤ 8 GB RAM per process, ≤ 20 GB disk, this machine only |
| Code | `algorithms/exact_single.py`, `experiments/EXP-0003-independent-verification/he_driver.cpp` (He's solver, GPL, not vendored), `research/EXP-0004-independent-proof-audit/tools/{gen_table_free_cert,check_lower_strict}.py`, `certificates/lower/check_lower.py` (v2), `certificates/verify.py`; new driver in this directory |
| Hold | The lead's 2026-11-25 hold on k > 61 runs is lifted by the prompt that started this experiment (certificate architecture exists). |

## Metric

K_max = the largest k such that every k' in 62..K_max has: (a) the same value from He's solver and from
`exact_single.py`; (b) a table-free certificate for ‖2^k'−1‖ > v−1 accepted by `check_lower.py` v2 (statement pinned with
`--target/--claim-gt/--table-sha256`) and by `check_lower_strict.py`; (c) the same certificate with the root raised to > v
rejected; (d) an upper-bound expression with v ones accepted by `certificates/verify.py` (otherwise the k is recorded as
"lower bound certified, upper bound from solver only"). Secondary: highest k with two agreeing implementations but no certificate.

## Method (per k)

1. He's solver (`he_driver K K`, u128) and `ExactSearch` (4·10⁸ table, peel bound as the starting upper bound) give v.
2. Certificate with U = v: `gen_table_free_cert.py` (header names the trivial table [0,1]; the 10⁸ table only seeds the search).
   The printed value must equal v.
3. Both checkers run on the unchanged certificate with the pinned statement. Body SHA-256 = SHA-256 of `zcat cert | tail -n +2`
   (the header embeds the commit, the gzip header embeds a time; this is the EXP-0004 definition).
4. Negative control: header `claim_gt` and the last claim's `j` are raised to v, same checkers, same pins; must be REJECTED
   (this is how EXP-0004 raised the root; the rejection reason is recorded).
5. Upper bound: an expression with v ones is rebuilt from the exact search's split decisions (peel expression when it already has v
   ones), parsed by `algorithms/expression.py` (no `eval`), and written to a temporary certificate JSON checked by `certificates/verify.py`.

`run_tablefree.sh` of EXP-0004 is hard-coded to k = 61 and stays unchanged (historical record); `run_k.py` here is the parameterised driver.
N is computed with Python integers (the bash `$(( (1<<K)-1 ))` of `run_cert.sh` overflows for k ≥ 63).

## Cost model (CONJECTURE, to be refined after the scaling step)

Recorded data: `exact_single` (EXP-0002) 14.3 s (k = 55), 27.8, 31.7, 38.3, 49.9, 83.7, 116.8 s (k = 61): growth ≈ 1.42 per k
(8.2× over 6 steps), but it depends on the slack of k (A(k)), not on k alone. EXP-0004: table-free generation 290 s, each checker ≈ 3 min,
table ≈ 1 min, total 8.2 CPU-min for one certificate at k = 61 (EXP-0007 perf model). He's solver: ≈ 20 s CPU for all k ≤ 61.
Per-k estimate at k = 62 incl. both checkers on the real and the tampered certificate: ≈ 25 CPU-min; × ≈ 1.4 per further k.
So 6 CPU-h allows roughly k = 62..65 or 66. The real numbers are written below after the measurement.

## Running CPU total (user+sys of all child processes, from `os.wait4`)

| Step | CPU-min | Cumulative |
|------|---------|------------|
| (planning only, pytest baseline 18 s) | 0.3 | 0.3 |

## Results

(to be filled in)
