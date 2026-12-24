# EXP-0016 — Least n with Δ = 4: covering S_44 (T0023)

- **Question.** Raise the lower bound for the least n with Δ(n) = 4 from 590399 (R-0335) as far as one run within the cap allows.
- **What the full decision would need** (`research/atlas2/T0018-certified-minima/needK.py`, refined): certifying
  C_*(n) ≥ C(n) − 3 for all n < 4721323 needs covering levels up to 53. The non-trivial numbers needing more than 44 are
  1081079 (48), 2041199 (50), 3243239 (48), 3346559 (47), 3541823, 3625367, 3669839 (45) and 3840479 (53). Extrapolating
  the T0015 build times (×1.8 per level: 493 s at level 43), S_48 alone costs about 2.6 h for its last level and
  S_53 about 110 CPU-h in total, with an estimated 15–20 GB RAM for 3.7 million pairs. This is far above the cap
  (4 CPU-h, 8 GB per run), so it is not attempted.
- **This run.** `least_delta.py 4 --x 1081079 --kmax 44 --workers 4`: builds S_2..S_44 once (T0015 construction), then
  certifies Δ(n) ≤ 3 for every n < 1081079 (trivial / derived from n/3 / Algorithm 7 in both implementations). The only
  numbers in range needing level > 40 are 590399 (44) and 907199 (43). The final step (X = 1081079 itself, needs level 48) is
  reported as infeasible. **Prediction:** none (each certificate either passes, or an Algorithm-7 value below v exhibits
  Δ(n) = 4, which would give a new upper bound for the least Δ = 4).
- **Cost class.** Build about 30 min single core, certificates about 20–30 min on 4 workers; about 1.5–2 CPU-h, 12 GB virtual
  (the 4 GB table is memory-mapped), one background job of at most 2 h wall.
- **Second implementation (task item 4).** Afterwards, T0020's checker on its own S_44 for 590399 and 907199 and a sample.

## Results (2026-12-24)

- **Main run** (`delta4_S44.log`, `delta4_S44.summary.json`): build of S_2..S_44 in 2306 s (|S_44| = 179 701, canonical SHA-256
  `2dab70db…6d7f19`; S_34, S_40, S_43 hashes equal to T0015/EXP-0013). For every n < 1081079: 266 722 trivial,
  219 593 derived from n/3, 594 763 Algorithm-7 certificates ACCEPT (594 443 per n with both implementations, 320 via the
  shared enumeration at levels 32–44, among them 590399 at level 44 and 907199 at level 43), **0 REJECT, 0 infeasible,
  0 disagreements**. 1081079 itself needs level 48: infeasible, as planned. Wall 5176 s, about 3.8 CPU-h (below the cap).
  Per-n records: `delta4_S44.jsonl` (not committed; 76 164 220 bytes, SHA-256 `f064c146…145149e`).
- **Second implementation (T0020, task item 4):** its S_44 (1 677 694 pairs, built from its S_43 in 408 s with
  `T0020-second-implementation/build_resume.py`): 590399 and 907199 ACCEPT (`t0020_check44.jsonl`); three false claims at
  level 44 (94454, 94456, 94457) REJECT with the table value found (`t0020_neg44.jsonl`).
- **Conclusion:** Δ(n) ≤ 3 for all n < 1081079, so **the least n with Δ(n) = 4 lies in [1081079, 4721323]** (was
  [590399, 4721323]); Δ(590399) = 3 exactly (C_* = 42). Same conditions as R-0335.
