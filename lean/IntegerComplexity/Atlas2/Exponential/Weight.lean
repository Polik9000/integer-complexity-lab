import IntegerComplexity.Atlas2.Exponential.Windows

namespace IntegerComplexity.Atlas.Exponential
variable {l p q r t : Seeds} {b : Seed} {x y z a w v W k B U : Nat}

theorem len_pow (v : Nat) : len3 (3^v) ≤ v+1 := by
  apply len3_le_iff.mpr
  exact Nat.pow_lt_pow_right (by decide) (by omega)

private theorem short (hs : 2*span l+W ≤ b.k) (hc : Clean w l x)
    (hw : w ≤ W) : x < 3^b.k :=
  len3_le_iff.mp (by have := hc.bound; omega)

private theorem short_plus (hs : 2*span l+W ≤ b.k) (hc : Clean w l x)
    (hw : w+1 ≤ W) (hv : v+1 ≤ w) : x+3^v < 3^b.k :=
  len3_le_iff.mp (by
    have := hc.bound; have := len_pow v; have := len3_add x (3^v); omega)

private theorem left_eq (b : Seed) (p : Seeds) (x : Nat) :
    A (b::p)*x = 3^b.k*(A p*x)+b.c*(A p*x) := by
  rw [A,Seed.a,Nat.mul_assoc,Nat.add_mul]

private theorem right_eq (b : Seed) (p : Seeds) (i j : Nat) :
    A p*(3^b.k*i+j) = 3^b.k*(A p*i)+A p*j := by
  rw [Nat.mul_add,Nat.mul_left_comm]

/-- At each stripped seed the high copy pays for the previous weight
and the low copy is a positive multiple of its constant. -/
theorem gain (d : Part l p q) (hs : Spread W l) (hx : Clean w q x)
    (hw : mass p + w ≤ W) (hp : 0 < x) : s x + sig p ≤ s (A p*x) := by
  induction d generalizing x with
  | nil => simp [sig,A]
  | @left l p q b d ih =>
    rw [mass] at hw
    have low := (lift_prod d hx).scale b.c
    rw [left_eq,blocks _ (short hs.1 low (by omega)),sig]
    have := ih hs.2 hx (by omega) hp
    have := b.minimum _ (Nat.mul_pos (Apos p) hp)
    omega
  | @right l p q b d ih =>
    obtain ⟨i,j,rfl,hi,hj⟩ := hx
    have hq := d.spans
    rw [right_eq,blocks _ (short hs.1 (lift_prod d hj) hw),
      blocks i (show j < 3^b.k from len3_le_iff.mp (by
        have := hj.bound; have := hs.1; omega))]
    by_cases h : i = 0
    · simp [h] at hp ⊢
      exact ih hs.2 hj hw hp
    have := ih hs.2 hi hw (by omega)
    by_cases h' : j = 0
    · simp [h']; omega
    have := ih hs.2 hj hw (by omega)
    omega

/-- Adding the shifted unit can destroy a whole low block. At least
one unit of weight remains there, and the high copies still pay s x. -/
theorem gain_one (d : Part l p q) (hs : Spread W l) (hx : Clean w q x)
    (hw : mass p + w + 1 ≤ W) (hv : v+1 ≤ w) (hne : p ≠ []) :
    s x + 1 ≤ s (A p*x+3^v) := by
  induction d generalizing x with
  | nil => contradiction
  | @left l p q b d _ =>
    rw [mass] at hw
    have low := (lift_prod d hx).scale b.c
    rw [left_eq,Nat.add_assoc _ _ (3^v),blocks _ (short_plus hs.1 low (by omega) (by omega))]
    have := weight_pos (Nat.add_pos_right (b.c*(A p*x)) (pp v))
    by_cases h : x = 0
    · have : s x = 0 := by rw [h,sz]
      omega
    have := gain d hs.2 hx (by omega) (by omega)
    omega
  | @right l p q b d ih =>
    obtain ⟨i,j,rfl,hi,hj⟩ := hx
    have hq := d.spans
    rw [right_eq,Nat.add_assoc _ _ (3^v),blocks _ (short_plus hs.1 (lift_prod d hj) hw (by omega)),
      blocks i (show j < 3^b.k from len3_le_iff.mp (by
        have := hj.bound; have := hs.1; omega))]
    have := ih hs.2 hj hw hne
    by_cases h : i = 0
    · simp [h]; omega
    have := gain d hs.2 hi (by omega) (by omega)
    omega

/-- A first group of size ≥ 2 loses no singleton contribution. -/
theorem gain_many (d : Part l p q) (hs : Spread W l) (hx : Clean w q x)
    (hw : mass p + w + 1 ≤ W) (hv : v+1 ≤ w) (hne : 2 ≤ p.length)
    (hp : 0 < x) : s x + 1 + sig p ≤ s (A p*x+3^v) := by
  induction d generalizing x with
  | nil => contradiction
  | @left l p q b d _ =>
    rw [mass] at hw
    have low := (lift_prod d hx).scale b.c
    rw [left_eq,Nat.add_assoc _ _ (3^v),blocks _ (short_plus hs.1 low (by omega) (by omega)),sig]
    have := gain d hs.2 hx (by omega) hp
    have h := gain_one (v := v) d hs.2 (hx.scale b.c) (by omega) (by omega)
      (by intro h; simp [h] at hne)
    rw [Nat.mul_left_comm (A p) b.c] at h
    have := b.minimum x hp
    omega
  | @right l p q b d ih =>
    obtain ⟨i,j,rfl,hi,hj⟩ := hx
    have hq := d.spans
    rw [right_eq,Nat.add_assoc _ _ (3^v),blocks _ (short_plus hs.1 (lift_prod d hj) hw (by omega)),
      blocks i (show j < 3^b.k from len3_le_iff.mp (by
        have := hj.bound; have := hs.1; omega))]
    by_cases h : i = 0
    · simp [h] at hp ⊢
      exact ih hs.2 hj hw hne hp
    have := gain d hs.2 hi (by omega) (by omega)
    have := gain_one (v := v) d hs.2 hj hw hv (by intro h; simp [h] at hne)
    omega

end IntegerComplexity.Atlas.Exponential
