import IntegerComplexity.Atlas.Stable

namespace IntegerComplexity.Atlas
variable {x y k n : Nat}

/-- Ternary weight, with the empty expansion at zero. -/
def s (n : Nat) : Nat := if n = 0 then 0 else s (n/3) + n%3
termination_by n
decreasing_by omega

@[simp] theorem sz : s 0 = 0 := by rw [s]; decide
theorem digit (n : Nat) : s n = s (n/3) + n%3 := by
  by_cases hn : n = 0
  · subst n; rfl
  · rw [s, ite_eq_right hn]

theorem low (x r : Nat) (hr : r < 3) : s (3*x+r) = s x+r := by
  rw [digit, show (3*x+r)/3 = x by omega, show (3*x+r)%3 = r by omega]

@[simp] theorem s1 : s 1 = 1 := by rw [digit, show 1/3 = 0 by decide, sz]
@[simp] theorem s2 : s 2 = 2 := by rw [digit, show 2/3 = 0 by decide, sz]
@[simp] theorem triple (x : Nat) : s (3*x) = s x := low x 0 (by decide)
@[simp] theorem sp (k x : Nat) : s (3^k*x) = s x := by
  induction k with
  | zero => simp
  | succ k ih => rw [Nat.pow_succ, Nat.mul_comm _ 3, Nat.mul_assoc, triple, ih]

theorem blocks (x : Nat) (hy : y < 3^k) : s (3^k*x+y) = s x + s y := by
  induction k generalizing y with
  | zero =>
    have : y = 0 := by simp at hy; omega
    simp [this]
  | succ k ih =>
    rw [Nat.pow_succ] at hy ⊢
    rw [show 3^k*3*x+y = 3*(3^k*x+y/3)+y%3 by rw [Nat.mul_add, ← Nat.mul_assoc, Nat.mul_comm 3 (3^k)]; omega,
        low _ _ (by omega), ih (by omega)]
    rw [Nat.add_assoc, ← digit]

theorem split (x k : Nat) : s x = s (x/3^k) + s (x%3^k) := by
  have := blocks (x/3^k) (Nat.mod_lt x (pp k))
  rwa [Nat.div_add_mod] at this

theorem inc (x : Nat) : s (x+1) ≤ s x + 1 := by
  induction x using Nat.strongRecOn with
  | ind x ih =>
    rw [digit (x+1), digit x]
    by_cases h : x%3 = 2
    · have e := ih (x/3) (by omega)
      rw [show (x+1)/3 = x/3+1 by omega]
      omega
    · rw [show (x+1)/3 = x/3 by omega]
      omega

theorem sa (x y : Nat) : s (x+y) ≤ s x + s y := by
  induction x using Nat.strongRecOn generalizing y with
  | ind x ih =>
    by_cases h : x = 0
    · simp [h]
    have hi := ih (x/3) (by omega) (y/3)
    rw [digit (x+y), digit x, digit y]
    by_cases hc : x%3 + y%3 < 3
    · rw [show (x+y)/3 = x/3+y/3 by omega]; omega
    · have := inc (x/3+y/3)
      rw [show (x+y)/3 = x/3+y/3+1 by omega]
      omega

theorem repeat_add (x r : Nat) : s (r*x) ≤ r*s x := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [Nat.succ_mul, Nat.succ_mul]
    exact Nat.le_trans (sa _ _) (Nat.add_le_add_right ih _)

theorem sm (x y : Nat) : s (x*y) ≤ s x*s y := by
  induction x using Nat.strongRecOn with
  | ind x ih =>
    by_cases h : x = 0
    · simp [h]
    have hi := ih (x/3) (by omega)
    rw [digit x, Nat.add_mul,
        show x*y = 3*(x/3*y)+x%3*y by rw [← Nat.mul_assoc, ← Nat.add_mul, Nat.div_add_mod]]
    apply Nat.le_trans (sa _ _)
    rw [triple]
    exact Nat.add_le_add hi (repeat_add y _)

theorem sw (n : Nat) : s n ≤ n := by
  induction n with
  | zero => simp
  | succ n ih => exact Nat.le_trans (inc n) (Nat.succ_le_succ ih)

theorem sl (h : x < 3^k) : s x ≤ 2*k := by
  induction k generalizing x with
  | zero => simp at h; simp [h]
  | succ k ih =>
    rw [Nat.pow_succ] at h
    have := ih (x := x/3) (by omega)
    rw [digit]
    omega

theorem full (k : Nat) : s (3^k-1) = 2*k := by
  induction k with
  | zero => exact sz
  | succ k ih =>
    have := pp k
    rw [Nat.pow_succ, show 3^k*3-1 = 3*(3^k-1)+2 by omega, low _ _ (by decide), ih]
    omega

theorem borrow {a b x y k : Nat} (h : x+y = 3^k*a+b) (hb : b < x) :
    2*k ≤ s y + s (x-b-1) := by
  have he : y+(x-b-1) = 3^k*(a-1)+(3^k-1) := by
    have hp := pp k
    cases a with
    | zero => simp at h; omega
    | succ a => rw [Nat.mul_succ] at h; simp; omega
  have ha := sa y (x-b-1)
  rw [he, blocks _ (by have := pp k; omega), full] at ha
  omega

theorem sC (hn : 0 < n) : s n ≤ C n := by
  by_cases hn3 : n < 3
  · have := cp hn
    have he := cube hn
    have := sw n
    by_cases h : C n < n
    · rw [show C n = 1 by omega, show n = 2 by omega] at he; contradiction
    · omega
  suffices ∀ k n : Nat, n^3 ≤ 3^k → s n ≤ k+1 ∧ (3 ≤ n → s n ≤ k) from (this _ _ (cube hn)).2 (by omega)
  intro k
  induction k using Nat.strongRecOn with
  | ind k ih =>
    intro n h
    by_cases hl : n < 3
    · have := sw n
      by_cases hk : k = 0
      · rw [hk] at h
        have h2 : n < 2 := Nat.lt_of_not_ge fun he =>
          Nat.not_le_of_lt (by decide : 3^0 < 2^3) (Nat.le_trans (Nat.pow_le_pow_left he 3) h)
        omega
      · omega
    have hk : 3 ≤ k := Nat.le_of_not_gt fun hlt =>
      Nat.not_lt_of_ge (Nat.le_trans (Nat.pow_le_pow_left (show 3 ≤ n by omega) 3) h)
        (Nat.pow_lt_pow_right (by decide) hlt)
    have hq : (n/3)^3 ≤ 3^(k-3) := by
      apply Nat.le_of_mul_le_mul_left (c := 3^3) _ (by decide)
      rw [← Nat.mul_pow, ← Nat.pow_add, Nat.add_sub_of_le hk]
      exact Nat.le_trans (Nat.pow_le_pow_left (by omega) _) h
    have := ih (k-3) (by omega) _ hq
    rw [digit n]
    omega

end IntegerComplexity.Atlas
