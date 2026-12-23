# Phase 1 — independent work (written before reading T0007/T0008)

Sources used: manuscript `main.tex` (Lemma 4.1 = lem:path, paragraph after eq. (13) = gamma, Prop. 4.3 = prop:one,
Lemma 2.1 = lem:digit for (4)), plus the black box (Cor. 3.3 explicit + seed statement) given in the task.
Numbering checked: eq.(7)=cutoff, (10)=rec, (11)=all, (12)=path, (13)=gamma.

## (1) One-drop lemma for general stable a — VERDICT: TRUE, with one missing hypothesis h ≥ 1

Statement (corrected): a ≥ 2 stable, 3 ∤ a, **h := ν₃(a+1) ≥ 1** (i.e. a ≡ 2 mod 3), b = (a+1)/3^h,
s(b) ≥ 3, γ(a) ≥ s(b) (γ(a) > s(b) as stated is more than enough). Then for k ≥ κ_B(a,b),
N = a3^k+b has d_j(N) = 0 for j ≠ h and d_h(N) = s(b) − 2 > 0.

If h = 0 is allowed (a ≡ 1 mod 3, b = a+1), "d_0" is undefined; the argument below gives
F(a, 3^j b) = C(a)+2 for all j ≥ 0, so N is *stable*. The statement must say h ≥ 1.

Proof. By the black box, L_j(N) − 3k = F(a, 3^j b) for all j. Compute F via paths (Section 4 preamble):
the cost of a path = sum of charges + C_*(final coefficient); F = min over paths. C_*(a) = C(a) (stable).

* Upper bound, all j: F(a,3^j b) ≤ C(a) + s(b) (Lemma 4.1, s(3^j b) = s(b)).
* Upper bound, j ≥ h: 3^j b = 3^{j−h}(a+1). Path: (if j>h) multiply by 3^{j−h} (u=1, charge 0); subtract 1 (charge 1);
  multiply by d=a (r=0, u=a | a, d | a): charge C(a), new state (1, 1); terminal cost F(1,1)=s(1)=1.
  Total C(a)+2.
* Lower bound. Take any path. (i) All multipliers powers of 3: cost ≥ C_*(a)+s(b) (Lemma 4.1).
  (ii) First multiplier with u ≠ 1 has 1<u<a: u | a is a proper divisor; cost ≥ C_*(u)+C_*(a/u) ≥ C(a)+γ(a)
  (paragraph after (13): earlier charges ≥ 0, C(3^v u)−3v ≥ C_*(u), continuation ≥ C_*(a/u) by (12)).
  (iii) First such multiplier is 3^v a. Before it the coefficient is a and only subtractions / divisions by 3^r occurred.
  Since 3^h b = a+1, gcd(a,b)=1; with 3∤a, a>1 divides no 3^x b, and every offset reached by 3-power divisions
  alone is 3^x b (3 ∤ b). So ≥ 1 subtraction (charge ≥ 1) precedes; the multiplier costs C(3^v a)−3v ≥ C_*(a) = C(a);
  the continuation is at coefficient 1 with a positive offset B'', cost s(B'') ≥ 1. Total ≥ C(a)+2.
  For j < h, case (iii) is impossible: offsets never increase and 3^j b ≤ (a+1)/3 < a.
* Hence F(a,3^j b) = C(a)+s(b) for j<h (needs γ(a) ≥ s(b)), and = C(a)+2 for j ≥ h (needs γ(a) ≥ 2, s(b) ≥ 2).
  Drops: d_h = s(b)−2, all others 0. ∎

Numerical sanity check (observation only): bottom-up F-table (`code/fcheck2.py`, exact C table to 3·10^7, C_* approximated
by min over available j) for all 139 stable a < 3000 with a ≡ 2 (3), s(b) ≥ 3, γ(a) > s(b), 3^{h+3}b ≤ 6·10^4:
F(a,3^j b) − C(a) equals [s(b)]*h + [2,2,…] in every case (only primes a occurred). Actual C(a3^k+b) for k ≤ 8 is
far from the asymptotic regime (expected: κ_B is astronomically large) — not a test of the claim.

## (2) The r-parameter family — VERDICT: TRUE (with the r = 1 convention to be fixed)

