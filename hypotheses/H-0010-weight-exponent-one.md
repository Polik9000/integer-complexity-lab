# H-0010 — The ternary digit sum is at most 2^{δ(n)+3}

- **Status:** `CONJECTURE` (registered 2026-12-24, Atlas II loop task T0017, before the test below).
- **Statement.** For every n ≥ 1: s(n) ≤ 2^{δ(n)+3}, i.e. log₂ s(n) − δ(n) ≤ 3 (s = ternary digit sum, δ(n) = ‖n‖ − 3log₃n).
- **Why it matters.** The manuscript's bound s(n) ≤ 2^{δ(n)/e} (exponent 1/e ≈ 9.33) gives the separation width
  2M(Λ) = 2·2^{Λ/e} and hence the exponential in Theorem A. H-0010 would give width 2^{Λ+O(1)}, matching the lower bound
  2^{Λ−2} of T0014 (R-0329) up to a constant factor: the onset of the affine formula would be 2^{Λ+O(log Λ)}.
  Note: in the pure form s(n) ≤ 2^{κδ(n)} (no constant) κ = 1/e is forced by n = 2 (s = 2, δ = e), and multiplying the bounds alone
  would square the constant 2³. This does not exclude other inductive invariants.
- **Evidence (seen before registration).** Exact table to 4·10⁹ (3 ∤ n): max of log₂ s(n) − δ(n) per dyadic block is
  2.04–2.39, overall 2.392 at n = 1934950400 (s = 32). The family 3^{2^r} − 1 gives log₂ s − δ → 2 from below.
- **Pre-registered test (T1).** Structured numbers beyond the table with explicit upper bounds for ‖n‖ (hence LOWER bounds
  for log₂ s − δ): n = 2^α · Π_{i∈I}(3^{2^i}+1) · Π_{e∈E}(3^e+1) · μ with α ≤ 12, I ⊆ {0..7}, E a set of ≤ 4 exponents
  ≤ 60, μ ∈ {1, 5, 7, 13, 19}, ‖n‖ bounded by the sum of the factor costs (2α + Σ(3·2^i+1) + Σ(3e+1) + ‖μ‖).
  **Prediction:** no case with s(n) − 2^{δ_upper(n)+3} > 0, i.e. log₂ s(n) − δ_upper(n) ≤ 3. One violation refutes H-0010
  (because δ ≤ δ_upper).
- **What it would not show.** A finite test proves nothing for all n.
- **Test result (2026-12-24).** T1 found no violation in 2,279,679 cases. The maximum of the lower bounds log₂ s(n) − δ_upper(n) was ≈ 2.392 (α = 11, I = {0}, E = {1, 11}).
  Status stays `CONJECTURE`.
- **Partial proof (2026-12-24, T0022, R-0341).** H-0010 holds for all n with δ(n) < 43δ(2) ≈ 4.61 (conditional on the covering
  S_43): there s(n) ≤ 2^{δ(n)+2.39267}, and the supremum of log₂ s − δ in that range is in [2.391885, 2.39267]. Stronger
  form suggested by these data (formulated after seeing them, not pre-registered): sup_n (log₂ s(n) − δ(n)) < 2.393 for all n.
  Status of H-0010 stays `CONJECTURE` (the asymptotic statement for δ → ∞ is open).
- **Consequences (R-0343).** H-0010 holds for all n < 3^97 and for all n outside a set of density zero (with Konyagin–Oganesyan
  Thm 2). A counterexample needs n ≥ 3^97 with 4.61 ≤ δ(n) < log₂ s(n) − 3.
- **Obstruction (R-0348).** A general proof would give ‖2^k‖ ≥ 3k log₃2 + log₂ s(2^k) − 3; induction over products fails because
  constants from different branches merge. The extremal constant is 2^15 (2.3918).


## Update 2026-12-24 (loop T0031)

Proven up to a factor polynomial in δ: s(n) ≤ 2^(δ(n)+1)(δ(n)+2)²(14.5 + 2.53 log₂(δ(n)+2)) for all n (R-0356, `PROVEN` relative to
`LITERATURE`). The exponent base 2 is sharp. Open: the constant 3 (i.e. removing the polynomial factor).

## Update 2026-12-25 (loop T0059)

- For δ(n) < 3.96, H-0010 holds with the exact constant, relative to the literature alone (R-0404, `PROVEN` relative to
  `LITERATURE`, finite step `COMPUTATIONALLY VERIFIED` by two independent implementations). There
  log₂ s(n) − δ(n) ≤ c₄ = 2.39188515605…, attained at N₄ = 2¹⁵(3¹⁰+1)(3²⁰+1). For δ < 2.97 the exact supremum is
  c₃ = 2.39188515527… (at N₃ = 2¹⁵(3¹⁰+1), the table maximum). This removes condition (A2) of R-0341 for this range. The
  range is shorter than 4.61 because the covering is Altman's literal S_(k,0.99) with k ≤ 4; k = 5 is out of reach in
  Python (about 2·10⁸ candidate products).
- H-0010 holds for all n < 3⁶², independent of (A2) (R-0404, Corollary 2).
- The stronger form sup_n (log₂ s(n) − δ(n)) < 2.393 cannot go below c_∞ = c₂ − 3log₃(1 − 3^(−10)) =
  2.3918851560508589910…: the family 2¹⁵·Π(3^(10·2^i)+1) reaches values arbitrarily close to it with δ → ∞ (R-0406, `PROVEN`).
- Status of H-0010 stays `CONJECTURE`. The asymptotic statement (δ → ∞) is open.
