import IntegerComplexity.Atlas.Separation

namespace IntegerComplexity.Atlas
variable {a b k z d x y r u c j : Nat}

/-- A certificate for a score, with no minimization built into the grammar. -/
inductive Path : Nat → Nat → Nat → Prop where
  | stop (a : Nat) : Path a 0 (star a)
  | plus {a x y z : Nat} (hx : 0 < x) (next : Path a y z) : Path a (x+y) (C x+z)
  | times {u c r y z : Nat} (hu : 0 < u) (h3 : ¬3 ∣ u) (hd : 1 < 3^r*u)
      (hy : 0 < y) (next : Path c y z) :
      Path (u*c) (3^r*u*y) (L u r+z)

theorem factor_id (u c r k y : Nat) :
    3^(r+k)*(u*c)+3^r*u*y = 3^r*u*(3^k*c+y) := by
  rw [Nat.pow_add, Nat.mul_add]; ac_rfl

theorem Path.upper (h : Path a b z) (ha : 0 < a) :
    Ev (fun k => C (3^k*a+b) ≤ 3*k+z) := by
  induction h with
  | stop a =>
    exact ⟨K a,fun k hk => by dsimp only; rw [Nat.add_zero,price ha,tail ha hk]; omega⟩
  | @plus a x y z hx p ih =>
    obtain ⟨m,hm⟩ := ih ha
    refine ⟨m,fun k hk => ?_⟩
    dsimp only
    rw [Nat.add_left_comm]
    have := ca hx (aff_pos ha k y)
    have := hm k hk
    omega
  | @times u c r y z hu _ _ hy p ih =>
    have hc : 0 < c := Nat.pos_of_mul_pos_left ha
    obtain ⟨m,hm⟩ := ih hc
    refine ⟨r+m,fun k hk => ?_⟩
    obtain ⟨i,rfl⟩ := Nat.exists_eq_add_of_le (show r ≤ k by omega)
    rw [factor_id]
    have := cm (pos hu r) (aff_pos hc i y)
    have := price hu r
    have := hm i (by omega)
    omega

/-- All sufficiently late optima have score certificates. The finite maximum
is over smaller offsets and no larger coefficients, with room for r. -/
theorem capture (ha : 0 < a) (b : Nat) :
    Ev (fun k => ∃ z, Path a b z ∧ C (3^k*a+b) = 3*k+z) := by
  induction b using Nat.strongRecOn generalizing a with
  | ind b ih =>
    by_cases hz : b = 0
    · subst b
      exact ⟨K a,fun k hk => ⟨_,.stop _,by rw [Nat.add_zero,price ha,tail ha hk]; omega⟩⟩
    let P := fun t c k => 0 < c → t < b →
      ∃ z, Path c t z ∧ C (3^k*c+t) = 3*k+z
    have hall : ∀ t, t ≤ b → Ev (fun k => ∀ c, c ≤ a → P t c k) := by
      intro t _
      apply Ev.finite (P := P t)
      intro c _
      by_cases h : 0 < c ∧ t < b
      · obtain ⟨m,hm⟩ := ih t h.2 h.1
        exact ⟨m,fun k hk _ _ => hm k hk⟩
      exact ⟨0,fun _ _ hp ht => False.elim (h ⟨hp,ht⟩)⟩
    obtain ⟨m,hm⟩ := Ev.bound (P := fun t k => ∀ c, c ≤ a → P t c k) b hall
    refine ⟨m+2*((3^(C a+b))^13+b)+a+b+4,fun k hk => ?_⟩
    have hl := aff_le ha k b
    have := grow k
    obtain ⟨x,y,hx,hxy,hc,hr⟩ := root (n := 3^k*a+b) (by omega)
    rcases hr with he | ⟨hd,he⟩
    · have hxb := sep_add ha (k := k) (b := b) (by omega) hx hxy he.symm (he ▸ hc)
      obtain ⟨v,rfl⟩ := Nat.exists_eq_add_of_le hxb
      have hy : y = 3^k*a+v := by omega
      obtain ⟨z,p,hp⟩ := hm v (by omega) k (by omega) a (by omega) ha (by omega)
      exact ⟨_,.plus hx p,by rw [hy] at hc; omega⟩
    · have hec := aff_cost ha k b
      have := starC x
      have := starC y
      obtain ⟨hxb,hxa⟩ := sep_mul (D := C a+b) ha (k := k) (b := b)
        (by omega) hx hxy he.symm (by omega)
      have hxb' := Nat.le_of_dvd (show 0 < b by omega) hxb
      obtain ⟨r,u,hu,h3,rfl⟩ := strip hx
      have hr : r < 3^r*u := Nat.lt_of_lt_of_le (grow _) (Nat.le_mul_of_pos_right _ hu)
      have hua := cancel3 h3 (Nat.dvd_trans (Nat.dvd_mul_left u (3^r)) hxa)
      obtain ⟨c,rfl⟩ := hua
      have hca := Nat.le_mul_of_pos_left c hu
      have hcp : 0 < c := Nat.pos_of_mul_pos_left ha
      obtain ⟨v,rfl⟩ := hxb
      have hv : 0 < v := Nat.pos_of_mul_pos_left (Nat.pos_of_ne_zero hz)
      have hvb : v < 3^r*u*v := by
        have := Nat.mul_lt_mul_of_pos_right hd hv
        omega
      obtain ⟨i,rfl⟩ := Nat.exists_eq_add_of_le (show r ≤ k by omega)
      rw [factor_id] at he
      have hy := Nat.mul_left_cancel hx he
      obtain ⟨z,p,hp⟩ := hm v (by omega) i (by omega) c hca hcp hvb
      rw [← hy,price hu] at hc
      exact ⟨_,.times hu h3 hd hv p,by omega⟩


