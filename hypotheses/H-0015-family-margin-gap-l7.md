# H-0015 — One-point margin (L1*) beyond ℓ + ℓ_(r−1) for ℓ ≥ 7 (repair of H-0013)

- **Status:** `CONJECTURE`. Formulated on 2026-12-25 (T0056) **after** H-0013 was refuted by small members (ℓ ≤ 6) found in
  the exact table, so the table data and EXP-0017/EXP-0018 are not evidence for it. Test T1 below is registered before it
  is run.
- **Related:** H-0013 (`REFUTED`), H-0012 (`REFUTED`), R-0347, R-0354, RQ-10, T0025, T0032, T0056 (red-team finding F1).
- **Statement.** For a = 3^ℓ + Σ_{i=1}^{r−1} 3^{ℓ_i} + 11 with 3 ≤ ℓ_1 < … < ℓ_{r−1} < ℓ (r ≥ 1; ℓ_0 := 2 when r = 1) and
  b = (a+1)/3: **if ℓ ≥ 7**, then C(a3^k + b) ≥ 3k + C(a) + 3 for every k ≥ ℓ + ℓ_(r−1).
- **Why it matters.** Same use as H-0013: excluding finitely many ℓ does not change the counting argument, so H-0015 gives
  (L1*) of T0025 with a threshold at most (1 + 1/c)ℓ for members with gap ℓ ≥ c·ℓ_(r−1), and hence #U(X) ≥ X^c (T0025
  Věta 2, R-0354(a) with d = 1).
- **Evidence so far (seen before formulation, not counted):** exact table (N ≤ 4·10⁸): every violation C(N) ≤ 3k + C(a) + 2
  with k ≥ ℓ + ℓ_(r−1) has ℓ ≤ 6 (5 cases; `research/atlas2/T0056-H0013-r2/h0013_refute.out`); EXP-0017 (k ≥ ℓ + 6,
  ℓ ≤ 16) and EXP-0018 (ℓ ∈ {17, 18, 19}) found no violation at or above ℓ + ℓ_(r−1). For r = 2 the threshold holds for
  k ≥ 3ℓ + c₀ by T0056 Věta 1 (R-0396; conditional on INV₃₄, the computer step of R-0395 and T0041 Důsledek 5), so for r = 2
  only the window [ℓ + ℓ₁, 3ℓ + c₀) is open.
- **What would refute it.** One member with ℓ ≥ 7 and one k ≥ ℓ + ℓ_(r−1) with an expression of at most 3k + C(a) + 2
  ones accepted by `certificates/verify.py` (with C(a) exact).
- **Test T1 (pre-registered, 2026-12-25).** `research/atlas2/T0056-H0013-r2/scan_h0013_repair.py`, no sampling:
  - R1: ℓ ∈ [7, 16], every member with ℓ_(r−1) ≤ 5, k ∈ [ℓ + ℓ_(r−1), ℓ + 5]. This window was never scanned: EXP-0017 started
    at k = ℓ + 6 and EXP-0018 had ℓ ≥ 17. 80 members, 150 pairs.
  - R2: ℓ ∈ {20, 21}, every member with r ≤ 2, k ∈ [ℓ + ℓ_(r−1), ℓ + ℓ_(r−1) + 4] (k ≤ 45). 37 members, 185 pairs.
  - Power check P: r = 2, ℓ ∈ {20, 21}, ℓ_1 ∈ {ℓ − 3, ℓ − 2}, k ∈ [ℓ + ℓ_1 − 4, ℓ + ℓ_1 − 1]. The search should find some
    violations here (crossing mechanism of EXP-0017).
  Method: exact table if N ≤ 4·10⁸, else `ubsearch.py` (T0021) with budget 3k + C(a) + 2. **Prediction:** no violation in
  R1 ∪ R2; at least one hit in P. A pass is weak evidence (heuristic search). A hit in R1 ∪ R2 refutes H-0015 once it is
  converted by `ub2expr.py` and accepted by `certificates/verify.py`.
- **Amendment to T1 (2026-12-25, before R2 and P were run).** The first start stopped with an error for ℓ ∈ {20, 21}:
  there a > 4·10⁸, so C(a) is not in the table. R1 had run for 77 of its 80 members by then, with no violation. Change, which
  affects only how C(a) is obtained: for a > 4·10⁸, C(a) := v, the ones count of an explicit expression (r = 1:
  3²(3^(ℓ−2)+1)+2 with 3ℓ+3 ones; r = 2: the expressions of `check_alg7.py`). v is certified exact by Algorithm 7 over S₃₄
  (T0015 certificate principle, conditional on INV₃₄). The whole of T1 (R1, R2, P) is then rerun unchanged.
- **Note on R1 (record check, 2026-12-25).** "Never scanned" holds for the heuristic scans EXP-0017 and EXP-0018 only. 6 of the
  150 R1 pairs have N ≤ 4·10⁸ and were already seen in the table scan `h0013_refute.py` before H-0015 was formulated, and 23
  have N ≤ 4·10⁹, inside the range of T0025's `lstar.py` (2026-12-24). So 144 pairs are fresh with respect to the 4·10⁸
  scan, and 127 with respect to both.
- **Result of T1 (EXP-0020, 2026-12-25).** Passed: no violation in R1 (80 members, 150 pairs) or R2 (37 members, 185
  pairs). The power check P found 4 violations below the threshold (k = ℓ + ℓ_1 − 3 for ℓ_1 = ℓ − 2, k = ℓ + ℓ_1 − 1 for
  ℓ_1 = ℓ − 3), all re-checked by the strict parser. Status stays `CONJECTURE` (weak support: heuristic search).
- **History:** 2026-12-25 formulated and T1 registered (T0056); amendment above; T1 passed (EXP-0020).
