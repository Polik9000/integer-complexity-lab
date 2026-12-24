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

## Results

(pending)
