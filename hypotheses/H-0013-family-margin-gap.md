# H-0013 — One-point margin (L1*) beyond ℓ + ℓ_(r−1)

- **Status:** `REFUTED` (2026-12-25, T0056 red team, finding F1). It fails at its own threshold for small members; see
  "Refutation" below. Repaired version for ℓ ≥ 7: H-0015. (Until 2026-12-25 the status was `CONJECTURE`. It was formulated on
  2026-12-24 **after** seeing the data of H-0012's test T1 (EXP-0017), so T1 is not evidence for it. Test T2 below was
  registered before it was run.)
- **Statement.** For a = 3^ℓ + Σ_{i<r} 3^{ℓ_i} + 11 (ℓ ≥ 3, 3 ≤ ℓ_1 < … < ℓ_{r−1} < ℓ for r > 1, ℓ_0 := 2 when r = 1) and b = (a+1)/3:
  C(a3^k + b) ≥ 3k + C(a) + 3 for every k ≥ ℓ + ℓ_(r−1).
- **Original motivation (before refutation).** For members with a gap ℓ ≥ c·ℓ_(r−1) the threshold is at most (1 + 1/c)ℓ, so H-0013 gives (L1*) of
  T0025 with c₀ = 2 and hence #U(X) ≥ X^c (T0025 Věta 2), without (L2_G).
- **What would refute it.** One member and k ≥ ℓ + ℓ_(r−1) with an expression of at most 3k + C(a) + 2 ones (checked by
  `certificates/verify.py`).
- **Test T2 (pre-registered).** Members with ℓ ∈ {17, 18, 19} (disjoint from T1, which had ℓ ≤ 16): all with r ≤ 2 and 100
  random per r = 3..6 (seed 34), k from ℓ + ℓ_(r−1) to ℓ + ℓ_(r−1) + 8 (at most 45); `ubsearch.py` with budget 3k + C(a) + 2.
  A pass is weak evidence (heuristic search).
- **Result of T2 (EXP-0018).** Passed: 448 fresh members, no violation for k ∈ [ℓ + ℓ_(r−1), ℓ + ℓ_(r−1) + 8]; the search
  re-finds the known violations just below the threshold at the same sizes. The historical T2 status was `CONJECTURE`. The counterexamples below supersede it.
- **Refutation (2026-12-25, T0056).** The exact table (N ≤ 4·10⁸, EXP-0011) has 66 pairs (member, k ≥ ℓ + ℓ_(r−1)). Five of
  them violate the statement, all with ℓ ≤ 6:
  - r = 1, threshold ℓ + 2: a = 38 (ℓ = 3), k = 5, C(N) = 28 < 29; a = 254 (ℓ = 5), k = 7, C(N) = 40 < 41;
  - r = 2: a = 335 (ℓ, ℓ_1) = (5, 4), k = 9, C(N) = 48 < 49; a = 767 (6, 3), k = 9, C(N) = 51 < 52, and k = 11,
    C(N) = 57 < 58.
  Certificates `certificates/atlas2/ATLAS2-T0056-H0013-*.json` (accepted by `verify.py`) give the upper bounds.
  Convention: the statement writes Σ_{i<r} with ℓ_0 := 2 for r = 1, i.e. r powers of 3 including 3^ℓ, and the count 66 takes
  ℓ ≥ 3 for r = 1 (as in T0025 and Důsledek P of T0056). If ℓ = 2 were allowed (a = 20), there would be 12 more violations
  (k = 4..15, C(N) = 3k + 11), so the refutation holds under either reading. C(a) comes
  from the exact table and again from a separate plain DP (`research/atlas2/T0056-H0013-r2/h0013_refute.py`). EXP-0017 missed
  these because it scanned only k ≥ ℓ + 6, and EXP-0018 had only ℓ ≥ 17. The point (5, 4, 9) had been noted in
  `research/atlas2/T0025-gapped-members/red-team/phase1.md` (as refuting the constants (1, 1, 1)) but was not carried over
  here. The at-threshold violations were also visible earlier: T0025 README §1 lists (5, 4, 9) for the constants (1, 1, 1), and §2 (`lstar.py`, 4·10⁹ table) gives a largest violating k − ℓ of 2 for r = 1, which is exactly the threshold ℓ + 2. Neither was checked against H-0013 when it was formulated. The conclusion of T2 is unaffected (T2 had ℓ ≥ 17); R-0347's sentence "all violations found have k ≤ ℓ + ℓ_(r−1) − 1"
  was true only for the scanned range.
- **PR #33 replay.** For N ≤ 4·10⁹ the full threshold scan gives the same five violations among 123 pairs.
  The extra pairs are retrospective data. The absence of further hits does not resolve H-0015.
- **History:** 2026-12-24 formulated, T2 passed (`CONJECTURE`); 2026-12-25 `REFUTED` (T0056), repaired as H-0015.
