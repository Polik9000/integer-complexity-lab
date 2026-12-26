import IntegerComplexity.Atlas.Affine

namespace IntegerComplexity.Atlas
variable {a b k z d f x y r u c j H : Nat}

/-- Strict penalty for every nontrivial stable split, including ties. -/
def Gap (a H : Nat) : Prop :=
  ∀ d f, 1 < d → 1 < f → a = d*f → star a + H < star d + star f

theorem transfer (ha : 0 < a) (hb : 0 < b) (hu : ¬3 ∣ b) (hlt : b < a)
    (hg : Gap a (H+s b)) : Ev (fun k => Gap (3^k*a+b) H) := by
  obtain ⟨t,ht⟩ := stable_bound ha b
  have hh : ∀ i, i ≤ a → Ev (fun k => ∀ v, v ≤ b → 0 < i → 3*k+star i ≤ star (3^k*i+v)) := by
    intro i _
    apply Ev.finite (P := fun v k => 0 < i → 3*k+star i ≤ star (3^k*i+v))
    intro v _
    by_cases hi : 0 < i
    · obtain ⟨r,hr⟩ := stable_bound hi v
      exact ⟨r,fun k hk _ => (hr k hk).1⟩
    exact ⟨0,fun _ _ hp => False.elim (hi hp)⟩
  obtain ⟨m,hm⟩ := Ev.bound (P := fun i k => ∀ v, v ≤ b → 0 < i → 3*k+star i ≤ star (3^k*i+v)) a hh
  let D := C a+b+H
  refine ⟨t+m+2*((3^D)^13+b)+a+b, fun k hk => ?_⟩
  have hsmall : ∀ d f, 1 < d → d ≤ f → 3^k*a+b = d*f →
      star (3^k*a+b)+H < star d+star f := by
    intro d f hd hdf he
    apply Nat.lt_of_not_ge
    intro hc
    have hupp := (ht k (by omega)).2
    have := aff_cost ha k b
    have := starC (3^k*a+b)
    obtain ⟨hdb,hda⟩ := sep_mul (D := D) ha (k := k) (b := b) (by omega)
      (by omega) hdf he.symm (by unfold D; omega)
    have h3 : ¬3 ∣ d := fun h => hu (Nat.dvd_trans h hdb)
    have hle := Nat.le_of_dvd hb hdb
    obtain ⟨i,hi⟩ := cancel3 h3 hda
    obtain ⟨v,hv⟩ := hdb
    have hip : 1 < i := by
      by_cases q : i = 0
      · simp [q] at hi; omega
      by_cases q' : i = 1
      · simp [q'] at hi; omega
      omega
    have hia : i ≤ a := hi ▸ Nat.le_mul_of_pos_left i (by omega : 0 < d)
    have hvb : v ≤ b := hv ▸ Nat.le_mul_of_pos_left v (by omega : 0 < d)
    have hf : 3^k*i+v = f := by
      apply Nat.mul_left_cancel (show 0 < d by omega)
      rw [← he,hi,hv,Nat.mul_add,Nat.mul_left_comm d]
    have hh := hm i hia k (by omega) v hvb (by omega)
    rw [hf] at hh
    have := hg d i hd hip hi
    omega
  intro d f hd hf he
  by_cases q : d ≤ f
  · exact hsmall d f hd q he
  rw [Nat.add_comm (star d)]
  exact hsmall f d hf (by omega) (he.trans (Nat.mul_comm _ _))

theorem Path.unit (p : Path a b z) (ha : a = 1) : s b ≤ z := by
  induction p with
  | stop => simp
  | plus hx _ ih =>
    have := ih ha
    have := sC hx
    exact Nat.le_trans (sa _ _) (by omega)
  | @times u c r y z hu _ _ _ p ih =>
    have hc : c = 1 := by
      have := Nat.le_mul_of_pos_left c hu
      by_cases h : c = 0
      · simp [h] at ha
      omega
    rw [hc,Nat.mul_one] at ha
    rw [ha,Nat.mul_one,sp]
    have := ih hc
    omega

theorem seed (b H : Nat) (hu : ¬3 ∣ b) :
    Ev (fun k => Gap (3^k+b) H ∧ ∀ j, L (3^k+b) j = 3*k+s b) := by
  obtain ⟨t,ht⟩ := trajectory (a := 1) (by decide) b
  let D := C 1+b+H
  refine ⟨t+2*((3^D)^13+b)+1+b,fun k hk => ?_⟩
  have hs : ∀ d f, 1 < d → d ≤ f → 3^k+b = d*f → star (3^k+b)+H < star d+star f := by
    intro d f hd hle he
    apply Nat.lt_of_not_ge
    intro hc
    have h1 := aff_cost (a := 1) (by decide) k b
    rw [Nat.mul_one] at h1
    have := starC (3^k+b)
    obtain ⟨hdb,hda⟩ := sep_mul (a := 1) (D := D) (by decide) (k := k) (b := b)
      (by omega) (by omega) hle (by rw [Nat.mul_one]; exact he.symm) (by unfold D; omega)
    have h3 : ¬3 ∣ d := fun h => hu (Nat.dvd_trans h hdb)
    have := Nat.le_of_dvd (by decide : 0 < 1) (cancel3 h3 hda)
    omega
  constructor
  · intro d f hd hf he
    by_cases q : d ≤ f
    · exact hs d f hd q he
    rw [Nat.add_comm (star d)]
    exact hs f d hf (by omega) (he.trans (Nat.mul_comm _ _))
  · intro j
    have h := ht k (by omega) j
    rw [Nat.mul_one] at h
    have hl := (best 1 (3^j*b)).unit rfl
    have hh := (pure 1 (3^j*b)).bound
    rw [star_one] at hh
    rw [sp] at hl hh
    omega

/-- All operations before the first full multiplier are summarized by w.
The charge includes every shift before it, but excludes v itself. -/
def Full (a b z : Nat) := ∃ r v y w q : Nat,
    0 < y ∧ b = 3^(r+v)*a*y+w ∧ L a v+s y+q ≤ z ∧ C w ≤ 3*r+q ∧ (w = 0 ∨ 0 < q)

theorem Full.plus (h : Full a b z) (hx : 0 < x) : Full a (x+b) (C x+z) := by
  obtain ⟨r,v,y,w,q,hy,he,hz,hw,hq⟩ := h
  refine ⟨r,v,y,x+w,C x+q,hy,by omega,by omega,?_,.inr (by have := cp hx; omega)⟩
  by_cases e : w = 0
  · rw [e,Nat.add_zero]; omega
  have := ca hx (show 0 < w by omega)
  omega

theorem Full.times (h : Full a b z) (i p : Nat) : Full a (3^i*b) (p+z) := by
  obtain ⟨r,v,y,w,q,hy,he,hz,hw,hq⟩ := h
  refine ⟨i+r,v,y,3^i*w,q,hy,?_,by omega,?_,by rcases hq with h | h; simp [h]; omega⟩
  · rw [he,Nat.mul_add,Nat.add_assoc i,Nat.pow_add 3 i]; ac_rfl
  · by_cases e : w = 0
    · rw [e,Nat.mul_zero]; rw [e] at hw; omega
    have := scale (show 0 < w by omega) i
    omega

theorem paths (p : Path a b z) (ha : 0 < a) (hg : Gap a H) :
    star a+s b ≤ z ∨ star a+H < z ∨ Full a b z := by
  induction p with
  | stop => simp
  | plus hx _ ih =>
    rcases ih ha hg with h | h | h
    · have := sC hx
      left
      apply Nat.le_trans (Nat.add_le_add_left (sa _ _) _)
      omega
    · exact .inr (.inl (by omega))
    · exact .inr (.inr (h.plus hx))
  | @times u c r y z hu _ _ hy p ih =>
    have hc : 0 < c := Nat.pos_of_mul_pos_left ha
    by_cases e : u = 1
    · subst u
      rw [Nat.one_mul] at ha hg
      rw [Nat.one_mul,Nat.mul_one]
      rcases ih ha hg with h | h | h
      · left; rw [sp]; omega
      · exact .inr (.inl (by omega))
      · exact .inr (.inr (h.times r _))
    by_cases ec : c = 1
    · subst c
      rw [Nat.mul_one]
      have := p.unit rfl
      exact .inr (.inr ⟨0,r,y,0,0,hy,by simp,by omega,by simp [C]⟩)
    have := hg u c (by omega) (by omega) rfl
    have := p.lower hc
    have := star_le u r
    exact .inr (.inl (by omega))

end IntegerComplexity.Atlas
