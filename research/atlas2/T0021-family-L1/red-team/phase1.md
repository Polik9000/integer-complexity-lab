# Red team I — phase 1 (own derivation, written before reading T0021 README / scripts)

Scripts (all mine, in this directory): basic.py, fact.py, mypock.py, exprs.py, obstr.py, obstr2.py, obstr2_test.py.
Definitions taken from lean/IntegerComplexity/Atlas/{Affine,Stable,Digits}.lean.

## (A) F(a,b) = C_*(a) + s(b) for a in {1} ∪ primes, b < a — HOLDS
Upper: `pure a b : Path a b (star a + s b)`.
Lower, induction on the Path (offsets only decrease, so b' < a throughout):
- stop: b = 0, z = star a = star a + s 0.
- plus: Path a (x+y) (C x + z), x>0, IH z ≥ star a + s y. Need C x ≥ s x and s(x+y) ≤ s x + s y (carries).
  C x ≥ s x: for x ≤ 8 by table; for x ≥ 9 with d = ⌊log3 x⌋ ≥ 2, s x ≤ 2(d+1) ≤ 3d ≤ 3 log3 x ≤ C x (Selfridge, `cube`).
- times: Path (u*c) (3^r u y) (L u r + z), u c = a. a prime/1 ⇒ (u,c) = (1,a) or (a,1).
  (a,1) needs offset 3^r a y ≥ a > b: impossible. (1,a): 1 < 3^r forces r ≥ 1, L 1 r = C(3^r) − 3r = 0,
  IH on y = b/3^r gives z ≥ star a + s y = star a + s(3^r y).
Edge cases: b = 0 ⇒ only `stop` (plus needs x>0, times needs y>0) ⇒ F(a,0)=C_*(a). a = 1 ⇒ b = 0, F(1,0)=star 1 = 0. a=3 also fine (u=3 excluded by 3∤u).
Remark: the proof only uses "no factorization a = u c with 1 < u ≤ b, 3∤u"; for this a (odd, 3∤a) any composite a would
have u = a/p ≤ a/5 < b, so primality really is needed.

## (B) Identity and cost — HOLDS; the dip condition in (C) is SUFFICIENT but off by one (conservative)
∏_{i<q}(3^{M2^i}+1) = (3^{M2^q}−1)/(3^M−1) = (3^{M2^q}−1)/(DR), so
D(3^j a R ∏ + B) = a3^{j+M2^q} − a3^j + BD. ✓ (needs a3^j ≤ BD for b ≥ 0.)
Cost: C ≤ C(D)+C(3^j a)+C(R)+Σ_{i<q}(3M2^i+1)+C(B) = C(D)+C(R)+C(B)+C(3^j a)+3M(2^q−1)+q.
Dip ⇔ (with F = C_*(a)+s(b)) C(D)+C(R)+C(B)+C(3^j a)+q < 3M+3j+C_*(a)+s(b).
The stated condition has an extra "+1": it is stronger than needed, so still implies the dip. Verified ones count = formula
exactly for q = 0..4 with the strict parser (exprs.py). Margin = 47 − q, so dips hold for q ≤ 46, not only q ≤ 45.

## (D) Instance m = 24 — all numeric claims HOLD (one rounding slip)
- D R + 1 = 3^98, 3a + b = 37 D, b = BD − 3a = (a+1)/3, a ≡ 2, b ≡ 1 (mod 3), b < a. ✓
- a = 3^98 + 71 middle powers (3,5,6,7,9,…,97) + 11: ℓ=98, ℓ_1=3, g=97, r=72; s(b)=74 (s(a)=75). ✓
- a PRIME: own recursive Pocklington chain (mypock.py, trial division below 1e10):
  a−1 = 2·83·239·5039074529·P33, P33 = 397428661090692105260815057650061 (F=P33 > √a);
  P33−1 ⊃ 1085605091023846301 ⊃ 10856050910238463 ⊃ 1809341818373077 ⊃ 11598344989571 ⊃ {619111,27961}. All proven. ✓
- Own expressions, strict parser: C(8)≤6, C(37)≤11, C(E)≤281, C(D)≤295 [D = 1+9·10·E, E=(1+3^4)(1+3^8)(1+3^16)(1+3^32(1+3^32))],
  C(a)≤304 [a = 9(3·37·E+1)+2], C(3a)≤307. ✓
- C_*(a) ≥ ⌈3 log3 a⌉ = ⌈294.894⌉ = 295 (L_j ≥ 3log3 a from Selfridge). ✓
- Dip condition 620+q < 666 ⇔ q ≤ 45 ✓ (exact condition gives q ≤ 46).
- (L1) threshold: Λ0+1 ≤ 304 − 294.8943 + 74 + 1 = **84.1057** (not ≤ 84.1 — rounding in the wrong direction);
  log3(a+b)+1 = 99.5600 ≤ 99.6 ✓. k_45 = 1+98·2^45 = 3.448·10^15. If 84.1c1+99.6c0 ≤ 3.4e15 (c ≥ 0) then the true threshold
  ≤ 3.4e15·84.1057/84.1 ≈ 3.4002e15 < k_45, so the conclusion survives; fix the coefficient to 84.11 (or 84.2).
  Logic is right: (L1) at j=0 says C(a3^k+b) = 3k+F(a,b) for every k ≥ T; a dip at some k_q ≥ T contradicts it. Needs c0,c1 ≥ 0
  and the hypotheses a≥2, 3∤a, b≥1, 3∤b (all true). It refutes only constants below that bound, not (L1) with large constants.

## (E) Obstruction — HOLDS (own proof; even ℓ ≤ 2g + j). Hypothesis never satisfied in brute force.
Let N = a3^j + b = B·R_t(y), R_t(y) = (3^{ty}−1)/(3^y−1), t≥3, 1≤B<3^y ⇒ the ternary string of N, padded to length ty, is
B's y-digit block repeated t times; every residue class mod y occupies ≥ 3 positions < ty.
- j < ℓ: if j ≥ ℓ, b < 3^ℓ ≤ 3^j so digits don't overlap; N has exactly one digit 2 (from 11·3^j; b and the rest of a are 0/1),
  but a digit repeats in all t ≥ 3 copies. Contradiction.
- Bounds: (a−3^ℓ) ≤ (3^{g+1}−5)/2 < 3^{g+1}/2, (b−3^{ℓ−1}) < 3^g/2 (also r=1, g=2). N = 3^{ℓ+j} + lower, lower < 3^{ℓ+j}, so
  N has ℓ+j+1 digits and ℓ+j ≥ (t−1)y ≥ 2y.
  Case g+j ≥ ℓ−1: lower < 3^{g+j+1}, so digits in (g+j, ℓ+j) are 0. Digit at ℓ+j−y equals top digit 1 ⇒ ℓ+j−y ≤ g+j ⇒ y ≥ ℓ−g
  ⇒ ℓ ≤ 2g+j.
  Case g+j ≤ ℓ−2: N = 3^{ℓ+j}+3^{ℓ−1}+P, P < 3^{g+j+1}. Nonzero digit at ℓ+j−y ⇒ y = j+1 or y ≥ ℓ−g (⇒ ℓ ≤ 2g+j).
  If y = j+1: window [ℓ−1, ℓ+j] (length y+1) has only two nonzero digits, same class ⇒ B has one nonzero digit ⇒ all nonzero
  digits of N in one class mod j+1. j ≥ 2: digits 0,1 of N are those of b ≡ 4 (mod 9), both 1 — contradiction.
  j = 1 (y=2): d0=1, d1=0, d2 = 1+b_2 (no carry), d3 = 1+b_3 ≠ 0 — contradiction. j = 0 (y=1): d0 = (2+1) mod 3 = 0 ⇒ B = 0.
  So ℓ ≤ 2g + j ≤ 3g + 2j + 3. The claimed bound holds with room.
- Brute force: obstr.py (all members ℓ ≤ 13, j < 2ℓ+6) and obstr2.py (all periodic N of ternary length ≤ 36, solving
  a = (3N−1)/(3^{j+1}+1)): **zero** members satisfy the hypothesis at all. So (E) is true but, in the tested range, vacuous;
  the m=24 instance is outside (E) anyway (y=2, B=37 ≥ 9).
