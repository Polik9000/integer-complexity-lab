import AtlasAudit.Spec
import AtlasReal

/-!
# Bridge between the independent definitions and those of PR #34

`AtlasAudit/Spec.lean` defines `Tm`, `cx`, `Lj`, `cstar`, `kst`, `dst`, `adm`
and `kmax` from Mathlib alone. This file proves that they coincide with the
definitions of PR #34:

* `Tm` ↔ `IntegerComplexity.Expr` (both directions, value and number of ones
  preserved);
* `cx = IntegerComplexity.Atlas.C` (for every `n`, including the junk value at 0);
* `Lj m j = IntegerComplexity.Atlas.L m j` (for `m > 0`; PR #34 uses truncated
  subtraction in `ℕ`, which is harmless because `3j ≤ C(3^j m)`);
* `cstar = IntegerComplexity.Atlas.star`, `kst = IntegerComplexity.Atlas.K`,
  `dst = IntegerComplexity.Atlas.Exponential.stableDefect` (for `m > 0`);
* `kmax = IntegerComplexity.Atlas.Exponential.Kmax` (for every real `D`).

Only these equalities refer to the PR #34 constants `C`, `star`, `K`,
`stableDefect`, `Kmax`; `AtlasAudit/Main.lean` uses them to transport the
arithmetic results of PR #34 and proves all statements about `kmax` itself.
-/

namespace AtlasAudit

namespace Tm

/-- Translation into the syntax of PR #34. -/
def toExpr : Tm → IntegerComplexity.Expr
  | one => .one
  | plus a b => .add a.toExpr b.toExpr
  | times a b => .mul a.toExpr b.toExpr

/-- Translation from the syntax of PR #34. -/
def ofExpr : IntegerComplexity.Expr → Tm
  | .one => one
  | .add a b => plus (ofExpr a) (ofExpr b)
  | .mul a b => times (ofExpr a) (ofExpr b)

theorem toExpr_eval (e : Tm) : e.toExpr.eval = e.val := by
  induction e with
  | one => rfl
  | plus a b iha ihb => simp only [toExpr, IntegerComplexity.Expr.eval, val, iha, ihb]
  | times a b iha ihb => simp only [toExpr, IntegerComplexity.Expr.eval, val, iha, ihb]

theorem toExpr_ones (e : Tm) : e.toExpr.ones = e.ones := by
  induction e with
  | one => rfl
  | plus a b iha ihb => simp only [toExpr, IntegerComplexity.Expr.ones, ones, iha, ihb]
  | times a b iha ihb => simp only [toExpr, IntegerComplexity.Expr.ones, ones, iha, ihb]

theorem ofExpr_val (e : IntegerComplexity.Expr) : (ofExpr e).val = e.eval := by
  induction e with
  | one => rfl
  | add a b iha ihb => simp only [ofExpr, IntegerComplexity.Expr.eval, val, iha, ihb]
  | mul a b iha ihb => simp only [ofExpr, IntegerComplexity.Expr.eval, val, iha, ihb]

theorem ofExpr_ones (e : IntegerComplexity.Expr) : (ofExpr e).ones = e.ones := by
  induction e with
  | one => rfl
  | add a b iha ihb => simp only [ofExpr, IntegerComplexity.Expr.ones, ones, iha, ihb]
  | mul a b iha ihb => simp only [ofExpr, IntegerComplexity.Expr.ones, ones, iha, ihb]

/-- Every expression has a positive value (so `cx 0` is the junk value `sInf ∅`). -/
theorem val_pos (e : Tm) : 0 < e.val := by
  induction e with
  | one => exact Nat.one_pos
  | plus a b iha _ => simp only [val]; omega
  | times a b iha ihb => simp only [val]; exact Nat.mul_pos iha ihb

end Tm

/-! ## `cx = C` -/

theorem cx_zero : cx 0 = 0 := by
  have h : {k : ℕ | ∃ e : Tm, e.val = 0 ∧ e.ones = k} = ∅ := by
    ext k
    simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false, not_exists, not_and]
    intro e he
    exact absurd he (Nat.pos_iff_ne_zero.mp e.val_pos)
  unfold cx
  rw [h, Nat.sInf_empty]

