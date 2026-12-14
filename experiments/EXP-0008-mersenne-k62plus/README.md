# EXP-0008: certified ‖2^k − 1‖ for k ≥ 62 (RQ-2, RQ-9)

| Field | Value |
|-------|-------|
| ID | EXP-0008 |
| Date | 2026-12-10 |
| Question | RQ-2 (exact ‖2^k − 1‖ beyond k = 61), RQ-9 (A(k) = ‖2^k − 1‖ − 2k) |
| Status | **done** (2026-12-10..14). K_max = **67**. Branch `claude/exp-0008-mersenne-k62plus-fcs7gl` (see BLOCKED.md B-2) |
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

## Cost model of the original plan (CONJECTURE; superseded by the fit below, which gave 1.30 per k instead of 1.42)

Recorded data: `exact_single` (EXP-0002) 14.3 s (k = 55), 27.8, 31.7, 38.3, 49.9, 83.7, 116.8 s (k = 61): growth ≈ 1.42 per k
(8.2× over 6 steps), but it depends on the slack of k (A(k)), not on k alone. EXP-0004: table-free generation 290 s, each checker ≈ 3 min,
table ≈ 1 min, total 8.2 CPU-min for one certificate at k = 61 (EXP-0007 perf model). He's solver: ≈ 20 s CPU for all k ≤ 61.
Per-k estimate at k = 62 incl. both checkers on the real and the tampered certificate: ≈ 25 CPU-min; × ≈ 1.4 per further k.
So 6 CPU-h allows roughly k = 62..65 or 66. The real numbers are written below after the measurement.

## Results

**K_max = 67.** For every k in 62..67 all four conditions (a)–(d) hold. All values below come from `results.jsonl`
(raw rows, one per k; `summarize.py` regenerates the table). A(k) = ‖2^k − 1‖ − 2k. "Iraids Cor. 2 bound" is
⌊log₂ k⌋ + H(k) − 3 with H(k) the binary Hamming weight (when this experiment ran, H was our reading; on 2026-12-14 it was
checked against the source, where Cor. 2 defines H verbatim as the Hamming weight, see `research/lit-Iraids2012.md`). Rows 55..61 are the scaling step; their k = 61 body hash equals EXP-0004's.
CPU = user+sys of each child process (`os.wait4`), single core each; two checkers and the two negative controls ran in parallel
on a 4-core machine, so wall time is lower than CPU.

