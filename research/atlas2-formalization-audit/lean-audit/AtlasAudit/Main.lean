import AtlasAudit.Bridge

/-!
# Independent restatement of the two main theorems of PR #34

All statements are about the definitions of `AtlasAudit/Spec.lean`; their exact
types are pinned in `scripts/Pinned.lean`. Design (see `README.md`):

* From PR #34 we take only **sup-free arithmetic facts about `C`, `star`, `K`**
  (`IntegerComplexity.Atlas.{one, star_one, first, attains, price, cube, cu, pos,
  pp, shift, Lzero}`, `IntegerComplexity.Atlas.Exponential.stabilizes_iff`), the
  lower-bound family `IntegerComplexity.Atlas.Exponential.exponential_family`,
  Theorem R in the form `IntegerComplexity.Atlas.Exponential.real_R`, and the
  integer upper estimate `IntegerComplexity.Atlas.Exponential.upper_integer`
  together with the definition of `envelope`. They reach our definitions only
  through `AtlasAudit/Bridge.lean`.
* We do **not** use `Kmax`, `indices`, `indices_bounded`, `uniform_star`,
  `pow_conv`, `R0399`, `continuous_lower`, `upper_ceil`, `envelope_bound`,
  `upper_real`, `upper_pointwise`, `attained_max`, `real_witnesses` or
  `stableDefect_nonneg`; `defect_iff` is reached only by `seeds`, inside PR #34's
  `real_R`. `scripts/Closure.lean` checks all of this on the compiled closure.
* The real arithmetic (`dst ≤ D ↔ 3^C_* ≤ 3^D m^3`, the passage from the
  integer budget `⌈D⌉₊` to the explicit bound, the integer floor `⌊D/3⌋ : ℤ`),
  nonnegativity of the defect, boundedness and nonemptiness of the admissible set,
  and every statement about the supremum `kmax` are proved here.
-/

namespace AtlasAudit

