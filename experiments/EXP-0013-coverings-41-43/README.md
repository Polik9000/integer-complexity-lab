# EXP-0013 — Coverings S_41..S_43 and the remaining certificates of T0018

- **Question.** Decide (i) whether Δ(98999) ≤ 2 and Δ(103319) ≤ 2, which would make 166571 the least n with Δ(n) = 3, and
  (ii) the exact minima of the patterns 202, 0012, 0011, 0101 (realizations 54208439, 36727331, 2671367, 1902899).
- **Method.** `research/atlas2/T0018-certified-minima/batch_cert.py --kmax 43 --policy min` on `items.txt` (format n:v):
  one build of S_2..S_43 by the T0015 construction, then Algorithm 7 in both implementations per item. Items:
  98999:37 and 103319:37 (C_* ≥ C − 2, i.e. Δ ≤ 2), and the four pattern realizations with v = v_obs.
  Needed levels (exact test): 43, 42, 41, 42, 43, 43.
- **Prediction (registered before the run).** None on the outcome. Either ACCEPT (the claim is certified) or REJECT
  (Algorithm 7 finds a smaller value, which then gives C_*(n) < v and changes the minimum). Both outcomes are recorded.
- **Cost class.** Single build process plus up to 4 workers; estimated 45–70 CPU-min (S_40 took 4 min, roughly ×2.2 per
  level), within the reviewer's cap of 4 CPU-h and 8 GB (`ulimit -v 8000000`). One background job, at most 2 h wall
  (session limit). Tobiáš approved runs over 30 min (STATE.md, Rozpočet).
- **Environment.** 4 vCPU Intel Xeon 2.3 GHz, 15 GB RAM, Linux, Python 3.
- **Outputs.** `batch43.log` and `batch43.jsonl` (small). The covering S_43 itself is not committed; its SHA-256 is recorded.
- **Not covered.** 590399 (needs K = 44, decides the least Δ = 4) and patterns 22, 111, 12, 31 (K ≥ 45).

## Results

**Run 1 (2026-12-24):** stopped after 34 s with `MemoryError` at k = 36. Cause: `ulimit -v 8000000` limits *virtual*
memory, which includes the 4 GB file-backed mmap of the table. Deviation from the plan: run 2 uses `ulimit -v 12000000`
(4 GB mmap + 8 GB, keeping the plan's 8 GB for the process's own memory).

**Run 2 (2026-12-24):** completed, rc = 0, 2694 s wall. Build of S_2..S_43 in one process 1100 s (|S_41| = 67 281,
|S_42| = 92 901, |S_43| = 129 294; canonical SHA-256 of S_34 and S_40 match T0015; S_43 `569376ad…04ab8`), then the six
checks on 4 workers in 1594 s wall. Total about 2.1 CPU-h, within the cap. **All 6 ACCEPT**, 0 disagreements between the two
Algorithm-7 implementations:

| n | claim | level | result |
|---|---|---|---|
| 98 999 | C_* ≥ 37 | 43 | ACCEPT; with the table C_*(98999) = 37, K = 1, drop 2, so Δ(98999) = 2 |
| 103 319 | C_* ≥ 37 | 42 | ACCEPT; C_* ∈ {37, 38}, Δ(103319) ∈ {1, 2} |
| 54 208 439 | C_* ≥ 54 | 41 | ACCEPT; pattern (2,0,2), K = 3 |
| 36 727 331 | C_* ≥ 53 | 42 | ACCEPT; pattern (0,0,1,2), K = 4 |
| 2 671 367 | C_* ≥ 46 | 43 | ACCEPT; pattern (0,0,1,1), K = 4 |
| 1 902 899 | C_* ≥ 45 | 43 | ACCEPT; pattern (0,1,0,1), K = 4 |

Conclusions (with T0018): **the least n with Δ(n) = 3 is 166571**; w((2,0,2)) = 54208439, w((0,0,1,2)) = 36727331,
w((0,0,1,1)) = 2671367, w((0,1,0,1)) = 1902899. Same labels and conditions as R-0335. Logs: `batch43.log`, `batch43.jsonl`.

## Run 3 — negative controls at levels 40–43 (plan, registered before the run)

Red team H (T0019) found that tampered copies and negative controls had been run only at levels ≤ 34 (T0015: tampered
certificates for n = 1787 at level 34) and 23–30 (T0018 `negctl.log`), not at the levels 40–43 used for R-0332 (249779),
R-0335 (seven patterns) and R-0336. A false claim v_obs + 1 for the certified items themselves would need level ≥ 46, so the
controls use other numbers whose false claim C_* ≥ v_obs + 1 is feasible exactly at the level to be tested
(`negctl_items.txt`): 110516:37 (level 40), 106261:37 (41), 102173:37 (42), 100001:37 (43); each has a table expression
showing C_* ≤ 36, so every claim is false. **Prediction:** all four REJECT, with Algorithm 7 finding value 36. Batch mode
builds its own coverings and does not read a covering file, so the "tampered covering" class of T0015 does not apply here;
a false statement is the tampering. Cost: as run 2 (about 1.5–2 CPU-h), `ulimit -v 12000000`.


## Run 4 — C_*(217697) ≥ 39 with the T0015 implementation (plan, registered before the run)

The independent second implementation (T0020) accepted C_*(217697) ≥ 39 with its S_42. With the table (L_8 = 39) this gives
C_*(217697) = 39 and K(217697) = 8, so 217697 would be the least n with K(n) = 8: every smaller n has 3^8·n < 4·10^9 and
no drop at step 8 in the table. Run 4 checks the same claim with the T0015 implementation: `batch_cert.py
items_run4.txt --kmax 42 --policy min --workers 1` (level 42). No prediction on the outcome; a REJECT would be a
disagreement between the implementations and would be investigated. Cost about 25 CPU-min.

## Results of runs 3 and 4 (2026-12-24)

**Run 3** (`negctl43.log`): all four false claims **REJECT**, as predicted. Algorithm 7 found value 36 in every case, with 0
disagreements between the two implementations: 110516 at level 40 (187 s), 106261 at 41 (314 s), 102173 at 42 (507 s),
100001 at 43 (847 s). Build 1572 s (in parallel with run 4 and T0020), wall 2420 s. The canonical hashes of S_40..S_43
equal those of run 2, so the build is deterministic. rc = 1 because the batch contained no ACCEPT; that is intended.

**Run 4** (`run4.log`): C_*(217697) ≥ 39 **ACCEPT** at level 42 (0 solutions over 92 901 pairs, 348 s; build 697 s).
With the table L = (40, 40, 40, 40, 40, 40, 40, 40, 39), this gives C_*(217697) = 39 and K(217697) = 8, drop pattern
(0,0,0,0,0,0,0,1). Since every n < 217697 has 3^8·n < 4·10^9 and no drop at step 8 in the table, **217697 is the least n
with K(n) = 8** (R-0337). The T0020 implementation gives the same result.

