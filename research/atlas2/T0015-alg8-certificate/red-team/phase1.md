# Phase 1 — rule soundness against INV_k (written before reading build.py / T0015 README)

Notation: α = δ(2) = 2 − 3log₃2; B_r leaders with δ < r; A_r all n with δ < r.
INV_k: every N ∈ B_{kα} is efficiently 3-represented (Altman 1310.2894 Def 4.6) by some pair in S_k.
"Valid pair" = element of P (Def 4.1), equivalently C ≥ ‖E‖ for a low-defect expression E of f
(TCS Prop 3.21). Validity gives Prop 4.5: ‖f(3^n)‖ ≤ C + 3Σn for all n ≥ 0.

## (i) What the induction step of Thm 4.10 actually uses

Going through the proof of Thm 4.10 (cases of Thm 2.9 = AZ Thm 4.4):
- case (1): picks (f,C) ∈ S_i efficiently representing u ∈ B_{iα} and (g,D) ∈ S_j for v ∈ B_{jα}; output (f⊗g, C+D).
- case (2): a = a′3^ℓ, a′ ∈ B_{kα} leader (Prop 2.6, ‖a‖ = ‖a′‖+3ℓ); picks (f,C) ∈ S_k for a′;
  output (f⊗x+b, C+‖b‖), evaluated at (n, ℓ).
- case (3): same plus a constant factor v ∈ B_α (taken from B_α, not from S).
- cases (4),(5): constants from T_α, B_α directly.
So the only properties of the lower S_i used are: (a) every pair is a valid low-defect pair (so outputs are in P),
(b) INV_i for leaders. Degree bounds (≤ k−1) are used only for the statement/finiteness, never in the covering
argument. Exact form (which expression, which cost beyond validity) is not used. Monotonicity B_{iα} ⊆ B_{jα} is
handled because INV_i covers all of B_{iα} (AZ proof uses u ∈ B_α ⊆ B_{2α}).

