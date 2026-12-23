# Phase 1 — independent verdicts (written before reading T0011)

Notation as in the task. Black boxes: Lemma 2.1, Lemma 2.2' (K(n) <= V(delta_st(n)), n>=2), Lemma C(ii),
T0007 Lemma 1/3, T0008 Veta 1. Facts used repeatedly:
- C_*(n) >= 3 log3 n (since C(3^j n) >= 3 log3(3^j n)); C_*(n) integer.
- n stable => 3n stable: C(3n) <= C(n)+3 = C_*(n)+3 = C_*(3n) <= C(3n).
- C(3^m+1) <= 3m+1; 3^{2^r}-1 = 2 * prod_{i=0}^{r-1} (3^{2^i}+1).
- Numerics: own C DP up to 1e7 (code/cdp.c; checked vs naive O(n^2) DP to 3000 and A005245 values,
  C(107)=16, C(321)=18, C(1439)=26). sha256 of c1e7.bin = 72e619f8...081b3.

## (1) TRUE.
Certifying K(n)>0 needs a lower bound C(n) >= m and an upper bound U >= C(3^j n), j>=1, with U-3j < m.
But U-3j >= C(3^j n)-3j >= ceil(3j+3log3 n)-3j = ceil(3 log3 n). So m >= ceil(3log3 n)+1; the trivial
bound m = ceil(3log3 n) never suffices (any n, including n=1 where it gives m=0 < 1).

