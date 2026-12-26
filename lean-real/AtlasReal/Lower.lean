import IntegerComplexity.Atlas2.Exponential.Family
import AtlasReal.Imports

/-! Exact real-valued statement of Atlas II, R-0399. -/
namespace IntegerComplexity.Atlas.Exponential

noncomputable def stableDefect (n : ℕ) : ℝ :=
  (star n : ℝ) - 3 * Real.logb 3 (n : ℝ)

def indices (D : ℝ) : Set ℝ :=
  {z | ∃ n : ℕ, 0 < n ∧ stableDefect n ≤ D ∧ z = (K n : ℝ)}

noncomputable def Kmax (D : ℝ) : ℝ := sSup (indices D)

theorem defect_iff {n E : ℕ} (hn : 0 < n) :
    stableDefect n ≤ (E : ℝ) ↔ 3 ^ star n ≤ 3 ^ E * n ^ 3 := by
  have hn' : 0 < (n : ℝ) := by exact_mod_cast hn
  have h3 : (1 : ℝ) < 3 := by norm_num
  have eq := Real.logb_le_logb h3 (show (0 : ℝ) < 3 ^ star n by positivity)
    (show (0 : ℝ) < 3 ^ E * (n : ℝ) ^ 3 by positivity)
  rw [Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow,
    Real.logb_pow, Real.logb_self_eq_one h3] at eq
  norm_num at eq
  unfold stableDefect
  rw [sub_le_iff_le_add]
  exact eq.trans (by norm_cast)

/-- Equivalent definition of the first stable index, without L, min or star. -/
theorem stabilizes_iff {n j : ℕ} (hn : 0 < n) :
    K n ≤ j ↔ ∀ t : ℕ, C (3^t*(3^j*n)) = C (3^j*n) + 3*t := by
  constructor
  · intro hj t
    rw [← shift,price hn,price hn,tail hn (show K n ≤ t+j by omega),tail hn hj]
    omega
  · intro ht
    have h := ht (K n)
    rw [← shift,price hn,price hn,tail hn (show K n ≤ K n + j by omega)] at h
    exact first (by omega)

/-- The general family in real notation, with the head, offset and
onset fixed before k. The full arithmetic data are in theorem_R. -/
theorem real_R {n q : ℕ} (hn : 0 < n) (hq : 0 < q) (qs : List ℕ)
    (ht : qs ≠ []) (hs : ∀ i ∈ qs, 0 < i) :
    ∃ a b k₀ : ℕ, 1 < a ∧ 0 < b ∧ ∀ k ≥ k₀,
      n*q*qs.prod ≤ K (3^k*a+b) ∧
      stableDefect (3^k*a+b) ≤ 2*(q : ℝ)+qs.sum+n+1 := by
  obtain ⟨l,b,he,_,hb,_,k,h⟩ := theorem_R hn hq qs ht hs
  have hh := congrArg List.length he
  rw [List.length_map,(constants_spec hn hq qs hs).1] at hh
  refine ⟨A l,b,k,Abig (by intro hz; rw [hz,List.length_nil] at hh; omega),hb,?_⟩
  intro i hi
  have hn' : 0 < 3^i*A l+b := by omega
  refine ⟨(h i hi).1, ?_⟩
  have hd := (defect_iff hn').2 (h i hi).2
  push_cast at hd ⊢
  exact hd

theorem real_witnesses (D : ℝ) (hD : 9 ≤ D) (X : ℕ) :
    ∃ n : ℕ, X ≤ n ∧ 1 < n ∧ stableDefect n ≤ D ∧ 3 ^ (⌊D / 3⌋₊ - 1) ≤ K n := by
  have hk : 3 ≤ ⌊D / 3⌋₊ := Nat.le_floor (by norm_num; linarith)
  obtain ⟨n,hX,hn,hK,he⟩ := exponential_family (⌊D / 3⌋₊ - 1) X (by omega)
  refine ⟨n,hX,hn,le_trans ((defect_iff (by omega)).2 he) ?_,hK⟩
  have hf := Nat.floor_le (show 0 ≤ D / 3 by linarith)
  rw [show 3*(⌊D / 3⌋₊-1)+3 = 3*⌊D / 3⌋₊ by omega]
  push_cast
  linarith

/-- Boundedness has an independent proof using just the pre-existing
coarse integer estimate. The real supremum is not used if unbounded. -/
theorem indices_bounded (D : ℝ) : BddAbove (indices D) := by
  refine ⟨(((3^(⌈D⌉₊+2))^13 : ℕ) : ℝ), ?_⟩
  rintro z ⟨n,hn,hd,rfl⟩
  have h := (defect_iff hn).1 (le_trans hd (Nat.le_ceil D))
  obtain ⟨h1,h2⟩ := pow_conv h hn
  exact_mod_cast uniform_star (D := ⌈D⌉₊+2) h1 (by omega)

/-- R-0399. The base, logarithm, parameter and supremum are real.
Only the exponent uses the natural floor (D / 3 ≥ 3). -/
theorem R0399 (D : ℝ) (hD : 9 ≤ D) :
    (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤ Kmax D := by
  obtain ⟨n,_,hn,hd,hk⟩ := real_witnesses D hD 0
  have hi : (K n : ℝ) ∈ indices D := ⟨n, by omega, hd, rfl⟩
  exact le_trans (by exact_mod_cast hk) (le_csSup (indices_bounded D) hi)

/-- The non-rounded estimate also holds for nonintegral D. -/
theorem continuous_lower (D : ℝ) (hD : 9 ≤ D) :
    (2 : ℝ) ^ ((D/3-2) * Real.logb 2 3) ≤ Kmax D := by
  apply le_trans _ (R0399 D hD)
  have hk : 3 ≤ ⌊D / 3⌋₊ := Nat.le_floor (by norm_num; linarith)
  rw [mul_comm _ (Real.logb 2 3),Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 2),
    Real.rpow_logb (by norm_num) (by norm_num) (by norm_num),← Real.rpow_natCast,
    Nat.cast_sub (by omega : 1 ≤ ⌊D / 3⌋₊),Nat.cast_one]
  exact Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith [Nat.lt_floor_add_one (D/3)])