/-- Our own proof of `m^3 ≤ 3^{C_*(m)}` (from the Selfridge bound `cube` of PR #34). -/
theorem cube_star {m : ℕ} (hm : 0 < m) : m ^ 3 ≤ 3 ^ IntegerComplexity.Atlas.star m := by
  have hh := IntegerComplexity.Atlas.cube (IntegerComplexity.Atlas.pos hm (IntegerComplexity.Atlas.K m))
  rw [IntegerComplexity.Atlas.price hm, IntegerComplexity.Atlas.attains, Nat.mul_pow,
    ← Nat.pow_mul, Nat.pow_add, Nat.mul_comm (IntegerComplexity.Atlas.K m) 3,
    Nat.mul_comm (3 ^ IntegerComplexity.Atlas.star m)] at hh
  exact Nat.le_of_mul_le_mul_left hh (IntegerComplexity.Atlas.pp _)

/-! ## B. Sanity of the definitions and non-vacuity of the hypotheses -/

theorem dst_le_iff : ∀ m : ℕ, 0 < m → ∀ D : ℝ,
    (dst m ≤ D ↔ (3 : ℝ) ^ (cstar m : ℝ) ≤ (3 : ℝ) ^ D * (m : ℝ) ^ 3) := by
  intro m hm D
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  have h3 : (3 : ℝ) ^ (3 * Real.logb 3 (m : ℝ)) = (m : ℝ) ^ 3 := by
    rw [mul_comm, Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 3),
      Real.rpow_logb (by norm_num) (by norm_num) hm']
    exact_mod_cast Real.rpow_natCast (m : ℝ) 3
  rw [← h3, ← Real.rpow_add (by norm_num : (0 : ℝ) < 3),
    Real.rpow_le_rpow_left_iff (by norm_num : (1 : ℝ) < 3), dst, sub_le_iff_le_add]

/-- The integer form of `dst_le_iff` for an integer budget `E`. -/
theorem dst_le_nat_iff {m : ℕ} (hm : 0 < m) (E : ℕ) :
    dst m ≤ (E : ℝ) ↔ 3 ^ IntegerComplexity.Atlas.star m ≤ 3 ^ E * m ^ 3 := by
  rw [dst_le_iff m hm, cstar_eq_star m hm]
  have h1 : (3 : ℝ) ^ (((IntegerComplexity.Atlas.star m : ℤ) : ℝ)) =
      ((3 ^ IntegerComplexity.Atlas.star m : ℕ) : ℝ) := by
    push_cast
    exact Real.rpow_natCast 3 _
  have h2 : (3 : ℝ) ^ ((E : ℕ) : ℝ) * (m : ℝ) ^ 3 = ((3 ^ E * m ^ 3 : ℕ) : ℝ) := by
    push_cast
    rw [Real.rpow_natCast]
  rw [h1, h2, Nat.cast_le]

theorem small_values : cx 1 = 1 ∧ cstar 1 = 0 ∧ kst 1 = 1 ∧ dst 1 = 0 := by
  have hc : cstar 1 = 0 := by
    rw [cstar_eq_star 1 Nat.one_pos, IntegerComplexity.Atlas.star_one]
    rfl
  refine ⟨by rw [cx_eq_C, IntegerComplexity.Atlas.one], hc, ?_, ?_⟩
  · rw [kst_eq_K 1 Nat.one_pos]
    have hle : IntegerComplexity.Atlas.K 1 ≤ 1 := by
      apply IntegerComplexity.Atlas.first
      have h3 : IntegerComplexity.Atlas.C 3 ≤ 3 := IntegerComplexity.Atlas.cu (by decide)
      rw [IntegerComplexity.Atlas.star_one, IntegerComplexity.Atlas.L]
      simp only [Nat.pow_one, Nat.mul_one]
      omega
    have hne : IntegerComplexity.Atlas.K 1 ≠ 0 := by
      intro h0
      have ha := IntegerComplexity.Atlas.attains 1
      rw [h0, IntegerComplexity.Atlas.Lzero, IntegerComplexity.Atlas.one,
        IntegerComplexity.Atlas.star_one] at ha
      exact absurd ha (by decide)
    omega
  · rw [dst, hc]
    simp

theorem dst_nonneg : ∀ m : ℕ, 0 < m → 0 ≤ dst m := by
  intro m hm
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  have hc : ((m : ℝ)) ^ 3 ≤ (3 : ℝ) ^ (IntegerComplexity.Atlas.star m) := by
    exact_mod_cast cube_star hm
  have hl := Real.logb_le_logb_of_le (by norm_num : (1 : ℝ) < 3) (by positivity) hc
  rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num : (1 : ℝ) < 3)] at hl
  rw [dst, cstar_eq_star m hm, sub_nonneg]
  push_cast at hl ⊢
  linarith

theorem kst_le_iff : ∀ m : ℕ, 0 < m → ∀ j : ℕ,
    (kst m ≤ j ↔ ∀ t : ℕ, cx (3 ^ (j + t) * m) = cx (3 ^ j * m) + 3 * t) := by
  intro m hm j
  rw [kst_eq_K m hm, IntegerComplexity.Atlas.Exponential.stabilizes_iff hm]
  refine forall_congr' fun t => ?_
  rw [cx_eq_C, cx_eq_C, Nat.add_comm j t, IntegerComplexity.Atlas.shift]

theorem adm_neg : ∀ D : ℝ, D < 0 → adm D = ∅ := by
  intro D hD
  apply Set.eq_empty_of_forall_notMem
  rintro k ⟨m, hm, hd, -⟩
  linarith [dst_nonneg m hm]

theorem adm_nonempty : ∀ D : ℝ, 0 ≤ D → (adm D).Nonempty := by
  intro D hD
  exact ⟨kst 1, 1, Nat.one_pos, small_values.2.2.2 ▸ hD, rfl⟩

/-! ## D. Main theorem 2: explicit upper bound, real `D ≥ 0`

From PR #34 we use only the integer estimate `upper_integer` (with the budget
`E = ⌈D⌉₊`) and the definition of `envelope`; the passage to the explicit real
bound is our own. -/

