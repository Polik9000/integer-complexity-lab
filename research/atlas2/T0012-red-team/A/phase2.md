# Phase 2 — comparison with T0003 README (Lemma 0, §1, §2 only; Oponentura not read)

## Line-by-line
- Lemma 0 (M,V ≤ Φ for D ≥ 1/2): checked the inequalities by hand and on a grid D∈[0.5,20): OK.
- Lemma 2.2′ = my O2 (K(n) ≤ V(δ_st(n)), n ≠ 1; n = 1 exception). Agree.
- Lemma S = manuscript Lemma 3.1 with Λ ≥ δ(N); sum part derived from k > 2M(Λ) via 3M ≥ 2B,
  2M ≥ B ≥ log_3 T; b < 3^k from k > 2l+2. Agree (I had k > B + M/2; same content).
- Pozorování P = my O1 (heredity). Agree.
- Věta A, κ = 2M(Λ)+V(Λ+1)+3log_3(b+1)+log_3(a+b)+3.
  * b=0: K(a) ≤ V(Λ) via δ_st(a) ≤ δ(a3^k); a=1 needs k ≥ 1 (κ ≥ 3). Agree.
  * lower bound: product child κ(a/u,b/d) ≤ κ − r via 3log_3((b+1)/(b/d+1)) ≥ 3log_3(d/2) ≥ 3r−1.9 ≥ r
    (checked: (b+1)/(b/d+1) ≥ d/2 ⟺ d ≤ b+2). I used coefficient 2 on log_3 b; same mechanism. Agree.
    They induct on the full equality, I on the lower bound only (free base case); both valid.
  * upper bound: δ_st(A) ≤ F − 3log_3 a ≤ Λ + 3log_3(1+b/(a3^k)) < Λ+1 (3^k ≥ 3b), K(A) ≤ V(Λ+1),
    3^p ≤ b. Identical to my (iii). Agree.
- Důsledek B, κ_B = κ(Λ₀,a,b)+4V₀+L(b). κ(Λ₀,a,3^jb) ≤ κ+4j is right, so only k ≥ κ+3V₀ is
  needed (4V₀ loose by V₀). The +L(b) is redundant: κ already contains V(Λ₀+1)+3log_3(b+1) ≥ V₀+L(b).
  My version: κ_mine + 2V₀. Agree on truth; constants differ only.

## Sharpness / weakened versions (computation: own DP for C(n), n ≤ 10^7, cross-checked against a naive
full DP to 6·10^4 with 0 mismatches; F by recurrence, C_* ≈ min_{3^j a' ≤ 10^7} L_j(a'); a ≤ 300,
b ≤ 6561, k ≥ 1: 19,361,511 triples)
- Rigorous family: a=1, b=2·3^x+1, k=2x: N=(3^x+1)^2, C(N) ≤ 6x+2 < 6x+3 = 3k+F(1,b), δ(N) < 2.
  k = 2log_3 b − 1.26…  ⇒ any κ(Λ,1,b) = f(Λ) + c·log_3 b with c < 2 is false for Λ ≥ 2.
- Family a=3^m+2, b=1, k=m: N=(3^m+1)^2, δ<2, C(N) ≤ 6m+2 < 3k+1+C_*(a) = 6m+3 (C_*(a)=3m+2 for large m
  by Lemma 4.2; numerically m ≤ 7) ⇒ coefficient of log_3 a must be ≥ 1.
- Λ-free thresholds: (a,b,k)=(1,17,14): C(3^14+17)=46 < 47 = 3k+s(17); 3^14+17 = 26·183961,
  183961 = 9(1+27+27²+27³)+1. δ ≈ 4.0. k/log_3(3ab) = 3.91, k − 2log_3(ab) = 8.84.
- Empirical lower bounds on f (cheaper-formula mismatches, log part 2log_3 b + log_3(a+b)):
  Λ≤2: 0.57 (1,6,7); Λ≤3: 4.27 (59,8,1); Λ≤4: 6.21 (1,14,17) — truncated by N ≤ 10^7.
- "Above" mismatches (C(N)−3k > F): 2,055,464, all with k < l + max(1, K(divisors of a)).
- Non-monotonicity: C(2998)=24 < C(1499)=25, so children's D' can exceed parent's D.
