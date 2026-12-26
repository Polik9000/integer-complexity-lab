import IntegerComplexity.Atlas.Separation

/-! Separation lemmas with logarithmic thresholds.

`sep_add` and `sep_mul` need `k` to exceed thresholds that are linear (or worse)
in the offset `b` and the coefficient `a`. Here the defect enters through an
abstract bound `C n ≤ 3*q + D` with `3^q ≤ n`, so the weight budget depends on
`D` alone, and the offsets enter only through their ternary length `len3`. -/
namespace IntegerComplexity.Atlas
variable {x y k a b q d f D M : Nat}

/-- Number of ternary digits; `len3 0 = 0`. -/
def len3 (n : Nat) : Nat := if n = 0 then 0 else len3 (n/3) + 1
termination_by n
decreasing_by omega

@[simp] theorem len3_zero : len3 0 = 0 := by rw [len3]; decide

theorem len3_pos {n : Nat} (hn : 0 < n) : len3 n = len3 (n/3) + 1 := by
  rw [len3, ite_eq_right (show n ≠ 0 by omega)]

theorem lt_len3 (n : Nat) : n < 3^(len3 n) := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases hn : n = 0
    · subst n; simp
    rw [len3_pos (by omega), Nat.pow_succ]
    have := ih (n/3) (by omega)
    omega

/-- The defining property: `len3 n` is the least `m` with `n < 3^m`. -/
theorem len3_le_iff {n m : Nat} : len3 n ≤ m ↔ n < 3^m := by
  constructor
  · intro h
    exact Nat.lt_of_lt_of_le (lt_len3 n) (pm h)
  · intro h
    induction m generalizing n with
    | zero => rw [show n = 0 by simp at h; omega, len3_zero]; exact Nat.le_refl 0
    | succ m ih =>
      by_cases hn : n = 0
      · subst n; simp
      rw [len3_pos (by omega)]
      rw [Nat.pow_succ] at h
      have := ih (n := n/3) (by omega)
      omega

theorem len3_lower {n : Nat} (hn : 0 < n) : 3^(len3 n - 1) ≤ n := by
  apply Nat.le_of_not_gt
  intro h
  have := len3_le_iff.mpr h
  have hz : len3 n = 0 := by omega
  have := lt_len3 n
  rw [hz] at this
  omega

theorem len3_mono {m n : Nat} (h : m ≤ n) : len3 m ≤ len3 n :=
  len3_le_iff.mpr (Nat.lt_of_le_of_lt h (lt_len3 n))

theorem len3_add (x y : Nat) : len3 (x+y) ≤ max (len3 x) (len3 y) + 1 := by
  apply len3_le_iff.mpr
  have hx := Nat.lt_of_lt_of_le (lt_len3 x) (pm (Nat.le_max_left (len3 x) (len3 y)))
  have hy := Nat.lt_of_lt_of_le (lt_len3 y) (pm (Nat.le_max_right (len3 x) (len3 y)))
  rw [Nat.pow_succ]
  omega

theorem len3_mul (x y : Nat) : len3 (x*y) ≤ len3 x + len3 y := by
  apply len3_le_iff.mpr
  rw [Nat.pow_add]
  exact Nat.lt_of_le_of_lt (Nat.mul_le_mul_left x (Nat.le_of_lt (lt_len3 y)))
    (Nat.mul_lt_mul_of_pos_right (lt_len3 x) (pp _))

/-- `sep_add` with the defect bound abstracted: the threshold depends on `D` only. -/
theorem sep_add_log (hk : (3^D)^13 + 1 ≤ k)
    (hq : 3^q ≤ 3^k*a+b) (hD : C (3^k*a+b) ≤ 3*q+D)
    (hx : 0 < x) (hxy : x ≤ y) (he : x+y = 3^k*a+b)
    (hc : C (x+y) = C x + C y) : x ≤ b := by
  by_cases ha : a = 0
  · subst a; omega
  have hl := aff_le (Nat.pos_of_ne_zero ha) k b
  have h9 := pm (show 2 ≤ k by have := Nat.pow_pos (n := 13) (pp D); omega)
  change 9 ≤ _ at h9
  have hb := sum_budget hx hxy (by omega) (defect (n := y) (by omega)).1
  rw [← hc, he] at hb
  have := hb.limit hq hD
  apply Nat.le_of_not_gt
  intro h
  have := borrow he h
  have := sw (x-b-1)
  omega