a = Σ_{i≤r} 3^{ℓ_i} + 11, 11 = (102)₃, so c := a − 3^{ℓ_r} = Σ_{i<r} 3^{ℓ_i} + 11, s(c) = r+2 (ℓ_1 ≥ 3: no collision with
positions 0..2); a ≡ 2 (mod 3); a+1 = Σ 3^{ℓ_i} + 12, 12 = (110)₃, b = Σ 3^{ℓ_i−1} + 4, 4 = (11)₃, digits at
positions 0,1 and ℓ_i − 1 ≥ 2: s(b) = r+2 ≥ 3, b ≡ 1 (3), so h = 1. 3∤c.

Bounds (r ≥ 2): c ≤ Σ_{m=3}^{ℓ_{r−1}} 3^m + 11 < 3^{ℓ_{r−1}+1}/2, so L(c) = ℓ_{r−1}+1, ⌊log₃c⌋ = ℓ_{r−1},
log₃(c+1) < ℓ_{r−1}+1. (r = 1: c = 11, L = 3, ⌊log₃⌋ = 2, log₃12 ≈ 2.26 — i.e. the same formulas with ℓ_0 := 2;
with ℓ_0 := 0 the generic estimates are false but the slack 7(Φ(6) − Φ(4)) ≈ 2.5·10^19 absorbs them.)

Stability of a: κ_B(1,c), Λ₀ = δ_st(1)+s(c) = r+2:
κ_B(1,c) ≤ 6Φ(r+2)+Φ(r+3)+4log₃(c+1)+3+L(c) ≤ 7Φ(r+3)+5ℓ_{r−1}+8 ≤ ℓ_r. ✓
γ(a) > H := r+2 = s(b): need ℓ_r > 2(M(2r+4)+ℓ_{r−1}) + log₃(c+1) (< 2Φ(2r+4)+3ℓ_{r−1}+1) and ℓ_r > ℓ_{r−1}+1. ✓
So a is stable, C(a) = 3ℓ_r + r + 2, γ(a) > s(b). (Note: ℓ_1,…,ℓ_{r−1} need NOT be large — the black box seed
statement handles arbitrary c; no induction needed.)

Threshold for k: δ_st(a) = 3ℓ_r + r+2 − 3log₃a < r+2, so 3 ≤ Λ₀ = δ_st(a)+s(b) < 2r+4. With M,V ≤ Φ and Φ increasing:
κ_B(a,b) ≤ 6Φ(2r+4)+Φ(2r+5) + 3log₃(b+1) + log₃(a+b) + 3 + L(b). b < 3^{ℓ_r}/2 ⇒ L(b) = ℓ_r, log₃(b+1) < ℓ_r;
a < 1.5·3^{ℓ_r} ⇒ log₃(a+b) < ℓ_r + 0.64. So κ_B(a,b) < 7Φ(2r+5) + 5ℓ_r + 4 ≤ k. ✓
By (1) with h = 1: d_1(N) = r, all other drops 0 ⇒ N ∈ U (in fact K(N)=1, Δ(N)=r).

Injectivity: b < 3^{ℓ_r} < 3^k, so the ternary string of N is that of a followed (after zeros) by that of b; b has only
digits 0/1 and a has its unique digit 2 at position 0. So k = position of the unique digit 2 of N, a = ⌊N/3^k⌋,
r = s(a) − 3, ℓ_i = positions of a's 1-digits ≥ 3. Distinct tuples (r; ℓ_1..ℓ_r; k) ⇒ distinct N, even across r. ✓

## (3) Counting — VERDICT: TRUE (for X ≥ X_0(r), resp. X ≥ X_0(ε); c_r can be lowered to cover all X ≥ 2 since 1 ∈ U)

