import IntegerComplexity.Atlas.Single

namespace IntegerComplexity.Atlas
variable {a b k z q t y r u v w i j h S B W : Nat}

/-- The size threshold is parameterized by B, allowing B = ceil(S/3). -/
structure Large (a t S B : Nat) : Prop where
  small : 3^B < a
  ratio : 3^(B+s a*S/2)*t ≤ a
  room : S ≤ 3*B
  lt : t < a

theorem force (_ha : 0 < a) (ht : 0 < t) (hu : ¬3 ∣ a)
    (hl : Large a t S B) (hw : w ≤ 3^B) (hs : s y ≤ S)
    (he : 3^u*(a+t) = a*y+w) : y = 3^u := by
  have hw' := hl.small
  have hlt := hl.lt
  rw [Nat.mul_add,Nat.mul_comm (3^u) a] at he
  have hge : 3^u ≤ y := by
    apply Nat.le_of_not_gt
    intro hy
    have := Nat.mul_le_mul_left a (show y+1 ≤ 3^u by omega)
    rw [Nat.mul_succ] at this
    omega
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le hge
  rw [Nat.mul_add a] at he
  have hd : d < 3^u := by
    have := Nat.mul_lt_mul_of_pos_left hlt (pp u)
    rw [Nat.mul_comm (3^u) a] at this
    exact Nat.lt_of_mul_lt_mul_left (a := a) (by omega)
  have he' : w+a*d = 3^u*t+0 := by omega
  have hw0 : 0 < w := by
    apply Nat.pos_of_ne_zero
    intro e
    have h : a ∣ 3^u*t := ⟨d,by omega⟩
    have := Nat.le_of_dvd ht (cancel3 hu h)
    omega
  by_cases hd0 : d = 0
  · rw [hd0,Nat.add_zero]
  have hbig := Nat.le_mul_of_pos_right a (Nat.pos_of_ne_zero hd0)
  have hj : B+s a*S/2 < u := by
    apply Nat.lt_of_not_ge
    intro h
    have := Nat.le_trans (Nat.mul_le_mul_right t (pm h)) hl.ratio
    omega
  have hs' := blocks 1 hd
  rw [Nat.mul_one,s1] at hs'
  have := Nat.le_trans (sm a d) (Nat.mul_le_mul_left (s a) (show s d ≤ S by omega))
  have := borrow he' hw0
  have := sl (show w-0-1 < 3^B by omega)
  omega