/-- Our own estimate of PR #34's `envelope ⌈D⌉₊`. -/
theorem envelope_le (D : ℝ) (hD : 0 ≤ D) :
    (IntegerComplexity.Atlas.Exponential.envelope ⌈D⌉₊ : ℝ) ≤
      4096 * (D + 2) ^ 2 * (2 : ℝ) ^ D := by
  set E := ⌈D⌉₊ with hE
  have hlt : (E : ℝ) < D + 1 := Nat.ceil_lt_add_one hD
  have hE0 : (0 : ℝ) ≤ E := Nat.cast_nonneg E
  -- `envelope E = 2^(E+1) * (576 E (E+2) + 2)`
  have henv : (IntegerComplexity.Atlas.Exponential.envelope E : ℝ) =
      (2 : ℝ) ^ ((E : ℝ) + 1) * (576 * (E : ℝ) * ((E : ℝ) + 2) + 2) := by
    unfold IntegerComplexity.Atlas.Exponential.envelope
      IntegerComplexity.Atlas.Exponential.unitWidth
    push_cast
    rw [show (E : ℝ) + 1 = ((E + 1 : ℕ) : ℝ) by push_cast; ring, Real.rpow_natCast]
    ring
  have hpow : (2 : ℝ) ^ ((E : ℝ) + 1) ≤ 4 * (2 : ℝ) ^ D := by
    have h4 : (4 : ℝ) * (2 : ℝ) ^ D = (2 : ℝ) ^ (D + 2) := by
      rw [Real.rpow_add (by norm_num : (0 : ℝ) < 2)]
      norm_num
      ring
    rw [h4]
    exact Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)
  have hpoly : 576 * (E : ℝ) * ((E : ℝ) + 2) + 2 ≤ 576 * (D + 1) * (D + 3) + 2 := by
    have := mul_le_mul hlt.le (show (E : ℝ) + 2 ≤ D + 3 by linarith) (by positivity)
      (by linarith)
    nlinarith
  have hfin : 4 * (576 * (D + 1) * (D + 3) + 2) ≤ 4096 * (D + 2) ^ 2 := by
    nlinarith [sq_nonneg D]
  rw [henv]
  have h2D : (0 : ℝ) < (2 : ℝ) ^ D := by positivity
  calc (2 : ℝ) ^ ((E : ℝ) + 1) * (576 * (E : ℝ) * ((E : ℝ) + 2) + 2)
      ≤ (4 * (2 : ℝ) ^ D) * (576 * (D + 1) * (D + 3) + 2) :=
        mul_le_mul hpow hpoly (by positivity) (by positivity)
    _ = (4 * (576 * (D + 1) * (D + 3) + 2)) * (2 : ℝ) ^ D := by ring
    _ ≤ 4096 * (D + 2) ^ 2 * (2 : ℝ) ^ D := mul_le_mul_of_nonneg_right hfin h2D.le

theorem upper_all : ∀ D : ℝ, 0 ≤ D → ∀ m : ℕ, 0 < m → dst m ≤ D →
    (kst m : ℝ) ≤ 4096 * (D + 2) ^ 2 * (2 : ℝ) ^ D := by
  intro D hD m hm hd
  -- integer budget `E = ⌈D⌉₊`, exact equivalence `dst m ≤ E ↔ 3^C_* ≤ 3^E m^3`
  have hb := (dst_le_nat_iff hm ⌈D⌉₊).1 (hd.trans (Nat.le_ceil D))
  have hk := IntegerComplexity.Atlas.Exponential.upper_integer hm hb
  rw [kst_eq_K m hm]
  exact (Nat.cast_le.2 hk).trans (envelope_le D hD)

theorem upper_point : ∀ m : ℕ, 0 < m →
    (kst m : ℝ) ≤ 4096 * (dst m + 2) ^ 2 * (2 : ℝ) ^ (dst m) := by
  intro m hm
  exact upper_all (dst m) (dst_nonneg m hm) m hm le_rfl

/-- Boundedness of the admissible indices, from `upper_all` only. -/
theorem adm_bdd : ∀ D : ℝ, BddAbove (adm D) := by
  intro D
  refine ⟨⌊4096 * (max D 0 + 2) ^ 2 * (2 : ℝ) ^ (max D 0)⌋₊, ?_⟩
  rintro k ⟨m, hm, hd, rfl⟩
  exact Nat.le_floor (upper_all (max D 0) (le_max_right D 0) m hm (hd.trans (le_max_left D 0)))