| k | v | A(k) | status | Iraids Cor. 2 bound | He s | exact_single s | gen s | strict s | v2 s | neg strict/v2 s | total CPU-min | max RSS MB | cert MB | records | UB | body SHA-256 |
|---|---|------|------|------|------|------|------|------|------|------|------|------|------|------|------|------|
| 55 | 114 | 4 | CV | 7 | 9 | 12 | 33 | 20 | 18 | 18/20 | 2.2 | 410 | 4.2 | 422231 | verified | `4a2fe37e6dc8927b9967fe0fad9a908c5e7850314e500259e6ae247a55117b28` |
| 56 | 116 | 4 | CV | 5 | 13 | 26 | 65 | 40 | 37 | 35/40 | 4.3 | 420 | 7.1 | 704324 | verified | `69f9134e57ee448c610674007b97a0bd201995d56b1d46f3c23b0abd395f2976` |
| 57 | 118 | 4 | CV | 6 | 10 | 27 | 75 | 43 | 45 | 41/46 | 4.8 | 424 | 7.7 | 749413 | verified | `8acd100d588c54eeb281d2350f06442350a7613b632ce0efb5a9372a8b62abcc` |
| 58 | 121 | 5 | CV | 6 | 11 | 37 | 86 | 53 | 53 | 52/59 | 5.9 | 428 | 9.6 | 921560 | verified | `a55482b18a2cc59645c79f014dbc925fee8e817af2a72afe51370346e6f65df0` |
| 59 | 124 | 6 | CV | 7 | 11 | 61 | 139 | 81 | 86 | 86/90 | 9.3 | 432 | 12.4 | 1181880 | verified | `bfc9d617a1a1156000587d0b389129d5b2cf8a0bd66a20595478abca630ad573` |
| 60 | 124 | 4 | CV | 6 | 11 | 77 | 218 | 114 | 119 | 114/120 | 12.9 | 476 | 23.6 | 2352344 | verified | `2e2897d1c109a1ffa626e18ee8aa5ceb1a6e3666aa67508e3ef9d3cf93f45b57` |
| 61 | 127 | 5 | CV | 7 | 13 | 105 | 297 | 159 | 166 | 160/168 | 17.9 | 495 | 31.2 | 3068111 | verified | `ba70b22d2272b1e469fb255cba154d8fe054819d68d2f311b302d970e82b9f59` |
| 62 | 128 | 4 | CV | 7 | 14 | 152 | 322 | 159 | 165 | 159/165 | 19.0 | 510 | 31.2 | 2980182 | verified (not peel) | `e997db2da95202f8232eff8c3b192a820d0c19b6e60922152064115e39cc9354` |
| 63 | 130 | 4 | CV | 8 | 10 | 139 | 325 | 192 | 197 | 191/197 | 20.9 | 560 | 33.1 | 3091302 | verified | `2a1cfc67965497413072127d244bcf5c8a539477de82da73a1c0b6444b204af7` |
| 64 | 132 | 4 | CV | 4 | 13 | 232 | 442 | 277 | 283 | 273/281 | 30.1 | 606 | 39.9 | 3701099 | verified (not peel) | `1adbe3616f6bba11e1f49893ceba30b3395215e461cc2a0a8101faee69f2aeb7` |
| 65 | 135 | 5 | CV | 5 | 14 | 272 | 545 | 324 | 334 | 325/334 | 35.9 | 727 | 47.3 | 4348449 | verified | `9271e45234f5cabca851cf1e72bc6b7a7aa4e5230526a09864e6495bc795be6b` |
| 66 | 137 | 5 | CV | 5 | 15 | 358 | 741 | 441 | 458 | 443/454 | 48.6 | 798 | 63.1 | 5762757 | verified | `5c640ebc71e761eb4866d47b5e47364e833a59a9af9337006fbd4bea228b0507` |
| 67 | 140 | 6 | CV | 6 | 17 | 468 | 983 | 606 | 627 | 604/619 | 65.6 | 880 | 76.9 | 6957631 | verified | `589a283289526afdd3a2eb1bbcb657f9febdfd0d4e7b41ccaf85dff92931060d` |
| 68 | 141 | 5 | CONJECTURE | 5 | 14 | 548 | – | – | – | – | 9.4 | 1062 | – | – | verified (not peel) | – |
| 69 | 144 | 6 | CONJECTURE | 6 | 19 | 665 | – | – | – | – | 11.4 | 1173 | – | – | verified | – |

Sum of per-k CPU: 298.2 CPU-min

"UB verified" = the expression with v ones, rebuilt from the exact search's split decisions, was accepted by `certificates/verify.py`.
"(not peel)" = the peel bound was above v, so the expression comes from the exact search (k = 62, 64, 68).
Expressions are stored in the `ub_expression` field of `results.jsonl` (no JSON certificate files are committed).

**Negative controls (c).** For every certified k both checkers rejected the certificate with the header `claim_gt` and the last claim
raised to v, always at the final claim (`sum split 1 + (2^k−2) not refuted` or a product split), never at a header or parse step.

**Base-case check.** k = 61 reproduced the EXP-0004 body SHA-256 `ba70b22d2272b1e469fb255cba154d8fe054819d68d2f311b302d970e82b9f59`
(3,068,111 records) and the same rejection line (3068112).

### Values (A(k) and Iraids' bound)

