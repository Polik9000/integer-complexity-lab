# Phase 1 — independent check (written before reading T0027 README)

Sources read: ~/lit/altman-wo/w.txt (arXiv:1310.2894v2), lines 255–720 (Thm 2.1, Defs 2.2–2.5,
Prop 2.6, Thms 2.7/2.9, Def 4.1, Prop 4.2, Props 4.5/4.9, Defs 4.6–4.8, Thm 4.10 + proof, Def 4.11–Thm 4.15).
arXiv abs page of math/0409604 (fetched): Evertse–Schlickewei–Schmidt, "Linear equations in variables which lie
in a multiplicative group", Ann. of Math. (2) 155 (2002) no. 3, 807–836. Abstract: K char 0, Γ ⊂ (K*)^n of
finite rank r, a_i ∈ K*; number of x ∈ Γ with a_1x_1+…+a_nx_n = 1 and no proper subsum vanishing is bounded
explicitly in terms of n and r only.

## (a) Reduction to leaders — CORRECT
- If C(3m) = C(m)+3 then δ(3m) = C(m)+3 − 3log₃3 − 3log₃m = δ(m). Yes.
- n ∈ U_P not a leader ⇒ 3 | n and C(n) ≥ C(n/3)+3; with C(n) ≤ C(n/3)+3 always, equality, so δ(n/3)=δ(n).
  n/3 ∈ U_P. Strict descent terminates at a leader m ∈ U_P, n = 3^j m, δ(m) = δ(n).
- Converse inclusion: δ(3^j m) ≤ δ(m) (C(3^j m) ≤ C(m)+3j), so with M_D := B_D ∩ U_P the set equality holds.
- Task's leader definition = Altman Def 2.3 ("smallest number with its defect"). Checked equivalence myself from
  Thm 2.1(2),(3): if 3|m and δ(m/3) > δ(m) then any m' with δ(m')=δ(m) is m·3^k (2.1(3)); k<0 impossible since
  δ(m/3^t) ≥ δ(m/3) > δ(m) for t ≥ 1 (2.1(2)). So B_D in Thm 4.10 is exactly "leaders with δ < D" in the task's sense.

## (b) Theorem 4.10 — CORRECT input, but MISQUOTED
- Statement (w.txt l.603): for every real r ≥ 0 a finite S_r of low-defect pairs, each of degree ≤ ⌊r⌋, such that
  every N ∈ B_r is efficiently 3-represented by some (f,C) ∈ S_r. B_r = {n : δ(n) < r, n leader} (Def 2.5).
  "Efficiently 3-represents" (Def 4.6): N = f(3^{n_1},…,3^{n_k}) with n_i ≥ 0 and ‖N‖ = C + 3Σn_i.
- There is NO 3^i prefactor in Thm 4.10. The prefactor belongs to the augmented polynomial f̂ = f ⊗ x (Def 4.11,
  Thm 4.15), which covers A_r (all n with δ<r). The proposal conflates 4.10 and 4.15.
- If one does use 4.15 for a leader N = 3^i f(3^e) with ‖N‖ = C+3(i+Σe): i ≥ 1 ⇒ 3|N and ‖N/3‖ ≤ C+3(i−1+Σe)
  (Prop 4.5 + Lemma 4.4 / Cor 4.12) = ‖N‖−3, so ‖N‖ = ‖N/3‖+3, not a leader. So "i = 0 for leaders" is true,
  but unnecessary when quoting 4.10 correctly. Also the complexity identity is never used for finiteness.
- Proof of 4.10 read; no gap found (induction on k via Thm 2.9 of Altman–Zelinsky, Integers 12 (2012)).
  Edge: r = 0 gives α = 0 outside Thm 2.7's range, but B_0 = ∅. Status of 4.10: LITERATURE.

## (c) Low-defect polynomials — CORRECT with one wording fix
- Prop 4.2: degree-r low-defect polynomial is in x_1..x_r, multilinear, coefficients NONNEGATIVE integers,
  constant term nonzero (positive), leading coeff nonzero. Example (2x1+1)x2+1 = 2x1x2 + x2 + 1 has coefficient 0
  on x1. So "positive integer coefficients" is false as stated; fix: sum over the support {S : c_S > 0}.
- Elements of S_r built in the proof (v(f⊗x1+b), constants vn, products f⊗g) are low-defect pairs by Def 4.1(1)/(2)
  and are asserted to be so in the theorem statement.

## (d) S-unit step — CORRECT
- m = Σ_{S∈supp f} c_S 3^{e_S}, e_S = Σ_{i∈S} e_i. Divide by m: Σ c_S y_S = 1, y_S = 3^{e_S}/m ∈ Γ_P :=
  ⟨P ∪ {3}⟩ ⊂ Q*, free of rank |P∖{3}|+1. Vector (y_S) ∈ Γ_P^n ⊂ (Q*)^n, finite rank ≤ n·rank Γ_P. Coefficients
  c_S ∈ Q*. ESS (Ann. Math. 155) form a_1x_1+…+a_nx_n = 1 matches exactly.
- Non-degenerate: every term c_S y_S > 0, so no subsum vanishes. ✓.
- ∅ ∈ supp f always (Prop 4.2, constant term positive) ⇒ y_∅ = c-free 1/m exists, m = 1/y_∅. ✓ n=1 (f constant)
  trivial. Finitely many f ∈ S_D ⇒ M_D finite. Repeated values y_S = y_S' are harmless.
- Remarks: ESS is overkill — for K = Q and S-units, qualitative finiteness is van der Poorten–Schlickewei (1982) /
  Evertse (1984) [recall, UNVERIFIED]. The finiteness is INEFFECTIVE for ≥3 terms (Subspace theorem): proof gives
  no bound on max M_D, hence no rate in the corollaries. ESS bounds the count, not the size.

## (e) Corollaries — CORRECT
- P={2}: δ(2^a3^b) < D ⇒ 2^a3^b = 3^j m, m ∈ M_D ⇒ a = v_2(m) ≤ A_D := max v_2(M_D). So inf_b δ(2^a3^b) ≥ D for
  a > A_D: uniform in b. ✓
- q ≥ 2 not a power of 3 has a prime p ≠ 3; P = primes of q other than 3; δ(q^a) = ‖q^a‖ − 3a log₃q;
  δ(q^a) < D ⇒ a·v_p(q) = v_p(m) ≤ max v_p(M_D) ⇒ a bounded. ✓ (q = 3^t excluded correctly: δ(3^{ta}) = 0.)
- No rate: purely qualitative.

## (f) Known? (recall only, UNVERIFIED)
- Altman 1310.2894 intro (read): "the behavior of powers of 2 remains unknown"; ‖2^k‖ = 2k verified k ≤ 39 [Iraids
  et al. 1203.6462]. Paper does not state δ(2^a) → ∞.
- Recall: Altman–Zelinsky proved ‖2^a3^k‖ = 2a+3k for a ≤ 21; Altman later extended (a ≤ 48, computational
  methods paper, Integers ~2018). Altman "representing numbers of bounded defect" (TCS 2016) and "the integer
  defect" (Moscow J. Comb. Number Th. 2019) may contain this as a remark — I do not recall it explicitly.
  The combination (finite low-defect cover + S-unit theorem) is short and natural; must be literature-checked
  before any novelty claim. Status of claim: PROVEN-candidate (human proof, depends on LITERATURE Thm 4.10 + ESS),
  not yet "checked" per CLAUDE.md until a second referee signs off.
