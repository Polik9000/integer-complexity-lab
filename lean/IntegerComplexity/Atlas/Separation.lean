import IntegerComplexity.Atlas.Defect

namespace IntegerComplexity.Atlas
variable {x y k a b c d f D M : Nat}

theorem aff_pos (ha : 0 < a) (k b : Nat) : 0 < 3^k*a+b := by have := pos ha k; omega
theorem aff_le (ha : 0 < a) (k b : Nat) : 3^k ≤ 3^k*a+b := by
  have := Nat.le_mul_of_pos_right (3^k) ha
  omega

theorem aff_cost (ha : 0 < a) (k b : Nat) : C (3^k*a+b) ≤ 3*k+(C a+b) := by
  have := scale ha k
  by_cases hb : b = 0
  · rw [hb, Nat.add_zero]; omega
  have := ca (pos ha k) (show 0 < b by omega)
  have := cu (n := b) (by omega)
  omega

theorem sep_add (ha : 0 < a) (hk : (3^(C a+b))^13 + 4 ≤ k)
    (hx : 0 < x) (hxy : x ≤ y) (he : x+y = 3^k*a+b)
    (hc : C (x+y) = C x + C y) : x ≤ b := by
  have hl := aff_le ha k b
  have := grow k
  have hb := sum_budget hx hxy (by omega) (defect (n := y) (by omega)).1
  rw [← hc, he] at hb
  have := hb.limit hl (aff_cost ha k b)
  apply Nat.le_of_not_gt
  intro h
  have := borrow he h
  have := sw (x-b-1)
  omega

/-- Cut f after b digits. The high part has bounded weight after multiplication
by d. A nonzero borrow from the high cluster would violate that bound. -/
theorem sep_weight (hm : 0 < M) (hk : 2*(M+b)+a+b ≤ k)
    (hle : d ≤ f) (he : d*f = 3^k*a+b) (hw : s d*s f ≤ M) :
    d ∣ b ∧ d ∣ 3^k*a := by
  have hsize : d ≤ 3^(k-(M+b)) := by
    have hh := Nat.mul_le_mul_left d hle
    rw [he] at hh
    have hb := Nat.le_mul_of_pos_left b (pp k)
    have hu := Nat.mul_le_mul_left (3^k) (Nat.le_of_lt (grow (a+b)))
    rw [Nat.mul_add, ← Nat.pow_add] at hu
    have ht := pm (show k+(a+b) ≤ k-(M+b)+(k-(M+b)) by omega)
    rw [Nat.pow_add 3 (k-(M+b))] at ht
    apply (Nat.pow_le_pow_iff_left (by decide : 2 ≠ 0)).mp
    rw [Nat.pow_two, Nat.pow_two]
    omega
  let l := d*(f%3^b)
  let r := d*(f/3^b)
  have eq : l+3^b*r = 3^k*a+b := by
    unfold l r
    rw [Nat.mul_left_comm (3^b), ← Nat.mul_add, Nat.mod_add_div, he]
  have hl : l ≤ 3^(k-M) := by
    have ht := Nat.mul_le_mul hsize (Nat.le_of_lt (Nat.mod_lt f (pp b)))
    rw [← Nat.pow_add, show k-(M+b)+b = k-M by omega] at ht
    exact ht
  have hr : s (3^b*r) ≤ M := by
    rw [sp]
    have := split f b
    exact Nat.le_trans (sm d _) (Nat.le_trans (Nat.mul_le_mul_left _ (by omega : s (f/3^b) ≤ s f)) hw)
  have hu : l ≤ b := by
    apply Nat.le_of_not_gt
    intro h
    have := borrow eq h
    have := sl (show l-b-1 < 3^(k-M) by omega)
    omega
  have hlb : l = b := by
    have hv := congrArg (fun n => n % 3^b) eq
    have hd := Nat.dvd_mul_right_of_dvd (Nat.pow_dvd_pow 3 (show b ≤ k by omega)) a
    obtain ⟨z,hz⟩ := hd
    rw [hz, Nat.add_mul_mod_self_left, Nat.mul_add_mod, Nat.mod_eq_of_lt (Nat.lt_of_le_of_lt hu (grow b)),
      Nat.mod_eq_of_lt (grow b)] at hv
    exact hv
  have hd : d ∣ b := ⟨_,hlb.symm⟩
  exact ⟨hd,(Nat.dvd_add_iff_left hd).mpr (he ▸ Nat.dvd_mul_right d f)⟩

theorem sep_mul (ha : 0 < a) (hk : 2*((3^D)^13+b)+a+b ≤ k)
    (hd : 0 < d) (hle : d ≤ f) (he : d*f = 3^k*a+b) (hc : star d + star f ≤ 3*k+D) :
    d ∣ b ∧ d ∣ 3^k*a := by
  have h := (weight_star hd).mul (weight_star (n := f) (by omega))
  rw [he] at h
  exact sep_weight (Nat.pow_pos (pp D)) hk hle he (h.limit (aff_le ha k b) hc)


theorem cancel3 (hd : ¬3 ∣ d) (he : d ∣ 3^k*a) : d ∣ a := by
  induction k with
  | zero => simpa using he
  | succ k ih =>
    rw [Nat.pow_succ',Nat.mul_assoc] at he
    obtain ⟨t,ht⟩ := he
    have hh : 3 ∣ d*t := ⟨_,ht.symm⟩
    obtain ⟨u,rfl⟩ := (three_mul hh).resolve_left hd
    rw [Nat.mul_left_comm d] at ht
    exact ih ⟨u,Nat.mul_left_cancel (by decide : 0 < 3) ht⟩

theorem strip (hd : 0 < d) : ∃ r u, 0 < u ∧ ¬3 ∣ u ∧ d = 3^r*u := by
  induction d using Nat.strongRecOn with
  | ind d ih =>
    by_cases h : 3 ∣ d
    · obtain ⟨v,rfl⟩ := h
      obtain ⟨r,u,hp,hu,e⟩ := ih v (by omega) (by omega)
      exact ⟨r+1,u,hp,hu,by rw [e,Nat.pow_succ',Nat.mul_assoc]⟩
    · exact ⟨0,d,hd,h,by simp⟩

/-- All eventual assertions below refer only to ordinary natural exponents. -/
def Ev (P : Nat → Prop) := ∃ k₀, ∀ k, k₀ ≤ k → P k

theorem Ev.finite {P : Nat → Nat → Prop} (n : Nat) (h : ∀ i, i ≤ n → Ev (P i)) :
    Ev (fun k => ∀ i, i ≤ n → P i k) := by
  induction n with
  | zero =>
    obtain ⟨r,hr⟩ := h 0 (by omega)
    exact ⟨r,fun k hk i hi => by rw [show i = 0 by omega]; exact hr k hk⟩
  | succ n ih =>
    obtain ⟨r,hr⟩ := ih (fun i hi => h i (by omega))
    obtain ⟨t,ht⟩ := h (n+1) (by omega)
    refine ⟨r+t,fun k hk i hi => ?_⟩
    by_cases e : i = n+1
    · rw [e]; exact ht k (by omega)
    exact hr k (by omega) i (by omega)

theorem Ev.bound {P : Nat → Nat → Prop} (n : Nat) (h : ∀ i, i ≤ n → Ev (P i)) :
    ∃ r, ∀ i, i ≤ n → ∀ k, r ≤ k → P i k := by
  obtain ⟨r,hr⟩ := Ev.finite n h
  exact ⟨r,fun i hi k hk => hr k hk i hi⟩

end IntegerComplexity.Atlas