Y := log₃X, A_r = 7Φ(2r+4)+10, B_r = 7Φ(2r+5)+10. N < 1.5·3^{ℓ_r+k} + 3^{ℓ_r} < 3^{ℓ_r+k+1}, so ℓ_r + k + 1 ≤ Y ⇒ N ≤ X.
Choose 3 ≤ ℓ_1<…<ℓ_{r−1} ≤ Y/80; ℓ_r ∈ [A_r + Y/16, A_r + Y/12] (⇒ ℓ_r ≥ A_r + 5ℓ_{r−1});
k ∈ [B_r + 5A_r + 5Y/12, Y − A_r − Y/12 − 1] (length Y/2 − O(Φ(2r+5))).
#U(X) ≥ C(⌊Y/80⌋−2, r−1)·(Y/48 − 1)·(Y/2 − B_r − 6A_r − 2) ≥ c_r Y^{r+1} for Y ≥ Y_0(r). ✓
Uniform part: let r = ⌊(1−η)(e/(2ln2)) ln Y⌋. Then 2^{(2r+5)/e} ≤ 2^{5/e} Y^{1−η}, so Φ(2r+5) = O(Y^{1−η} log Y) = o(Y) and
the intervals above are nonempty with lengths ≍ Y. ln #U(X) ≥ (r−1)ln(Y/(80r)) + 2 ln Y − O(1)
= (r+1) ln Y − O(r ln r) = (1−η)(e/(2 ln 2))(ln Y)² − O(ln Y ln ln Y); ln Y = ln ln X − ln ln 3.
Hence #U(X) ≥ exp((e/(2 ln 2) − ε)(ln ln X)²) for X ≥ X_0(ε). e/(2 ln 2) = 0.0773362…
(Here e = log₃(9/8) = 0.1072107.) The constant comes from D = 2r+4 inside Φ(D) ≈ 2^{D/e}.

## (4) Counting numbers of bounded defect — VERDICT: TRUE (proof below)

Claim: #{n ≤ X : δ(n) ≤ s} ≤ (s/e+1)(8·3^{s/3})^{s/e}(log₃X+1)^{s/e+1}, all s ≥ 0, X ≥ 1.

Facts (Lemma 2.1 proof): δ ≥ 0; δ(n) ≥ e unless n = 3^r, r ≥ 1 (δ(1)=1); tight product: defects add;
tight sum w = x+y, x ≤ y, w ≥ 4: δ(w) − δ(y) ≥ e and x ≤ 2·3^{δ(w)/3}; tight sum 3 = 1+2 has δ(3)−δ(2) = −e and
2 = 1+1 has δ(2) − δ(1) = e−1 < 0 — these two are the exceptions to "each tight sum raises the defect by e".

Encoding. Product node P (value ≥ 1): P = 3^m · w_1⋯w_t, from the maximal tight-product chain at the top of an optimal
formula, with every terminal factor equal to 3 absorbed into 3^m (terminal 3^r, r≥2, cannot occur: they split tightly,
and no tight sum gives 3^r, r≥2, since that would force δ ≥ e). Factors are ≥ 2 (multiplying by 1 is never tight).
n = 1 is P with m=0, t=0. Each w_i ∉ {1,3} is a sum node: w_i = 2 (encoded x=1, child P=1 with m=0,t=0) or w_i ≥ 4 with
tight sum w_i = x_i + y_i, x_i ≤ y_i, y_i ≥ 2 a product node, x_i ≤ 2·3^{δ(w_i)/3}.
Defect accounting by induction: δ(P) ≥ e·#(sum nodes below P) for P ≥ 2 (P = 3^m: 0; product: additive),
δ(w) ≥ e·#(sum nodes in w's subtree): w = 2: δ = e, one node; w ≥ 4: δ(w) ≥ e + δ(y). Defects are monotone down the tree
(δ ≥ 0), so all x-labels are ≤ 2·3^{s/3}, and T := #sum nodes ≤ s/e. All 3^m ≤ (some node value) ≤ n ≤ X.
Shape: plane tree on {virtual root} ∪ {sum nodes}: ≤ Catalan(T) ≤ 4^T. Labels: T x-labels (≤ 2·3^{s/3} each),
T+1 m-labels (≤ ⌊log₃X⌋+1 each). The labelled tree determines n. Thus for each T,
#{n} ≤ (8·3^{s/3})^T (log₃X+1)^{T+1}; summing over T = 0..⌊s/e⌋ and using bases ≥ 1 gives the claim. ∎
Edge cases: n=1 (T=0, m=0 — inside the T=0 count regardless of s), w=2 (handled as a leaf with δ=e), powers of 3
(T=0; for s<e the set is {3^r ≤ X}, count ⌊log₃X⌋ ≤ log₃X+1).

Numerical sanity (observation): exact table to 3·10^7 (fixed-point DP, rigorous via x ≤ 2·3^{δ/3} ≤ A=90 check;
max δ = 10.224 at 27494879): every tight sum n ≥ 4 ≤ 10^7 has δ(n)−δ(y) ≥ e (min = e exactly, at 4 = 2+2) and
x ≤ 2·3^{δ/3}; counts vs bound for s ∈ {0,…,2}, X ≤ 3·10^7 all satisfied (bound is very loose for s ≥ 0.2).