/-- The supremum is attained by a positive integer different from one.
Thus including or omitting n = 1 gives the same answer on this range. -/
theorem attained_max (D : ℝ) (hD : 9 ≤ D) :
    ∃ n : ℕ, 1 < n ∧ stableDefect n ≤ D ∧ Kmax D = (K n : ℝ) := by
  classical
  let P (k : ℕ) := ∃ n, 0 < n ∧ stableDefect n ≤ D ∧ k = K n
  let B : ℕ := (3^(⌈D⌉₊+2))^13
  have bound : ∀ k, P k → k ≤ B := by
    rintro k ⟨n,hn,hd,rfl⟩
    obtain ⟨h1,h2⟩ := pow_conv ((defect_iff hn).1 (le_trans hd (Nat.le_ceil D))) hn
    exact uniform_star h1 (by omega)
  obtain ⟨m,_,hm,hd,hk⟩ := real_witnesses D hD 0
  have hp : P (K m) := ⟨m,by omega,hd,rfl⟩
  obtain ⟨n,hn,he,en⟩ := Nat.findGreatest_spec (bound _ hp) hp
  have top : ∀ k, P k → k ≤ K n := by
    intro k h
    rw [← en]
    exact Nat.le_findGreatest (bound k h) h
  have hg : IsGreatest (indices D) (K n : ℝ) := by
    refine ⟨⟨n,hn,he,rfl⟩,?_⟩
    rintro _ ⟨i,hi,hi',rfl⟩
    exact_mod_cast top (K i) ⟨i,hi,hi',rfl⟩
  refine ⟨n,?_,he,hg.csSup_eq⟩
  have hn' := top _ hp
  have hf : 3 ≤ ⌊D / 3⌋₊ := Nat.le_floor (by norm_num; linarith)
  have huge := pm (show 2 ≤ ⌊D / 3⌋₊ - 1 by omega)
  have h1 : K 1 ≤ 1 := first (by
    rw [star_one,L,Nat.mul_one,Nat.pow_one]
    exact Nat.sub_eq_zero_of_le (cu (by decide)))
  by_cases ne : n = 1
  · rw [ne] at hn'
    change 9 ≤ _ at huge
    omega
  omega

end IntegerComplexity.Atlas.Exponential
