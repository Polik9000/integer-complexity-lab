import IntegerComplexity.Atlas2.Bridge

/-! A direct integer estimate for the exponential upper bound.
Two independent inequalities account for large additions and for the
total width of small coefficients. Both are multiplicative at products. -/
namespace IntegerComplexity.Atlas.Exponential
variable {x y n m d z u D j t : Nat}

private theorem geometric (x y m : Nat) :
    (x+y)^m*(x+y) ≤ (x+y)*y^m + m*x*(x+y)^m := by
  induction m with
  | zero => simp
  | succ m ih =>
    have h := Nat.mul_le_mul_right (x+y) ih
    rw [Nat.add_mul, Nat.mul_assoc (m*x),← Nat.pow_succ,
      Nat.mul_assoc (x+y),Nat.mul_add (y^m),Nat.mul_add (x+y)] at h
    have h1 := Nat.pow_le_pow_left (show y ≤ x+y by omega) m
    have h2 := Nat.mul_le_mul_left x (Nat.mul_le_mul_right (x+y) h1)
    rw [show (x+y)*(y^m*x) = x*(y^m*(x+y)) by ac_rfl,
        ← Nat.pow_succ y] at h
    rw [← Nat.pow_succ] at h2
    rw [Nat.succ_mul,Nat.add_mul (m*x)]
    simp only [Nat.succ_eq_add_one] at h h2 ⊢
    omega

private theorem close_sum (hx : 0 < x) (h : 2*m*x ≤ x+y) :
    (x+y)^m ≤ 2*y^m := by
  have hh := Nat.mul_le_mul_right ((x+y)^m) h
  rw [Nat.mul_assoc 2, Nat.mul_assoc 2, Nat.mul_comm (x+y)] at hh
  have hg := geometric x y m
  apply Nat.le_of_mul_le_mul_left _ (show 0 < x+y by omega)
  rw [Nat.mul_left_comm (x+y) 2,Nat.mul_comm (x+y) ((x+y)^m)]
  omega

/-- For y ≥ 12d, an optimal addition x+y, x ≤ y, costs at least
1-1/d units of defect over y. -/
theorem large_addition (hx : 0 < x) (hxy : x ≤ y) (hd : 1 ≤ d) (hy : 12*d ≤ y) :
    3^(d-1)*((x+y)^3)^d ≤ (3^C x)^d*(y^3)^d := by
  by_cases h : x ≤ 2
  · have hh := close_sum (y := y) (m := 3*d) hx (by
      have := Nat.mul_le_mul_left (2*(3*d)) h
      rw [← Nat.mul_assoc 2 3 d] at this ⊢
      omega)
    rw [← Nat.pow_mul,← Nat.pow_mul y]
    have h1 : 3^(d-1)*2 ≤ (3^C x)^d := by
      apply Nat.le_trans (Nat.mul_le_mul_left _ (by decide : 2 ≤ 3))
      rw [← Nat.pow_succ, show (d-1).succ = d by omega,← Nat.pow_mul]
      exact pm (Nat.le_mul_of_pos_left d (cp hx))
    exact Nat.le_trans (Nat.mul_le_mul_left _ hh)
      (by rw [← Nat.mul_assoc]; exact Nat.mul_le_mul_right _ h1)
  have hc : 3 ≤ C x := leC hx (lowerBound_of_cube
    (Nat.lt_of_lt_of_le (by decide : 3^2 < 3^3) (Nat.pow_le_pow_left (by omega) _)))
  have hh : 3*(x+y)^3 ≤ 3^C x*y^3 := by
    have h1 := Nat.pow_le_pow_left (show x+y ≤ 2*y by omega) 3
    rw [Nat.mul_pow] at h1
    have h2 := Nat.mul_le_mul_right (y^3) (pm hc)
    change (x+y)^3 ≤ 8*y^3 at h1
    change 27*y^3 ≤ _ at h2
    omega
  have he := Nat.pow_le_pow_left hh d
  rw [Nat.mul_pow,Nat.mul_pow] at he
  exact Nat.le_trans (Nat.mul_le_mul_right _ (pm (by omega : d-1 ≤ d))) he

def Score (n d z : Nat) := z*(n^3)^d ≤ (3^C n)^d

theorem Score.base (hn : 0 < n) (d : Nat) : Score n d 1 := by
  unfold Score; rw [Nat.one_mul]; exact Nat.pow_le_pow_left (cube hn) _

theorem Score.product (hx : Score x d z) (hy : Score y d u)
    (hc : C (x*y) = C x+C y) : Score (x*y) d (z*u) := by
  unfold Score at *
  rw [hc,Nat.pow_add,Nat.mul_pow,Nat.mul_pow,Nat.mul_pow,
    show z*u*((x^3)^d*(y^3)^d) = z*(x^3)^d*(u*(y^3)^d) by ac_rfl]
  exact Nat.mul_le_mul hx hy

theorem Score.add (hy : Score y d z) (hc : C (x+y) = C x+C y)
    (h : u*((x+y)^3)^d ≤ (3^C x)^d*(y^3)^d) : Score (x+y) d (u*z) := by
  unfold Score at *
  rw [hc,Nat.pow_add,Nat.mul_pow,Nat.mul_comm u z,Nat.mul_assoc]
  apply Nat.le_trans (Nat.mul_le_mul_left _ h)
  rw [Nat.mul_left_comm]
  exact Nat.mul_le_mul_left _ hy

theorem Score.tick (hy : Score y 6 z) (hc : C (x+y) = C x+C y)
    (hx : 0 < x) (hxy : x ≤ y) (hn : 4 ≤ x+y) : Score (x+y) 6 (2*z) := by
  apply hy.add hc
  rw [← Nat.mul_pow]
  exact gap (gains hx hxy hn)

theorem Score.bound (hs : Score n d z) (hn : 0 < n) (hb : DefectLe n D) :
    z ≤ 3^(D*d) := by
  have hh := Nat.le_trans hs (Nat.pow_le_pow_left hb d)
  rw [Nat.mul_pow, ← Nat.pow_mul 3] at hh
  exact Nat.le_of_mul_le_mul_right hh (Nat.pow_pos (Nat.pow_pos hn))

theorem Score.count (hs : Score n (D+2) (3^((D+1)*j))) (hn : 0 < n) (hb : DefectLe n D) :
    j ≤ D+1 := by
  have hh := hs.bound hn hb
  apply Nat.le_of_not_gt; intro he
  have : D*(D+2) < (D+1)*j := Nat.lt_of_lt_of_le
    (Nat.mul_lt_mul_of_pos_right (Nat.lt_succ_self D) (by omega))
    (Nat.mul_le_mul_left _ he)
  exact Nat.not_lt_of_ge hh (Nat.pow_lt_pow_right (by decide) this)

theorem Score.size (hs : Score n 6 (2^t)) (hn : 0 < n) (hb : DefectLe n D) :
    t ≤ 12*D := by
  have hh := Nat.le_trans (hs.bound hn hb)
    (Nat.pow_le_pow_left (by decide : 3 ≤ 2^2) _)
  rw [← Nat.pow_mul,show 2*(D*6) = 12*D by omega] at hh
  exact Nat.le_of_not_gt (fun he => Nat.not_lt_of_ge hh (Nat.pow_lt_pow_right (by decide) he))

end IntegerComplexity.Atlas.Exponential
