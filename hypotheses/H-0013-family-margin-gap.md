# H-0013 — One-point margin (L1*) beyond ℓ + ℓ_(r−1)

- **Status:** `CONJECTURE`. Formulated on 2026-12-24 **after** seeing the data of H-0012's test T1 (EXP-0017), so T1 is not
  evidence for it; test T2 below is registered before it is run.
- **Statement.** For a = 3^ℓ + Σ_{i<r} 3^{ℓ_i} + 11 (3 ≤ ℓ_1 < … < ℓ_{r−1} < ℓ; ℓ_0 := 2 when r = 1) and b = (a+1)/3:
  C(a3^k + b) ≥ 3k + C(a) + 3 for every k ≥ ℓ + ℓ_(r−1).
- **Why it matters.** For members with a gap ℓ ≥ c·ℓ_(r−1) the threshold is at most (1 + 1/c)ℓ, so H-0013 gives (L1*) of
  T0025 with c₀ = 2 and hence #U(X) ≥ X^c (T0025 Věta 2), without (L2_G).
- **What would refute it.** One member and k ≥ ℓ + ℓ_(r−1) with an expression of at most 3k + C(a) + 2 ones (checked by
  `certificates/verify.py`).
- **Test T2 (pre-registered).** Members with ℓ ∈ {17, 18, 19} (disjoint from T1, which had ℓ ≤ 16): all with r ≤ 2 and 100
  random per r = 3..6 (seed 34), k from ℓ + ℓ_(r−1) to ℓ + ℓ_(r−1) + 8 (at most 45); `ubsearch.py` with budget 3k + C(a) + 2.
  A pass is weak evidence (heuristic search).
- **Result of T2 (EXP-0018).** Passed: 448 fresh members, no violation for k ∈ [ℓ + ℓ_(r−1), ℓ + ℓ_(r−1) + 8]; the search
  re-finds the known violations just below the threshold at the same sizes. Status stays `CONJECTURE`.

