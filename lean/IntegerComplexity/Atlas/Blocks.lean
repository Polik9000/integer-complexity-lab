import IntegerComplexity.Atlas.Plan

namespace IntegerComplexity.Atlas
variable {a b k z q t y r u v w i j h g m S B e R T A : Nat}

theorem Uadd (h q : Nat) : U (h+q) = 3^h*U q + U h := by
  induction h with
  | zero => simp [U]
  | succ h ih =>
    rw [Nat.succ_add,U,ih,Nat.pow_succ',U,Nat.mul_add,← Nat.mul_assoc]
    omega

theorem Uval (h : Nat) : 2*U h + 1 = 3^h := by
  induction h with
  | zero => rfl
  | succ h ih => rw [U,Nat.pow_succ]; omega

theorem Uplus (hq : 0 < q) : U q+1 < 3^q ∧ s (U q+1) = q+1 ∧ ¬3 ∣ U q+1 := by
  cases q with
  | zero => omega
  | succ q =>
    have := Uval (q+1)
    rw [U] at this ⊢
    rw [Nat.add_assoc,low _ _ (by decide),Uweight]
    omega

def block (q v : Nat) := 3^q*v+(U q+1)

theorem block_info (hq : 0 < q) (v : Nat) :
    s (block q v) = s v+(q+1) ∧ ¬3 ∣ block q v ∧ 0 < block q v := by
  unfold block
  obtain ⟨hl,hs,hu⟩ := Uplus hq
  rw [blocks _ hl,hs]
  exact ⟨rfl,prime_shift hq hu v,by omega⟩

def adjust (e : Nat) := 3^e-1
def residue (h q e : Nat) := 3^h*(3^q*adjust e)+U h

theorem correction (he : e ≤ 2) :
    13+adjust e < 3^3 ∧ s (13+adjust e) = 3 ∧ s (adjust e) = 2*e := by
  have ha := full e
  have h13 : s 13 = 3 := by
    exact (low 4 1 (by decide)).trans (by rw [show s 4 = 2 from (low 1 1 (by decide)).trans (by rw [s1])])
  have h15 : s 15 = 3 := (triple 5).trans ((low 1 2 (by decide)).trans (by rw [s1]))
  have h21 : s 21 = 3 := (triple 7).trans ((low 2 1 (by decide)).trans (by rw [s2]))
  refine ⟨?_,?_,ha⟩ <;> (rcases (by omega : e = 0 ∨ e = 1 ∨ e = 2) with rfl | rfl | rfl)
  all_goals first | decide | exact h13 | exact h15 | exact h21

theorem residue_info (hh : 0 < h) (_hq : 0 < q) (he : e ≤ 2) :
    residue h q e < 3^(h+(q+3)) ∧ s (residue h q e) = h+2*e ∧ ¬3 ∣ residue h q e := by
  have h1 := Uval h
  have h2 := (correction he).1
  have h3 := Nat.mul_le_mul_left (3^q) (show adjust e+1 ≤ 3^3 by omega)
  rw [Nat.mul_succ,← Nat.pow_add] at h3
  have h4 := Nat.mul_le_mul_left (3^h) (show 3^q*adjust e+1 ≤ 3^(q+3) by have := pp q; omega)
  rw [Nat.mul_succ,← Nat.pow_add] at h4
  have hu : ¬3 ∣ U h := by cases h with
    | zero => omega
    | succ i => exact Uunit i
  unfold residue
  rw [blocks _ (by omega : U h < 3^h),sp,(correction he).2.2,Uweight]
  exact ⟨by omega,by omega,prime_shift hh hu _⟩

def inside (q e v : Nat) := block q (3^3*v+(13+adjust e))

theorem carry (h q e v : Nat) :
    block (h+(q+3)) v + residue h q e = 3^h*inside q e v := by
  unfold inside block residue
  rw [Uadd h,Uadd q,Nat.pow_add 3 h,Nat.pow_add 3 q]
  have hu : U 3 = 13 := rfl
  rw [hu]
  have := Uval h
  grind

theorem inside_s (hq : 0 < q) (he : e ≤ 2) (v : Nat) :
    s (inside q e v) = s v+3+(q+1) := by
  unfold inside
  rw [(block_info hq _).1,blocks _ (correction he).1,(correction he).2.1]

/-- The gap stretches from R to h+T in the old coefficient. After adding
the middle unit and shifting, the low part fits below z+1. -/
theorem digits (hh : 0 < h) (hq : 0 < q) (he : e ≤ 2)
    (hr : h+(q+3) ≤ R) (hz : R < z) (ht : z+1 ≤ T)
    (hv : block (h+(q+3)) v < 3^R) (A : Nat) :
    ∃ v', block q v' < 3^(z+1) ∧
      3^h*(3^T*A+block q v') =
        (3^(h+T)*A+block (h+(q+3)) v)+(3^z+residue h q e) ∧
      s (3^T*A+block q v')+h = s (3^(h+T)*A+block (h+(q+3)) v)+1 := by
  have hc := carry h q e v
  have hl := (residue_info hh hq he).1
  have hm := pm hr
  have hp := pm (show R+1 ≤ z by omega)
  rw [Nat.pow_succ] at hp
  have hsize : inside q e v < 3^(z-h) := by
    apply Nat.lt_of_mul_lt_mul_left (a := 3^h)
    rw [← Nat.pow_add,Nat.add_sub_of_le (by omega)]
    omega
  let v' := 3^(z-h-q)+(3^3*v+(13+adjust e))
  have eq : block q v' = 3^(z-h)+inside q e v := by
    unfold v' inside block
    rw [Nat.mul_add,← Nat.pow_add,Nat.add_sub_of_le (by omega),Nat.add_assoc]
  have hnew : block q v' < 3^(z+1) := by
    rw [eq,Nat.pow_succ]
    have := pm (show z-h ≤ z by omega)
    omega
  refine ⟨v',hnew,?_,?_⟩
  · rw [eq,Nat.mul_add,Nat.mul_add (3^h),← Nat.pow_add,← Nat.mul_assoc,
        ← Nat.pow_add,Nat.add_sub_of_le (by omega)]
    omega
  · rw [blocks _ (Nat.lt_of_lt_of_le hnew (pm ht)),blocks _ (Nat.lt_of_lt_of_le hv (pm (by omega)))]
    have hs := blocks 1 hsize
    rw [Nat.mul_one,s1,inside_s hq he] at hs
    rw [eq,hs,(block_info (by omega) _).1]
    omega

end IntegerComplexity.Atlas
