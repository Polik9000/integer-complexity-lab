import F5Audit.Meaning

/-!
# F5 audit: the independent statement has content

Positive regression tests. Everything here is derived from `audit_E : TargetE`
alone (no audited declaration is used), so it shows that `TargetE` is not
vacuous and says what Theorem E is supposed to say.
-/

namespace F5Audit

/-- A finitely supported sequence with a single nonzero value `G` at index `h`. -/
def pulse (h : Nat) (G : Int) (j : Nat) : Int := if j = h then G else 0

theorem pulse_nonneg {h : Nat} {G : Int} (hG : 0 ≤ G) (j : Nat) : 0 ≤ pulse h G j := by
  unfold pulse; split <;> omega

theorem pulse_support (h : Nat) (G : Int) : ∃ H : Nat, ∀ j : Nat, H < j → pulse h G j = 0 :=
  ⟨h, fun j hj => by simp [pulse, show j ≠ h by omega]⟩

/-- Tripling can lower the complexity: some `n` has `‖3n‖ = ‖n‖ - 2`
(drop 5 at the first step). -/
theorem tripling_saves_two : ∃ n c c' : Nat, 0 < n ∧ IsCx n c ∧ IsCx (3 * n) c' ∧ c' + 2 = c := by
  obtain ⟨hcx, hsuff, -, -⟩ := audit_E
  obtain ⟨a, b, k₀, ha, hb, -, -, h⟩ := hsuff (pulse 1 5) (fun j _ => pulse_nonneg (by decide) j)
    (pulse_support 1 5)
  let n := a * 3 ^ k₀ + b
  have hn : 0 < n := by omega
  have h3 : 0 < 3 * n := by omega
  obtain ⟨c, hc, -⟩ := hcx.1 n hn
  obtain ⟨c', hc', -⟩ := hcx.1 (3 * n) h3
  have e := h k₀ (Nat.le_refl _) 1 (Nat.le_refl _) c c'
    (by simpa using hc) (by simpa using hc')
  simp [pulse] at e
  exact ⟨n, c, c', hn, hc, hc', by omega⟩

/-- No positive integer has infinitely many positive drops (constant drop 1). -/
theorem no_constant_drop (n : Nat) (hn : 0 < n) :
    ¬ ∀ j : Nat, 1 ≤ j → ∀ c c' : Nat, IsCx (3 ^ (j - 1) * n) c → IsCx (3 ^ j * n) c' →
      (c : Int) + 3 - (c' : Int) = 1 := by
  intro hall
  obtain ⟨hcx, -, hnec, -⟩ := audit_E
  have hp : ∀ j, 0 < 3 ^ j * n := fun j => Nat.mul_pos (Nat.pow_pos (by decide)) hn
  let c := fun j => (hcx.1 (3 ^ j * n) (hp j)).choose
  have hc : ∀ j, IsCx (3 ^ j * n) (c j) := fun j => (hcx.1 (3 ^ j * n) (hp j)).choose_spec.1
  obtain ⟨-, H, hH⟩ := hnec n hn c hc
  have e1 := hH (H + 1) (by omega)
  have e2 := hall (H + 1) (by omega) (c (H + 1 - 1)) (c (H + 1)) (hc _) (hc _)
  omega

/-- Altman's Question 2.5, last sentence, in the independent vocabulary:
for every bound N there is n > N prime to 3 with a positive drop after
step N (so K(n) > N) and total saving above N (so Δ(n) > N). -/
theorem late_and_large (N : Nat) :
    ∃ n : Nat, N < n ∧ ¬ 3 ∣ n ∧
      ∀ c : Nat → Nat, (∀ j : Nat, IsCx (3 ^ j * n) (c j)) →
        N + 1 < (c N : Int) + 3 - (c (N + 1) : Int) ∧
        N < (c 0 : Int) - ((c (N + 1) : Int) - 3 * (N + 1)) := by
  obtain ⟨-, -, -, hinf⟩ := audit_E
  obtain ⟨n, hN, hu, h⟩ := hinf (pulse (N + 1) (N + 2))
    (fun j _ => pulse_nonneg (by omega) j) (pulse_support _ _) N
  refine ⟨n, hN, hu, fun c hc => ?_⟩
  -- every drop except the one at N+1 vanishes
  have hd : ∀ j, 1 ≤ j → (c (j - 1) : Int) + 3 - (c j : Int) = pulse (N + 1) (N + 2) j :=
    fun j hj => h j hj _ _ (hc _) (hc _)
  have hdrop := hd (N + 1) (by omega)
  simp [pulse] at hdrop
  -- telescoping over steps 1..N: no drops there
  have tele : ∀ i, i ≤ N → (c i : Int) = (c 0 : Int) + 3 * i := by
    intro i hi
    induction i with
    | zero => simp
    | succ i ih =>
      have e := hd (i + 1) (by omega)
      simp [pulse] at e
      have := ih (by omega)
      push_cast
      omega
  have tN := tele N (Nat.le_refl _)
  constructor <;> omega

end F5Audit
