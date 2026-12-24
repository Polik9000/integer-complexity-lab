# Red team V — Phase 1 (written before reading T0041 README/PREREG)

Setting: Z = H·3^β + L, 0 ≤ L < 3^α, digits of Z on [α, β) all zero, W = β − α.
Tight node: C(Z) = C(x) + C(y). Defects go down the tree: product δ(Z)=δ(x)+δ(y);
sum δ(Z) = δ(x)+δ(y)+3log3(xy/(x+y)) ≥ δ(x)+δ(y). So every subterm of an optimal tree of Z
has δ ≤ δ(Z) =: D, and the smaller summand of a tight sum is ≤ 2·3^{δ/3}
(xy/(x+y) ≤ 3^{δ/3} and y/(x+y) ≥ 1/2).

## (a) Carry analysis

Key identity (base-3 schoolbook): if c_k are the column sums before carrying, then
s(result) = Σc_k − 2·Σ(carries). Inside a zero block a column is either
*quiet* (carry_in = 0 and c_k = 0, carry_out = 0) or *active* (c_k + carry_in ≥ 3, carry_out ≥ 1).
Once active, the next block column is active (carry_in ≥ 1, digit 0 ⇒ ≥3). So the block is
[quiet prefix [α,γ)] + [active suffix [γ,β)], cost ≥ 2 per active column.

### Sum Z = x + y
Σ c_k = s(x)+s(y). So s(x)+s(y) ≥ s(Z) + 2(β − γ). In the quiet prefix both x and y have
zero digits. So the sum dichotomy is *not* clean: in general the block is split — both summands
share the quiet prefix [α,γ), and the active suffix costs ≥ 2 per column; within the active
suffix x_k + y_k ∈ {2,3}, so one summand has digit sum ≥ (β−γ) (roughly; the small summand
y ≤ 2·3^{D/3} has at most len(y) digits, so x pays essentially all of it, and in fact the
active columns above len(y) have x_k = 2, i.e. x carries a block of 2's).
Clean form: x_l + y_l ∈ {L, 3^β + L} (x_l = x mod 3^β): first case = both inherit [α,β);
second case = carry case, s(x)+s(y) ≥ 2(β−γ)+1 with γ the first active column.
With y small (< 3^α): inherited by x iff y ≤ L; otherwise x has 2's on [α,β), s(x) ≥ 2W.

### Product Z = u·y, 3 ∤ u, ℓ = len3(u)
Column sums c_k = Σ_i u_i y_{k−i}, Σ c_k = s(u)s(y).
Claim (my derivation): either
 (I) u | H, u | L and y = (H/u)·3^β + L/u, with L/u < 3^{α−ℓ+1} (block fully inherited,
     same top position β, even longer at the bottom), or
 (II) s(u)s(y) ≥ s(Z) + 2(W − ℓ + 2)  (≥ 2W − 2ℓ + 5).
Proof sketch: let the quiet prefix be [α, α+q). If q ≥ ℓ−1: carry into γ=α+q is 0 so
Σ_{k<γ} c_k 3^k = Z mod 3^γ = L; this sum ≥ u_0·(y mod 3^γ) ⇒ y mod 3^γ ≤ L < 3^α, so y has
zeros on [α,γ); every term u_i y_j (j<α) has i+j ≤ α+ℓ−2 < γ, hence the sum equals u·(y mod 3^α),
so L = u·y', and u(y − y') = H·3^β ⇒ u | H (3∤u). If q ≤ ℓ−2, at least W−ℓ+2 active columns.
So: "block inherited by the cofactor y, or digit-sum cost linear in W − len3(u)".
Factors of 3: x = 3^r u, apply to Y = 3^r y; s(Y) = s(y); inheritance then shifts the block down
by r in y and needs 3^r | L (automatic if r ≤ β since 3^r | Z); if L > 0 then r ≤ v3(L) < α.

Cost in defect via Věta W: log2 s ≤ δ + ψ(δ), ψ(0) = 3 + log2(17.03) ≈ 7.09.
(II) ⇒ log2(2(W−ℓ)+5) ≤ δ(u)+δ(y)+2ψ(D) = δ(Z) + 2ψ(D) (tight product), i.e.
W − ℓ ≲ 2^{D + 2ψ(D) − 1} ≈ 2^{13.2}·2^D at D=0. So the "cost" is only ~log2(W − ℓ) − 14:
logarithmic, with a huge additive constant. For n ≤ 4e9 (len3 ≤ 21) the Věta-W route is
vacuous; finite computations can only test the digit-level dichotomies, not the defect cost.
Crucially the product cost needs W ≫ len3(u): with u the smaller factor coprime to 3, u ≤ √Z,
so the natural hypothesis is W ≥ (1/2)log3 N + 2^{D+2ψ(D)} (or similar). "u ≤ √N ≤ 3^W" alone
gives only W − ℓ ≥ −1, i.e. nothing. Counterexample shape showing the half-length barrier is
real: (3^m+1)(3^m+2) = 3^{2m} + 3^{m+1} + 2 has zero blocks of length m−1 not inherited by
either factor (both factors have length m+1).
Also if 3 | both factors, or neither factor is coprime to 3, one must pick u = the 3-free part
of one factor and push 3^r onto the other.

## (b) Expectations

Provable (I believe):
1. Column/carry dichotomies above (sum: shared quiet prefix + active suffix; product: full
   inheritance into cofactor or s(u)s(y) ≥ s(Z) + 2(W − len3 u + 2)).
2. With Věta W and δ(Z) ≤ D: a path down an optimal tree along which the block survives, of
   affine form z ↦ u·z (u | H-part and L-part), z ↦ z + c (c ≤ L-part, c ≤ 2·3^{D/3}),
   z ↦ 3^r z, ending at a node H_k·3^{β_k} (L-part = 0). Hence a lower bound
   C(Z) ≥ min over such paths [C_*(H_k) + 3β_k + Σ C(u_i) + Σ C(c_i)], i.e. a "corrected
   additivity" C(Z) ≈ min_{u | H} [C_*(H/u) + 3β + F(u, L)], where F(u, L) = cheapest joint
   construction of the pair (multiplier u, offset L) via (m,l)→(mu', lu'), (m,l)→(m, l+c).
   The naive additivity C(Z) = C_*(H) + 3β + C(L) must fail when gcd(H, L) has a cheap common
   factor (u(H/u·3^β + L/u) shares C(u)). Hypotheses needed: W large vs both D (exponentially,
   2^{D+2ψ}) and vs (1/2)·len3(Z) (to control the factor u).
3. Upper bound C(Z) ≤ L_β(H/u) + 3β + F(u,L); matching the lower bound needs L_β(H/u) =
   C_*(H/u), i.e. β beyond the stabilization index — this is where an "instability" hypothesis
   (bounded Δ / bounded stabilization index) enters.
Not provable / doubtful:
- Any effective statement for realistic sizes (constants 2^{14}).
- Inheritance into one factor without a length hypothesis (half-length barrier above).
- Exact additivity with zero error term for all H without stabilization assumptions.
- Pre-registered tests on n ≤ 4e9 can only test the digit-sum dichotomy / the corrected formula
  as an OBSERVATION/COMPUTATIONALLY VERIFIED finite statement, not the asymptotic theorem.
