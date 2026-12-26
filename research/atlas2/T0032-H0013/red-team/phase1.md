# Phase 1 — independent reconstruction (written before reading T0032 README)

Numerics: chk.py in this directory (python3 chk.py).

## (V1) generalized Věta 2 with k = P(ℓ,r)

Construction: L = ⌊log₃X⌋−1, r = ⌊θm⌋ distinct t_i ∈ [0,m), ℓ_i = 3+G t_i, ℓ = max, k = P(ℓ,r) (integer, or ⌈P⌉),
a = Σ3^{ℓ_i}+11, b = (a+1)/3 = Σ3^{ℓ_i−1}+4. (L1*) at k + T0025 Lemma 1 ⇒ N = a3^k+b ∈ U. a < 2·3^ℓ (Σ_{i<r}3^{ℓ_i}+11 ≤ (3^ℓ−27)/2+11).

* Size: N < 3^{ℓ+k+1}, ℓ+k+1 ≤ 3+Gm + A(3+(G+θ)m)^d + 1 (ℓ ≤ 3+G(m−1), r ≤ θm: the (G+θ) is right).
  **Problem for d = 1.** The ℓ in ℓ+k+1 is O(m); it is o(m^d) only for d > 1. For d = 1 the construction gives
  m ≈ L/(G + A(G+θ)), not L/(A(G+θ)); the stated exponent overclaims by the factor A(G+θ)/(G+A(G+θ)).
  Example P = 2ℓ (A=2,d=1, the natural H-0013-type linear threshold): true size 3Gm, claimed denominator 2(G+θ) < 3G
  whenever θ < G/2. Fix: hypothesis ℓ+P(ℓ,r) ≤ A(ℓ+r)^d, or denominator A(G+θ)+G when d = 1, or restrict to d > 1.
  For d > 1 the bound is right: m = (1−o(1))(L/A)^{1/d}/(G+θ), count C(m,r) ≥ e^{mH(θ)−O(log m)}.
* Distinctness: 3^{ℓ+k} ≤ N < 2·3^{ℓ+k}+3^ℓ ≤ 3^{ℓ+k+1} for every k ≥ 0 (no need for b < 3^k here). r is fixed, so
  ℓ ↦ ℓ+P(ℓ,r) strictly increasing (P nondecreasing) ⇒ N determines ℓ, then k. Then b is determined even without
  b < 3^k: since a = 3b−1, N = b(3^{k+1}+1) − 3^k, so b = (N+3^k)/(3^{k+1}+1). b's ternary digits (1 at 0,1 and
  ℓ_i−1 ≥ 2) give {ℓ_i}. So P > ℓ is NOT needed for distinctness (it gives b < 3^ℓ < 3^k, which also works, and is
  harmless: (L1*) fails for k ≤ ℓ anyway per T0025 data). Monotonicity in ℓ IS needed (or: ℓ+P strictly increasing).
* Exponent: (H(θ)−o(1))(log₃X/(A(G+θ)^d))^{1/d}, correct for d > 1 (o(1) depends on θ,G,A,d).
Verdict: correct for d > 1; wrong constant for d = 1 (the d relevant to linear thresholds like H-0013).

## (T2) count obstruction to certified instability

Steps: C_*(n) ≤ C(3^j n)−3j ≤ u_n−3j < v_n, so δ_st(n) < v_n − 3log₃n (C(n) ≥ v_n is not used in the counting; it
only makes v_n−3log₃n a *proven* defect). Suppose all n ∈ A∩[1,X] have v_n−3log₃n ≤ s ⇒ δ_st(n) < s.
m = 3^{K(n)}n: δ(m) = δ_st(n) < s; for n ≠ 1 Lemma 2.2′ gives K(n) ≤ V(s), m ≤ 3^{V(s)}X; given m, n = m/3^K with
K ∈ [0,V(s)] ⇒ ≤ V(s)+1 preimages. T0008 Věta 1 at 3^{V(s)}X gives exactly the RHS. Correct.
* n = 1: K(1) = 1 is not covered by Lemma 2.2′. If V(s) ≥ 1 the same bound holds (K(1)=1 ≤ V(s), m=3, δ=0). If
  V(s) = 0 (s < e): every n ≠ 1 in A would have K(n) = 0, i.e. be stable — impossible; so A∩[1,X] ⊆ {1} and
  #≤1≤RHS. Claim survives, but the proof needs this sentence. (s < 0 trivial: v_n−3log₃n > δ_st(n) ≥ 0.)
