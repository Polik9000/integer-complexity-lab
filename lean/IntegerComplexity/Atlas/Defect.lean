import IntegerComplexity.Atlas.Digits

namespace IntegerComplexity.Atlas
variable {x y n j a b m : Nat}

theorem root (h : 1 < n) :
    ∃ x y, 0 < x ∧ x ≤ y ∧ C n = C x + C y ∧ (n = x+y ∨ 1 < x ∧ n = x*y) := by
  obtain ⟨e, he, hc⟩ := (expression_min (show 0 < n by omega)).1
  cases e with
  | one => cases he; contradiction
  | add u v =>
    simp only [Expr.eval, Expr.ones] at he hc
    have hu := u.eval_pos
    have hv := v.eval_pos
    have := ca hu hv
    rw [he] at this
    have := C_le (UpperBound.of_expr u)
    have := C_le (UpperBound.of_expr v)
    by_cases q : u.eval ≤ v.eval
    · exact ⟨_,_,hu,q,by omega,.inl he.symm⟩
    · exact ⟨_,_,hv,by show v.eval ≤ u.eval; omega,by omega,.inl (by omega)⟩
  | mul u v =>
    simp only [Expr.eval, Expr.ones] at he hc
    have hu := u.eval_pos
    have hv := v.eval_pos
    have := cm hu hv
    rw [he] at this
    have := C_le (UpperBound.of_expr u)
    have := C_le (UpperBound.of_expr v)
    have := cp hu
    have := cp hv
    have h1 : 1 < u.eval := by
      apply Nat.lt_of_not_ge
      intro q
      rw [show u.eval = 1 by omega, Nat.one_mul] at he
      subst n; omega
    have h2 : 1 < v.eval := by
      apply Nat.lt_of_not_ge
      intro q
      rw [show v.eval = 1 by omega, Nat.mul_one] at he
      subst n; omega
    by_cases q : u.eval ≤ v.eval
    · exact ⟨_,_,hu,q,by omega,.inr ⟨h1,he.symm⟩⟩
    · exact ⟨_,_,hv,by show v.eval ≤ u.eval; omega,by omega,.inr ⟨h2,he.symm.trans (Nat.mul_comm _ _)⟩⟩

/-- An integral version of z ≤ 3^(13 δ), allowing slack costs. -/
def Budget (n c z : Nat) := z * (n^3)^13 ≤ (3^c)^13

theorem Budget.mono {i k : Nat} (h : Budget n i k) (hle : j ≤ k) : Budget n i j :=
  Nat.le_trans (Nat.mul_le_mul_right _ hle) h

theorem Budget.mul {i k z w : Nat} (hz : Budget x i z) (hw : Budget y k w) :
    Budget (x*y) (i+k) (z*w) := by
  unfold Budget at *
  rw [Nat.mul_pow, Nat.mul_pow, Nat.pow_add, Nat.mul_pow,
      show z*w*((x^3)^13*(y^3)^13) = z*(x^3)^13*(w*(y^3)^13) by ac_rfl]
  exact Nat.mul_le_mul hz hw

theorem gap {p q : Nat} (h : 9*p ≤ 8*q) : 2*p^6 ≤ q^6 := by
  have hh := Nat.pow_le_pow_left h 6
  rw [Nat.mul_pow, Nat.mul_pow] at hh
  change 531441 * p^6 ≤ 262144 * q^6 at hh
  omega

theorem gains (hx : 0 < x) (hxy : x ≤ y) (hn : 4 ≤ x+y) :
    9*(x+y)^3 ≤ 8*(3^C x * y^3) := by
  by_cases h : x = 1
  · subst x
    have h : 3*(1+y) ≤ 4*y := by omega
    have := Nat.pow_le_pow_left h 3
    rw [Nat.mul_pow, Nat.mul_pow] at this
    change 27*(1+y)^3 ≤ 64*y^3 at this
    rw [one]
    change 9*(1+y)^3 ≤ 8*(3*y^3)
    omega
  have h2 : 2 ≤ C x := leC hx (lowerBound_of_cube
    (Nat.lt_of_lt_of_le (by decide : 3^1 < 2^3) (Nat.pow_le_pow_left (by omega) _)))
  have hh := Nat.pow_le_pow_left (show x+y ≤ 2*y by omega) 3
  rw [Nat.mul_pow] at hh
  have ht := Nat.mul_le_mul_right (y^3) (pm h2)
  change (x+y)^3 ≤ 8*y^3 at hh
  change 9*y^3 ≤ _ at ht
  omega

