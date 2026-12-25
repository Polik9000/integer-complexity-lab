# EXP-0021 — T0058: tightness of products, first-step hazard by defect, sum witnesses (table to 4·10⁹)

- **ID:** EXP-0021. **Task:** loop T0058 ("Horní mez: má U nulovou hustotu?"), step 1.
- **Status of this file:** plan and predictions are written and committed **before the run**. Results are appended below
  the line "Results" after the run, without changing the plan.

## Question

The existing block shares (R-0305, H-0005) give only lower bounds for #U(X)/X. Three statistics have not been computed
before, and they bear on whether U could have density 0:
1. **Tightness** t_x(b): the share of n (3 ∤ n, 2^b ≤ n < 2^(b+1)) with C(xn) = C(x) + C(n), for x ∈ {2, 4, 5, 7, 8, 10, 11, 107}.
   - Stability is tightness with all powers of 3: n is stable iff C(3^k n) = C(3^k) + C(n) for all k.
   - R-0301: if x ∈ U and C(xy) = C(x) + C(y), then xy ∈ U.
   If tightness becomes rarer for larger n for every x, that points away from "almost all n are stable".
2. **Hazard by defect** h(b, d): the share of F1 = {n : C(3n) ≤ C(n) + 2} among 3 ∤ n in block b with ⌊δ(n)⌋ = d.
   Also reported: the mean δ(n) per block.
3. **Witness type:** among F1 (3 ∤ n), the share with a sum witness C(3n − j) + C(j) ≤ C(n) + 2 for some j ≤ 100, and for j = 1 alone.

## Method

- One pass of `stats.c` over the exact table C(0..4·10⁹) from EXP-0011 (`cost.bin`, SHA-256
  `3e0f0db5b2445b1fcbb583f04d367bf02a378c47ab745464f1b711fa78c37284`, checked again on 2026-12-25 before this run).
- All comparisons are exact integer comparisons. Only the δ-binning uses double-precision log₃, so a bin boundary may be
  misassigned in rare cases; this affects S2 bins only.
- Blocks are reported as "full" if the whole block satisfies xn ≤ N (S1) or 3n ≤ N (S2, S3).
- Code test before registration: the program ran on C(1..10⁷) (`c10m.bin`) only to check that it runs. Only the sanity
  line was looked at: C(1, 2, 6, 107, 299, 897) = 1, 2, 5, 16, 19, 21, which agrees with R-0302. No other output was inspected.

## Commands

```
cc -O2 -Wall -o stats stats.c -lm
./stats cost.bin > stats.jsonl            # cost.bin = EXP-0011 table, N = 4e9
python3 score.py stats.jsonl > score.txt
```

## Cost class

One thread, expected under 15 CPU-min, 4 GB read through mmap (RAM 15 GB). Within the 30 CPU-min limit; no plan approval needed.

## Predictions (registered before the run; scoring in `score.py`)

- **P1.** For each x ∈ {2, 4, 5, 7, 8, 10, 11}, t_x(b) is strictly decreasing over consecutive full blocks with b ≥ 20.
- **P2.** For b ∈ {24, 28}, h(b, d) is nondecreasing in d over the bins with ≥ 10⁴ members.
- **P3.** For every d with ≥ 10⁴ members in each of the blocks b = 20, 24 and 28: h(20, d) < h(24, d) < h(28, d). That is,
  size matters beyond the defect. This is the least certain prediction.
- **P4.** The mean δ(n) (3 ∤ n) increases from block to block over the full blocks 20..29, with every increment in
  [0.02, 0.25]. For comparison, Konyagin–Oganesyan Thm 2 (δ > 0.06 log₃ n for almost all n) would correspond to at least
  0.038 per block asymptotically. That is a statement about almost all n, not about the mean in a finite range.
- **P5.** Over the full blocks 24..29, sum witnesses with j ≤ 100 explain ≥ 50 % of F1, and j = 1 alone explains ≥ 25 %.

## What it cannot show

- Nothing about density. Finite tables cannot decide d(U), and all trends are `OBSERVATION`.
- The tightness shares are not certificates of stability or instability for x ≠ 3^k.

## Environment

Intel Xeon @ 2.30 GHz (4 vCPU), 15 GB RAM, Linux 6.18, cc (Ubuntu 13.3.0), Python 3.13.18.

## Results

Run 2026-12-25 on the machine above: `stats` 20.7 s wall, 20.4 s user (`stats.jsonl`, 257 lines, 18 KB). Git commit
of the code: d894ec6 (unchanged). The outputs (`stats.jsonl`, `score.txt`, `q1.txt`, `model.txt`) are committed together with
this section, after the predictions (d894ec6) and Q1 (91881a1). Git shows only that the predictions were committed before the
results, not the time of the run; the code is deterministic and the red team reproduced every output byte for byte.

