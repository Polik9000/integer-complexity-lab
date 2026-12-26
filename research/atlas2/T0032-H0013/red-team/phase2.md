# Phase 2 — comparison with T0032 README

Věta 1: matches phase 1 except: README asserts d = 1 case ("Pro d=1 jde o X^c (T0025 Věta 2)") with the formula
A(G+θ). The proof's "m = ⌊(log₃X/A)^{1/d}/(G+θ)⌋ − O(1) dává N ≤ X" is false for d = 1: ℓ+k+1 ≈ Gm + A(G+θ)m.
Inconsistent with T0025 Věta 2 itself: P = c₀(ℓ+1)+c₁(r+1), A = max(c₀,c₁) gives claimed denominator
max(c₀,c₁)(G+θ) vs T0025's correct (1+c₀)G + c₁θ. For 1 < d < 2 "−O(1)" should be "(1−o(1))" (asymptotics fine).
Distinctness: "b<3^ℓ<3^k, tedy ⌊log₃N⌋=ℓ+k" – wrong reason (follows from 3^ℓ ≤ a < 2·3^ℓ, b < 3^ℓ); P>ℓ unnecessary
via b = (N+3^k)/(3^{k+1}+1). Minor. k = ⌈P⌉ if P not integer.
Srovnání: threshold from Věta A is 2M(Λ)+V(Λ+1)+O(ℓ) ≈ Φ(r+5)/2 (V dominates), not 2^{(r+4)/e}; and needs F(a,b) ≥ C(a)+3
(stable a, γ ≥ 3), unknown for small top gap. "0,155" rounds up a lower-bound constant 0.15467 (same slip T0008 corrected).

Tvrzení 2: matches. "1 ∉ A lze předpokládat" is not a free WLOG (removing 1 changes the count); fix: unstable n have
K(n) ≥ 1, so ≤ V(s) preimages for n ≠ 1, leaving room for n = 1 when V(s) ≥ 1; if V(s) = 0, A∩[1,X] ⊆ {1}.
"explicit v_N" reason: non sequitur (proof never uses explicitness). "Ukazuje, že důkaz H-0013 musí být relativní" overclaims.

Tvrzení 3: matches (r=1 and fixed-r = T0028 Věta 3 step 3 bound 3Φ(r+5)+4ℓ+7). "Pro r=2 by ji šlo dokázat pokrytím S_43" is
an unlabelled sketch.

§4: identity "2∏_{i<q}(3^{2^i x}+1)+1 = 3^{2^q x}" FALSE for x ≥ 2 (true only x = 1, the form in R-0324/R-0329);
correct: (3^x−1)∏_{i<q}(3^{2^i x}+1)+1 = 3^{2^q x}; extra defect ≈ q + δ(3^x−1) ≈ q + log₂x (x = 2^p), so the
qualitative "width W costs ≈ log₂W defect" survives. "všechna porušení (R-0347) jsou křížící činitele 3^{ℓ_i}+1": T0025
showed the mechanism only for r = 2, ℓ = ℓ₁+2, k = 2ℓ₁−1; the rest is OBSERVATION of k ≤ ℓ+ℓ_{r−1}−1. "Zkusili jsme …
ve všech případech": no list/script/record (rule 4/5); "a−1 dělí číslo velikosti 3^{k−x} ⇒ k ≲ ℓ+x" unjustified as
stated. "jen lemma o řetězcích je dokázané": no statement/proof in README and its σ' is admitted non-explicit → label
sketch. (S) "z výrazu plyne cesta v F" asserted, unproved in polynomial language. Altman TCS 2016 Thm 4.9 not checked here.
