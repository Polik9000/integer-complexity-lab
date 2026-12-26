# EXP-0017 — Test T1 of H-0012 (one-point margin (L1*) in the T0007 family)

- **Question.** Is there a family member and k ≥ ℓ + 6 with C(a3^k + b) ≤ 3k + C(a) + 2? (H-0012, registered before the run.)
- **Method.** `research/atlas2/T0025-gapped-members/scan_h0012.py 6 16 300 out.jsonl`: all members with r ≤ 2 and 300 random
  members (seed 12) for each r = 3..6, ℓ ≤ 16; for each k in [ℓ+6, 40] the exact table if N ≤ 4·10^9, else `ubsearch.py`
  (T0021) with budget 3k + C(a) + 2. Found violations are rigorous (expressions); absence is not a proof.
- **Cost class.** About 1 300 members at 1–8 s each, 4 workers: about 1.5 CPU-h, 25 min wall; capped at 60 min wall.
- **Why this run is allowed** (STATE.md, Strategie): it tests a pre-registered prediction that decides a general statement
  (H-0012, which would imply #U(X) ≥ X^c via T0025 Věta 2).

## Results (2026-12-24)

1 305 members (all 105 with r ≤ 2, 300 random per r = 3..6), 932 s wall, 3 708 worker-seconds (≈ 1 CPU-h). Output
`h0012_T1.jsonl`. **16 violations** (member, k) with an expression of exactly 3k + C(a) + 2 ones, all re-checked with the
strict parser (`ub2expr.py`); certificate for the smallest one: `certificates/atlas2/ATLAS2-T0025-H0012-l10-k16.json`
(a = 3^10 + 3^7 + 11, k = 16 = ℓ + 6). **H-0012 is refuted.**

Structure of the violations (`OBSERVATION`):
- by r: 13 (r = 2), 2 (r = 4), 1 (r = 6);
- k − ℓ ≤ 12 and k/ℓ ≤ 1.75, no violation with k ≥ 2ℓ;
- every violation has **k ≤ ℓ + ℓ_(r−1) − 1** and a small top gap **ℓ − ℓ_(r−1) ∈ {2, 3, 4, 5}**;
- mechanism for r = 2: (N − 1)/3 = (3^(ℓ_1) + 1)·Q with a sparse Q (e.g. ℓ = 11, ℓ_1 = 9, k = 17:
  Q = 3^18 + 3^16 + 3^7 + 1), a "crossing" factor that needs k ≈ ℓ + ℓ_1.