theorem Path.lower (h : Path a b z) (ha : 0 < a) : star a ≤ z := by
  induction h with
  | stop => exact Nat.le_refl _
  | plus _ _ ih => have := ih ha; omega
  | @times u c r y z hu _ _ _ _ ih =>
    have hc : 0 < c := Nat.pos_of_mul_pos_left ha
    exact Nat.le_trans (star_mul hu hc) (Nat.add_le_add (star_le _ _) (ih hc))

theorem pure (a b : Nat) : Path a b (star a + s b) := by
  induction b using Nat.strongRecOn with
  | ind b ih =>
    by_cases h : b = 0
    · rw [h,sz,Nat.add_zero]; exact .stop _
    by_cases hb : b%3 = 0
    · have hp := Path.times (r := 1) (u := 1) (by decide) (by decide) (by decide)
        (show 0 < b/3 by omega) (ih (b/3) (by omega))
      have h3 : L 1 1 = 0 := by
        have := cu (n := 3) (by decide)
        simp [L]; omega
      rw [h3,Nat.zero_add,Nat.one_mul,Nat.mul_one,Nat.pow_one,
        show 3*(b/3) = b by omega] at hp
      rw [digit b,hb,Nat.add_zero]
      exact hp
    · have hp := Path.plus (x := 1) (by decide) (ih (b-1) (by omega))
      rw [one,show 1+(b-1) = b by omega,digit (b-1),show (b-1)/3 = b/3 by omega] at hp
      rw [digit b,show star a+(s (b/3)+b%3) = 1+(star a+(s (b/3)+(b-1)%3)) by omega]
      exact hp

noncomputable def F (a b : Nat) :=
  (least (P := Path a b) ⟨_,pure a b⟩).choose

theorem best (a b : Nat) : Path a b (F a b) :=
  (least (P := Path a b) ⟨_,pure a b⟩).choose_spec.1
theorem Path.bound (p : Path a b z) : F a b ≤ z :=
  (least (P := Path a b) ⟨_,pure a b⟩).choose_spec.2 _ p

theorem affine (ha : 0 < a) (b : Nat) : Ev (fun k => C (3^k*a+b) = 3*k+F a b) := by
  obtain ⟨r,hr⟩ := capture ha b
  obtain ⟨t,ht⟩ := (best a b).upper ha
  refine ⟨r+t,fun k hk => ?_⟩
  obtain ⟨z,p,hp⟩ := hr k (by omega)
  have := p.bound
  have := ht k (by omega)
  omega

theorem column (ha : 0 < a) (b j : Nat) :
    Ev (fun k => L (3^k*a+b) j = 3*k+F a (3^j*b)) := by
  obtain ⟨r,hr⟩ := affine ha (3^j*b)
  refine ⟨r,fun k hk => ?_⟩
  have he := hr (j+k) (by omega)
  have hp := price (aff_pos ha k b) j
  rw [Nat.mul_add,← shift] at hp
  omega

/-- Only finitely many columns are compared at a moving k. -/
theorem trajectory (ha : 0 < a) (b : Nat) :
    Ev (fun k => ∀ j, L (3^k*a+b) j = 3*k+F a (3^j*b)) := by
  let V := (3^(C a+b))^13
  have ht : ∀ k j, V ≤ j → L (3^k*a+b) j = star (3^k*a+b) :=
    fun k _ hj => tail (aff_pos ha k b)
      (Nat.le_trans (uniform (aff_le ha k b) (aff_cost ha k b)) hj)
  obtain ⟨r,hr⟩ := Ev.bound (P := fun j k => L (3^k*a+b) j = 3*k+F a (3^j*b))
    V (fun j _ => column ha b j)
  refine ⟨r,fun k hk j => ?_⟩
  by_cases h : j ≤ V
  · exact hr j h k hk
  obtain ⟨t,hj⟩ := column ha b j
  have h1 := hj (r+t) (by omega)
  have h2 := hr V (by omega) (r+t) (by omega)
  have h3 := hr V (by omega) k hk
  dsimp only at h1
  rw [ht _ j (by omega)] at h1 ⊢
  rw [ht _ V (by omega)] at h2 h3
  omega

theorem stable_bound (ha : 0 < a) (b : Nat) :
    Ev (fun k => 3*k+star a ≤ star (3^k*a+b) ∧ star (3^k*a+b) ≤ 3*k+star a+s b) := by
  obtain ⟨r,hr⟩ := trajectory ha b
  refine ⟨r,fun k hk => ?_⟩
  have e := hr k hk (K (3^k*a+b))
  rw [attains] at e
  have hp := best a (3^K (3^k*a+b)*b)
  have := hp.lower ha
  have h := (pure a (3^K (3^k*a+b)*b)).bound
  rw [sp] at h
  omega

end IntegerComplexity.Atlas
