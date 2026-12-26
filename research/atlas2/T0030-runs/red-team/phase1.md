# Phase 1 — independent reconstruction (written before reading T0030-runs/README.md)

Sources read: T0003 README (Thm A, Cor B, Lemma C, Lemma 0, Lemma 2.2'), T0007 README (Lemma 1, family),
T0028 README (Lemma 1/2), manuscript main.tex §2–§4 (Lemma 2.1, 2.2, 3.1, (10), Prop 3.2, Cor 3.3, Lemma 4.1, (13), Lemma 4.2, Prop 4.3).

## (L4) C_*(a)+min(s(x),γ(a)) ≤ F(a,x) ≤ C_*(a)+s(x), a≥2, 3∤a, 1≤x<a — CORRECT
Upper: manuscript Lemma 4.1 (any a,b). Lower: take any complete path from (a,x).
(i) all multipliers powers of 3 → cost ≥ C_*(a)+s(x) (Lemma 4.1, exact min over such paths).
(ii) first other multiplier 3^v u, 3∤u, u>1; coefficient is still a, so u|a.
  - 1<u<a: charge C(3^v u)−3v ≥ C_*(u); continuation ≥ F(a/u,·) ≥ C_*(a/u) (Lemma 4.1 lower); earlier charges ≥0;
    total ≥ C_*(u)+C_*(a/u) ≥ C_*(a)+γ(a) (def. (13)).
  - u=a: label needs a | B' with 1 ≤ B' ≤ x < a (offsets only decrease, label requires B'>0): impossible.
No 3∤x needed. 3∤a only used to say u=a is "the" full divisor case; with 3|a the u=a case is anyway impossible
since 3∤u. (So 3∤a is superfluous.) γ=+∞ (a prime) is fine.
Numerics (OBSERVATION): own table to 2e8 (repo complexity_table.c, matches ~/data c400m prefix), F by
recursion (10), C_* as min over 3^j m ≤ 2e8: all 333 000 pairs a≤1000, 3∤a, x<a satisfy L4; 0 violations.
(Script scripts/l4check.py.)

## (T1) runs of L unstable numbers — CORRECT (one cosmetic remark)
- a ≡ 2 (mod 3), b=(a+1)/3 = Σ3^{ℓ_j−1}+4 ✓. ℓ_1 ≥ log₃(L+4)+1 gives 4+i ≤ L+3 < 3^{ℓ_1−1}, so s(b+i)=r+s(4+i) ≥ r+1 = H_0 ✓.
  Integer ℓ_1 ≥ ⌈log₃(L+4)+1⌉ ≥ 3 automatically (log₃5+1>2), so T0007's ℓ_1≥3 (needed for s(c_r)=r+2) holds ✓.
- b+L−1 < a (a > 3^{ℓ_1} ≥ 3(L+4)) so L4 applies to x=b+i ✓.
- Lemma C(ii) with c=c_r (3∤c_r, s(c_r)=r+2), H=H_0−1: a stable, C(a)=3ℓ_r+r+2, γ(a)>H_0−1, γ integer ⇒ γ(a)≥H_0 ✓.
  Note s(c_r)+H = 2H_0, so ℓ_r ≳ 2M(2H_0): ℓ_r is already of size L^{6/e}, not only k.
- 3N_i = a(3^{k+1}+1)+3i+1 ✓ ⇒ C(3N_i)−3 ≤ C(a)+3k+1+C(3i+1)=U_i ✓ ⇒ C_*(N_i) ≤ L_1 ≤ U_i.
- If C(N_i) ≤ U_i: δ(N_i) < U_i − 3log₃(a3^k) = δ(a)+1+C(3i+1)=Λ_i; δ(a)<r+2=H_0+1 ⇒ Λ_i < 2H_0 ✓.
- Theorem A: hypotheses are only Λ≥0 real, a≥1, b≥0, k≥κ(Λ,a,b), δ(N)≤Λ. No b<a, no condition on a, no 3∤b.
  κ is nondecreasing in Λ (M,V nondecreasing: V = ⌊D/e⌋(B+⌊M/2⌋), all factors ≥0, nondecreasing) and in b ✓.
  So k ≥ κ(2H_0,a,b+L) suffices for all i<L ✓. Only the lower-bound direction of Thm A is used.
- C(N_i) = 3k+F(a,b+i) ≥ 3k+C(a)+min(s(b+i),γ(a)) ≥ 3k+C(a)+H_0 ≥ U_i+1: contradiction ✓. So N_i∈U.
- Infinitely many / distinct: every k ≥ κ works; N_0(k+1)−N_0(k)=2a3^k > L, so runs are disjoint ✓.
- Size: H_0 ≤ 2+3⌊log₂(3L−2)⌋+1 ≤ 3log₂L+7.76 (C(n)≤3⌊log₂n⌋+1 checked to 2e8; it is the binary Horner bound).
  ℓ_r ≤ max(7Φ(H_0+2)+O(log L), 2Φ(2H_0)+O(log L)); k ≤ 2Φ(2H_0)+Φ(2H_0+1)+4ℓ_r+O(1); log₃N_0 ≤ ℓ_r+k+1
  ≤ ~13Φ(2H_0+1) = O(log L)·2^{(6log₂L+16.5)/e} = L^{6/e+o(1)} ✓ (6/e≈55.96; the o(1) hides a factor ≈2^{154}).
  Exponent is an artifact of 3log₂ (better generic upper bounds for C would lower it); not an error.
- Dependencies: Thm A, Lemma C(ii), Lemma 0, Lemma 2.2' (via Cor B in C(ii)), manuscript Lemma 4.1/(13)/Lemma 3.1.
  No circularity. Status = PROVEN conditional on that chain, which is reviewed only internally (same-model referees)
  and rests on an unpublished manuscript.

## (T2) 3^k,…,3^k+L stable for k ≥ max_{b≤L} κ_B(1,b) — CORRECT, essentially already known in-project
- 3^k: C=3k, C_*=3k+C_*(1)=3k (k≥1) ✓.
- Cor B has hypotheses a,b≥1 only; no 3∤b. Its proof: Horner over 3^{k−L(b)} (needs k−L(b)≥K(1)=1 ✓) gives
  C(N) ≤ 3k+s(b), δ(N)<s(b)=Λ_0; Thm A on 3^jN with offset 3^jb (divisibility by 3 irrelevant) for j≤V_0;
  K(N) ≤ V_0 by Lemma 2.2' (N≠1). F(1,3^jb)=s(3^jb)=s(b) (Lemma 4.1: u|1 forces u=1). So L_j(N)=3k+s(b) for j≤V_0,
  C_*(N)=min_{j≤V_0}L_j = C(N) ✓. Only Thm A lower direction + Horner + K-bound actually needed.
- Caveat: T0003 Lemma C(ii) is *stated* with 3∤c; cite Cor B directly (or note the stability half of C(ii) does
  not use 3∤c). Qualitatively T2 is immediate from manuscript Lemma 4.2 ("for each fixed c≥1, 3^ℓ+c is eventually
  stable of cost 3ℓ+s(c)", no 3∤c) by taking the max of the L thresholds. Only the explicit k_0 is new.
- k_0: s(b) ≤ 2(⌊log₃L⌋+1); κ_B(1,b) ≤ 7Φ(s(b)+1)+O(log L) = O(log L)·2^{(2log₃L+3)/e} = L^{2log₃2/e+o(1)} ✓ (≈11.77).

## (C3) densities, syndeticity, run-length lower bounds — CORRECT
T1 ⇒ U thick ⇒ d*(U)=1, d_*(S)=0, S not syndetic. T2 ⇒ S thick ⇒ d*(S)=1, d_*(U)=0, U not syndetic.
Inversion: least start N(L) is nondecreasing in L; take L=⌊(log₃X)^{e/6−ε}⌋ ⇒ log₃N(L) ≤ L^{6/e+ε'} < log₃X ⇒
λ_U(X) ≥ (log₃X)^{e/6−o(1)} (e/6≈0.0179) ✓. Same for S with 3^{k_0}+L ≤ X: λ_S ≥ (log₃X)^{e/(2log₃2)−o(1)} (≈0.0850) ✓.
(Here λ = longest run inside [1,X]; if λ is defined differently, recheck.)

## Things I could not break
No missing hypothesis found. Minor: superfluous 3∤a in L4; ℓ_1≥3 implicit but automatic; T2 citation must be
Cor B not Lemma C(ii) when 3|b; constants astronomically large (bounds say nothing about the data range).
