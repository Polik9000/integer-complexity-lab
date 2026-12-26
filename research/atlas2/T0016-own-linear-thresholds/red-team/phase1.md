# Phase 1 verdicts (written before reading T0016 README / dips_a.py)

Definitions checked against lean/IntegerComplexity/Atlas/Affine.lean (Path, F), Stable.lean (L n j = C(3^j n) - 3j,
star = C_*, K), Digits.lean (s). Path a 0 z arises only from `stop` (plus/times give y >= 1), so F(a,0) = C_*(a).

## (A) F(a,b) >= C_*(a) + s(b)/sigma(a)   -- VERDICT: TRUE (proof below)

Lemma 1 (path decomposition). If Path c y z with c >= 1 then y = sum_i x_i 3^{e_i} U_i with x_i >= 1, e_i >= 0,
U_i | c, 3 ∤ U_i, and z >= C_*(c) + sum_i C(x_i).
- stop: empty sum, z = C_*(c).
- plus (x > 0): add the term x*3^0*1; z' = C(x) + z.
- times (u>0, 3∤u, 1<3^r u, Path c' y z, c = u c'): y' = 3^r u y = sum x_i 3^{e_i+r} (u U_i), u U_i | u c' = c,
  3 ∤ u U_i. z' = L(u,r) + z >= L(u,r) + C_*(c') + sum C(x_i). Need L(u,r) + C_*(c') >= C_*(uc'):
  L(u,r) >= C_*(u) (C_* is min over j of L_j); C_*(u)+C_*(c') = L_{j1}(u)+L_{j2}(c') >= L_{j1+j2}(uc') >= C_*(uc')
  by C(xy) <= C(x)+C(y) (needs u, c' >= 1: c' >= 1 since uc' = c >= 1). OK. (Lean: star_le, star_mul, used in Path.lower.)

Lemma 2. s is subadditive (s(m+n) = s(m)+s(n) - 2*carries) and submultiplicative: s(mn) = s(sum_i m_i 3^i n)
<= sum_i m_i s(n) = s(m)s(n). Also s(3^e x) = s(x).

Lemma 3. s(n) <= C(n) for all n >= 1. Proof: with L = floor(log3 n), s(n) <= 2(L+1); C(n) >= 3 log3 n >= 3L
(Selfridge lower bound, standard). 2L+2 <= 3L for L >= 2; n <= 8 by hand: (s,C) = (1,1),(2,2),(1,3),(2,4),(3,5),
(2,5),(3,6),(4,6). NB a naive structural induction fails at products (s(m)s(n) is not <= C(m)+C(n)); the log
bound is needed. Numerically: 0 violations for 1 <= n <= 1e7 (exact table).

Conclusion: s(b) <= sum s(x_i U_i) <= sum s(x_i) s(U_i) <= sigma(a) sum C(x_i) <= sigma(a)(z - C_*(a)) for every
path; take z = F(a,b). Integer form: F(a,b) >= C_*(a) + ceil(s(b)/sigma(a)). Equality case a=1 gives F_one.
Restricting sigma to 3-free divisors changes nothing (s(3U)=s(U)).

Numerical: exact F by DP over the last Path constructor (check_A.py, check_B.py). DP reproduces F(1,b)=s(b) for all
b <= 6561; agrees with C(a3^k+b)-3k at the largest table k for 815/820 pairs (a<=20, b<=40; the 5 exceptions are
dips below F at that k, e.g. 7*3^18+17 = 2^4*5*359*94427). (A) holds on all 24060 pairs a<=60, b<=400
(2360 tight). [C_*(c) in the DP = min over table j; exact for the a used in (B) by the ceil(3log3 a) bound.]

## (B) dip construction -- VERDICT: TRUE as stated
- Identity: R = (3^{m2^q}-1)/(3^m-1); (3^m-1)(a3^jR+1) = a3^{j+m2^q} - a3^j + 3^m - 1 = a3^k + b. (asserted in code)
- 3^{2^p}-1 = 2*prod_{i<p}(3^{2^i}+1): C <= 2 + sum_{i<p}(3*2^i+1) = 3m+p-1 (p>=1).
- R = prod_{t<q}(1+3^{m2^t}): C(R) <= 3m(2^q-1)+q for q>=1, and C(1)=1 for q=0; so <= 3m(2^q-1)+q+1 always
  (claim is valid, loose by 1 when q>=1).
- C(a3^j) = 3j + C_*(a) because L_j is nonincreasing in j and j >= K(a).
- Total: C(a3^k+b) <= (3m+p-1) + (3j+C_*(a)) + C(R) + 1 <= 3k + C_*(a)+p+q+1.
- s(b): 3^m-1 = (22..2)_3 (m digits), a3^j < 3^m, digitwise 2-d, no borrow: s(b) = 2m - s(a). b ≡ -1 (mod 3)
  since j >= 1, so 3 ∤ b, b >= 2.
- By (A): F(a,b) >= C_*(a) + (2m-s(a))/sigma(a) >= C_*(a)+p+q+2 > bound. Strict. OK.
Table spot checks (m=8 and 16): every case with N <= 4e9 has C(N)-3k <= claimed bound (often 1-2 below).
m=8 exact F: a=2: F(2,6554)=9 (=(A) bound), k=9: C-3k=5, k=17: 6. a=4: F=12, k=9:7, k=17:8.
a=5: F=12, a=7: F=15 (condition on q fails for m=8, yet C-3k at k=9,17 is 7,9 resp. 8,10 < F).
m=16, q=0, k=17: a=2,4,5,7: C-3k = 6,8,8,9 vs (A) lower bounds for F 17,19,15,16.

## (C) refutation of (L1) -- VERDICT: TRUE (L1 is false for every c0, c1)
Fix a >= 2, 3 ∤ a (e.g. a=2), j = max(1,K(a)). For p -> inf let m=2^p, q = floor((2m-s(a))/sigma(a)) - p - 2
(-> inf, >= 0 for large p), b = 3^m-1-a3^j (b >= 2, 3 ∤ b, a3^j < 3^m for large p), k = j + m2^q.
Lambda0 = delta_st(a) + 2m - s(a) = 2m + O_a(1); log3(a+b) < m. Threshold T <= c1(2m+O(1)) + c0(m+1) = O(m)
(if constants may be negative, T is even smaller). k >= m 2^q, and 2^q -> inf, so k >= T for p large. Conclusion
at j=0 says C(a3^k+b) - 3k = F(a,3^0 b) = F(a,b); (B) gives C(a3^k+b)-3k <= C_*(a)+p+q+1 < F(a,b). Contradiction.
Stronger: with q = q_max, k >= m 2^{(2m-s(a))/sigma - p - 3} = 2^{s(b)/sigma(a) - 3}, so the onset of the
affine regime is at least exponential in s(b) (hence in Lambda0) for fixed a; no threshold polynomial in Lambda0
and log(a+b) can work. (Only needs the j=0 column; note (B) never needs the full trajectory.)
