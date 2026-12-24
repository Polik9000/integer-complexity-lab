# Phase 1 (from scratch, before reading T0025 README)

Sources read: T0011 README (whole; §3 Thm 7), T0021 README §2 (lines 28-57) for the 47-digit member.
Scripts: scripts/arith.py, scripts/spot.py, scripts/stab.py; table c2e8.bin = repo complexity_table.c, N=2e8,
fnv1a=a87399da114d10ed, 17 s.

## Arithmetic
- All exponents >= 3 => a ≡ 11 (mod 27), a ≡ 2 (mod 3): 3∤a, b=(a+1)/3 integer, b = Σ_{i<=r} 3^{ℓ_i-1} + 4,
  ternary digits 0/1 at {0,1} ∪ {ℓ_i-1}. Checked exhaustively for ℓ<=15 (8191 exponent sets). OK.
- r=1: the chain "3<=ℓ_1<...<ℓ_{r-1}<ℓ" is empty, so ℓ>=3 must be stated (read ℓ_1=ℓ_r=ℓ). ℓ=0: a=12, 3|a,
  b not integral. ℓ=1,2: b=5=12_3, 7=21_3 (digit pattern breaks). Construction has ℓ>=3, so harmless. Wording fix.

## (1)
3N = a(3^{k+1}+1)+1, C(3^{k+1}+1) <= 3k+4 => C(3N) <= C(a)+3k+5; j=1 gives L_1(N) <= 3k+C(a)+2 < C(N). CORRECT
(any a with 3b=a+1, any k>=0). Table check: 27 120 pairs (a,k), 0 violations.

## (2) counting
- binom(m,r) >= e^{mH(r/m)}/(m+1); r/m in (θ-1/m, θ], H increasing on (0,1/2], mean value with H'<=ln(2/θ)
  => e^{mH(θ)-O_θ(1)}/(m+1). The O(1) is needed (slack -0.24 at θ=0.1, -0.55 at θ=0.01; numerically). OK.
- Size: ℓ<=3+G(m-1), r<=θm, k<=c1(r+1)+c0(ℓ+1)+1 => ℓ+k+1 <= mD + (1+c0)(3-G)+c0+c1+2, D=(1+c0)G+c1θ.
  So c* = (1+c0)(3-G)+c0+c1+2 (<= 3c0+c1+4 for G>=1) gives ℓ+k+1<=L, N<3^{ℓ+k+1}<=3^L<X. OK (ℓ+k<=L suffices).
  Needs r=⌊θm⌋>=1 (X large), G integer >=1, c1>=0 implicitly.
- Distinctness: GAP in wording. k depends on the subset (through ℓ), so "b = N mod 3^k" needs k read off N.
  Fix: N has exactly one ternary digit 2, at position k (a's only 2 is its last digit; b<3^k has digits 0/1) —
  exactly T0011 Thm 7 step 3; or: N in [3^{ℓ+k},3^{ℓ+k+1}) and ℓ+k(ℓ) strictly increasing. Exhaustive checks
  for 4 parameter sets (up to 184 756 subsets): #distinct N = binom(m,r), all N<=X, unique 2 at k.
- Exponent: m = ln X/(D ln3) + O(1), H natural log => X^{H(θ)/(D ln 3)-o(1)}. CORRECT.

## Versus T0011 Thm 7
- Old: (L1) universal (refuted in universal form, T0016) + (L2_G): top exponent ℓ_r >= c1(2r+5)+c0(ℓ_{r-1}+2)
  (big top gap), a stable, C(a)=3ℓ+r+2, γ(a)>r+2; instability via T0007 Lemma 1. New route through (1) needs no
  stability/γ — legitimate, and it sidesteps the Tvrzení 5 obstruction to (L2_G).
- But L1* is a NEW, different hypothesis, not implied by (L1)+(L2_G): it covers members whose top gap is only G
  (old Thm 7 excluded these — that is exactly why T0021's 47-digit member was "not a Thm 7 member").
  T0021's member (exponents {3,5,6}+4i, min gap 1) is in scope of L1* only for G=1, and its proven drop
  C(N)<3k+C_*(a)+74 (>=46 at k=99) does not reach 3k+C(a)+3, so it does not refute L1*.
- Implicit content of L1*: Horner gives C(N) <= C_*(a)+3k+s(b), s(b)=r+2 (k-ℓ>=K(a)), so L1* forces
  C(a)-C_*(a) <= r-1; for r=1: every 3^ℓ+11, ℓ>=3, stable (old assumption only for ℓ >= 7c1+4c0) and
  C(N)=3k+C(a)+3 exactly. Data ℓ<=17 (32 767 members): no member with C(a)-C*(a)>=r. Not an error.
- OBSERVATION: (G,c0,c1)=(1,1,1) is refuted: a=335 (ℓ_1=4, ℓ=5, r=2), k=9=threshold, N=6593917,
  C(N)=48 < 49=3k+C(a)+3 (table, one implementation). So constants must be larger; implication unaffected.
- L1* states "every k >= threshold"; proof uses one k per member. Could be weakened.

Verdict phase 1: implication CORRECT modulo wording (ℓ>=3 for r=1; how k is recovered for distinctness;
G integer, c1>=0; c* explicit). L1* is a genuinely different/stronger-in-scope hypothesis; must not be presented as
"Thm 7 with better constants".
