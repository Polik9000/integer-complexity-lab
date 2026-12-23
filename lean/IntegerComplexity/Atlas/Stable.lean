import IntegerComplexity.Atlas.Spec

namespace IntegerComplexity.Atlas
variable {a b k n j : Nat}

theorem pp (i : Nat) : 0 < 3^i := Nat.pow_pos (by decide)
theorem grow (i : Nat) : i < 3^i := Nat.lt_pow_self (by decide)
theorem pm {i j : Nat} (h : i ≤ j) : 3^i ≤ 3^j := Nat.pow_le_pow_right (by decide) h
theorem pos (hn : 0 < n) (i : Nat) : 0 < 3^i*n := Nat.mul_pos (pp i) hn
theorem cp (h : 0 < n) : 0 < C n := leC h (lowerBound_one _)
theorem cu (h : 0 < n) : C n ≤ n := C_le (upperBound_self h)

theorem ca (ha : 0 < a) (hb : 0 < b) : C (a+b) ≤ C a + C b :=
  C_le ((exactC ha).1.add (exactC hb).1)
theorem cm (ha : 0 < a) (hb : 0 < b) : C (a*b) ≤ C a + C b :=
  C_le ((exactC ha).1.mul (exactC hb).1)
theorem cube (hn : 0 < n) : n^3 ≤ 3^C n := by
  obtain ⟨e, rfl, he⟩ := (expression_min hn).1
  rw [← he]
  exact e.selfridge

theorem shift (i j n : Nat) : 3^(i+j)*n = 3^i*(3^j*n) := by
  rw [Nat.pow_add, Nat.mul_assoc]

theorem scale (hn : 0 < n) (i : Nat) : C (3^i*n) ≤ C n + 3*i := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [Nat.add_comm i, shift]
    have := cm (pp 1) (pos hn i)
    have h : C (3^1) ≤ 3 := cu (by decide)
    omega

theorem scale_lb (hn : 0 < n) (i : Nat) : 3*i ≤ C (3^i*n) := by
  have h := cube (pos hn i)
  have he : 3^i ≤ 3^i*n := Nat.le_mul_of_pos_right _ hn
  have hle := Nat.le_trans (Nat.pow_le_pow_left he 3) h
  rw [← Nat.pow_mul, Nat.mul_comm i] at hle
  exact Nat.le_of_not_gt fun hlt => Nat.not_lt_of_ge hle (Nat.pow_lt_pow_right (by decide) hlt)

noncomputable def L (n j : Nat) := C (3^j*n) - 3*j

theorem price (hn : 0 < n) (i : Nat) : C (3^i*n) = L n i + 3*i :=
  (Nat.sub_add_cancel (scale_lb hn i)).symm

@[simp] theorem Lzero (n : Nat) : L n 0 = C n := by simp [L]

theorem anti (hn : 0 < n) (h : j ≤ k) : L n k ≤ L n j := by
  obtain ⟨i,rfl⟩ := Nat.exists_eq_add_of_le h
  have e := scale (pos hn j) i
  rw [← shift, Nat.add_comm i, price hn, price hn] at e
  omega

theorem hasMin (n : Nat) : ∃ v, (∃ i, L n i = v) ∧ ∀ i, v ≤ L n i := by
  obtain ⟨v,hv,hm⟩ := least (P := fun v => ∃ i, L n i = v) ⟨_,0,rfl⟩
  exact ⟨v,hv,fun i => hm _ ⟨i,rfl⟩⟩

noncomputable def star (n : Nat) := (hasMin n).choose
noncomputable def K (n : Nat) := (least (hasMin n).choose_spec.1).choose
noncomputable def Delta (n : Nat) := C n - star n

theorem attains (n : Nat) : L n (K n) = star n := (least (hasMin n).choose_spec.1).choose_spec.1
theorem first {i : Nat} (h : L n i = star n) : K n ≤ i :=
  (least (hasMin n).choose_spec.1).choose_spec.2 i h
theorem star_le (n i : Nat) : star n ≤ L n i := (hasMin n).choose_spec.2 i
theorem starC (n : Nat) : star n ≤ C n := by simpa using star_le n 0
theorem tail (hn : 0 < n) (h : K n ≤ j) : L n j = star n :=
  Nat.le_antisymm (by simpa [attains] using anti hn h) (star_le n j)

