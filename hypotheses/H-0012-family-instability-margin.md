# H-0012 — One-point margin (L1*) for the T0007 family

- **Status:** `REFUTED` (2026-12-24, test T1, EXP-0017; registered before the test). Certificate
  `certificates/atlas2/ATLAS2-T0025-H0012-l10-k16.json`.
- **Statement.** For a = 3^ℓ + Σ_{i<r} 3^{ℓ_i} + 11 (3 ≤ ℓ_1 < … < ℓ_{r−1} < ℓ) and b = (a+1)/3: C(a3^k + b) ≥ 3k + C(a) + 3
  for every k ≥ ℓ + 6.
- **Why it matters.** With any linear threshold in place of ℓ + 6 it implies (L1*) of T0025 and hence #U(X) ≥ X^c
  (T0025 Věta 2), without (L2_G).
- **Evidence before registration.** Exact table: 27 119 pairs (member, k) with r ≤ 5; all violations have k ≤ ℓ + 5
  (`research/atlas2/T0025-gapped-members/lstar.py`).
- **Test T1 (pre-registered).** Members with ℓ ≤ 16 (C(a) exact from the table): all with r ≤ 2 and a random sample of 300
  per r = 3, …, 6 (seed 12, `scan_h0012.py`; the full set of about 6 500 members would cost about 7 CPU-h, above the cap),
  ℓ + 6 ≤ k ≤ 40: search for an
  expression with at most 3k + C(a) + 2 ones by `research/atlas2/T0021-family-L1/ubsearch.py`. **Refutation:** one such
  expression, checked by `certificates/verify.py`. A pass is weak evidence (heuristic search; it re-finds 93–95 % of
  known dips, T0021).
- **Result of T1.** 16 violations among 1 305 members, all with k ≤ ℓ + ℓ_(r−1) − 1 and top gap ℓ − ℓ_(r−1) ≤ 5; see H-0013.
