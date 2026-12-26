# Phase 1 — independent analysis (written before reading T0003 README)

Source read: manuscript main.tex §§2–4 only (Lemma 2.1 digit bounds, Lemma 2.2 first attainment,
eq. (7) cutoffs M,T,B,V, Lemma 3.1 separation, rec. (10) F, Prop 3.2, Cor 3.3, Lemmas 4.1, 4.2).
Notation: N = a3^k + b, l = floor(log_3 b) (b ≥ 1), e = log_3(9/8).

## 0. Where the manuscript uses D = C(a)+C(b)

* §3 intro: δ(N) ≤ C(a)+C(b) by direct construction (in fact δ(N) ≤ δ(a)+C(b)).
* Lemma 3.1 (sum part): x ≤ T(D) uses δ(N) ≤ D (Lemma 2.1 last clause); s(y) ≤ M(D) uses
  δ(y) ≤ δ(N) − e ≤ D. Threshold actually needed: 3^k > T(D) and 2k − 2B(D) > M(D), i.e.
  k > B(D) + M(D)/2 — independent of a, b.
* Lemma 3.1 (product part): s(d)s(f) ≤ 2^{δ(N)/e} (tight) or 2^{(δ_st(N)+H)/e} (slack), both
  ≤ M(D+H) using only δ(N) ≤ D (δ_st ≤ δ). Width (9): k > 2(M'+l) + log_3(a+b).
* Prop 3.2: D enters only through Lemma 3.1 at the parent. Children get their own (implicit)
  thresholds from the induction hypothesis "for all coefficients"; each child (a, b−x) or
  (a/u, b/d) has its own D' = C(a')+C(b'), which need not be ≤ D (C is not monotone under
  division of a by u). Qualitatively harmless (finitely many children, "eventually").
* Cor 3.3: V = V(C(a)+C(b)) bounds K(N) via Lemma 2.2, again only through δ(N) ≤ D.
* Conclusion: everywhere only δ(N) ≤ D (resp. δ(child) ≤ D) is used, never D = C(a)+C(b) per se.

## 1. Two observations that make the threshold uniform

(O1) Heredity. At a tight sum N = x+y (x ≤ y, N ≥ 4): δ(y) ≤ δ(N) − e. At a tight product
N = d f: δ(f) = δ(N) − δ(d) ≤ δ(N). So "δ ≤ Λ" passes to every child of an optimal formula;
the induction can run with ONE Λ, no child-dependent D'.

