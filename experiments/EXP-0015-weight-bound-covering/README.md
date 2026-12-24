# EXP-0015 — Digit-weight bound over coverings S_43 (T0022)

- **Question.** Bound sup (log2 s(n) − δ(n)) over all n with δ(n) < 43δ(2) using a covering S_43 of leaders
  (T0022 `cover_weight2.py`; for S_34 the bound is 2.5905 in both implementations).
- **Method.** (1) T0015 construction: `dump_cover.py 43` (one build, about 18 min, 12 GB virtual limit because the 4 GB table
  is memory-mapped), then `cover_weight2.py`. (2) T0020 construction: its S_43 (1 135 638 pairs, built in T0020), converted by
  `conv_t0020.py`, then `cover_weight2.py`. Two processes in parallel.
- **Cost class.** About 1–1.5 CPU-h in total, within the reviewer's cap (4 CPU-h, 8 GB per run, at most two runs).
- **Outputs.** The maxima and the top pairs (small text files); coverings are not committed (S_43 of T0015: canonical SHA-256
  `569376ad…04ab8`, EXP-0013; T0020 S43.txt `26e7896b…37a50`).

## Results (2026-12-24)

- T0015 S_43: built by `dump_cover.py 43` in about 15 min (129 294 pairs, same sizes as EXP-0013), bound computation 9 s.
- T0020 S_43: conversion and bound computation 64 s.
- Refined bound (E ≤ 10, `cover_weight2.py … 2.393`): **2.39267 for both S_43 and both S_34**; with E = 1 only: 2.68977 /
  2.6898 (S_43) and 2.5905 (S_34). Outputs `research/atlas2/T0022-weight-bound/cw*.txt`.
- Total about 0.5 CPU-h, below the plan's estimate.
