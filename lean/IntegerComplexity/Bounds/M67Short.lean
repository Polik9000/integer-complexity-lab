import IntegerComplexity.PoC.Selfridge

/-!
A short certificate-free lower bound for M67. The only divisibility scan is
through 256. No factorization, list of costs or external solver is assumed.
-/
namespace IntegerComplexity.M67Short

private abbrev N : Nat := 2^67 - 1
private abbrev T : Nat := N - 1

private theorem mono {i j : Nat} (hi : 1 ≤ i) (h : i ≤ j) : emax i ≤ emax j := by
  induction h with
  | refl => exact Nat.le_refl _
  | @step j h ih =>
    change i ≤ j at h
    change emax i ≤ emax (j+1)
    have := emax_succ j (by omega)
    omega

-- The first differences of emax are nondecreasing from index one.
private theorem convex : ∀ i, 1 ≤ i → 2 * emax (i+1) ≤ emax i + emax (i+2)
  | 0, h => by omega
  | 1, _ => by decide
  | 2, _ => by decide
  | 3, _ => by decide
  | 4, _ => by decide
  | i+5, _ => by
      have := convex (i+2) (by omega)
      show 2 * (3 * emax (i+2+1)) ≤ 3 * emax (i+2) + 3 * emax (i+2+2)
      omega

private theorem diff {i j : Nat} (hi : 1 ≤ i) (h : i ≤ j) :
    emax (i+1) + emax j ≤ emax i + emax (j+1) := by
  induction h with
  | refl => omega
  | @step j h ih =>
    change i ≤ j at h
    change emax (i+1) + emax (j+1) ≤ emax i + emax (j+2)
    have := convex j (by omega)
    omega

private theorem shift (d a b : Nat) (ha : 1 ≤ a) (h : a ≤ b) :
    emax (a+d) + emax b ≤ emax a + emax (b+d) := by
  induction d with
  | zero => exact Nat.le_refl _
  | succ d ih =>
    have := diff (i:=a+d) (j:=b+d) (by omega) (by omega)
    rw [← Nat.add_assoc, ← Nat.add_assoc]
    omega

private theorem addCap (a b : Expr) (s : Nat) (hs : 1 ≤ s)
    (ha : s ≤ a.ones) (hb : s ≤ b.ones) :
    a.eval + b.eval ≤ emax s + emax (a.ones+b.ones-s) := by
  have t := shift (a.ones-s) s b.ones hs hb
  rw [show s + (a.ones-s) = a.ones by omega,
      show b.ones + (a.ones-s) = a.ones+b.ones-s by omega] at t
  exact Nat.le_trans (Nat.add_le_add a.eval_le_emax b.eval_le_emax) t

private theorem sumCap (a b : Expr) :
    a.eval + b.eval ≤ 1 + emax (a.ones+b.ones-1) :=
  addCap a b 1 (by decide) a.ones_pos b.ones_pos

private theorem ratio : ∀ i, 2 ≤ i → 4 * emax i ≤ 3 * emax (i+1)
  | 0, h | 1, h => by omega
  | 2, _ => by decide
  | 3, _ => by decide
  | 4, _ => by decide
  | i+5, _ => by
    have := ratio (i+2) (by omega)
    show 4 * (3 * emax (i+2)) ≤ 3 * (3 * emax (i+2+1))
    omega

private theorem closeSmall {x y : Nat} (hx : x ∣ 18) (hy : y ∣ 18) (h : x*y ∣ T) :
    x*y ∣ 18 := by
  have t := Nat.dvd_gcd (Nat.mul_dvd_mul hx hy) h
  rw [show Nat.gcd (18*18) T = 18 by decide] at t
  exact t

private theorem loss {x k : Nat} (pos : 1 ≤ x) (hk : 2 ≤ k)
    (hx : x ∣ T) (big : ¬ x ∣ 18) (cap : x ≤ 1 + emax (k-1)) :
    5*x ≤ 4*emax k := by
  by_cases small : k ≤ 5
  · have hm := mono (i:=k-1) (j:=4) (by omega) (by omega)
    rw [show emax 4 = 4 by decide] at hm
    have not4 : x ≠ 4 := fun e => (by decide : ¬ 4 ∣ T) (e ▸ hx)
    have not5 : x ≠ 5 := fun e => (by decide : ¬ 5 ∣ T) (e ▸ hx)
    have : x = 1 ∨ x = 2 ∨ x = 3 := by omega
    rcases this with e|e|e <;> subst x <;> exact absurd (by decide) big
  by_cases h6 : k = 6
  · subst k
    change x ≤ 1 + 6 at cap
    change 5*x ≤ 4*9
    omega
  by_cases h7 : k = 7
  · subst k
    have ne : x ≠ 10 := fun e => (by decide : ¬ 10 ∣ T) (e ▸ hx)
    change x ≤ 1 + 9 at cap
    change 5*x ≤ 4*12
    omega
  by_cases h8 : k = 8
  · subst k
    change x ≤ 1 + 12 at cap
    change 5*x ≤ 4*18
    omega
  have r := ratio (k-1) (by omega)
  rw [show k-1+1 = k by omega] at r
  have m := mono (i:=9) (j:=k) (by decide) (by omega)
  rw [show emax 9 = 27 by decide] at m
  omega