(O2) Sharpened Lemma 2.2. Its proof only uses δ(m) ≤ D for m = 3^{K(n)} n, and
δ(m) = δ_st(n). Hence, for n ≥ 2: K(n) ≤ V(δ_st(n)). (n = 1 is the one exception:
K(1) = 1, δ_st(1) = 0, V(0) = 0; the manuscript's m = 3 case uses δ(1) = 1.)
So in general K(n) ≤ max(1, V(δ_st(n))).

(O3) The lower bound C(N) ≥ 3k + F(a,b) has a FREE base case: C(a3^k) − 3k = L_k(a) ≥ C_*(a)
for every k ≥ 0. K(a) enters only in the upper bound.

## 2. My statement (Claim A, explicit)

For Λ ≥ 0, a ≥ 1, b ≥ 1 put
  κ_L(Λ,a,b) = 2M(Λ) + 2 log_3 b + log_3(a+b) + 1,
  κ(Λ,a,b)   = max( κ_L(Λ,a,b),  l + V(Λ+1) ),
and κ(Λ,a,0) = max(1, V(Λ)).  (Here f(Λ) ≍ V(Λ+1) ≈ (Λ+1)/e · 2^{(Λ+1)/e}/2.)
Then for all k ≥ κ(Λ,a,b) with δ(a3^k+b) ≤ Λ:  C(a3^k+b) = 3k + F(a,b).

Proof sketch.
(i) b = 0. δ(a3^k) = L_k(a) − 3log_3 a ≥ δ_st(a), so δ_st(a) ≤ Λ, so K(a) ≤ V(Λ) (a ≥ 2, O2),
K(1) = 1. For k ≥ K(a), C(a3^k) = 3k + C_*(a). (Threshold 1 is needed at a = 1: k = 0,
N = 1, δ = 1 ≤ Λ for Λ ≥ 1, C(1) = 1 ≠ 0 = F(1,0).)

(ii) Lower bound, induction on b, statement P(b): ∀a ∀k ≥ κ_L(Λ,a,b): δ(N) ≤ Λ ⇒
C(N) ≥ 3k + F(a,b). P(0) free (O3). Root of an optimal formula of N:
 - tight sum x+y, x ≤ y: k ≥ κ_L ≥ B(Λ)+⌊M(Λ)/2⌋+1 (true since B ≤ 1.5M, checked numerically)
   gives x ≤ b by Lemma 3.1; y = a3^k + (b−x), δ(y) ≤ Λ (O1), κ_L(·,a,b−x) ≤ κ_L(·,a,b),
   so C(N) = C(x)+C(y) ≥ 3k + C(x) + F(a,b−x) ≥ 3k + F(a,b).
 - tight product d f, d ≤ f: κ_L > 2(M(Λ)+l) + log_3(a+b) gives d | b, d | a3^k; d = 3^r u,
   3∤u ⇒ u | a, r ≤ ν_3(b) ≤ l < k. Child f = (a/u)3^{k−r} + b/d, δ(f) ≤ Λ, and
   κ_L(Λ,a/u,b/d) + r ≤ 2M + 2log_3 b − 2r + r + log_3(a+b) + 1 ≤ κ_L(Λ,a,b) (d ≥ 3^r).
   So C(N) ≥ C(d) − 3r + 3k + F(a/u,b/d) ≥ 3k + F(a,b).
 The coefficient 2 on log_3 b is what absorbs the "+r per product child" of Prop. 3.2.

(iii) Upper bound. Take an optimal F-path, terminal (A,0,p), p ≤ l. Charges are ≥ 0 and
C(3^r u) − 3r = L_r(u) ≥ C_*(u) ≥ 3log_3 u, so δ_st(A) ≤ F(a,b) − 3log_3 a. By (ii),
3k + F(a,b) ≤ C(N) ≤ Λ + 3log_3 N, so F(a,b) − 3log_3 a ≤ Λ + 3log_3(1 + b/(a3^k)) < Λ + 1
once 3^{k−1} ≥ b (implied by κ_L). By O2, K(A) ≤ V(Λ+1) (A ≥ 2) and K(1)=1 ≤ V(Λ+1).
Realizing the path backwards (adds/multiplies only) costs 3k + F(a,b) once k − p ≥ K(A),
i.e. k ≥ l + V(Λ+1). Hence equality.  ∎

Verdict on Claim A: TRUE, with κ = f(Λ) + O(log(a+b)), f(Λ) = max(2M(Λ)+1, V(Λ+1)).
Remarks: (a) log a in κ is necessary: a = 3^m+2, b = 1, k = m gives N = (3^m+1)^2,
C(N) ≤ 6m+2 < 3k + F(a,1) = 6m+3 (F = 1 + C_*(a), C_*(a) = 3m+2 for large m by Lemma 4.2),
with δ(N) < 2. (b) The width (9) is lossy: N ≤ (a+1)3^k when b < 3^k, so log_3(a+1) suffices.

## 3. Claim B

Λ₀ = δ_st(a) + s(b), b ≥ 1 (so Λ₀ ≥ 1), J = V(Λ₀).
Step 1: for k ≥ l + max(1,K(a)), the base-3 path gives C(N) ≤ 3k + C_*(a) + s(b), hence
δ(N) ≤ Λ₀; K(a) ≤ V(Λ₀) by O2. Since L_j is nonincreasing, δ(3^jN) ≤ δ(N) ≤ Λ₀ ∀j.
Step 2: for j ≤ J apply Claim A to (a, 3^j b, k+j). κ_L(Λ₀,a,3^jb) ≤ κ_L(Λ₀,a,b) + 3j and
the upper part needs l + j + V(Λ₀+1) ≤ k + j. So k ≥ κ(Λ₀,a,b) + 2J suffices.
Step 3: K(N) ≤ V(δ(N)) ≤ J (Lemma 2.2), so L_j(N) = L_J(N) for j ≥ J.
Step 4: F(a,3^jb) = F(a,3^Jb) for all j ≥ J (pure identity: pick, for each j, one k so large that
Step 2 holds at j and J; then use Step 3 — the manuscript's Cor. 3.3 trick).
Hence for k ≥ κ(Λ₀,a,b) + 2V(Λ₀): L_j(N) − 3k = F(a,3^jb) for all j ≥ 0 simultaneously.
(c = 2 with my κ; c = 1 with the refined width log_3(a+1); the separation width really grows
by j/2·2 = j because log_3 d ≤ ½ log_3(3^jN) grows while the gap k−l is fixed.)
b = 0: identity is L_{k+j}(a) = C_*(a) ∀j, i.e. k ≥ K(a) ≤ max(1,V(δ_st(a))).

Verdict on Claim B: TRUE (with c = 2, or c = 1 after the width refinement).

## 4. Points to check against the other text
- Is K(terminal coefficient) bounded via δ_st (O2) or via δ? Using δ(A) would be unjustified.
- Is the lower bound induction run with hereditary Λ (O1)? Is the base case b = 0 handled
  without K(a) in the lower bound?
- Does a = 1 get the extra "k ≥ 1"?
- Does the per-product-child "+r" get absorbed (coefficient ≥ 1 on log_3 b beyond the width term)?