/-- `sep_weight` with the cut after `len3 b` digits instead of `b` digits. -/
theorem sep_weight_log (hm : 0 < M) (hk : 2*(M+len3 b)+len3 a ≤ k)
    (hle : d ≤ f) (he : d*f = 3^k*a+b) (hw : s d*s f ≤ M) :
    d ∣ b ∧ d ∣ 3^k*a := by
  have hb3 := lt_len3 b
  have hbk : b < 3^k := Nat.lt_of_lt_of_le hb3 (pm (by omega))
  have hsize : d ≤ 3^(k-(M+len3 b)) := by
    have hh := Nat.mul_le_mul_left d hle
    rw [he] at hh
    have ha : 3^k*(a+1) ≤ 3^k*3^(len3 a) := Nat.mul_le_mul_left _ (lt_len3 a)
    rw [Nat.mul_add_one, ← Nat.pow_add] at ha
    have ht := pm (show k+len3 a ≤ k-(M+len3 b)+(k-(M+len3 b)) by omega)
    rw [Nat.pow_add 3 (k-(M+len3 b))] at ht
    apply (Nat.pow_le_pow_iff_left (by decide : 2 ≠ 0)).mp
    rw [Nat.pow_two, Nat.pow_two]
    omega
  let l := d*(f%3^(len3 b))
  let r := d*(f/3^(len3 b))
  have eq : l+3^(len3 b)*r = 3^k*a+b := by
    unfold l r
    rw [Nat.mul_left_comm (3^(len3 b)), ← Nat.mul_add, Nat.mod_add_div, he]
  have hl : l ≤ 3^(k-M) := by
    have ht := Nat.mul_le_mul hsize (Nat.le_of_lt (Nat.mod_lt f (pp (len3 b))))
    rw [← Nat.pow_add, show k-(M+len3 b)+len3 b = k-M by omega] at ht
    exact ht
  have hr : s (3^(len3 b)*r) ≤ M := by
    rw [sp]
    have := split f (len3 b)
    exact Nat.le_trans (sm d _) (Nat.le_trans (Nat.mul_le_mul_left _ (by omega : s (f/3^(len3 b)) ≤ s f)) hw)
  have hu : l ≤ b := by
    apply Nat.le_of_not_gt
    intro h
    have := borrow eq h
    have := sl (show l-b-1 < 3^(k-M) by omega)
    omega
  have hlb : l = b := by
    have hv := congrArg (fun n => n % 3^(len3 b)) eq
    have hd := Nat.dvd_mul_right_of_dvd (Nat.pow_dvd_pow 3 (show len3 b ≤ k by omega)) a
    obtain ⟨z,hz⟩ := hd
    rw [hz, Nat.add_mul_mod_self_left, Nat.mul_add_mod, Nat.mod_eq_of_lt (Nat.lt_of_le_of_lt hu hb3),
      Nat.mod_eq_of_lt hb3] at hv
    exact hv
  have hd : d ∣ b := ⟨_,hlb.symm⟩
  exact ⟨hd,(Nat.dvd_add_iff_left hd).mpr (he ▸ Nat.dvd_mul_right d f)⟩

/-- `sep_mul` with the defect bound abstracted and a logarithmic threshold. -/
theorem sep_mul_log (hk : 2*((3^D)^13+len3 b)+len3 a ≤ k)
    (hd : 0 < d) (hle : d ≤ f) (he : d*f = 3^k*a+b)
    (hq : 3^q ≤ 3^k*a+b) (hc : star d + star f ≤ 3*q+D) :
    d ∣ b ∧ d ∣ 3^k*a := by
  have h := (weight_star hd).mul (weight_star (n := f) (by omega))
  rw [he] at h
  exact sep_weight_log (Nat.pow_pos (pp D)) hk hle he (h.limit hq hc)

end IntegerComplexity.Atlas