| k | 62 | 63 | 64 | 65 | 66 | 67 | 68 | 69 |
|---|----|----|----|----|----|----|----|----|
| ‖2^k − 1‖ | 128 | 130 | 132 | 135 | 137 | 140 | 141 | 144 |
| A(k) | 4 | 4 | 4 | 5 | 5 | 6 | 5 | 6 |
| certificate | yes | yes | yes | yes | yes | yes | no | no |
| status | CV | CV | CV | CV | CV | CV | CONJECTURE | CONJECTURE |

CV = `COMPUTATIONALLY VERIFIED` (R-0203); k = 68, 69 are `CONJECTURE` (R-0204). The k = 55..61 rows of the big table are scaling re-runs of R-0201/R-0007 data (same values as EXP-0002/0003).

### CPU per step (CPU-min)

| Step | k = 55..61 | k = 62..69 | Total |
|------|-----------|-----------|-------|
| He's solver (incl. ≈ 9 s base-table init per call) | 1.3 | 1.9 | 3.2 |
| `exact_single.py` + expression rebuild | 5.7 | 47.3 | 53.0 |
| `verify.py` (upper bound) | 0.0 | 0.0 | 0.0 |
| table-free generation | 15.2 | 56.0 | 71.2 |
| body SHA-256 | 0.1 | 0.2 | 0.3 |
| tampering | 0.2 | 0.5 | 0.6 |
| `check_lower_strict.py` real | 8.5 | 33.3 | 41.8 |
| `check_lower.py` v2 real | 8.7 | 34.4 | 43.1 |
| strict, tampered | 8.4 | 33.3 | 41.7 |
| v2, tampered | 9.0 | 34.2 | 43.2 |