* Asymptotics: ln RHS = (ln2/e² + ln3/(3e))s² + O(s log s) + (s/e)·max(0, ln log₃X − (s/e)ln2) …;
  constants 60.304 + 3.416 = 63.720, 1/√63.72 = 0.12527. "≈63.7 s² when V(s) ≥ log₃X" right; if V(s) < log₃X
  the RHS is *larger* (extra (s/e) ln log₃X), but that term is o(s²) once s ≫ ln ln X, which holds for
  s ≍ (ln X)^{c/2}. Hence #A ≥ exp((ln X)^c) ⇒ some n ≤ X with v_n−3log₃n ≥ (0.1252−o(1))(ln X)^{c/2}; "0.125" OK.
* "(L1*) gives no explicit v_N, so T2 does not exclude it": conclusion right, reason wrong. T2's proof never uses
  explicitness; it applies to any valid pair v_n, u_n. (L1*) supplies v_N = 3k+C(a)+3 with u_N = 3k+C(a)+5 for 3N,
  so certified defect v_N−3log₃N = δ(a)+3−O(b/(a3^k)). T2 then only forces δ(a) ≳ 0.125√(log #family) − 3 for
  some members — automatic, since the a's are exp(H(θ)m) distinct numbers and T0008 Věta 1 bounds those with small
  δ; and δ(a) < r+2 = θm+2 leaves room. If δ(a) were bounded for all members, T2 WOULD refute (L1*) for X^c many
  members, explicit or not. Correct reason: (L1*) is a relative bound (excess 3 over δ(a)); the absolute defect
  is carried by δ(a), which grows. Also note: T2 with v_n = C(n) is trivially true for all of U.

## (T3) r = 1

a = 3^ℓ+11, c = 11 = 102₃ (s = 3), b = 3^{ℓ−1}+4 = 1…011₃, s(b) = 3 for ℓ ≥ 3. Lemma C(ii) (c=11, H=2):
a stable, C(a) = 3ℓ+3 for ℓ ≥ κ_B(1,11); γ(a) > 2 ⇒ γ(a) ≥ 3 for ℓ > 2(M(5)+2)+log₃12 (≈2.2·10¹⁴), ℓ > L(11).
T0030 Lemma 4 (b < a): F(a,b) ≥ C_*(a)+min(3,γ(a)) = C(a)+3. δ(a) = 3−3log₃(1+11·3^{−ℓ}) < 3 ⇒ δ(a)+2 < 5 ✓;
κ nondecreasing in Λ ⇒ T0028 Lemma 1 (its proof shows C(N) ≥ 3k+C(a)+3 = (L1*)) for every k ≥ κ(5,a,b) ✓.
κ(5,a,b) = 2M(5)+V(6)+3log₃(b+1)+log₃(a+b)+3; the last three terms minus 4ℓ are ≤ 1.79 (ℓ=3), → 0.262; so
≤ 4ℓ+2M(5)+V(6)+2 already; "+8" correct (loose). V(6) ≈ 1.93·10¹⁸, M(5) ≈ 1.09·10¹⁴.
Remark: this is the r = 1 case of T0028 Věta 3 (ℓ₀ := 2, there with k ≥ A₁′+5ℓ), slightly sharper; it says nothing
about r → ∞, which Věta 2 needs. For a fixed (c₀,c₁) instance of (L1*) one needs c₀(ℓ+1)+2c₁ ≥ κ, i.e. c₀ ≥ 5 and ℓ
large (or c₀ = 4 with c₁ astronomically large).
Verdict: correct.
