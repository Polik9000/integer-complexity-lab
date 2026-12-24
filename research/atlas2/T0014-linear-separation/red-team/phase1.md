# Phase 1 verdicts (written before reading T0014)

Tools: own DP table C(n), n <= 10^7 (code/dp.c, code/C1e7.bin); agrees byte-for-byte with
cost.bin[0..10^7]. AZ Thm 5.1 list reproduced exactly on [1,10^7] (843 numbers, complexities match).

## (A) TRUE (all three consequences), with remarks
b = 3^m-1-3^j has digits all 2 except a 1 at position j, so s(b)=2m-1.
Identity: 3^k+b = (3^m-1)(3^j P_q + 1), P_q = prod_{i<q}(3^{m2^i}+1), since
3^{m2^q}-1 = (3^m-1)P_q. And 3^{2^p}-1 = 2 prod_{i<p}(3^{2^i}+1), so C(3^m-1) <= 3m+p-1;
C(3^j P_q + 1) <= 3j+3m(2^q-1)+q+1 (if j=q=0 the bracket is 2, cost 2 = one more).
Total <= 3k+p+q (+1 iff j=q=0) <= 3k+p+q+1, and p+q+1 < 2m-1 iff q <= 2m-p-3. Checked
symbolically/numerically p<=3 (identity + cost), table spot checks p=1,2.
1. q=2m-p-3: k = j+2^{2m-3} = j+2^{s(b)-2}; dip at k, so k0 >= k+1 > 2^{s(b)-2}. OK
   (infinite family, s(b) = 2^{p+1}-1 only).
2. a=1: C_*(1)=0 (C(3^j)=3j, j>=1), so Lambda0 = s(b) = 2m-1, log3(1+b) < m; any
   c1(Lambda0+1)+c0(log3(a+b)+1) = O(m) < 2^{2m-3} for large m. OK.
3. At the dip delta(N) <= p+q+1 - 3log3(1+b/3^k) < p+q+1 (NOT Lambda0; Lambda0-1 at most).
   Pointwise reading ("for k >= kappa with delta(a3^k+b) <= Lambda"): for integer
   Lambda >= 2 take p minimal with 2^{p+1}-2 >= Lambda (so m < Lambda+2), j=0, q=Lambda-p-1
   (0 <= q <= 2m-p-3 holds); then k = 2^{Lambda-1}, delta <= Lambda, conclusion fails, so
   f(Lambda) + O(Lambda) > 2^{Lambda-1}: f(Lambda) >= 2^{Lambda-O(1)} for EVERY Lambda. OK.
   Caveat: if Lambda must bound delta uniformly in k, then Lambda >= sup_k delta ~ s(b), only
   Lambda ~ 2^{p+1}-1 are hit; for monotone f one gets only 2^{Lambda/2-O(1)} in general.

## (B) TRUE
For b<n: s(b) <= 2(floor(log3 b)+1) and C(n) >= 3log3 n (d-digit n, d>=3: 3(d-1) >= 2d >
s(b)); n<=8 by hand. Hence R*(c) <= -1. Also s(b)-C(b+c) <= 2log3 b+2-3log3(b+c) <=
2-log3(b+c) <= 2-log3 c (b=0: -C(c) <= -3log3 c). Max attained (bound -> -inf).
Identity: delta(N) = delta_st(a) + sigma - 3log3(1-c/(a3^k)), N=a3^k-c; with c <= 3^{k/2}
the last term is <= eps_k (strict if a>=2). Needs k>=1, a>=1.
Exact R*(c), c<=1300, computed (code/rstar_mine.txt): R*(1)=-1, R*(2)=-2, R*(3)=R*(4)=-3,...;
all <= -1 and <= 2-log3 c. Stopping rule must use a monotone bound (2-log3(b+c)); the naive
per-digit bound 2d-3log3(3^{d-1}+c) is NOT monotone in d.

## (C) TRUE
C(a3^k) <= C(a3^k-c)+C(c) and C(a3^k)-3k = L_k(a) >= C_*(a). Equality iff both are equalities.
(Needs a3^k > c.)

## (D) TRUE; finite list
If sigma <= R*(c) then delta(N) < 12delta(2), N in AZ list. j := v3(N) = v3(c) <= k/2
(c < 3^k). N = mu 3^j, 3 not| mu; c = 3^j c', K = k-j >= k/2 >= 2, mu + c' = a3^K,
1 <= c' <= X := 3^{K-k/2} <= 3^{K-2}, c' = (-mu mod 3^K) uniquely.
a >= 2 => mu >= 2*3^K - X >= (17/9)3^K.
Finite families (mu <= 2048): 3^K <= 9mu/17 => K <= 6, 4 <= k <= 2K <= 12, j <= K <= 6,
a <= (2048+81)/9 < 237, N <= 2048*3^6. mu=1 (families 1,8): none.
Family (7), mu = 2^al(2^b 3^l+1), l>=1 (l=0 reduces to (2),(3)): if l >= K then
3^K | 2^al+c' with 0 < 2^al+c' <= 4+X < 3^K, impossible; so l < K, 3^l | 2^al+c', 3^l <= 4+X,
mu <= 20+4X, but mu >= (2*3^{k/2}-1)X >= 17X => k=4, X=1, c'=1, 3|2^al+1 => al=1,l=1,
mu in {8,14}, 9 not| mu+1. No candidates.
Enumeration: 20 candidates (a,k,c) (a in {2,3,4,6,9,17,19,25,38,57}, k in {4,5,6}); same 20 by
brute force over all N <= 10^7 with delta(N) < 12delta(2). For all: sigma >= 0 using
U(a)=min_i L_i(a) >= C_*(a) (upper bound on C_* is the safe direction), so sigma > -1 >= R*(c).
Exact R* not needed for the check; hypothesis holds for all 20 anyway.