Sum of per-k CPU: **298.2 CPU-min**. One-off costs (C tables 1e8 and 4e8: 0.7; He's checkout, build and k = 55..61 comparison: 0.3; the k = 40 harness test: 0.3;
the baseline pytest: 0.3; He's k = 62..68 look-ahead: 0.8) ≈ 2.5 CPU-min. **Total ≈ 301 CPU-min ≈ 5.0 CPU-h of the 6 CPU-h budget.**
The CPU of two killed first attempts (k = 59 and k = 60, background job lost while the session was idle) was not measured and is not included. Worst case it is one full k = 59 run plus one full k = 60 run, 9.3 + 12.9 ≈ 22 CPU-min, so the total is at most ≈ 5.4 CPU-h, still under the 6 CPU-h budget.
Peak RSS per process: 1.2 GB (`exact_single`, k = 69); checkers ≈ 0.36 GB; generator ≈ 0.37 GB. Disk: tables 0.5 GB, certificates ≈ 0.6 GB in the work directory (not committed).

### Why the certified loop stopped at 67

After k = 67 the running total was ≈ 280 CPU-min; the model (below) predicted ≈ 87–97 CPU-min for k = 68, more than the remaining ≈ 80. That is the planned
stop (budget), not a failure. With the remaining budget the two solvers alone were run for k = 68 and 69 (secondary metric): they agree (141, 144).
**Secondary metric: highest k with two agreeing implementations but no certificate = 69.** Nothing was run beyond 69.

## Scaling model (CONJECTURE)

Log-linear least squares over the 13 certified rows k = 55..67 (max log-residual 0.29–0.41, so the factor depends on A(k) and is only a ±30 % estimate):

| Quantity | growth per k |
|----------|--------------|
| total CPU of one certified k | 1.30 |
| table-free generation | 1.30 |
| `exact_single` | 1.33 (k = 55..69: 1.32) |
| checkers (each) | 1.30–1.31 |
| certificate records | 1.25 |
| certificate size | 1.26 |
| `exact_single` RSS | 1.07 |

He's solver is not the bottleneck: 3–9 s of solving up to k = 69 (the rest of its CPU is table initialisation).
The EXP-0004 estimate (1.42 per k) was too high for k > 61; the first plan used it.

**Feasibility on this one machine (single core per process, extrapolated from the fit, `CONJECTURE`):**
total CPU of one certified k ≈ 87 CPU-min at k = 68, 146 at 70, 247 at 72, 540 at 75 (9 CPU-h), ≈ 2,000 (33 CPU-h) at 80.
So the approved 6 CPU-h allows k ≤ 67 for the whole range in one go (**measured**), and a single k reaches 6 CPU-h at k ≈ 73 (**extrapolated**).
The certificate for one k is 77 MB at k = 67 (**measured**); the extrapolation gives ≈ 110 MB at 68, ≈ 0.5 GB at 75 and ≈ 1 GB at k ≈ 78, a few GB at 85. The 50 MB commit
limit is already exceeded from k = 66 (47 MB at k = 65, 63 MB at 66, 77 MB at 67). Memory is not the limit (< 2 GB predicted at k = 80). Python checkers at ≈ 10 min per k at k = 67
make the checking cost about equal to the search cost; a C or Lean-native checker would be the first thing to change. **Practical limit on one machine: k ≈ 72–75
with a day of CPU, k ≈ 80 only with a faster checker and generator.**

## Conclusions and evidence statuses

| Claim | Status |
|-------|--------|
| ‖2^k − 1‖ = 128, 130, 132, 135, 137, 140 for k = 62..67 | `COMPUTATIONALLY VERIFIED`: two implementations (He's solver, ours), a table-free lower-bound certificate accepted by two checkers with the statement pinned, a rejected tampered copy, and an upper-bound expression accepted by `verify.py`. The two implementations use the same mathematical method (EXP-0003); the checkers trust only the lemmas of the certificate spec; **not `PROVEN`**, no external review, no Lean check for k > 61. |
| ‖2^68 − 1‖ = 141, ‖2^69 − 1‖ = 144 | `CONJECTURE`. Evidence: two agreeing implementations (same method) and verified upper-bound expressions (so ≤ 141, ≤ 144 are `COMPUTATIONALLY VERIFIED`); **no lower-bound certificate**. Refuted by: a rejected correct certificate, a solver disagreement, or an expression with fewer ones. |
| ‖2^64 − 1‖ = 132 equals the value 2^(j+1) + j − 2 for j = 6 predicted in our own plan note (`research/2026-11-25-rq1-strategy-and-exp0003-plan.md:80`) | `OBSERVATION` as first recorded, not checked against the source. **Updated 2026-12-14:** source read; this is the case k = 6 of Iraids et al.'s Observation 2 (stated there for k ≤ 5), now `COMPUTATIONALLY VERIFIED` + `LITERATURE`, see RESULTS R-0207 and `research/lit-Iraids2012.md`. |
| Iraids Cor. 2 (A(k) ≤ ⌊log₂ k⌋ + H(k) − 3, H = Hamming weight, our reading) is tight for every k = 64..69 and for no other k in 40..63; A(k+1) ≤ A(k) + 1 (Thm 8) holds for 20 ≤ k ≤ 69 | `OBSERVATION` as first recorded. **Updated 2026-12-14:** H is the Hamming weight in the source (verbatim). Split by evidence in R-0207: k = 64..67 `COMPUTATIONALLY VERIFIED`, k = 68, 69 `CONJECTURE` (rests on R-0204). |

## Addendum 2026-12-14: B-6 backfill, k = 40..54

After the label rule for pruned searches was adopted (CLAUDE.md §4, BLOCKED B-6), the same pipeline certified the R-0201 values
k = 40..54, which had only two agreeing solvers: `for k in $(seq 40 54); do python3 experiments/EXP-0008-mersenne-k62plus/run_k.py W $k; done`
(commit `fc558be`, same container type; tables rebuilt, 1e8 table SHA-256 `34dbc4da…38f6` reproduced). Rows: `results_k40-54.jsonl`
(phase "B-6 backfill"). All 15 values equal EXP-0002 and EXP-0003; all four verdicts hold for every k; `verify.py` accepts every expression.
CPU 820 s (13.7 CPU-min) for the pipeline plus ≈ 1 CPU-min for the tables; certificates 25,933 (k = 40) to 324,493 records (k = 54),
≤ 3.2 MB gzip, not committed. With the EXP-0008 scaling rows (k = 55..61), every k in 40..67 now has a certificate.

## Re-check the upper bounds (d) without committed certificates

```bash
python3 - <<'PY'
import json, subprocess, sys, tempfile, os
for l in open("experiments/EXP-0008-mersenne-k62plus/results.jsonl"):
    r = json.loads(l)
    if r["k"] < 62: continue
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
    json.dump({"id": f"M{r['k']}", "n": r["n"], "ones": r["v_exact"], "expression": r["ub_expression"]}, f); f.close()
    print(subprocess.run([sys.executable, "certificates/verify.py", f.name], capture_output=True, text=True).stdout.strip()); os.unlink(f.name)
PY
```

## Not shown

- No proof of correctness of the search beyond the conditional proof in `research/proof-exact-search.md`; no external review of the checkers (EXP-0004/0005 only).
- The two solvers share the method (Selfridge-pruned exhaustive split search); a common flaw in that method would not be caught by agreement (the certificates remove this dependence only through the checkers' own lemmas).
- No Lean check for any k > 61, and none for R-0010/R-0007 changed here. Nothing about k = 61 in Lean was run.
- k = 68 and 69 have no lower-bound certificate. k ≥ 70 was not run at all.
- The fits come from 13 points with a ±30 % spread; the feasibility numbers are extrapolations.
- Certificates (≈ 0.5 GB) are not committed. To regenerate k: `python3 experiments/EXP-0008-mersenne-k62plus/run_k.py WORK K` (needs `WORK/table_1e8.bin`, `table_4e8.bin` from `algorithms/c/complexity_table.c`
  with SHA-256 of the 1e8 table `34dbc4da…38f6`, and `WORK/he/he_driver_upstream` from `experiments/EXP-0003-independent-verification/run_he.sh WORK/he 2 2`);
  the body SHA-256 in `results.jsonl` must then match.

## Reproduce

```bash
W=/path/to/work; mkdir -p $W
gcc -O2 -o $W/complexity_table algorithms/c/complexity_table.c
$W/complexity_table 100000000 $W/table_1e8.bin   # sha256 34dbc4da4f105ff7cc01942a6d7b491efba5bceee44bbad87fb0540e461b38f6
$W/complexity_table 400000000 $W/table_4e8.bin
bash experiments/EXP-0003-independent-verification/run_he.sh $W/he 2 2    # builds $W/he/he_driver_upstream (clones He's repo at 742e8c5)
for k in 62 63 64 65 66 67; do python3 experiments/EXP-0008-mersenne-k62plus/run_k.py $W $k; done   # ≈ 3.7 CPU-h
for k in 68 69; do python3 experiments/EXP-0008-mersenne-k62plus/run_k.py $W $k --no-cert; done      # ≈ 21 CPU-min
python3 experiments/EXP-0008-mersenne-k62plus/summarize.py
```

## Environment

Cloud container, 4 cores, 15 GB RAM, Linux 6.18, Python 3.13.18, gcc 13.3.0. Code commit of the runs: see the `commit` field in each row of `results.jsonl`
(the working tree differed from that commit only by files of this experiment directory).

## Recommendation for the next phase

1. Do not extend the Python pipeline much beyond k ≈ 72; if more k are wanted, first write the checker (and ideally the generator) in C and keep the Python/Lean ones as reference.
2. Treat 128..144 as new data: ask the lead whether to send the table (k = 40..69, A(k)) to a reviewer and read Iraids et al. 2012, Observation 2 and the definition of H verbatim, so that the k = 64 match and the tightness observation can be labelled `LITERATURE`-checked. *(2026-12-14: source read, `research/lit-Iraids2012.md`; review package prepared, `review-packages/RP-0002-mersenne-k62-69/`, not sent.)*
3. The tightness at k = 64..69 deserves a hypothesis file (RQ-9): A(k) = ⌊log₂ k⌋ + H(k) − 3 for these k, which a few more k (70..72, one day of CPU) would test.
