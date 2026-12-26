# Phase 1 (written before reading T0037 README)

Family: a = 3^l + sum_{i<r} 3^{l_i} + 11, 3 <= l_1 < ... < l; s(a)=r+3, b=(a+1)/3, s(b)=r+2, C(a) <= 3l+s(c)=3l+r+2 (Horner, leading 1 absorbed in 3^l). All checked.
gcd(a,b) | 3b-a = 1; b = 1 mod 3 => first move of any path in F(a,b) is a subtraction (t >= 1).
Parity: a = k+2 = r+1 (mod 2) => a even iff r odd; prime a needs r even.

## V1
- 2^{5.39267} = 42.0103 > 42 (NOT < 42). delta<3 gives s(n) <= 42 => r <= 39, so the threshold must be r >= 40, not 39.
  s=42 needs delta >= log2 42 - 2.39267 = 2.99965 < 3: not excluded. ERROR (off by one).
- R-0341 applies (delta < 3 < 3.645 = 34 delta(2); S_34 suffices, better reviewed than S_43); conditional on covering (A1,A2).
- Integrality improves it a lot: C_*(a) integer and 3log3 a > 3l, so delta_st(a) >= 2 already gives C_*(a) > 3l+2, i.e.
  C_*(a) >= 3l+3 and Delta(a) <= r-1. delta<2 => s <= 2^{4.39267} = 21.005 => r <= 18. So r >= 19 suffices (cond. R-0341);
  Veta W at delta=2: 2503.7 => r >= 2501 unconditional. (With delta>=3 one gets C_*>=3l+4, Delta <= r-2.)
- Veta W at delta=3: 8149.79 => s <= 8149 => r <= 8146; r >= 8147 suffices; claimed 8150 is safe but not sharp.
- Pure paths >= C_*(a)+s(b) = C_*(a)+r+2 >= C(a)+3: correct given Delta <= r-1.

## T2a
F_prime correct (Lemma 4: case (ii) vacuous, (iii) impossible since 0<offset<a; Horner upper). F = C_*(a)+r+2 >= C(a)+3
for r >= 40 by the claimed route, r >= 19 by integrality. Note prime a forces r even. Conditional on R-0341 (or r>=2501 uncond.).

## T2c
- L(d,v) = C(3^v d) - 3v >= C_*(d) for every v >= 0 (C(3^k d)-3k is non-increasing, C_* = its min). OK.
- C_*(d)+C_*(e) = C(d)+C(e)-Delta(d)-Delta(e) >= C(a)-Delta(d)-Delta(e) since C(a) <= C(d)+C(e). OK.
- Tail: b'' <= b/d < a/d = e, Lemma 4 (or b''=0: F(e,0)=C_*(e), s(0)=0). OK.
- GAP: the prefix before the first divisor multiplier may interleave free x3 steps between subtractions. Its cost is
  sum C(t_i), which can be < C(t) for t = total subtracted at original scale: (-1, x3, -1) costs 2 but t = 4, C(4)=4.
  In this family this prefix is natural (b-1 = 0 mod 3). Fix: use P = sum C(t_i) >= max(1, s(t)) (C >= s, s subadditive),
  or restrict "C(t)" to a single merged subtraction directly followed by 3^v d. With that, (A) is excluded for divisor paths if
  P + min(s(b''),gamma(e)) >= 3 + Delta(d) + Delta(e).

## L3
Borrow argument correct: x < 3^alpha; no borrow => digits of y on [alpha, inf) equal Z's; borrow => it runs through the zero block,
each 0 -> 2, stops at first nonzero digit >= beta (exists, Z >= 3^beta; automatic since y >= 0). x <= y not needed for the dichotomy.
Case (ii): s(y) >= 2W; P (needs x<=y, Z>=4, tight) gives delta(Z) > delta(y) (indeed >= delta(y)+e); Veta W inverted gives
delta(y) >= log2(2W) - (2+o(1)) log2 log2(2W) (o(1) as W -> inf; RHS increasing in s eventually). Correct.

## Data (divpaths.py / .txt), reran with table ~/data/exp0011/cost.bin; seed 37, S=400 reproduce the counts exactly.
- Logic: cst_ub = min_j C(3^j n)-3j is an upper bound on C_*, so flagged splits are rigorous witnesses of
  C_*(d)+C_*(e) <= C(a)+2; 'ok' proves nothing. Divisors only up to sqrt(a), fine (test symmetric). `key` unused.
- Threshold slack: since t >= 1 is forced, a divisor path costs >= 1 + C_*(d)+C_*(e); splits at exactly C(a)+2 cannot break (A).
  Test should be <= C(a)+1.
- "cheap split" is necessary, not sufficient: needs an actual t with d | (b-t)/3^... and small C(t)+min(s(b''),gamma).
- Duplicates matter for rates: distinct members per r (samples -> distinct): r=1 757->15, r=2 802->126, r=3 757->260,
  r=16 56->16, r=17 24->1. r=1 "236 with C(a)<Horner" = 2 distinct (l=5,6). Printed examples repeat the same a 3x.
- Odd r <=> a even => d=2 always available; the 100% rows for odd r are parity.
- Distinct, strict test (<= C+1): r=1 11/15, r=2 29/126, r=4 160/302, r=6 190/277 ...; r=1 splits for l=15,16,17,19 are only
  at slack exactly 2 (no threat).
- r >= 6: every distinct sampled member has C(a) < Horner: data is entirely in the small-size regime, r <= 17 < 19/40, no overlap
  with V1/T2a.
- r=1 vs Lemma C(ii): no contradiction. Threshold for gamma(3^l+11) > 0 is l > 2(M(3)+2)+log3 12, M(3) = ceil(2^{3/e}) ~ 2.6e8;
  data l <= 19. Mechanism: e=a/2 = R_l + 6 has s(e) = l (repunit-like, small defect for small l); by R-0341/Veta W the d=2
  split stops being cheap once s(e)=l is large (l > ~128 cond. / ~6e4 uncond.).
