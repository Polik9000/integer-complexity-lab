import F5Audit.Content

/-!
# F5 audit: nearby statements are false (sharpness of the encoding)

Derived from `audit_E` alone. If the target had been mis-encoded so loosely that
it said nothing, these refutations could not be proved.
-/

namespace F5Audit

/-- Theorem E with every drop shifted by one is false: already `d = 0` cannot be
realized as `d + 1`, because that would be a constant drop 1 forever. -/
theorem shifted_value_false :
    ¬ ∀ d : Nat → Int, (∀ j : Nat, 1 ≤ j → 0 ≤ d j) → (∃ H : Nat, ∀ j : Nat, H < j → d j = 0) →
      ∃ a b k₀ : Nat, 0 < a ∧ 0 < b ∧ 0 < k₀ ∧ ¬ 3 ∣ b ∧
        ∀ k : Nat, k₀ ≤ k → ∀ j : Nat, 1 ≤ j → ∀ c c' : Nat,
          IsCx (3 ^ (j - 1) * (a * 3 ^ k + b)) c →
          IsCx (3 ^ j * (a * 3 ^ k + b)) c' →
          (c : Int) + 3 - (c' : Int) = d j + 1 := by
  intro h
  obtain ⟨a, b, k₀, ha, -, -, -, hk⟩ := h (fun _ => 0) (fun _ _ => Int.le_refl 0) ⟨0, fun _ _ => rfl⟩
  have hpos : 0 < a * 3 ^ k₀ + b := by
    have := Nat.mul_pos ha (Nat.pow_pos (n := k₀) (by decide : 0 < 3)); omega
  exact no_constant_drop (a * 3 ^ k₀ + b) hpos
    (fun j hj c c' hc hc' => by simpa using hk k₀ (Nat.le_refl _) j hj c c' hc hc')

/-- Why the target constrains only `j ≥ 1`: at `j = 0` the natural-number
subtraction `j - 1` truncates to `0`, both complexities are taken at the same
number, and the "drop" is identically 3. A target quantifying over all `j`
would therefore force `d 0 = 3`, an artefact and not mathematics. -/
theorem index_zero_artefact (n : Nat) (hn : 0 < n) (c c' : Nat)
    (hc : IsCx (3 ^ (0 - 1) * n) c) (hc' : IsCx (3 ^ 0 * n) c') :
    (c : Int) + 3 - (c' : Int) = 3 := by
  obtain ⟨hcx, -, -, -⟩ := audit_E
  have hp : 0 < 3 ^ 0 * n := by simpa using hn
  obtain ⟨e, -, he⟩ := hcx.1 _ hp
  have h1 : c = e := he c (by simpa using hc)
  have h2 : c' = e := he c' hc'
  subst h1; subst h2; omega

/-- The family realizes the requested drops for *every* large exponent with one
fixed pair `(a, b)`: two different exponents give the same drop sequence. -/
theorem same_drops_two_exponents :
    ∃ a b k : Nat, 0 < a ∧ ¬ 3 ∣ b ∧ ∀ c₁ c₁' c₂ c₂' : Nat,
      IsCx (a * 3 ^ k + b) c₁ → IsCx (3 * (a * 3 ^ k + b)) c₁' →
      IsCx (a * 3 ^ (k + 1) + b) c₂ → IsCx (3 * (a * 3 ^ (k + 1) + b)) c₂' →
      (c₁ : Int) - c₁' = (c₂ : Int) - c₂' ∧ (c₁ : Int) + 3 - c₁' = 4 := by
  obtain ⟨-, hsuff, -, -⟩ := audit_E
  obtain ⟨a, b, k₀, ha, -, -, hb, h⟩ := hsuff (pulse 1 4) (fun j _ => pulse_nonneg (by decide) j)
    (pulse_support 1 4)
  refine ⟨a, b, k₀, ha, hb, fun c₁ c₁' c₂ c₂' h1 h1' h2 h2' => ?_⟩
  have e1 := h k₀ (Nat.le_refl _) 1 (Nat.le_refl _) c₁ c₁' (by simpa using h1) (by simpa using h1')
  have e2 := h (k₀ + 1) (by omega) 1 (Nat.le_refl _) c₂ c₂' (by simpa using h2) (by simpa using h2')
  simp [pulse] at e1 e2
  constructor <;> omega

end F5Audit