theorem bdd_image (D : ℝ) : BddAbove ((fun k : ℕ => (k : ℝ)) '' adm D) :=
  Nat.mono_cast.map_bddAbove (adm_bdd D)

theorem main_upper : ∀ D : ℝ, 0 ≤ D → kmax D ≤ 4096 * (D + 2) ^ 2 * (2 : ℝ) ^ D := by
  intro D hD
  apply csSup_le ((adm_nonempty D hD).image _)
  rintro _ ⟨k, ⟨m, hm, hd, rfl⟩, rfl⟩
  exact upper_all D hD m hm hd

/-! ## C. Main theorem 1: exponential lower bound, real `D ≥ 9`

From PR #34 we use only `exponential_family` (an integer statement with an
integer budget `3r + 3`); the integer floor `⌊D/3⌋ : ℤ`, the passage to the
real budget and the supremum are handled here. -/

theorem lower_witnesses : ∀ D : ℝ, 9 ≤ D → ∀ X : ℕ, ∃ m : ℕ, X ≤ m ∧ 1 < m ∧ dst m ≤ D ∧
    (3 : ℝ) ^ (⌊D / 3⌋ - 1) ≤ (kst m : ℝ) := by
  intro D hD X
  have hf : (3 : ℤ) ≤ ⌊D / 3⌋ := Int.le_floor.2 (by push_cast; linarith)
  set r : ℕ := (⌊D / 3⌋ - 1).toNat with hr
  have hrz : (r : ℤ) = ⌊D / 3⌋ - 1 := Int.toNat_of_nonneg (by omega)
  have hr2 : 2 ≤ r := by omega
  obtain ⟨N, hX, hN, hK, he⟩ :=
    IntegerComplexity.Atlas.Exponential.exponential_family r X hr2
  have hN0 : 0 < N := by omega
  refine ⟨N, hX, hN, ?_, ?_⟩
  · have hd := (dst_le_nat_iff hN0 (3 * r + 3)).2 he
    refine hd.trans ?_
    have hfl : ((⌊D / 3⌋ : ℤ) : ℝ) ≤ D / 3 := Int.floor_le (D / 3)
    have hrr : ((r : ℕ) : ℝ) = ((⌊D / 3⌋ : ℤ) : ℝ) - 1 := by
      have := congrArg (fun z : ℤ => (z : ℝ)) hrz
      push_cast at this
      exact this
    push_cast
    linarith
  · rw [← hrz, zpow_natCast, kst_eq_K N hN0]
    exact_mod_cast hK

theorem main_lower : ∀ D : ℝ, 9 ≤ D → (3 : ℝ) ^ (⌊D / 3⌋ - 1) ≤ kmax D := by
  intro D hD
  obtain ⟨m, -, hm, hd, hk⟩ := lower_witnesses D hD 0
  exact hk.trans (le_csSup (bdd_image D) ⟨kst m, ⟨m, by omega, hd, rfl⟩, rfl⟩)

theorem main_lower_rpow : ∀ D : ℝ, 9 ≤ D → (3 : ℝ) ^ (D / 3 - 2) ≤ kmax D := by
  intro D hD
  refine le_trans ?_ (main_lower D hD)
  rw [← Real.rpow_intCast]
  apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
  have := Int.lt_floor_add_one (D / 3)
  push_cast
  linarith

/-! ## E. Existence and attainment of the maximum -/