theorem full_charge (ha : 0 < a) (ht : 0 < t) (hu : ¬3 ∣ a)
    (hl : Large a t S B) (hst : C t = star t)
    (hp : Full a (3^i*(a+t)) z) (hz : z ≤ star a+S) :
    ∃ v, v ≤ i ∧ C (3^v*a)+1+C t ≤ z := by
  obtain ⟨r,v,y,w,q,hy,he,hq,hw,_⟩ := hp
  have hle : r+v ≤ i := by
    apply Nat.le_of_not_gt
    intro hi
    have hc := Nat.mul_le_mul_right a (pm (show i+1 ≤ r+v by omega))
    rw [Nat.pow_succ',Nat.mul_assoc] at hc
    have := Nat.le_mul_of_pos_right (3^(r+v)*a) hy
    have := Nat.mul_lt_mul_of_pos_left hl.lt (pp i)
    rw [Nat.mul_add] at he
    omega
  obtain ⟨u,rfl⟩ := Nat.exists_eq_add_of_le hle
  rw [shift, Nat.mul_assoc (3^(r+v)) a] at he
  have hd : 3^(r+v) ∣ w :=
    (Nat.dvd_add_iff_right (Nat.dvd_mul_right _ _)).mpr (he ▸ Nat.dvd_mul_right _ _)
  obtain ⟨m,rfl⟩ := hd
  rw [← Nat.mul_add] at he
  have he' := Nat.mul_left_cancel (pp _) he
  have := star_le a v
  have hm : m ≤ 3^B := by
    by_cases h : m = 0
    · exact h ▸ Nat.zero_le _
    have hr := hl.room
    have hh := Nat.le_trans (cube (pos (Nat.pos_of_ne_zero h) (r+v)))
      (pm (show C (3^(r+v)*m) ≤ (r+v)*3+B*3 by omega))
    rw [Nat.mul_pow, Nat.pow_add 3 ((r+v)*3),Nat.pow_mul 3 (r+v),Nat.pow_mul 3 B] at hh
    exact (Nat.pow_le_pow_iff_left (by decide : 3 ≠ 0)).mp
      (Nat.le_of_mul_le_mul_left hh (Nat.pow_pos (pp _)))
  have ey := force ha ht hu hl hm (by omega : s y ≤ S) he'
  have ew : m = 3^u*t := by rw [ey,Nat.mul_add,Nat.mul_comm _ a] at he'; omega
  rw [ew,← shift,price ht] at hw
  have := star_le t (r+v+u)
  have := price ha v
  have := s_pos hy
  exact ⟨v,by omega,by omega⟩


noncomputable def record (a : Nat) : Nat → Nat
  | 0 => C a
  | i+1 => min (record a i) (C (3^(i+1)*a))

theorem record_le (hv : v ≤ i) (a : Nat) : record a i ≤ C (3^v*a) := by
  induction i with
  | zero => simp [show v = 0 by omega,record]
  | succ i ih =>
    rw [record]
    by_cases h : v = i+1
    · rw [h]; omega
    have := ih (by omega)
    omega

theorem record_at (a i : Nat) : ∃ v, v ≤ i ∧ record a i = C (3^v*a) := by
  induction i with
  | zero => exact ⟨0,by omega,by simp [record]⟩
  | succ i ih =>
    rw [record]
    obtain ⟨v,hv,he⟩ := ih
    by_cases h : record a i ≤ C (3^(i+1)*a)
    · exact ⟨v,by omega,by omega⟩
    exact ⟨i+1,by omega,by omega⟩

theorem offer (ha : 1 < a) (hu : ¬3 ∣ a) (ht : 0 < t) (v : Nat) :
    F a (3^v*(a+t)) ≤ C (3^v*a)+1+C t := by
  have hp := Path.times (u := a) (r := v) (c := 1) (y := 1) (by omega) hu
    (by have := Nat.le_mul_of_pos_left a (pp v); omega) (by decide) (pure 1 1)
  have he := (Path.plus (pos ht v) hp).bound
  rw [Nat.mul_one,Nat.mul_one,star_one,s1,Nat.add_comm (3^v*t),← Nat.mul_add] at he
  have := scale ht v
  have := price (n := a) (by omega) v
  omega

/-- Equation (4) in two ranges. No finite sentinel for an empty minimum. -/
theorem insertion (ha : 0 < a) (ht : 0 < t) (hu : ¬3 ∣ a)
    (hl : Large a t S B) (hst : C t = star t)
    (he : 3^h*b = a+t) (hs : s b = S) (hg : Gap a S) :
    Ev (fun k =>
      (∀ j, j < h → L (3^k*a+b) j = 3*k+star a+S) ∧
      ∀ i, L (3^k*a+b) (h+i) = 3*k+min (star a+S) (record a i+1+C t)) := by
  obtain ⟨m,hm⟩ := trajectory ha b
  refine ⟨m,fun k hk => ?_⟩
  have htj := hm k hk
  have hi : ∀ j, F a (3^j*b) ≤ star a+S := by
    intro j
    have := (pure a (3^j*b)).bound
    rwa [sp,hs] at this
  constructor
  · intro j hj
    have := hi j
    rw [htj]
    rcases paths (best a (3^j*b)) ha hg with p | p | p
    · rw [sp,hs] at p; omega
    · omega
    · obtain ⟨r,v,y,w,q,hy,eq,_⟩ := p
      have := before hl.lt he hj
      have := Nat.le_mul_of_pos_left a (pp (r+v))
      have := Nat.le_mul_of_pos_right (3^(r+v)*a) hy
      omega
  · intro i
    have hhi := hi (h+i)
    have hlower : min (star a+S) (record a i+1+C t) ≤ F a (3^(h+i)*b) := by
      rcases paths (best a (3^(h+i)*b)) ha hg with p | p | p
      · rw [sp,hs] at p; omega
      · omega
      · have eq : 3^(h+i)*b = 3^i*(a+t) := by rw [Nat.add_comm,shift,he]
        have p' : Full a (3^i*(a+t)) (F a (3^(h+i)*b)) := by rw [← eq]; exact p
        obtain ⟨v,hv,hq⟩ := full_charge ha ht hu hl hst p' hhi
        have := record_le hv a
        omega
    obtain ⟨v,hv,hr⟩ := record_at a i
    have ho := offer (a := a) (by have := hl.lt; omega) hu ht v
    have hv' := htj (h+v)
    rw [show 3^(h+v)*b = 3^v*(a+t) by rw [Nat.add_comm,shift,he]] at hv'
    have := anti (aff_pos ha k b) (show h+v ≤ h+i by omega)
    have := htj (h+i)
    omega

end IntegerComplexity.Atlas
