# H-0009 — Subtraction inequality (numbers just below a·3^k are not cheap)

- **Status:** `CONJECTURE` (registered 2026-12-23 before the held-out test; Atlas II loop task T0011).
- **Notation.** C = integer complexity, C_*(a) = min_j (C(3^j a) − 3j), δ_st(a) = C_*(a) − 3 log₃ a, s = ternary digit sum,
  R*(c) = max_{b ≥ 0} (s(b) − C(b + c)) (finite; computed exactly for c ≤ 250 in `research/atlas2/T0011-beyond-separation/Rstar-250.txt`,
  values between −9 and −1, R*(1) = −1).
- **Statement.** For every a ≥ 1 with 3 ∤ a, every k ≥ ⌈2 δ_st(a)⌉ + 4 and every 1 ≤ c ≤ 3^{k/2}:
  σ(a, c, k) := C(a·3^k − c) − 3k − C_*(a) > R*(c).
- **Why it matters (proved in T0011, Lemma 6).** If N = a3^k + b has a tight sum N = x + y with b < x ≤ y, then
  σ(a, x − b, k) ≤ s(b) − C(x) ≤ R*(x − b) (for k ≥ K(a) + L(b)). So H-0009 gives the sum part of the separation lemma
  (Lemma 3.1 of the PR #30 manuscript) at a width **linear** in the defect, instead of 2M(Λ) = 2·2^{Λ/e}.
- **Training data (seen before registration).** a ≤ 1000, c ≤ 250, table to 4·10⁹: 667 values of a, largest onset 6 (a = 59,
  δ_st ≈ 2.87); onset ≤ 2δ_st(a) + 2 everywhere (equality at a = 1).
- **Pre-registered test (T1).** a ∈ [1001, 100000], 3 ∤ a, c ≤ min(250, 3^{k/2}), all k with a·3^k ≤ 4·10⁹, C_*(a)
  approximated from above by the observed minimum (this can only lower σ). **Prediction:** no violation σ ≤ R*(c) at any
  k ≥ ⌈2δ_st(a)⌉ + 4. Secondary (information only): onset ≤ ⌈2δ_st(a)⌉ + 2. Refuted by a single violation of the primary
  prediction (after checking that it is not an artefact of the C_* approximation).
- **What it would not show.** The product part of separation and the stabilization length (H-0008) are separate inputs; a finite
  test does not prove the inequality for any infinite set.
- **Test result (2026-12-23, after registration, commit 860fd2e → results in T0011).** 66,000 values of a; 10,696 with
  ⌈2δ_st^obs(a)⌉ + 4 ≤ k_max, 20,447 pairs (a, k) at or above this observed threshold: **0 violations** of the primary prediction, 0 of the
  secondary one. Largest observed onset 10. The raised threshold may skip k covered by H-0009. Status stays `CONJECTURE`.
- **Reviewer's observation (T0011 review, training only, not a test).** Empirical onset of C(a3^k + b) = 3k + F(a, b) for
  a, b < 80, 3 ∤ ab, table to 4·10⁸: at most 1.42·(Λ₀ + log₃(a+b) + 2), worst (a, b) = (7, 17). Consistent with a linear (L1).
- **T0014 (2026-12-24).** Proven for every a with δ_st(a) < 1 + 12δ(2) − ε_k (≈ 2.25 for k ≥ 8), conditional on Altman–Zelinsky
  2012 Thm 5.1 (R-0328); since its own range is k ≥ ⌈2δ_st⌉ + 4, H-0009 holds in full for δ_st(a) < 2.25. For c ≤ 3 a violation requires both L_k(a) = C_*(a) and a tight sum a3^k = (a3^k − c) + c. Caveat: H-0009 gives only the
  sum part of separation; R-0329 shows that for a = 1 the affine formula itself needs an exponential onset (via products), so H-0009
  alone cannot give linear thresholds for all a ≥ 1 (see also R-0333 for every fixed a ≥ 2). Status stays `CONJECTURE` in general.

