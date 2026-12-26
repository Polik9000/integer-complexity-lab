# Phase 1 — independent check (written before reading T0036 README)

Notation: C = complexity, monomial S ⊆ [d] with c_S > 0, exponent e_S = Σ_{i∈S} n_i, L_q = Σ_{e_S<q} c_S 3^{e_S}, μ = log_3 f(1..1).

## (L1) shift transfer — CORRECT
- Any multilinear f is A x_v + B (A = ∂f/∂x_v, B = f|_{x_v=0}); hypothesis is only about the point.
- N_t = a3^{k+t} + b. Prop 4.5: C(N_t) ≤ C + 3(Σn + t) = C(N) + 3t.
- Uniform δ: δ(N_t) ≤ δ_{f,C}(n + t e_v) < δ(f,C) (Prop 4.9), or directly δ(N_t) ≤ C(N) − 3k − 3log_3 a. Fixed Λ ≥ 0.
- a ≥ 1 (leading coeff. sits in A), b ≥ 1 (constant term sits in B). κ(Λ,a,b) fixed. For k+t ≥ κ, Theorem A gives
  3(k+t) + F(a,b) = C(N_t) ≤ C(N) + 3t. No threshold on k, no need for 3∤a or b < 3^k. OK.

## (T2) — CORRECT (remarks only)
- (M1) accessibility: induction over Def 4.1. Constant: {∅}. f⊗g: monomials S⊔T (nonneg coeffs, no cancellation),
  remove from the nonempty part. f⊗x+c: {S∪{x}} ∪ {∅}; S∪{x} with S=∅ → remove x; else remove from S. OK.
  Randomized check of 20000 polynomials: code/m1.py, 0 failures.
- (M2) L_p ≤ f(1..1)·3^{p−1} ≤ 3^{⌈μ⌉+d}·3^{p−1} = 3^{p+σ−2}. The 2^d factor is wasteful but harmless.
- (M3) digits of N zero on [ℓ,k) when b < 3^ℓ, ℓ ≤ k; digit k = a mod 3 ≠ 0.
- Case 1 (2(e*−ℓ−σ) > C(N)/3): since e* ≤ ⌊log_3 N⌋ ≤ ℓ+k and C(N)/3 ≥ log_3 N ≥ ℓ+k, it forces k > ℓ+2σ. Then:
  * e* ≤ k: otherwise L_{k+1} = L_{ℓ+σ} ≤ 3^{ℓ+2σ−2} < 3^k ≤ N mod 3^{k+1} (uses 3∤a). OK.
  * L_{e*} = L_{ℓ+σ} ≤ 3^{ℓ+2σ−2} < 3^{e*}, so L_{e*} = N mod 3^{e*} = b, high part = a3^k exactly.
  * chain from ∅ to a high monomial jumps from < ℓ+σ to ≥ e*: added variable has n_v ≥ e*−ℓ−σ+1.
  * two such variables: n_v+n_w > C(N)/3 ≥ Σn_i, a contradiction. So one v, contained in every high monomial.
  * No low monomial contains v: n_v ≥ e*−ℓ−σ+1 > (ℓ+k)/2+1 > ℓ+σ. So {S∋v} = high, {S∌v} = low, A·3^{n_v} = a3^k, B = b. (L1) applies.
- Window part: if (p−σ,p] is empty for some p ∈ [e*+σ,k), then L_{p+1} = L_{p−σ+1} ≤ 3^{p−1}, so L_{p+1} = N mod 3^{p+1} = b.
  But the monomial at exponent e* ≤ p−σ is low and ≥ 3^{ℓ+σ} > b. Contradiction. This holds UNCONDITIONALLY, not only
  "otherwise"; it is vacuous if e* > k (random test: 470 such cases at small k). Windows of length σ−1 also work.
- e* exists iff some exponent ≥ ℓ+σ; this is guaranteed for k ≥ 2σ−1 (else N ≤ 3^{ℓ+2σ−2} < 3^{ℓ+k}). The statement should say so.
- Randomized test of the case-1 split and the window claim (code/t2.py): 5520 decompositions, 3447 in case 1, 0 failures.

## (C3) — PARTLY: constants need a fix
- Hypotheses of T2 for "b=(a+1)/3": 3∤a is automatic. b < 3^ℓ fails for a = 3^{ℓ+1}−1. 3∤N fails for a ≡ 8 (mod 9).
  So T2 needs the T0025 family (a = 3^ℓ+Σ3^{ℓ_i}+11, ℓ_i ≥ 3), not just b=(a+1)/3.
- C(N)/3 ≤ k + log_3 a + δ(a)/3 + 2/3. The 1.3 needs a < 2·3^ℓ (log_3 2 + 2/3 = 1.2976). For a general a ∈ [3^ℓ,3^{ℓ+1}) it is 5/3.
  The family has a < 1.5·3^ℓ+11 < 2·3^ℓ, so OK there. The threshold e* > (k+3ℓ)/2+σ+0.65+δ(a)/6 then implies case 1. OK.
- Case 2: e* < (k+3ℓ)/2+σ+0.65+δ(a)/6. Disjoint windows ending at p_j = k−1−jσ ≥ e*+σ give count > (k−1−e*)/σ − 1,
  plus 1 for e* itself (e* < k here). Provable: count > (k − 3ℓ − 3.3 − δ(a)/3)/(2σ) − 1 (or −2 without e*).
  The stated "(k−3ℓ)/(2σ) − 4" follows only if σ ≥ 0.55 + δ(a)/18 (or 0.825 + δ(a)/12 without e*). No lower bound on σ in
  terms of δ(a) is available: s(N) = 2r+5 only forces σ ≳ log r, while δ(a) can be up to r+3. ERROR (constant level). Fix: keep δ(a)/3 inside.
- Threshold k ≥ 3ℓ+4σ+3+δ(a)/3: it gives existence of e*, e* ≤ k, and e* < k in case 2. It does not make the count positive
  (at the threshold the count is about 0). σ depends on the representation; state it with σ_max over S_{K,α}.
- σ = O(r² log r): yes, for pairs in Altman's S_{K,α} (W2 does not apply to arbitrary low-defect pairs). Failure of (L1*) gives
  δ(N) < δ(a)+2 =: Λ; α = 1−1/(Λ+2), K ≤ Λ+2, μ ≤ c_α K², c_α = O(log Λ), d ≤ K−1; δ(a) ≤ s(a) = r+3. OK.
- Unconditional consequence: the number of distinct exponents is ≤ 2^d ≤ 2^{K−1}, so if F(a,b) ≥ C(a)+3, (L1*) holds for
  k ≥ 3ℓ + δ(a)/3 + O(σ_max·2^{K}) — exponential in r. A polynomial threshold needs (i) F(a,b) ≥ C(a)+3 (unknown for a
  small top gap, T0032) and (ii) a poly(r) bound on distinct exponents. Both are conditional.
- Link: T0032 Věta 1 needs ℓ+P ≤ A(ℓ+r)^d. With P = 3ℓ + Θ(r² log r · E) and E = O(1), this is degree 2+ε, not 2: it gives
  exp(c(log X/log log X)^{1/2}) = exp((log X)^{1/2−o(1)}), not exp(c(log X)^{1/2}). With E = poly(r) of degree e it is degree 2+e+ε.
