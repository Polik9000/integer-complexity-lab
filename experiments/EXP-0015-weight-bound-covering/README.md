# EXP-0015 — Digit-weight bound over coverings S_43 (T0022)

- **Question.** Bound sup (log2 s(n) − δ(n)) over all n with δ(n) < 43δ(2) using a covering S_43 of leaders
  (T0022 `cover_weight2.py`; for S_34 the bound is 2.5905 in both implementations).
- **Method.** (1) T0015 construction: `dump_cover.py 43` (one build, about 18 min, 12 GB virtual limit because the 4 GB table
  is memory-mapped), then `cover_weight2.py`. (2) T0020 construction: its S_43 (1 135 638 pairs, built in T0020), converted by
  `conv_t0020.py`, then `cover_weight2.py`. Two processes in parallel.
- **Cost class.** About 1–1.5 CPU-h in total, within the reviewer's cap (4 CPU-h, 8 GB per run, at most two runs).
- **Outputs.** The maxima and the top pairs (small text files); coverings are not committed (S_43 of T0015: canonical SHA-256
  `569376ad…04ab8`, EXP-0013; T0020 S43.txt `26e7896b…37a50`).

## Results

(pending)