theorem star_scale (hn : 0 < n) (i : Nat) : star (3^i*n) = star n + 3*i := by
  let j := K n + K (3^i*n)
  have h := price (pos hn i) j
  rw [tail (pos hn i) (show K (3^i*n) ≤ j by unfold j; omega), ← shift,
      price hn, tail hn (by unfold j; omega)] at h
  omega

theorem star_mul (ha : 0 < a) (hb : 0 < b) : star (a*b) ≤ star a + star b := by
  have h := cm (pos ha (K a)) (pos hb (K b))
  rw [price ha, attains, price hb, attains,
      show 3^K a*a*(3^K b*b) = 3^(K a+K b)*(a*b) by rw [Nat.pow_add]; ac_rfl,
      price (Nat.mul_pos ha hb)] at h
  have := star_le (a*b) (K a+K b)
  omega

theorem one : C 1 = 1 := Nat.le_antisymm (cu (by decide)) (cp (by decide))
theorem star_one : star 1 = 0 := by
  have := star_le 1 1
  have h : C 3 ≤ 3 := cu (by decide)
  simp [L] at this
  omega

theorem star_pos (h : 1 < n) : 0 < star n := by
  have hp := price (n := n) (by omega) (K n)
  rw [attains] at hp
  have hg := Nat.mul_lt_mul_of_pos_left h (pp (K n))
  rw [Nat.mul_one] at hg
  have he := Nat.pow_lt_pow_left hg (show 3 ≠ 0 by decide)
  rw [← Nat.pow_mul, Nat.mul_comm (K n)] at he
  have := leC (pos (n := n) (by omega) (K n)) (lowerBound_of_cube he)
  omega

noncomputable def drops (n : Nat) (j : Nat) := L n (j-1) - L n j

theorem actual (hn : 0 < n) : Realizes n (drops n) := by
  refine ⟨hn, fun i => ?_⟩
  rw [price hn, price hn]
  have := anti hn (show i ≤ i+1 by omega)
  simp only [drops, Nat.add_sub_cancel]
  omega

theorem step {d : Nat → Nat} (h : Realizes n d) (i : Nat) :
    L n i = L n (i+1) + d (i+1) := by
  have he := h.2 i
  rw [price h.1, price h.1] at he
  omega

theorem necessary {d : Nat → Nat} (h : Realizes n d) : FiniteSupport d := by
  refine ⟨K n, fun j hj => ?_⟩
  cases j with
  | zero => omega
  | succ i =>
    have he := step h i
    rw [tail h.1 (by omega), tail h.1 (by omega)] at he
    omega

theorem last_iff {d : Nat → Nat} (h : Realizes n d) (r : Nat) :
    K n ≤ r ↔ ∀ j, r < j → d j = 0 := by
  constructor
  · intro hr j hj
    cases j with
    | zero => omega
    | succ i =>
      have he := step h i
      rw [tail h.1 (by omega), tail h.1 (by omega)] at he
      omega
  · intro hz
    have e : ∀ i, L n (r+i) = L n r := by
      intro i
      induction i with
      | zero => rfl
      | succ i ih =>
        rw [Nat.add_succ, ← ih]
        change L n (r+i+1) = _
        have := step h (r+i)
        rw [hz _ (by omega)] at this
        omega
    exact first ((e (K n)).symm.trans (tail h.1 (by omega)))

def total (d : Nat → Nat) : Nat → Nat
  | 0 => 0
  | i+1 => total d i + d (i+1)

theorem telescoping {d : Nat → Nat} (h : Realizes n d) (i : Nat) :
    C n = L n i + total d i := by
  induction i with
  | zero => simp [total]
  | succ i ih => rw [total]; have := step h i; omega

theorem saving {d : Nat → Nat} (h : Realizes n d) (hi : K n ≤ j) :
    Delta n = total d j := by
  have ht := telescoping h j
  rw [tail h.1 hi] at ht
  unfold Delta
  omega

end IntegerComplexity.Atlas
