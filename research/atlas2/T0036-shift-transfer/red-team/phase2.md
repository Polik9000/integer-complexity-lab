# Phase 2 — comparison with T0036 README

The README matches phase 1 on: Lemma 1, the uniform δ bound (δ(N_{k+t}) ≤ δ(N)+3log_3(N/(a3^k)) is correct), M1, M2, M3,
the case-1 split, the bridge argument (P_p ≥ 3^{e*} > b, P_p ≡ b mod 3^{p+1}), the 0.65 threshold, the 2^d remark, and
W2 → σ = O(Λ² log Λ).

## Errors / gaps
1. Věta 2 allows "e* = ∞" and then claims C(N) ≥ 3k+F(a,b). Not proved: e* = ∞ forces k ≤ 2σ−2, and there Theorem A gives
   nothing. Fix: add k ≥ 2σ−1 (then e* < ∞), or drop the e* = ∞ clause.
2. The proof of Věta 2, step 1, uses "k v Důsledku 3", but the theorem has no such hypothesis. This is unnecessary: a finite
   e* ≤ ⌊log_3 N⌋ ≤ ℓ+k, together with the condition, gives k > ℓ+2σ. That also justifies the missing step "ℓ+σ < n_v" in step 3.
3. Věta 2 states "(k−e*)/σ − 1 exponents", but the proof gives "(k−e*)/σ − 2" windows. The −1 is right only if e* itself is counted.
4. Důsledek 3: "a < 3^{ℓ+1}, 3log_3 a < 3ℓ+3" is then replaced by 1.9. The right constant from a < 3^{ℓ+1} is 3, giving 5/3
   instead of 1.3. The 1.9 = 3log_3 2 needs a < 2·3^ℓ, which the family satisfies. Fix: cite that.
5. Důsledek 3 (B): "užito 1+δ(a)/6 ≤ σ" is assumed, not proved. No lower bound on σ in terms of δ(a) is known (digit sums give
   only σ ≳ log r, while δ(a) ≤ r+3). Fix: "≥ (k − 3ℓ − 2 − δ(a)/3)/(2σ) − 3".
6. "e* ≥ ℓ+2σ in both branches" is false in branch 2, but not used. What is used is e* < ∞ and, in branch 2, e* < k.
7. σ depends on the representation, but the threshold and (B) are quantified over "every representation". Use
   σ_max = c_α K² + K + 2.
8. The README does not state δ(a) ≤ s(a) = r+3 (Horner), which is needed for Λ = O(r).
9. Link: r² log r is not degree 2 in T0032 Věta 1 (ℓ ≍ r ≍ m there). It gives exp(c√(log X/log log X)) = exp((log X)^{1/2−o(1)}).
   Ruling out (B) at k = 3ℓ+Cr² log r means only O(1) bridge exponents. With E(r) exponents the degree is 2+deg E+ε.
   The README does present this as conditional ("Kdyby…"); it is conditional on F ≥ C(a)+3 and on the exponent bound.
10. "Oponentura: viz níže" points to nothing: there is no review section, yet all three items are labelled PROVEN.
11. Lemma 1 is labelled `PROVEN`, but it uses Altman Prop 4.5, so for consistency it should be "PROVEN vůči LITERATURE".
