import AtlasReal
import IntegerComplexity.Atlas2.Exponential.Regression

/-! verify2-dolni-definice: independent re-check of the statement layer of the
lower bound of PR #34 (afaa260). Only reads compiled declarations. -/

open IntegerComplexity IntegerComplexity.Atlas IntegerComplexity.Atlas.Exponential

/-! ## (a) definitions -/
set_option pp.fullNames true in
#print IntegerComplexity.Atlas.Exponential.stableDefect
set_option pp.fullNames true in
#print IntegerComplexity.Atlas.Exponential.indices
set_option pp.fullNames true in
#print IntegerComplexity.Atlas.Exponential.Kmax
set_option pp.fullNames true in
#print IntegerComplexity.Atlas.L
set_option pp.fullNames true in
#print IntegerComplexity.Atlas.C

-- `star` inside stableDefect is Atlas.star (not Mathlib's Star.star): checked by rfl.
example (n : ℕ) :
    stableDefect n = ((IntegerComplexity.Atlas.star n : ℕ) : ℝ) - 3 * (Real.log n / Real.log 3) := by
  simp [stableDefect, Real.logb]

-- C n is the minimum of ones over expressions (via LowerBound/UpperBound directly).
example (n : ℕ) (hn : 0 < n) :
    (∃ e : Expr, e.eval = n ∧ e.ones = C n) ∧ ∀ e : Expr, e.eval = n → C n ≤ e.ones := by
  refine ⟨?_, fun e he => (exactC hn).2 e he⟩
  obtain ⟨e, he, hle⟩ := (exactC hn).1
  exact ⟨e, he, Nat.le_antisymm hle ((exactC hn).2 e he)⟩

-- L without truncation for n > 0 (in ℤ).
example (n j : ℕ) (hn : 0 < n) : ((L n j : ℕ) : ℤ) = (C (3 ^ j * n) : ℤ) - 3 * (j : ℤ) := by
  have h1 := scale_lb hn j
  simp only [L]; omega

-- star n = min over j of L n j; K n = least j with L n j = star n.
example (n : ℕ) : (∀ j, IntegerComplexity.Atlas.star n ≤ L n j) ∧ ∃ j, L n j = IntegerComplexity.Atlas.star n :=
  ⟨IntegerComplexity.Atlas.star_le n, ⟨K n, attains n⟩⟩
example (n j : ℕ) : L n j = IntegerComplexity.Atlas.star n → K n ≤ j := first
example (n : ℕ) : L n (K n) = IntegerComplexity.Atlas.star n := attains n

-- junk values at 0
example : C 0 = 0 := by simp [C]
example (j : ℕ) : L 0 j = 0 := by simp [L, C]
example : IntegerComplexity.Atlas.star 0 = 0 := by
  have := IntegerComplexity.Atlas.star_le 0 0; simp [L, C] at this; exact this
example : K 0 = 0 := by
  have h0 : IntegerComplexity.Atlas.star 0 = 0 := by
    have := IntegerComplexity.Atlas.star_le 0 0; simp [L, C] at this; exact this
  exact Nat.le_zero.mp (first (by simp [L, C, h0]))

-- Kmax D is sup { K(m) : m > 0, δ_st(m) ≤ D } in image form.
example (D : ℝ) :
    Kmax D = sSup ((fun m : ℕ => (K m : ℝ)) '' {m : ℕ | 0 < m ∧ stableDefect m ≤ D}) := by
  unfold Kmax indices
  congr 1
  ext z
  simp only [Set.mem_ofPred_eq, Set.mem_image]
  constructor
  · rintro ⟨n, hn, hd, rfl⟩; exact ⟨n, ⟨hn, hd⟩, rfl⟩
  · rintro ⟨n, ⟨hn, hd⟩, rfl⟩; exact ⟨n, hn, hd, rfl⟩

/-! ## (b) quantifier order -/
set_option pp.funBinderTypes true in
#check @theorem_R
#check @real_R
#check @exponential_family
set_option pp.explicit true in
#check @R0399

-- real_R with the binder `∀ k ≥ k₀` written out.
example {n q : ℕ} (hn : 0 < n) (hq : 0 < q) (qs : List ℕ) (ht : qs ≠ []) (hs : ∀ i ∈ qs, 0 < i) :
    ∃ a : ℕ, ∃ b : ℕ, ∃ k₀ : ℕ, 1 < a ∧ 0 < b ∧ ∀ k : ℕ, k₀ ≤ k →
      n*q*qs.prod ≤ K (3^k*a+b) ∧ stableDefect (3^k*a+b) ≤ 2*(q : ℝ)+qs.sum+n+1 :=
  real_R hn hq qs ht hs

-- theorem_R: Ev unfolds to ∃ k₀ ∀ k ≥ k₀ (Ev is a def, not something weaker).
example (P : ℕ → Prop) : Ev P = ∃ k₀, ∀ k, k₀ ≤ k → P k := rfl

-- satisfiable instances (own choice of parameters)
#check real_R (n := 2) (q := 3) (by decide) (by decide) [1, 1, 5] (by simp) (by simp)
#check theorem_R (n := 4) (m := 2) (by decide) (by decide) [3] (by simp) (by simp)
#check exponential_family 2 1000 (by decide)

-- from real_R: infinitely many distinct N (strictly increasing in k), so not vacuous
example : ∃ a b k₀ : ℕ, 1 < a ∧ 0 < b ∧ ∀ k ≥ k₀, 3^k*a+b < 3^(k+1)*a+b ∧ 6 ≤ K (3^k*a+b) := by
  obtain ⟨a, b, k₀, ha, hb, h⟩ :=
    real_R (n := 2) (q := 3) (by decide) (by decide) [1] (by simp) (by simp)
  refine ⟨a, b, k₀, ha, hb, fun k hk => ⟨?_, by simpa using (h k hk).1⟩⟩
  have hx : 0 < 3^k*a := Nat.mul_pos (pp k) (by omega)
  have he : 3^(k+1)*a = 3*(3^k*a) := by rw [pow_succ]; ring
  omega

/-! ## (c) natural floor and truncated subtraction -/
example (D : ℝ) (hD : 9 ≤ D) : (((⌊D / 3⌋₊ - 1 : ℕ)) : ℝ) = (⌊D / 3⌋ : ℝ) - 1 := by
  have h0 : (0 : ℝ) ≤ D / 3 := by linarith
  have h3 : 3 ≤ ⌊D / 3⌋₊ := Nat.le_floor (by push_cast; linarith)
  rw [Nat.cast_sub (by omega), ← Int.natCast_floor_eq_floor h0]
  push_cast; ring

example (D : ℝ) (hD : 9 ≤ D) : (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) = (3 : ℝ) ^ (⌊D / 3⌋ - 1 : ℤ) := by
  have h0 : (0 : ℝ) ≤ D / 3 := by linarith
  have h3 : 3 ≤ ⌊D / 3⌋₊ := Nat.le_floor (by push_cast; linarith)
  rw [← Int.natCast_floor_eq_floor h0, show ((⌊D / 3⌋₊ : ℤ) - 1) = ((⌊D / 3⌋₊ - 1 : ℕ) : ℤ) by omega,
    zpow_natCast]

-- ⌊D/3⌋₊ is Nat.floor applied to the real quotient D/3:
example (D : ℝ) : ⌊D / 3⌋₊ = Nat.floor (D / 3) := rfl
-- sample values
example : ⌊(9 : ℝ) / 3⌋₊ - 1 = 2 := by norm_num
example : ⌊(11.99 : ℝ) / 3⌋₊ - 1 = 2 := by
  have : ⌊(11.99 : ℝ) / 3⌋₊ = 3 := by rw [Nat.floor_eq_iff (by norm_num)]; norm_num
  rw [this]
example : ⌊(12 : ℝ) / 3⌋₊ - 1 = 3 := by
  have : ⌊(12 : ℝ) / 3⌋₊ = 4 := by rw [Nat.floor_eq_iff (by norm_num)]; norm_num
  rw [this]

-- R0399 is not vacuous: Kmax D > 0 forces a nonempty, bounded index set
example (D : ℝ) (hD : 9 ≤ D) : (indices D).Nonempty ∧ BddAbove (indices D) := by
  have h := R0399 D hD
  have hp : (0 : ℝ) < Kmax D := lt_of_lt_of_le (by positivity) h
  by_contra hc
  rw [not_and_or] at hc
  rcases hc with hc | hc
  · rw [Set.not_nonempty_iff_eq_empty] at hc
    simp [Kmax, hc] at hp
  · rw [Kmax, Real.sSup_of_not_bddAbove hc] at hp; exact lt_irrefl _ hp

/-! ## (d) F1: pinned upper form vs. pointwise form -/
-- the sSup-form is vacuous for an unbounded set
example (S : Set ℝ) (h : ¬ BddAbove S) (D : ℝ) (hD : 0 ≤ D) :
    sSup S ≤ (2 : ℝ)^D * (4096 * (D + 2)^2) := by
  rw [Real.sSup_of_not_bddAbove h]; positivity

-- upper_pointwise (log form) is equivalent to the 4096 form
example {n : ℕ} (hn : 0 < n) :
    (K n : ℝ) ≤ 4096 * (stableDefect n + 2)^2 * (2 : ℝ)^(stableDefect n) := by
  have h := upper_pointwise hn
  have hd := stableDefect_nonneg hn
  have h2 : (0 : ℝ) < 2 := by norm_num
  have hl := Real.rpow_logb h2 (by norm_num) (show 0 < stableDefect n + 2 by linarith)
  rw [Real.rpow_add h2, Real.rpow_add h2,
    show 2 * Real.logb 2 (stableDefect n + 2) = Real.logb 2 (stableDefect n + 2) * (2 : ℕ) by
      push_cast; ring,
    Real.rpow_mul_natCast h2.le, hl] at h
  have h12 : (2 : ℝ) ^ (12 : ℝ) = 4096 := by
    rw [show (12 : ℝ) = ((12 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]; norm_num
  rw [h12] at h
  linarith

/-! ## (d) F2: dependency check with an own closure -/
open Lean Elab Command in
partial def reach (env : Environment) (todo : List Name) (seen : NameSet) : NameSet :=
  match todo with
  | [] => seen
  | n :: rest =>
    if seen.contains n then reach env rest seen else
    let seen := seen.insert n
    match env.find? n with
    | none => reach env rest seen
    | some ci =>
      let more := ci.type.getUsedConstants.toList ++
        (match ci.value? (allowOpaque := true) with
         | some v => v.getUsedConstants.toList
         | none => [])
      reach env (more ++ rest) seen

open Lean Elab Command in
elab "#dep " a:ident b:ident : command => do
  let env ← getEnv
  let na ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo a
  let nb ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo b
  logInfo m!"{na} -> {nb}: {(reach env [na] {}).contains nb}"

#dep upper_pointwise indices_bounded
#dep upper_pointwise uniform_star
#dep upper_pointwise theorem_R
#dep upper_pointwise R0399
#dep upper_ceil indices_bounded
#dep upper_ceil uniform_star
#dep upper_ceil theorem_R
#dep R0399 upper_integer
#dep R0399 upper_ceil
#dep R0399 uniform_star

#print axioms upper_pointwise
#print axioms R0399