theorem sum_budget (hx : 0 < x) (hxy : x ≤ y) (hn : 4 ≤ x+y)
    (hs : Budget y (C y) (s y)) : Budget (x+y) (C x + C y) (x+s y) := by
  have hy : 0 < y := by omega
  let p := (x+y)^3
  let q := 3^(C x+C y)
  have he : x*p ≤ 2*q := by
    by_cases h : x = 1
    · rw [h, Nat.one_mul]
      exact Nat.le_trans (cube (n := x+y) (by omega)) (Nat.le_trans (pm (ca hx hy)) (by unfold q; omega))
    have h1 : x*(x+y) ≤ 2*(x*y) := by
      have := Nat.mul_le_mul_left x hxy
      rw [Nat.mul_add]; omega
    have h2 := add_le_mul_of_two_le (x := x) (y := y) (by omega) (by omega)
    unfold p q
    rw [Nat.pow_succ', ← Nat.mul_assoc, Nat.pow_add]
    apply Nat.le_trans (Nat.mul_le_mul h1 (Nat.pow_le_pow_left h2 2))
    rw [Nat.mul_assoc, ← Nat.pow_succ', Nat.mul_pow]
    exact Nat.mul_le_mul_left _ (Nat.mul_le_mul (cube hx) (cube hy))
  have hg : 9*p ≤ 8*q := by
    unfold q
    rw [Nat.pow_add]
    exact Nat.le_trans (gains hx hxy hn) (Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (cube hy)))
  have ht := Nat.mul_le_mul he (Nat.mul_le_mul (gap hg) (gap hg))
  have hx' : 2*(x*p^13) ≤ q^13 := by
    rw [show 13 = 1+(6+6) by rfl, Nat.pow_add, Nat.pow_add q, Nat.pow_add p 6, Nat.pow_add q 6,
      Nat.pow_one, Nat.pow_one, ← Nat.mul_assoc x]
    rw [show 2*p^6*(2*p^6) = 4*(p^6*p^6) by rw [show (4:Nat)=2*2 by rfl]; ac_rfl,
        ← Nat.mul_assoc, Nat.mul_comm _ 4, Nat.mul_assoc 2, Nat.mul_assoc 4] at ht
    omega
  have hy' : 2*(s y*p^13) ≤ q^13 := by
    have h := gains hx hxy hn
    have hb : 2*p^13 ≤ (3^C x*y^3)^13 := by
      rw [show 13 = 6+7 by rfl, Nat.pow_add, Nat.pow_add, ← Nat.mul_assoc]
      exact Nat.mul_le_mul (gap h) (Nat.pow_le_pow_left (by unfold p; omega) _)
    rw [Nat.mul_pow] at hb
    unfold q
    rw [Nat.pow_add, Nat.mul_pow, Nat.mul_left_comm 2]
    apply Nat.le_trans (Nat.mul_le_mul_left _ hb)
    rw [Nat.mul_left_comm]
    exact Nat.mul_le_mul_left _ hs
  change (x+s y)*p^13 ≤ q^13
  rw [Nat.add_mul]
  omega


theorem three_mul (h : 3 ∣ x*y) : 3 ∣ x ∨ 3 ∣ y := by
  have he := Nat.mod_eq_zero_of_dvd h
  rw [Nat.mul_mod] at he
  by_cases hx : 3 ∣ x
  · exact .inl hx
  right
  apply Nat.dvd_of_mod_eq_zero
  have h1 : x%3 = 1 ∨ x%3 = 2 := by omega
  rcases h1 with h1 | h1 <;> rw [h1] at he <;> omega

theorem distribute (h : 3^j ∣ x*y) : ∃ r t : Nat, j = r+t ∧ 3^r ∣ x ∧ 3^t ∣ y := by
  induction j generalizing x y with
  | zero => exact ⟨0,0,rfl,Nat.one_dvd _,Nat.one_dvd _⟩
  | succ j ih =>
    rw [Nat.pow_succ'] at h
    rcases three_mul (Nat.dvd_trans (Nat.dvd_mul_right _ _) h) with ⟨u,rfl⟩ | ⟨u,rfl⟩
    · rw [Nat.mul_assoc] at h
      obtain ⟨r,t,e,⟨v,hv⟩,ht⟩ := ih (Nat.dvd_of_mul_dvd_mul_left (by decide : 0 < 3) h)
      exact ⟨r+1,t,by omega,⟨v,by rw [hv, Nat.pow_succ', Nat.mul_assoc]⟩,ht⟩
    · rw [Nat.mul_left_comm x] at h
      obtain ⟨r,t,e,hr,⟨v,hv⟩⟩ := ih (Nat.dvd_of_mul_dvd_mul_left (by decide : 0 < 3) h)
      exact ⟨r,t+1,by omega,hr,⟨v,by rw [hv, Nat.pow_succ', Nat.mul_assoc]⟩⟩

def Reduced (n : Nat) := ∀ t, 0 < t → n = 3*t → C n < C t + 3

theorem reduced_factor (_hx : 0 < x) (hy : 0 < y)
    (hc : C (x*y) = C x + C y) (hr : Reduced (x*y)) : Reduced x := by
  intro t ht he
  have h := hr (t*y) (Nat.mul_pos ht hy) (by rw [he, Nat.mul_assoc])
  have := cm ht hy
  omega

theorem baseB (hn : 0 < n) : Budget n (C n) 1 := by
  unfold Budget
  rw [Nat.one_mul]
  exact Nat.pow_le_pow_left (cube hn) _

/-- Weight bound together with the valuation bound at a first minimum. -/
theorem defect (hn : 0 < n) :
    Budget n (C n) (s n) ∧ (n ≠ 3 → Reduced n → ∀ i, 3^i ∣ n → Budget n (C n) (i+1)) := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases h : n ≤ 3
    · have h1 : n = 1 ∨ n = 2 ∨ n = 3 := by omega
      rcases h1 with rfl | rfl | rfl
      · rw [s1]
        exact ⟨baseB hn, fun _ _ i hi => (baseB hn).mono (by have := grow i; have := Nat.le_of_dvd hn hi; omega)⟩
      · have h2 : C 2 = 2 := Nat.le_antisymm (cu hn) (leC hn (lowerBound_of_cube (by decide : 3^1 < 2^3)))
        have hb : Budget 2 (C 2) 2 := by rw [h2]; unfold Budget; decide
        rw [s2]
        exact ⟨hb, fun _ _ i hi => hb.mono (by have := grow i; have := Nat.le_of_dvd hn hi; omega)⟩
      · have hs : s 3 = 1 := (triple 1).trans s1
        rw [hs]
        exact ⟨baseB hn, fun h => False.elim (h rfl)⟩
    obtain ⟨x,y,hx,hxy,hc,hr⟩ := root (n := n) (by omega)
    have hy : 0 < y := by omega
    rcases hr with rfl | ⟨hx2,rfl⟩
    · have hb := sum_budget hx hxy (by omega) (ih y (by omega) hy).1
      rw [hc]
      refine ⟨hb.mono (Nat.le_trans (sa _ _) (Nat.add_le_add_right (sw x) _)), ?_⟩
      intro _ _ i hi
      obtain ⟨a,ha⟩ := hi
      have := borrow (b := 0) (k := i) (a := a) (y := y) ha hx
      have := sw (x-0-1)
      apply hb.mono; omega
    · have ix := ih x (by have := Nat.mul_lt_mul_of_pos_left (show 1 < y by omega) hx; omega) hx
      have iy := ih y (by have := Nat.mul_lt_mul_of_pos_right hx2 hy; omega) hy
      rw [hc]
      refine ⟨(ix.1.mul iy.1).mono (sm x y), ?_⟩
      intro _ hr i hi
      obtain ⟨r,t,rfl,hrx,hty⟩ := distribute hi
      have h3 : C 3 = 3 := Nat.le_antisymm (cu (by decide)) (leC (by decide) (lowerBound_of_cube (by decide : 3^2 < 3^3)))
      have nx : x ≠ 3 := by
        intro e
        have := hr y hy (by rw [e])
        rw [hc,e] at this
        omega
      have ny : y ≠ 3 := by
        intro e
        have := hr x hx (by rw [e, Nat.mul_comm])
        rw [hc,e] at this
        omega
      have bx := ix.2 nx (reduced_factor hx hy hc hr) r hrx
      rw [Nat.mul_comm x, Nat.add_comm (C x)] at hc
      rw [Nat.mul_comm x] at hr
      have by' := iy.2 ny (reduced_factor hy hx hc hr) t hty
      apply (bx.mul by').mono
      rw [Nat.add_mul, Nat.mul_add]; omega


theorem Budget.unshift {c k z : Nat} (h : Budget (3^k*n) (c+3*k) z) :
    Budget n c z := by
  unfold Budget at *
  rw [Nat.mul_pow, Nat.mul_pow, Nat.pow_add, Nat.mul_pow, ← Nat.pow_mul 3 k,
    Nat.mul_comm k 3, Nat.mul_left_comm z, Nat.mul_comm ((3^c)^13)] at h
  exact Nat.le_of_mul_le_mul_left h (Nat.pow_pos (pp _))

theorem weight_star (hn : 0 < n) : Budget n (star n) (s n) := by
  have hb := (defect (pos hn (K n))).1
  rw [sp, price hn, attains] at hb
  exact hb.unshift

theorem Budget.limit {c k z D : Nat} (h : Budget n c z) (hn : 3^k ≤ n)
    (hc : c ≤ 3*k+D) : z ≤ (3^D)^13 := by
  unfold Budget at h
  have he := Nat.le_trans (Nat.mul_le_mul_left z (Nat.pow_le_pow_left (Nat.pow_le_pow_left hn 3) 13))
    (Nat.le_trans h (Nat.pow_le_pow_left (pm hc) 13))
  rw [← Nat.pow_mul 3 k, Nat.mul_comm k 3, Nat.pow_add, Nat.mul_pow,
      Nat.mul_comm ((3^(3*k))^13)] at he
  exact Nat.le_of_mul_le_mul_right he (Nat.pow_pos (pp _))

theorem uniform {D k : Nat} (hn : 3^k ≤ n) (hc : C n ≤ 3*k+D) :
    K n ≤ (3^D)^13 := by
  have hp := Nat.lt_of_lt_of_le (pp k) hn
  by_cases hk : K n = 0
  · omega
  obtain ⟨i,hi⟩ := Nat.exists_eq_succ_of_ne_zero hk
  have he : 3^(K n)*n = 3*(3^i*n) := by rw [hi, Nat.pow_succ', Nat.mul_assoc]
  have hr : Reduced (3^(K n)*n) := by
    intro t ht et
    rw [he] at et
    have := Nat.mul_left_cancel (by decide : 0 < 3) et
    subst t
    rw [price hp, attains, price hp, hi]
    have := star_le n i
    have hne : L n i ≠ star n := fun h => by have := first h; omega
    omega
  by_cases h : 3^(K n)*n = 3
  · have := grow (K n)
    have := Nat.le_mul_of_pos_right (3^K n) hp
    have hle : K n ≤ 1 := by
      apply Nat.le_of_not_gt; intro hh
      have hh' := pm (show 2 ≤ K n by omega)
      change 9 ≤ _ at hh'
      omega
    have := Nat.pow_pos (n := 13) (pp D)
    omega
  have hb := (defect (pos hp (K n))).2 h hr (K n) (Nat.dvd_mul_right _ _)
  rw [price hp, attains] at hb
  have := hb.unshift.limit hn (Nat.le_trans (starC _) hc)
  omega

end IntegerComplexity.Atlas