theorem kmax_attained : ∀ D : ℝ, 0 ≤ D → ∃ m : ℕ, 0 < m ∧ dst m ≤ D ∧
    (∀ m' : ℕ, 0 < m' → dst m' ≤ D → kst m' ≤ kst m) ∧ kmax D = (kst m : ℝ) := by
  intro D hD
  obtain ⟨m, hm, hd, hk⟩ := Nat.sSup_mem (adm_nonempty D hD) (adm_bdd D)
  have top : ∀ m' : ℕ, 0 < m' → dst m' ≤ D → kst m' ≤ kst m := by
    intro m' hm' hd'
    rw [hk]
    exact le_csSup (adm_bdd D) ⟨m', hm', hd', rfl⟩
  refine ⟨m, hm, hd, top, ?_⟩
  apply IsGreatest.csSup_eq
  refine ⟨⟨kst m, ⟨m, hm, hd, rfl⟩, rfl⟩, ?_⟩
  rintro _ ⟨k, ⟨m', hm', hd', rfl⟩, rfl⟩
  show ((kst m' : ℕ) : ℝ) ≤ (kst m : ℝ)
  exact_mod_cast top m' hm' hd'

theorem kmax_attained_big : ∀ D : ℝ, 9 ≤ D → ∃ m : ℕ, 1 < m ∧ dst m ≤ D ∧
    (∀ m' : ℕ, 0 < m' → dst m' ≤ D → kst m' ≤ kst m) ∧ kmax D = (kst m : ℝ) := by
  intro D hD
  obtain ⟨m, hm, hd, top, he⟩ := kmax_attained D (by linarith)
  refine ⟨m, ?_, hd, top, he⟩
  by_contra h1
  have hm1 : m = 1 := by omega
  obtain ⟨w, -, hw, hwd, hwk⟩ := lower_witnesses D hD 0
  have hf : (3 : ℤ) ≤ ⌊D / 3⌋ := Int.le_floor.2 (by push_cast; linarith)
  have hgt : (1 : ℝ) < (3 : ℝ) ^ (⌊D / 3⌋ - 1) := one_lt_zpow₀ (by norm_num) (by omega)
  have hle : kst w ≤ kst 1 := hm1 ▸ top w (by omega) hwd
  rw [small_values.2.2.1] at hle
  have : (kst w : ℝ) ≤ 1 := by exact_mod_cast hle
  linarith

/-! ## F. Arbitrary number of seeds (Theorem R in budget form) -/

theorem seeds : ∀ (r : ℕ) (hr : 2 ≤ r) (n : ℕ), 0 < n → ∀ q : Fin r → ℕ, (∀ i, 0 < q i) →
    ∃ a b k₀ : ℕ, 1 < a ∧ 0 < b ∧ ∀ k : ℕ, k₀ ≤ k →
      n * ∏ i, q i ≤ kst (3 ^ k * a + b) ∧
      dst (3 ^ k * a + b) ≤ (q ⟨0, by omega⟩ : ℝ) + ∑ i, (q i : ℝ) + n + 1 := by
  intro r hr n hn q hq
  obtain ⟨s, rfl⟩ : ∃ s, r = s + 1 := ⟨r - 1, by omega⟩
  have hs : 1 ≤ s := by omega
  let qs : List ℕ := List.ofFn (fun i : Fin s => q i.succ)
  have hqs : qs ≠ [] := by
    intro h
    have := congrArg List.length h
    simp only [qs, List.length_ofFn, List.length_nil] at this
    omega
  have hpos : ∀ i ∈ qs, 0 < i := by
    intro i hi
    obtain ⟨j, rfl⟩ := List.mem_ofFn.1 hi
    exact hq _
  obtain ⟨a, b, k₀, ha, hb, h⟩ :=
    IntegerComplexity.Atlas.Exponential.real_R hn (hq 0) qs hqs hpos
  have hprod : ∏ i, q i = q 0 * qs.prod := by
    rw [Fin.prod_univ_succ, List.prod_ofFn]
  have hsum : ∑ i, (q i : ℝ) = (q 0 : ℝ) + (qs.sum : ℝ) := by
    rw [Fin.sum_univ_succ, List.sum_ofFn]
    push_cast
    rfl
  have h0 : (⟨0, by omega⟩ : Fin (s + 1)) = 0 := rfl
  refine ⟨a, b, k₀, ha, hb, fun k hk => ?_⟩
  obtain ⟨h1, h2⟩ := h k hk
  have hpos' : 0 < 3 ^ k * a + b := by omega
  refine ⟨?_, ?_⟩
  · rw [kst_eq_K _ hpos', hprod, ← Nat.mul_assoc]
    exact h1
  · rw [dst_eq _ hpos', h0, hsum]
    refine h2.trans (le_of_eq ?_)
    ring

end AtlasAudit