private theorem scaled {x y i j s r : Nat} (h : s*x ≤ r*emax i)
    (h' : y ≤ emax j) (hi : 1 ≤ i) (hj : 1 ≤ j) :
    s*(x*y) ≤ r*emax (i+j) := by
  rw [← Nat.mul_assoc]
  apply Nat.le_trans (Nat.mul_le_mul h h')
  rw [Nat.mul_assoc]
  exact Nat.mul_le_mul_left r (emax_mul i j hi hj)

private theorem lossT (e : Expr) (h : e.eval ∣ T) (big : ¬ e.eval ∣ 18) :
    5*e.eval ≤ 4*emax e.ones := by
  induction e with
  | one => exact absurd (by decide) big
  | add a b _ _ =>
    exact loss (Expr.add a b).eval_pos (Nat.add_le_add a.ones_pos b.ones_pos) h big (sumCap a b)
  | mul a b ia ib =>
    change a.eval*b.eval ∣ T at h
    change 5*(a.eval*b.eval) ≤ 4*emax (a.ones+b.ones)
    by_cases ha : a.eval ∣ 18
    · have nb : ¬ b.eval ∣ 18 := fun hb => big (closeSmall ha hb h)
      rw [Nat.mul_comm a.eval b.eval, Nat.add_comm a.ones b.ones]
      exact scaled (ib (Nat.dvd_trans (Nat.dvd_mul_left _ _) h) nb)
        a.eval_le_emax b.ones_pos a.ones_pos
    exact scaled (ia (Nat.dvd_trans (Nat.dvd_mul_right _ _) h) ha)
      b.eval_le_emax a.ones_pos b.ones_pos

-- emax 0 = 1 accommodates an empty product of peeled-off factors.
private theorem prod (i j : Nat) : emax i * emax j ≤ emax (i+j) := by
  by_cases a : i = 0
  · subst i; simp [emax]
  by_cases b : j = 0
  · subst j; simp [emax]
  exact emax_mul i j (by omega) (by omega)

private theorem pair {a b x y c d : Nat} (h : c*a ≤ d*x) (g : c*b ≤ d*y) :
    (c*c)*(a*b) ≤ (d*d)*(x*y) := by
  have t := Nat.mul_le_mul h g
  simpa only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm] using t

-- Peel off factors dividing 18. The gcd test keeps their accumulated value ≤ 18.
private theorem peel (e : Expr) (u s : Nat) (hu : u ∣ 18) (hs : u ≤ emax s)
    (val : u*e.eval = T) (budget : s + e.ones ≤ 128) : False := by
  induction e generalizing u s with
  | one =>
    rw [Expr.eval, Nat.mul_one] at val
    subst u
    exact (by decide : ¬ T ∣ 18) hu
  | add a b _ _ =>
    rw [Expr.eval] at val
    rw [Expr.ones] at budget
    have m := Nat.mul_le_mul_left u (sumCap a b)
    rw [val, Nat.mul_add, Nat.mul_one] at m
    have hu' := Nat.le_of_dvd (by decide : 0 < 18) hu
    have pa := a.ones_pos
    have pb := b.ones_pos
    have z := Nat.le_trans (Nat.mul_le_mul_right (emax (a.ones+b.ones-1)) hs)
      (prod s (a.ones+b.ones-1))
    have z' := mono (i:=s+(a.ones+b.ones-1)) (j:=127) (by omega) (by omega)
    have gap : emax 127 + 18 < T := by decide
    omega
  | mul a b ia ib =>
    rw [Expr.eval] at val
    rw [Expr.ones] at budget
    have va : u*a.eval*b.eval = T := by rw [Nat.mul_assoc, val]
    have vb : u*b.eval*a.eval = T := by rw [Nat.mul_assoc, Nat.mul_comm b.eval, val]
    by_cases ha : a.eval ∣ 18
    · have h := closeSmall hu ha (show u*a.eval ∣ T from ⟨_, va.symm⟩)
      exact ib _ (s+a.ones) h (Nat.le_trans (Nat.mul_le_mul hs a.eval_le_emax)
        (prod s a.ones)) va (by omega)
    by_cases hb : b.eval ∣ 18
    · have h := closeSmall hu hb (show u*b.eval ∣ T from ⟨_, vb.symm⟩)
      exact ia _ (s+b.ones) h (Nat.le_trans (Nat.mul_le_mul hs b.eval_le_emax)
        (prod s b.ones)) vb (by omega)
    have hd : a.eval*b.eval ∣ T := by rw [← val]; exact Nat.dvd_mul_left _ _
    have h := pair (lossT a (Nat.dvd_trans (Nat.dvd_mul_right _ _) hd) ha)
                   (lossT b (Nat.dvd_trans (Nat.dvd_mul_left _ _) hd) hb)
    have m := Nat.mul_le_mul_left u h
    rw [Nat.mul_left_comm u (5*5), Nat.mul_left_comm u (4*4), val] at m
    have z := Nat.le_trans (Nat.mul_le_mul hs (prod a.ones b.ones)) (prod s (a.ones+b.ones))
    have := a.ones_pos
    have z' := mono (by omega) budget
    have gap : 16*emax 128 < 25*T := by decide
    omega

theorem predecessor : LowerBound (2^67 - 2) 129 := by
  intro e h
  have t : 1 * e.eval = T := by rw [Nat.one_mul, h]; rfl
  by_cases small : e.ones ≤ 128
  · exact False.elim (peel e 1 0 (by decide) (by decide) t (by omega))
  omega

private theorem rough {x : Nat} (dvd : x ∣ N) (ne : x ≠ 1) : 257 ≤ x := by
  have scan : (List.range 257).all (fun d => decide (d = 1 ∨ ¬ d ∣ N)) = true := by
    decide +kernel
  by_cases h : x < 257
  · have := of_decide_eq_true (List.all_eq_true.mp scan x (List.mem_range.mpr h))
    exact False.elim ((this.resolve_left ne) dvd)
  omega

private theorem roughBound (e : Expr) (dvd : e.eval ∣ N) (ne : e.eval ≠ 1) :
    256*e.eval ≤ 257*emax (e.ones-1) := by
  induction e with
  | one => exact absurd rfl ne
  | add a b _ _ =>
    have h := rough dvd ne
    rw [Expr.eval] at h
    rw [Expr.eval, Expr.ones]
    have := sumCap a b
    omega
  | mul a b ia ib =>
    rw [Expr.eval] at dvd ne ⊢
    rw [Expr.ones]
    have pa := a.ones_pos
    have pb := b.ones_pos
    by_cases ha : a.eval = 1
    · rw [ha, Nat.one_mul]
      have := b.eval_le_emax
      have := mono (i:=b.ones) (j:=a.ones+b.ones-1) pb (by omega)
      omega
    have da := Nat.dvd_trans (Nat.dvd_mul_right _ _) dvd
    have m : 2 ≤ a.ones := by
      by_cases e1 : a.ones = 1
      · have t := a.eval_le_emax
        rw [e1, show emax 1 = 1 by rfl] at t
        have := rough da ha
        omega
      omega
    rw [show a.ones+b.ones-1 = (a.ones-1)+b.ones by omega]
    exact scaled (ia da ha) b.eval_le_emax (by omega) pb

/-- A direct lower bound, independent of the ranked search and of the Cole factors. -/
theorem lower : LowerBound (2^67 - 1) 130 := by
  intro e
  induction e with
  | one => intro h; exact absurd h (by decide)
  | add a b _ _ =>
    intro h
    rw [Expr.eval] at h
    rw [Expr.ones]
    have pa := a.ones_pos
    have pb := b.ones_pos
    by_cases ha : a.ones = 1
    · have t := a.eval_le_emax
      rw [ha, show emax 1 = 1 by rfl] at t
      have := a.eval_pos
      have := predecessor b (by omega)
      omega
    by_cases hb : b.ones = 1
    · have t := b.eval_le_emax
      rw [hb, show emax 1 = 1 by rfl] at t
      have := b.eval_pos
      have := predecessor a (by omega)
      omega
    by_cases low : a.ones+b.ones ≤ 129
    · have z := addCap a b 2 (by decide) (by omega) (by omega)
      have := mono (i:=a.ones+b.ones-2) (j:=127) (by omega) (by omega)
      have gap : emax 2 + emax 127 < 2^67-1 := by decide
      omega
    omega
  | mul a b ia ib =>
    intro h
    rw [Expr.eval] at h
    rw [Expr.ones]
    by_cases ha : a.eval = 1
    · rw [ha, Nat.one_mul] at h
      have := ib h
      omega
    by_cases hb : b.eval = 1
    · rw [hb, Nat.mul_one] at h
      have := ia h
      omega
    have da : a.eval ∣ N := ⟨_, h.symm⟩
    have db : b.eval ∣ N := by rw [← show a.eval*b.eval = N from h]; exact Nat.dvd_mul_left _ _
    have pa := a.ones_pos
    have pb := b.ones_pos
    have qa := a.eval_le_emax
    have va := rough da ha
    have sa : 2 ≤ a.ones := by
      by_cases ha1 : a.ones = 1
      · rw [ha1, show emax 1 = 1 by rfl] at qa; omega
      omega
    by_cases low : a.ones+b.ones ≤ 129
    · have z := pair (roughBound a da ha) (roughBound b db hb)
      rw [h] at z
      have z' := prod (a.ones-1) (b.ones-1)
      have := mono (i:=(a.ones-1)+(b.ones-1)) (j:=127) (by omega) (by omega)
      have gap : (257*257)*emax 127 < (256*256)*(2^67-1) := by decide
      omega
    omega

end IntegerComplexity.M67Short