Scoring (`score.txt`):
- **P1 PASS.** t_x(b) strictly decreasing for all seven x. For example t_2: 90.65 % (b = 20) → 89.72 % (b = 29); t_11:
  34.14 % → 32.32 % (b = 27). x = 107 is not part of P1: 6.40 % (b = 20) → 5.83 % (b = 24).
- **P2 PASS.** h(b, d) increasing in d (b = 24, 28).
- **P3 FAIL.** At fixed d the hazard falls with size: d = 6 gives 22.06 % (b = 20), 6.32 % (24), 1.62 % (28).
- **P4 PASS.** Increments of mean δ: 0.209, 0.207, 0.205, 0.203, 0.201, 0.200, 0.199, 0.197, 0.196 (b = 20→21 … 28→29).
- **P5 FAIL** (narrowly): sum witnesses explain 49.5 % of F1 in blocks 24..29. All of them have j = 1; no case needed
  2 ≤ j ≤ 100. The share falls from 59.3 % (b = 12) to 48.9 % (b = 30).

Held-out check **Q1 PASS** (`q1.txt`): 10/10 cells, h/φ ∈ [0.922, 1.135]. Block 29 ratios are 1.04–1.14.

Notes on Q1 (from the red team, `research/atlas2/T0058-U-upper/red-team/phase2.md`):
- The Q1 text above says "nine points"; `q1.py` uses eight (bin b = 20, d = 7 has 4 010 < 10⁴ members). The code is binding.
- Q1 is an **interpolation** test: the odd blocks lie between the blocks 20/24/28/30 already seen, and their aggregate F1 shares
  (R-0305) and mean δ (P4 output) were known. It is sharp in the drift rate: it passes only for a shift of 0.18–0.20 per block
  (0.15 and 0.22 fail), and the actual increments are 0.196–0.209.
- The partial block 30, seen before Q1 was registered, has a bin in the tested range with ratio 1.52 (d = 7, z = 0.41). On a fine
  grid with z computed per number this is mostly a bin-centre artefact (z ≈ 0.4: 7.64 % against 7.00 % at b = 29).
- z taken at the bin centre is off by up to 0.3 from the true mean z of the bin, so the z axis of φ is shifted.
- On a fine grid (z per number, width 0.2, `red-team/indep_check.txt`) the collapse holds within about ±7 % for b = 28–30 on
  z ∈ [0.4, 2.2] (b = 25 is 10–17 % lower for z < 1). For z ≤ 0 the hazard at fixed z **rises** with size (z ∈ [−0.4, −0.2):
  0.87 / 1.18 / 1.28 / 1.33 % at b = 25 / 28 / 29 / 30). About half of the numbers have z ≤ 0. The range z ∈ [0.3, 2.8] was
  chosen after looking at blocks 20/24/28.

Post-hoc (`model.py`, `model.txt`, no evidence label):
- The sd of δ (3 ∤ n) rises slowly from 0.73 (b = 14) to 0.80 (b = 30).
- A hazard model φ(z − s·j), with s ≈ 0.32 per factor 3, gives at b = 26: 5.28 / 7.88 / 9.07 % for H = 1/2/3 against the
  observed 5.84 / 7.26 / 7.87 %, and 9.86 % for H = 40.
- The cumulative shares hide a larger per-step error (red team): the model's hazards at steps 2 and 3 are 1.8–2.1 times the
  observed ones (b = 26: 2.74 % against 1.51 %, 1.29 % against 0.66 %; b = 22: 2.48 % against 1.19 %), and step 1 is
  underestimated by 6–10 %. Numbers that did not drop at step 1 have a lower hazard than their z predicts, so "Markov in z"
  is refuted by these data. The model's 9–10 % is not supported; the observed lower bound is 7.87 % among 3 ∤ n (b = 26,
  H = 3).

Labels:
- The counts are `COMPUTATIONALLY VERIFIED` (finite, one implementation). The F1 shares agree with R-0305 in every block
  (e.g. 6.202 % at b = 29), and the sanity values agree with R-0302.
- Trends and the collapse are `OBSERVATION`.
- The model is a heuristic.

## Held-out check Q1 (registered after the main run, before looking at the odd blocks)

After the run I looked at the S2 bins of blocks 16, 20, 24, 28 and 30 only. In blocks 20, 24, 28 the hazard looked like a
function of the **relative** defect z = d + 1/2 − mean δ(b) alone. Q1 tests this on the odd blocks 21, 23, 25, 27, 29, whose
bins had not been looked at. φ(z) is the log-linear interpolation of the nine points from blocks 20, 24, 28 with
z ∈ [0.3, 2.8] (`q1.py`). **Prediction:** every odd-block bin with ≥ 10⁵ members and z inside the range of these points has
h/φ ∈ [0.8, 1.25].
