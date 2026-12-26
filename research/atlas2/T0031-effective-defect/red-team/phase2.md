# Phase 2 — comparison with T0031 README

README proof = phase-1 reconstruction step for step (W1, W2, choice of alpha,k, subadditivity, constants). No substantive error.
Minor issues / fixes:
1. "Ekvivalentně δ ≥ log2 s − (2+o(1)) log2log2 s": the asymptotic form is a consequence, not an equivalent. Replace by "v důsledku".
2. "až na polylogaritmický činitel": the factor is (δ+2)^2·log δ, i.e. polynomial in δ (polylog in n only via δ=O(log n)). Reword.
3. Dependency label of Věta W: add AZ2012 Thm 4.4 (= WO Thm 2.9), which the WO 4.10 proof uses; WO Def 2.8, Prop 2.6, Prop 4.2.
4. Důsledek 2: give κ_W explicitly: κ_W = 2M'(Λ) + V_W(Λ+1) + 3log3(b+1) + log3(a+b) + 3 with M'(D)=⌈2^{D+2}P(D)^2⌉
   (product use needs P^2; the README has P^2 in the bullet but never names the width function). Conditional on T0022 Věta 2's
   enumeration of the three uses (manuscript PR #30 not read by me).
5. Důsledek 1 for q^a: rests on Stewart's general-base statement, unread (and Mittal–Sharma quote not checked by me).
   e·log2 N3 (manuscript bound) is better than Věta W for s below about 2^10; "zlepšuje" holds asymptotically.
6. Add: δ(2^a)→∞ qualitatively follows from WO Thm 4.10 for fixed r (bounded digit sum on {δ<r}) + N3(2^a)→∞; T0026 §3's
   "maybe subspace theorem" is unnecessary.
7. Add a sanity section: 3^{2^r}−1 (s=2^{r+1}, δ=r−1+tiny for r=3,4) shows log2 s − δ → 2, so base 2 is sharp; leaders
   with δ<1 checked against cost.bin up to 1e9 (exactly the AZ 1.6 list).
8. T0028 remark (0.155 → 1.443): sketch, unverified; keep out of RESULTS.md.