theorem C_zero : IntegerComplexity.Atlas.C 0 = 0 := by
  unfold IntegerComplexity.Atlas.C
  simp

theorem cx_eq_C : ∀ n : ℕ, cx n = IntegerComplexity.Atlas.C n := by
  intro n
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · rw [cx_zero, C_zero]
  · obtain ⟨⟨e, he, hc⟩, hmin⟩ := IntegerComplexity.Atlas.expression_min hn
    apply IsLeast.csInf_eq
    refine ⟨⟨Tm.ofExpr e, by rw [Tm.ofExpr_val, he], by rw [Tm.ofExpr_ones, hc]⟩, ?_⟩
    rintro k ⟨t, ht, rfl⟩
    rw [← Tm.toExpr_ones]
    exact hmin t.toExpr (by rw [Tm.toExpr_eval, ht])

/-! ## `Lj`, `cstar`, `kst`, `dst` -/

theorem Lj_eq_L {m : ℕ} (hm : 0 < m) (j : ℕ) :
    Lj m j = (IntegerComplexity.Atlas.L m j : ℤ) := by
  unfold Lj
  rw [cx_eq_C, IntegerComplexity.Atlas.price hm j]
  push_cast
  ring

theorem cstar_eq_star : ∀ m : ℕ, 0 < m → cstar m = (IntegerComplexity.Atlas.star m : ℤ) := by
  intro m hm
  unfold cstar
  apply le_antisymm
  · have hb : BddBelow (Set.range (Lj m)) := by
      refine ⟨(IntegerComplexity.Atlas.star m : ℤ), ?_⟩
      rintro _ ⟨j, rfl⟩
      rw [Lj_eq_L hm]
      exact_mod_cast IntegerComplexity.Atlas.star_le m j
    refine (ciInf_le hb (IntegerComplexity.Atlas.K m)).trans (le_of_eq ?_)
    rw [Lj_eq_L hm, IntegerComplexity.Atlas.attains]
  · apply le_ciInf
    intro j
    rw [Lj_eq_L hm]
    exact_mod_cast IntegerComplexity.Atlas.star_le m j

theorem kst_eq_K : ∀ m : ℕ, 0 < m → kst m = IntegerComplexity.Atlas.K m := by
  intro m hm
  unfold kst
  apply IsLeast.csInf_eq
  refine ⟨?_, ?_⟩
  · show Lj m _ = cstar m
    rw [Lj_eq_L hm, cstar_eq_star m hm, IntegerComplexity.Atlas.attains]
  · intro j (hj : Lj m j = cstar m)
    rw [Lj_eq_L hm, cstar_eq_star m hm] at hj
    exact IntegerComplexity.Atlas.first (by exact_mod_cast hj)

theorem dst_eq : ∀ m : ℕ, 0 < m →
    dst m = IntegerComplexity.Atlas.Exponential.stableDefect m := by
  intro m hm
  unfold dst IntegerComplexity.Atlas.Exponential.stableDefect
  rw [cstar_eq_star m hm]
  push_cast
  rfl

/-! ## `kmax = Kmax` -/

theorem image_adm_eq_indices (D : ℝ) :
    (fun k : ℕ => (k : ℝ)) '' adm D = IntegerComplexity.Atlas.Exponential.indices D := by
  ext z
  constructor
  · rintro ⟨k, ⟨m, hm, hd, rfl⟩, rfl⟩
    exact ⟨m, hm, by rwa [← dst_eq m hm], by rw [kst_eq_K m hm]⟩
  · rintro ⟨m, hm, hd, rfl⟩
    exact ⟨kst m, ⟨m, hm, by rwa [dst_eq m hm], rfl⟩, by rw [kst_eq_K m hm]⟩

theorem kmax_eq : ∀ D : ℝ, kmax D = IntegerComplexity.Atlas.Exponential.Kmax D := by
  intro D
  unfold kmax IntegerComplexity.Atlas.Exponential.Kmax
  rw [image_adm_eq_indices]

end AtlasAudit
