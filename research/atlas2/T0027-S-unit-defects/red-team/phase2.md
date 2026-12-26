# Phase 2 — comparison with T0027 README (read after phase1.md)

README matches the proposal; proof sound. Findings:
1. Step 2 misquotes Altman Thm 4.10 with a 3^i prefactor; 4.10 gives m = f(3^e) directly (prefactor is Thm 4.15,
   augmented f̂ = f⊗x). "i = 0 for leaders" is true but needs Prop 4.5 + Lemma 4.4 (Cor 4.12); drop it or cite 4.15.
2. Step 2 "kladnými celými koeficienty" false: Prop 4.2 says nonnegative ((2x1+1)x2+1 has 0·x1). Step 3's
   c_S ≥ 1 over support 𝒮 is fine; fix wording + cite Prop 4.2 for ∅ ∈ 𝒮.
3. Rank |𝒮|(|P|+1) only correct if 3 ∉ P; write "≤". Harmless.
4. Leader def used = Altman Def 2.3 equivalence (via Thm 2.1(2),(3)/(5)); cite it, since B_r is defined via
   "smallest number with given defect".
5. Label "PROVEN relativně k LITERATURE" is not one of CLAUDE.md §4 exact labels; use PROVEN with dependency note
   (inputs peer-reviewed: Michigan Math J 64 (2015), Ann. Math 155 (2002)) once checked.
6. Sequential reformulation and Důsledek 2 proof: checked, correct (upward-closedness in k gives the converse).
7. ESS citation and non-degeneracy definition match arXiv abstract. Ineffectivity correctly noted.
