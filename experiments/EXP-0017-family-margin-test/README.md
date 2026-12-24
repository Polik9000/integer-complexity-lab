# EXP-0017 — Test T1 of H-0012 (one-point margin (L1*) in the T0007 family)

- **Question.** Is there a family member and k ≥ ℓ + 6 with C(a3^k + b) ≤ 3k + C(a) + 2? (H-0012, registered before the run.)
- **Method.** `research/atlas2/T0025-gapped-members/scan_h0012.py 6 16 300 out.jsonl`: all members with r ≤ 2 and 300 random
  members (seed 12) for each r = 3..6, ℓ ≤ 16; for each k in [ℓ+6, 40] the exact table if N ≤ 4·10^9, else `ubsearch.py`
  (T0021) with budget 3k + C(a) + 2. Found violations are rigorous (expressions); absence is not a proof.
- **Cost class.** About 1 300 members at 1–8 s each, 4 workers: about 1.5 CPU-h, 25 min wall; capped at 60 min wall.
- **Why this run is allowed** (STATE.md, Strategie): it tests a pre-registered prediction that decides a general statement
  (H-0012, which would imply #U(X) ≥ X^c via T0025 Věta 2).

## Results

(pending)