## (2) TRUE.
Write q = 3^t q', 3 ∤ q'. Let o = ord_{q'}(3).
(a) t=0: pick c>=1 with c ≡ r-1 (mod q), c ≡ 1 (mod 3) (CRT, gcd(q,3)=1). Then n = 3^{ol}+c ≡ r (mod q),
    and by Lemma C(ii) n is stable for all large l (infinitely many distinct n).
(b) t>=1, 3 ∤ r: take l ≡ 0 (mod o), l >= t, c ≡ r (mod 3^t), c ≡ r-1 (mod q'); then 3 ∤ c and
    3^l+c ≡ r (mod q); stable for large l by Lemma C(ii).
(c) t>=1, v = v_3(r) >= 1 (r taken as a representative; r ≡ 0 mod 3^t included): if v >= t, r = 3^t r',
    need m ≡ r' (mod q') — case (a) — then 3^t m stable. If 1 <= v < t, r = 3^v r0, 3 ∤ r0, need
    m ≡ r0 (mod 3^{t-v} q') — case (b) — then 3^v m stable. Needs the closure "stable => 3x stable"
    (Lemma C(ii) alone needs 3 ∤ c, so it cannot hit classes with 3 | r directly).

## (3) TRUE (with integer m; the stated bound even with V+1 instead of V).
Let n be certified unstable. Then C_*(n) < m with m integer, m <= 3log3 n + s, so C_*(n) <= m-1, i.e.
delta_st(n) <= s-1. (Integrality matters: with real m one only gets delta_st(n) < s; but C(n) >= m real
implies C(n) >= ceil(m) and the hypothesis must be read for the integer bound.) Needs s >= 1, else nothing
is certifiable (delta_st >= 0).
- n = 1: unstable (C(1)=1 > C_*(1)=0), delta_st(1)=0; Lemma 2.2' excludes it (V(D)=0 for D<e while K(1)=1)
  => the "1 +" term.
- n >= 2: 1 <= K(n) <= V(s-1); m' = 3^{K(n)} n has delta(m') = delta_st(n) <= s-1 and m' <= 3^{V(s-1)} X;
  n -> (K(n), m') is injective. Count <= V(s-1) * #{m' <= 3^{V(s-1)}X : delta(m') <= s-1}
  <= V(s-1) * F(s-1, 3^{V(s-1)}X), F = T0008 bound (monotone in X). (V+1) is a harmless weakening.
Asymptotics, D = s-1: ln F(D,3^V X) <= (D/e)ln8 + (D^2/(3e))ln3 + (D/e+1) ln(V(D)+log3 X+1) + ln(D/e+1),
V(D) <= Phi(D) = (D/e)2^{D/e}. Hence ln(count) <= c2 D^2 + (D/e) ln ln X + O(D log D) with
c2 = ln2/e^2 + ln3/(3e) = 60.305 + 3.416 = 63.720.
- exp((lnlnX)^A), A>2: the (D/e)lnlnX term is o((lnlnX)^A) for D = O((lnlnX)^{A/2}), so necessary
  s >= (1-o(1)) (lnlnX)^{A/2}/sqrt(c2) ≈ 0.1253 (lnlnX)^{A/2}; in this regime 2^{D/e} >> log X, so the
  ln2/e^2 part (coming from the 3^{V} inflation) really dominates.
- X^c: necessary s >= (1-o(1)) sqrt(c ln X / c2) ≈ 0.1253 sqrt(c ln X).
Both far beyond delta < e log2 log3 n of digit separation (T0002 C').

## (4) TRUE.
s(3^m-1) = 2m (m twos) => s(n_r) = 2^{r+1}. C(n_r) <= C(2) + sum_{i<r}(3*2^i+1) = 3*2^r + r - 1, so
delta(n_r) <= r - 1 + 3 log3(1/(1-3^{-2^r})) <= r - 1 + 0.0339 (r=2 worst) < r - 0.96.
Numerics: C(80)=13, delta=1.0339<1.04; C(6560)=26, delta=2.0004<2.04 (exact table);
3^16-1 = 2*4*10*82*6562, 51 ones, delta <= 3.00000006 < 3.04.

## (5) TRUE; second part can be sharpened.
(a) a = 3^m+1, m=2^r, r>=1: 2 | a, a/2 = 1 + prod_{i<r}(3^{2^i}+1), C(a/2) <= 3m + r - 2; C_*(2)=2;
    C_*(a) >= ceil(3log3 a) = 3m+1 (and C(a) <= 3m+1, so C_*(a)=3m+1). gamma(a) <= 2+3m+r-2-3m-1 = r-1.
    Table: gamma(10)<=0, gamma(82)<=1, gamma(6562)<=2; 3^16+1 = 2(1+4*10*82*6562): gamma <= 52-49 = 3.
(b) a = 3^m+11, m=2^r: d=2 gives a/2 = prod_{i<r}(3^{2^i}+1) + 6, C <= 3m+r+2, total 3m+r+4; with
    C_*(a) = 3m+3 (Lemma C(ii), large r) gamma <= r+1 — the claim. Better: 4 | a (m even), a/4 =
    2*prod_{1<=i<r}(3^{2^i}+1) + 3, C(a/4) <= 3m+r-2, C_*(4)=4: total 3m+r+2, so
    gamma <= r+1 for ALL r>=1 (using only C_*(a) >= 3m+1), and gamma <= r-1 for large r.
    Table: gamma(20)<=0, gamma(92)<=1 (C(92)=14 < 15 = 3*4+3: a=92 is below the Lemma C(ii) onset),
    gamma(6572)<=2; 3^16+11 = 4(2*10*82*6562+3): gamma <= 54-49 = 5, and <=3 if C_*(a)=51.
Meaning: gamma(3^l+c) > H for fixed c needs l > 2^{H+1} along l=2^r: thresholds for the seed's gamma
cannot be linear in H when c is fixed.

## (6) TRUE (hypothesis slightly stronger than needed).
y = N - x = a3^k - c. Tight: C(N) = C(b+c) + C(a3^k-c). Horner: N = (..((a3^{k-L+1}+β_{L-1})3+β_{L-2})..)3+β_0,
L=L(b), cost C(a3^{k-L+1}) + 3(L-1) + s(b) = C_*(a)+3k+s(b) provided k-L(b)+1 >= K(a). Subtract.
NOTE: the Horner bound needs only k >= K(a)+L(b)-1, not k-L(b) >= K(a) (sufficient, off by one, harmless).
Sharp: e.g. a=2, b=3, k=0 = K+L-2 fails (C(5)=5 > 3). Numerically no violation at k=K+L-1 in 99351 cases.
R*(c): for b'>=1, s(b') <= 2L(b'), C(b'+c) >= 3log3(b'+c) > 3(L(b')-1) => s(b')-C(b'+c) <= 2-L(b') (<= 3-L(b')
as stated). Integer values bounded above (b'=0 gives -C(c)) => max attained, at some b' with
L(b') <= 3 + C(c) (finite search). Numerically R*(c) in [-9,-1] for c<=29, 100, 1000 (attained at
b' = 3^j - 1), and R*(c) <= -1 for every c>=1 (L>=3 by the cut-off; b'<=8 by hand).

## (7) TRUE as a conditional statement (with room to spare in the 8).
T0007 family: a = sum_{i<=r}3^{l_i} + 11 = 3^{l_r} + c_r, b = (a+1)/3, s(b) = r+2, 3∤a, 3∤b.
(L2_G) with l = l_r >= c1(2r+5)+c0(l_{r-1}+2): a stable, C(a) = 3l_r+r+2, gamma(a) > r+2 = s(b).
Lambda0 = delta(a)+r+2 < 2r+4; log3(a+b)+1 < l_r+2 (a+b < 3^{l_r+1}). So (L1) applies for
k >= c1(2r+5)+c0(l_r+2); T0007 Lemma 1 only uses the conclusion "L_j - 3k = F(a,3^j b) for all j", so N in U.
Distinctness (T0007 Lemma 3 argument) needs only k > l_r - 1 (b < 3^k): lowest digit 2 at position k.
Counting: L = floor(log3 X)-1, N < 3^{l_r+k+1}. Put Y = floor(L/(8c0^2)), choose l_1..l_{r-1} in the
progression {3, 3+G, 3+2G, ...} ∩ [3,Y] (n_Y ≈ Y/G points), r-1 = floor(θ n_Y); fix
l_r = ceil(c1(2r+5)+c0(Y+2)), k = ceil(c1(2r+5)+c0(l_r+2)). Then with θ <= 1/(2c1): 2c1 r <= Y/G + O(c1),
l_r + k <= (2+c0)c1(2r+5) + c0(1+c0)(Y+2) + O(c0) <= (c0^2+2c0+2)Y + O(c0+c1) <= 2.5 c0^2 Y + O(1) < L.
Count >= binom(n_Y, floor θ n_Y) >= exp(n_Y H(θ) - O(log n_Y)) (θ <= 1/2 not even needed for this
bound, but natural), ln #U(X) >= (H(θ)-o(1)) L/(8 c0^2 G) = (H(θ)/(8c0^2 G ln3) - o(1)) ln X.
Constant 8 is generous (≈2.5 would do with this bookkeeping).
Caveat: the theorem is only as good as (L1), (L2_G); (L2_G) with a linear threshold is far from what
Lemma C(ii) proves (threshold ~ 2^{(2r+4)/e}); (5) shows linear-in-H seed thresholds fail for FIXED c,
but in (L2_G) H = s(c) - 0 grows with c and the threshold contains c0*l_{r-1}, so (5) does not refute it.
