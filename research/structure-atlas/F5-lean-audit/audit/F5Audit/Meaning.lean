import F5Audit.Target
import IntegerComplexity.Atlas.Results

/-!
# F5 audit: the independent target follows from the audited theorems

Only the *statements* of the audited declarations are used:
`complexity_iff`, `Expr.eval_pos`, `fixed_family`, `characterization`, `actual`,
`necessary`. Their proofs are whatever the kernel accepted.
-/

namespace F5Audit
open IntegerComplexity IntegerComplexity.Atlas

/-! ## Translation between the two syntaxes -/

def Fm.toExpr : Fm → Expr
  | .unit => .one
  | .sum f g => .add f.toExpr g.toExpr
  | .prod f g => .mul f.toExpr g.toExpr

def ofExpr : Expr → Fm
  | .one => .unit
  | .add a b => .sum (ofExpr a) (ofExpr b)
  | .mul a b => .prod (ofExpr a) (ofExpr b)

theorem toExpr_eval (f : Fm) : f.toExpr.eval = f.val := by
  induction f with
  | unit => rfl
  | sum f g ihf ihg => simp only [Fm.toExpr, Expr.eval, Fm.val, ihf, ihg]
  | prod f g ihf ihg => simp only [Fm.toExpr, Expr.eval, Fm.val, ihf, ihg]

theorem toExpr_ones (f : Fm) : f.toExpr.ones = f.size := by
  induction f with
  | unit => rfl
  | sum f g ihf ihg => simp only [Fm.toExpr, Expr.ones, Fm.size, ihf, ihg]
  | prod f g ihf ihg => simp only [Fm.toExpr, Expr.ones, Fm.size, ihf, ihg]

theorem ofExpr_val (e : Expr) : (ofExpr e).val = e.eval := by
  induction e with
  | one => rfl
  | add a b iha ihb => simp only [ofExpr, Fm.val, Expr.eval, iha, ihb]
  | mul a b iha ihb => simp only [ofExpr, Fm.val, Expr.eval, iha, ihb]

theorem ofExpr_size (e : Expr) : (ofExpr e).size = e.ones := by
  induction e with
  | one => rfl
  | add a b iha ihb => simp only [ofExpr, Fm.size, Expr.ones, iha, ihb]
  | mul a b iha ihb => simp only [ofExpr, Fm.size, Expr.ones, iha, ihb]

theorem val_pos (f : Fm) : 0 < f.val := by
  rw [← toExpr_eval]; exact f.toExpr.eval_pos

/-! ## The audited `C` is exactly the independent minimum -/

theorem isCx_iff_hasComplexity (n c : Nat) : IsCx n c ↔ HasComplexity n c := by
  constructor
  · rintro ⟨⟨f, hv, hs⟩, hmin⟩
    refine ⟨⟨f.toExpr, by rw [toExpr_eval, hv], by rw [toExpr_ones, hs]; exact Nat.le_refl _⟩, ?_⟩
    intro e he
    have := hmin (ofExpr e) (by rw [ofExpr_val, he])
    rwa [ofExpr_size] at this
  · rintro ⟨⟨e, he, hle⟩, hlow⟩
    refine ⟨⟨ofExpr e, by rw [ofExpr_val, he], ?_⟩, ?_⟩
    · rw [ofExpr_size]; exact Nat.le_antisymm hle (hlow e he)
    · intro f hf
      have := hlow f.toExpr (by rw [toExpr_eval, hf])
      rwa [toExpr_ones] at this

theorem isCx_iff (hn : 0 < n) : IsCx n c ↔ C n = c := by
  rw [isCx_iff_hasComplexity]; exact complexity_iff hn

theorem isCx_C (hn : 0 < n) : IsCx n (C n) := (isCx_iff hn).mpr rfl

theorem not_isCx_zero (c : Nat) : ¬ IsCx 0 c := by
  rintro ⟨⟨f, hv, _⟩, _⟩
  have := val_pos f
  omega

