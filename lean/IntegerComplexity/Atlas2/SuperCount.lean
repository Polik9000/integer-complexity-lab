import IntegerComplexity.Atlas2.Count

/-! Superpolylogarithmically many unstable numbers (T0029).

`SuperUnstable`: for all large `X` there are at least `W^((V/60 - 5)/2)` distinct unstable numbers `n ≤ X`,
where `W = len3 X ≈ log₃ X` and `V = len3 W ≈ log₃ log₃ X`; i.e. `#U(X) ≥ exp(c (ln ln X)²)` with an explicit
small `c > 0` (stated as `W^(V/60-5) ≤ |l|²`). The proof is the construction of `many_unstable` with the number
of exponents `r = V/60 - 5` growing with `X` and block length `T = 3^(V/2+1)`. -/
namespace IntegerComplexity.Atlas

/-- For all large `X`: at least `√(W^(V/60-5))` distinct unstable `n ≤ X`, `W = len3 X`, `V = len3 W`. -/
def SuperUnstable : Prop :=
  ∃ X₀ : Nat, ∀ X, X₀ ≤ X →
    ∃ l : List Nat, l.Nodup ∧ (len3 X)^(len3 (len3 X) / 60 - 5) ≤ l.length^2 ∧
      ∀ n ∈ l, Unstable n ∧ n ≤ X

theorem lin_le_pow3 : ∀ u, 6 ≤ u → 16*u + 176 ≤ 3^u := by
  intro u hu
  induction u with
  | zero => omega
  | succ u ih =>
    by_cases h : u = 5
    · subst h; decide
    · have := ih (by omega)
      rw [Nat.pow_succ]
      omega

theorem super_unstable : SuperUnstable := by
  refine ⟨3^(3^400), fun X hX => ?_⟩
  obtain ⟨E, hE⟩ : ∃ E, 3^400 = E := ⟨_, rfl⟩
  rw [hE] at hX
  have hX0 : 0 < X := Nat.lt_of_lt_of_le (pp _) hX
  obtain ⟨W, hW⟩ : ∃ W, W = len3 X := ⟨_, rfl⟩
  have hW1 : E < W := by
    apply Nat.lt_of_not_ge
    intro h
    have h1 := len3_le_iff.mp (hW ▸ h)
    have h2 : 3^W ≤ 3^E := pm h
    omega
  have hW0 : 0 < W := Nat.lt_of_le_of_lt (Nat.zero_le _) hW1
  obtain ⟨V, hV⟩ : ∃ V, V = len3 W := ⟨_, rfl⟩
  have hV1 : 400 < V := by
    apply Nat.lt_of_not_ge
    intro h
    have h2 := len3_le_iff.mp (hV ▸ h)
    have h3 : 3^V ≤ 3^400 := pm h
    rw [hE] at h3
    omega
  have hWlo : 3^(V-1) ≤ W := hV ▸ len3_lower hW0
  have hWhi : W < 3^V := hV ▸ lt_len3 W
  obtain ⟨r, hr⟩ : ∃ r, r = V/60 - 5 := ⟨_, rfl⟩
  obtain ⟨H, hH⟩ : ∃ H, H = V/2 + 1 := ⟨_, rfl⟩
  obtain ⟨T, hT⟩ : ∃ T, T = 3^H := ⟨_, rfl⟩
  obtain ⟨A, hA⟩ : ∃ A, A = (3^(2*(r+2)+8))^13 := ⟨_, rfl⟩
  -- A ≤ 3^(V-40)
  obtain ⟨Y, hY⟩ : ∃ Y, Y = 3^(V-40) := ⟨_, rfl⟩
  have hAY : A ≤ Y := by
    rw [hA, hY, ← Nat.pow_mul]
    apply pm
    omega
  -- 8(r+1) * T ≤ 3^31 * Y
  obtain ⟨u, hu⟩ : ∃ u, u = V - 10 - V/2 := ⟨_, rfl⟩
  have hu6 : 6 ≤ u := by omega
  have hlin := lin_le_pow3 u hu6
  have hrT : 8*(r+1)*T ≤ 3^31*Y := by
    have e1 : 8*(r+1) ≤ 3^u := by omega
    have e2 : 3^31*Y = 3^u * 3^H := by
      rw [hY, ← Nat.pow_add, ← Nat.pow_add]
      congr 1
      omega
    rw [e2, hT]
    exact Nat.mul_le_mul_right _ e1
  have hY1 : 1 ≤ Y := by rw [hY]; exact pp _
  have hWY : 3^39*Y ≤ W := by
    have : 3^39*Y = 3^(V-1) := by rw [hY, ← Nat.pow_add]; congr 1; omega
    omega
  obtain ⟨l, hl⟩ : ∃ l, l = 2*A + 2*(3 + (r+1)*T) + 1 := ⟨_, rfl⟩
  obtain ⟨k, hk⟩ : ∃ k, k = A + 3*l + 1 := ⟨_, rfl⟩
  have hkl : k + l + 1 ≤ W - 1 := by
    have : 8*((r+1)*T) = 8*(r+1)*T := by rw [Nat.mul_assoc]
    omega
  refine ⟨famList r T l k, famList_nodup r T l k, ?_, ?_⟩
  · rw [famList_length, ← hW, ← hV]
    -- W^(V/60-5) ≤ W^(r+1) ≤ (3^(2H))^(r+1) = ((3^H)^(r+1))^2
    have e1 : W^(V/60 - 5) ≤ W^(r+1) := Nat.pow_le_pow_right hW0 (by omega)
    have e2 : W ≤ T^2 := by
      rw [hT, ← Nat.pow_mul]
      have : 3^V ≤ 3^(H*2) := pm (by omega)
      omega
    have e3 : W^(r+1) ≤ (T^2)^(r+1) := Nat.pow_le_pow_left e2 _
    have e4 : (T^2)^(r+1) = (T^(r+1))^2 := by
      rw [← Nat.pow_mul, ← Nat.pow_mul, Nat.mul_comm]
    omega
  · intro n hn
    obtain ⟨hun, hn3⟩ := famList_mem r T l k (by rw [hA] at hl; omega) (by rw [hA] at hk; omega) n hn
    refine ⟨hun, ?_⟩
    have h1 := pm (show k+l+1 ≤ len3 X - 1 by omega)
    have h2 := len3_lower hX0
    omega

end IntegerComplexity.Atlas