Every requirement on S_i is about LEADERS (u, v, a′). Non-leaders enter only as a = a′3^ℓ (absorbed by the
new variable's exponent ℓ ≥ 0) and as the solid b (taken from the list of solids, not from S). Hence an invariant
about leaders only is sufficient.

Remark for α = δ(2): B_α = {3}, T_α = {1,2,3}. A leader N with 3 | N has ‖N‖ < 3 + ‖N/3‖, so N = 3·u is never a
good factorization of a leader: cases (3), (5) and case (1) at k+1 = 2 never produce leaders. (Sanity check for R4.)

## Rule verdicts

### R1 (drop (f,C) if a low-defect expression for the same f costs C′ < C) — SOUND
If (f,C) efficiently represented N then ‖N‖ = C+3Σn > C′+3Σn ≥ ‖N‖ (Prop 4.5 for (f,C′)). Contradiction, so
(f,C) represents nothing and its removal cannot break INV. Independent of whether the cheaper pair is kept.
Caveat: the cheaper "expression" must be a low-defect expression (each variable occurs once, multiplicatively, as
E·x + c). For a general formula in which x occurs additively, 3^0 = 1 costs 1, not 0, and Prop 4.5 fails.

### D1 (same polynomial, keep the cheapest) — SOUND
Special case of R1 (dropped pair has a strictly cheaper valid pair, or equal cost ⇒ identical represented set).
"Same polynomial" must be real polynomial identity (up to renaming variables); equality of some canonical tree is
also fine (TCS Cor 3.8: same tree ⇒ same polynomial).

### R2 (constant (c,C) kept iff C = ‖c‖, c leader, δ(c) < kα) — SOUND
A constant pair efficiently represents only N = c, and only if C = ‖c‖. It is needed for INV_k only if
c ∈ B_{kα}. (ii): non-leaders are never needed as building blocks from S (see (i)): rule (2) uses a leader a′, the
3^ℓ goes into the exponent; v ∈ B_α and T_α are inserted directly; solids b are inserted directly.
Requirement for the code: b must range over ALL solids with the cost bound (9, 18, 27, … are solid non-leaders),
not over S or over leaders. Depends on exact ‖·‖ values (cost table) for leader test and δ(c).

### T (truncate each pair to kα, TCS Thm 4.8/4.9) — SOUND if implemented exactly
If (f,C) efficiently represents N ∈ B_{kα} at n, then δ_{f,C}(n) = ‖N‖ − 3log₃N = δ(N) < kα, so n ∈ S = {δ_{f,C} < kα}
= ∪_{p∈T} S(p) and the 3-substitution (g,D) of p efficiently represents N (proof of Thm 4.9). Outputs are
truncations, hence valid (Prop 4.5 of TCS / Prop 4.1). (iii): level k+1 needs only INV_k for leaders a′ ∈ B_{kα},
u, v ∈ B_{iα}: nothing with δ ≥ kα. Consistent.
Implementation hazards: (a) the K of Cor 4.7 must satisfy δ_{f,C}(K+1 on ALL minimal variables, 0 elsewhere) ≥ s;
(b) all comparisons "δ < kα" should be exact. Ties δ = kα really occur (e.g. (2x+2, 4) at x=1 gives N = 4,
δ = 2α exactly). Rounding toward "keep" is harmless; rounding a true δ < kα up to "drop" loses coverage.
Exact test: δ_{f,C}(n) < kα ⟺ 3^{C+3Σn−2k}·8^k < N³ (move the power of 3 if the exponent is negative).
(c) degree-0 outputs need strict δ < s; deg ≥ 1 outputs allow δ(g,D) ≤ s (but δ(g,D) = kα is impossible for deg ≥ 1
when ‖2^k3^j‖ = 2k+3j, by TCS Prop 3.24).

### R4 (drop f = 3G when (G, C−3) is valid) — SOUND
If (f,C) efficiently represents N: N = 3G(3^n), ‖N‖ = C+3Σn ≥ 3 + ‖G(3^n)‖ = 3 + ‖N/3‖ (Prop 4.5 for (G,C−3)),
and ‖N‖ ≤ 3 + ‖N/3‖ always, so δ(N) = δ(N/3): N is not a leader (Def 2.3). (iv): only leaders are needed, so
the drop is safe. Requires (G,C−3) to be a genuine valid pair (low-defect expression of cost ≤ C−3).
Note: for α = δ(2) every case-(3) output 3(f⊗x+b) is R4-dropped — consistent with the remark above.

### R5 (root leaf w·x+c, 3 | w+c, cost(f|_{x=1}/3) ≤ C−3 ⇒ w→3w, C→C+3) — SOUND
"Root leaf" = f = h·(w x + c), w a constant (x both maximal and minimal). At n_x = 0, N = h(3^m)(w+c) is divisible
by 3 and N/3 = (h·(w+c)/3)(3^m); if that polynomial has a valid pair of cost ≤ C−3, then as in R4 N is a non-leader.
So any leader efficiently represented has n_x ≥ 1 and is efficiently represented by
f′ = h·(3w x′ + c) at n_x−1 with cost C+3 (C+3+3(n_x−1)+3Σm = C+3Σn). (f′, C+3) is valid since ‖3w‖ ≤ ‖w‖+3
(indeed x → 3x′ keeps validity for any variable: E·3x′+c = (3E)x′+c). The leaf/root conditions are what make
"3 | N at n_x=0" a constant fact. δ(f′,C+3) = δ(f,C).

### D2 (drop f if f = g|_{some leaves := 3^{e}} and C_f ≥ C_g + 3Σe, g kept) — SOUND, direction correct
If (f,C_f) efficiently represents N at m: ‖N‖ ≤ C_g + 3Σe + 3Σm ≤ C_f + 3Σm = ‖N‖, so (g,C_g) efficiently
represents N at (e,m). Direction ≥ is right (≤ would be unsound). Leaf-ness is not needed for soundness.
Conditions for the code: (1) polynomial identity f = g∘subst with a bijection of remaining variables; (2) g must
remain represented in the final S_k — fine under later T and R5 (both preserve every leader g efficiently
represents) and under R1/R2/R4/D1 (g represents a leader ⇒ g is not droppable by those rules); D2 chains are fine
if well-founded: require ≥ 1 substituted leaf (else it is D1) or a tie-break, otherwise two identical pairs could
eliminate each other.

### Sharper Thm 2.9(2): δ_{f,C}(0,…,0) + ‖b‖ < (k+1)α + 3log₃2 — SOUND
In case (2)/(3), with (f,C) ∈ S_k efficiently representing a′ at n: δ(a) = δ(a′) = δ_{f,C}(n) ≥ δ_{f,C}(0,…,0) by
TCS Prop 2.14 (δ_{f,C} increasing in each variable), so δ_{f,C}(0)+‖b‖ ≤ δ(a)+‖b‖ < (k+1)α+3log₃2. Holds for any
valid pair (truncated or R5-modified ones too). The filter depends on the particular (f,C), which is fine because
the pair added is (f⊗x+b, …) for that f. Case (3) inherits the same condition on (a,b) (AZ proof, m-irreducible u).
Needs exact/rounding-safe comparison (rounding must err toward keeping b).

## Overall phase-1 view
Every rule except D2 removes pairs that efficiently represent no element of B_{kα} ("absolute" drops) or
re-parametrizes pairs (T, R5) preserving each represented leader; D2 is a relative drop and needs a
well-founded reference. Induction: if pruned S_1..S_k satisfy INV and validity, then rules (1)–(5) give INV_{k+1}
by the proof of Thm 4.10, and each pruning preserves it. Points for phase 2: exactness of comparisons, K in
truncation, R1/R4 "expression" = low-defect expression, b over all solids, D2 tie-break, rule order.