theorem targetCx : TargetCx :=
  ⟨fun _ hn => ⟨_, isCx_C hn, fun _ h => ((isCx_iff hn).mp h).symm⟩, not_isCx_zero⟩

/-! ## Theorem E in the independent formulation -/

theorem pos3 (hn : 0 < n) (i : Nat) : 0 < 3 ^ i * n :=
  Nat.mul_pos (Nat.pow_pos (by decide)) hn

/-- Pass from an integer sequence to the audited `Nat → Nat` encoding. -/
theorem toNat_support {d : Nat → Int} (hd : ∃ H : Nat, ∀ j : Nat, H < j → d j = 0) :
    FiniteSupport (fun j => (d j).toNat) := by
  obtain ⟨H, hH⟩ := hd
  exact ⟨H, fun j hj => by simp [hH j hj]⟩

theorem drop_eq {d : Nat → Int} {j c c' : Nat} (hnn : 0 ≤ d j)
    (h : c + 3 = c' + (d j).toNat) : (c : Int) + 3 - (c' : Int) = d j := by
  have h1 : ((d j).toNat : Int) = d j := Int.toNat_of_nonneg hnn
  have h2 : ((c + 3 : Nat) : Int) = ((c' + (d j).toNat : Nat) : Int) := congrArg _ h
  push_cast at h2
  omega

theorem targetSuff : TargetSuff := by
  intro d hnn hd
  obtain ⟨a, b, k₀, ha, hb, hk, hu, h⟩ := fixed_family (fun j => (d j).toNat) (toNat_support hd)
  refine ⟨a, b, k₀, ha, hb, hk, hu, fun k hle j hj c c' hc hc' => ?_⟩
  have hn : 0 < a * 3 ^ k + b := by omega
  rw [isCx_iff (pos3 hn _)] at hc hc'
  subst hc hc'
  exact drop_eq (hnn j hj) (h k hle j hj)

theorem targetNec : TargetNec := by
  intro n hn c hc
  have hcC : ∀ j, c j = C (3 ^ j * n) := fun j => ((isCx_iff (pos3 hn j)).mp (hc j)).symm
  have hr := actual hn
  have key : ∀ j, 1 ≤ j → (c (j - 1) : Int) + 3 - (c j : Int) = (drops n j : Int) := by
    intro j hj
    obtain ⟨i, rfl⟩ : ∃ i, j = i + 1 := ⟨j - 1, by omega⟩
    have e := hr.2 i
    rw [hcC, hcC, show i + 1 - 1 = i by omega]
    have e' : ((C (3 ^ i * n) + 3 : Nat) : Int) = ((C (3 ^ (i + 1) * n) + drops n (i + 1) : Nat) : Int) :=
      congrArg _ e
    push_cast at e'
    omega
  refine ⟨fun j hj => by rw [key j hj]; exact Int.natCast_nonneg _, ?_⟩
  obtain ⟨H, hH⟩ := necessary hr
  refine ⟨H, fun j hj => ?_⟩
  rw [key j (by omega), hH j hj]
  rfl

theorem targetInf : TargetInf := by
  intro d hnn hd N
  obtain ⟨n, hN, hu, hr⟩ := (characterization (fun j => (d j).toNat)).mp (toNat_support hd) N
  refine ⟨n, hN, hu, fun j hj c c' hc hc' => ?_⟩
  rw [isCx_iff (pos3 hr.1 _)] at hc hc'
  subst hc hc'
  obtain ⟨i, rfl⟩ : ∃ i, j = i + 1 := ⟨j - 1, by omega⟩
  rw [show i + 1 - 1 = i by omega]
  exact drop_eq (hnn _ hj) (hr.2 i)

/-- **Main audit theorem.** The type is the constant `TargetE` from a module
that imports only `Init`. -/
theorem audit_E : TargetE := ⟨targetCx, targetSuff, targetNec, targetInf⟩

end F5Audit
