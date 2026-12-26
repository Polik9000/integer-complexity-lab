# EXP-0018 — Test T2 of H-0013 (margin beyond ℓ + ℓ_(r−1))

- **Question / method.** As registered in `hypotheses/H-0013-family-margin-gap.md` (before the run):
  `research/atlas2/T0025-gapped-members/scan_h0013.py 100 out.jsonl` — members with ℓ ∈ {17,18,19} (all with r ≤ 2,
  100 random per r = 3..6, seed 34), k ∈ [ℓ + ℓ_(r−1), ℓ + ℓ_(r−1) + 8] ∩ [·, 45], search for ≤ 3k + C(a) + 2 ones.
- **Cost.** 448 members at 0.1–4 s each: below 30 CPU-min.

## Results (2026-12-24)

448 members, 780 worker-seconds: **no violation** (H-0013 test T2 passed; `h0013_T2.jsonl`). Power check at the same sizes:
the search finds the expected violations just below the threshold for r = 2 (ℓ ∈ {17,18,19}, ℓ_1 = ℓ − 3: k = ℓ + ℓ_1 − 1;
ℓ_1 = ℓ − 2: k = ℓ + ℓ_1 − 3), so the boundary k = ℓ + ℓ_(r−1) is sharp in these cases.
