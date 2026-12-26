# Phase 1 (written before reading T0039 README)

## V1  F(a,b) >= C_*(a) + min(s(b), 1 + mu + gamma)
Path calculus per lean Atlas/Affine.lean: stop (offset 0, cost star a), plus (subtract x>0, cost C x),
times (multiplier 3^r u, 3∤u, 3^r u>1, new offset y>0, cost L u r = C(3^r u)-3r, new a = a/u).
- Lemma 1a (F(e,x) >= C_*(e)+1, e>=2, 1<=x<e): induction on e / path. plus to 0 costs C(x)>=1; plus to x'>0 or
  u=1 times: IH (offset stays <e). times u>1: c=e/u; c=1 impossible (offset >= e); else y<c, cost
  >= L(u,r) + C_*(c)+1 >= C_*(u)+C_*(c)+1 >= C_*(e)+1 (star u <= L u r; C_* submultiplicative since
  C(3^{i+j}uc) <= C(3^i u)+C(3^j c)). OK. Note gamma(e) may be 0 (e.g. 6), so Lemma 4 alone does not give it.
- Main: case (i) only u=1 => >= C_*(a)+s(b); case (iii) u=a impossible (offset b<a); case (ii) first u=d>1, d<a.
  prefix T = x1 + 3^{r1}(x2+...), b-T = 3^w d b'' with b''=y>=1 (Lean requires y>0; if a formulation allows b''=0 then
  T=b and cost >= s(b)+C_*(d)+C_*(a/d) >= C_*(a)+s(b) -- falls in the s(b) branch; no gap).
  T>=1 (else d|b, gcd(a,b)=1), T<b (b-T>=d), T≡b (mod d), 3b≡1 (mod d) => d | 3T-1 => s(T)>=mu.
  P = sum C(x_i) >= sum s(x_i) >= s(T). Offset: d b'' <= b-1 < a => b''< a/d, a/d>=2 => Lemma 1a.
  Total >= mu + C_*(d) + C_*(a/d) + 1 >= C_*(a) + gamma(a) + mu + 1. Nothing about Delta(d), Delta(a/d) needed.
  VERDICT: correct (PROVEN, elementary given path calculus = F).
- Brute force (my own C table to 3^11, C_* ~ min_j L_j within table): all 399 a≡2 mod 3, a<1200 satisfy the bound; 19 cases
  equality through the mu-branch (e.g. a=20: F=11=9+min(3,1+1+0)); Lemma 1a: 68971 states, 0 violations.

## C2
F >= C(a)-Delta + min(r+2, 1+mu+gamma) >= C(a)+3 iff Delta <= min(r-1, mu+gamma-2). Correct, no r>=19 needed (r>=19 only for
Delta<=r-1 via Veta 1). Lemma 2b: s(t)=1 iff t=3^{m-1}; 3^{l-1} < b = 3^{l-1}+sum 3^{l_i-1}+4 < 3^l, so t<b iff m<=l. Correct.
m=1 gives 2|a => mu=1; a ≡ r+1 (mod 2), so odd r => mu=1.

## T3
t0 = 3^{-1} mod p in [1,p-1] < b, s(t0) <= 2*(#digits) <= 2 ceil(log3 p). Correct. mu>=r+1 => ceil(log3 p) >= (r+1)/2 =>
p > 3^{(r-1)/2}. Correct. Primes p>b with p|a force a in {p,2p} (a<3b); 2p => mu=1. NOTE: roughness is only NECESSARY for
mu>=r+1, not sufficient => a rough-count gives an UPPER bound on #{mu>=r+1}, not the needed lower bound.

## T4
Sum over tau of e(h a/Q) = e(h c0/Q) prod_i (e(h x_i/Q)+e(h x_i w/Q)), w=3^G, x_i=w^{3+2i}; |.| = 2|cos(pi h x_i (1-w)/Q)|,
h x_i(1-w) ≢ 0 (mod Q) since x_i(1-w) is a unit => <= 2cos(pi/Q). Count = 2^n/Q + theta 2^n cos(pi/Q)^n, |theta|<=(Q-1)/Q.
Correct. Numerically checked G=1..5, n<=12, Q<40, all rho: max err/bound 0.47. p | 3^G-1: w≡1, 3^l≡3 => a ≡ n+14; mod 2 a≡n.
Correct (checked). Fixed-y count via inclusion-exclusion: main term 2^n prod_{p<y, p∤3(3^G-1)}(1-1/p) times indicator
[no p<y, p|3^G-1, divides n+14]; error <= 2^{pi(y)} 2^n cos(pi/P_y)^n => only y ~ c log n admissible, vs needed
y = 3^{(r-1)/2} = a^{~1/(4G)}. Gap is astronomically large.

## Lean
SubCount.lean compiles silently; #print axioms l1star_count_sub = propext, Classical.choice, Quot.sound. L1StarOn = L1StarAt
plus good es l = true; goodBlk filters blk 2 3 n with good applied to (G·u, G(3+2n)+1); conclusion: Nodup list of length
|goodBlk| of Unstable N <= X. Says what is claimed. It does NOT estimate |goodBlk| (needs the analytic count).

## Data
mu_exact.py: t-set = all t<3^l with s(t)<=3 (complete), mu capped at 4, correct; no (4,D) key appears so cap harmless.
D = C(a)-min_j L_j(a) <= Delta(a): lower bound, correct; violation D>mu-2 certifies Delta>mu-2 i.e. violation of the
gamma-FREE condition Delta<=mu-2 only (not of Delta<=mu+gamma-2, not (A)). All mu=1 members count trivially as "violations"
(condition Delta<=-1 impossible): (1,0)+(1,1) = hist[1]. Non-trivial ones (mu>=2): l=11:1, 12:1, 13:7, 14:25, 15:27.
l<=15 => r<=13<19, so Delta<=r-1 part untouched.
mu_data.py: samples WITH replacement (n=7 has only 128 members, 400 draws); docstring promises mu_le(sig) not implemented;
coprime/rough logic correct; G=4,n=11 zero coprime explained by 5 | n+14 (T4).
stab_data.py: correct; certified-unstable shares are lower bounds; mu>=2 members show HIGHER certified-unstable share
(l=17: 10.1% vs 5.2%) -- relevant against heuristics that mu>=2 members are "nicer".

## Extra phase-1 numerics (before README)
mutest2.py: exact mu (cap r+1) for ALL 32 block members, n=5: G=2 (l=27,r=6): mu>=7 for 5 members = 3 primes + 2 semiprimes
(min factor a^0.45, a^0.50); 20/32 satisfy the T3 bound p>3^{(r-1)/2}. G=3 (l=40): 5 members = 3 primes + 2 semiprimes
(min factor a^0.35, a^0.45); 17/32 satisfy T3 bound. Saddle point: #{t<3^l: s(t)<=r}, l=2Gr, = 3^{x r}, x=2.22,2.57,2.82,3.02
for G=2..5 => heuristically mu>=r+1 needs every p<=b dividing a to be >~ a^{0.555,0.43,0.35,0.30}: for G=2 ~ a prime.
