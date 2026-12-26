import IntegerComplexity.Atlas2.Runs

/-! The combinatorial step of the weight bound (T0031 Věta W, T0035).

If `m = Σ cᵢ·3^eᵢ` (a polynomial with nonnegative coefficients evaluated at powers of 3), then
`s m ≤ Σ s cᵢ`, and if every coefficient is `< 3^B`, then `s m ≤ (#terms)·2B`. In Věta W the number of terms is at most
`2^(k-1)` (degree `≤ k-1`, multilinear) and `B ≤ c_α k² + 1` (Lemma W2); those two inputs come from Altman's covering
theorem and are not formalized here. -/
namespace IntegerComplexity.Atlas

theorem s_sum_terms : ∀ ts : List (Nat × Nat),
    s ((ts.map (fun p => p.1 * 3^p.2)).sum) ≤ (ts.map (fun p => s p.1)).sum
  | [] => by simp
  | p :: t => by
    simp only [List.map_cons, List.sum_cons]
    have h1 := sa (p.1 * 3^p.2) ((t.map (fun p => p.1 * 3^p.2)).sum)
    have h2 : s (p.1 * 3^p.2) = s p.1 := by rw [Nat.mul_comm, sp]
    have h3 := s_sum_terms t
    omega

theorem s_terms_bound (B : Nat) : ∀ ts : List (Nat × Nat), (∀ p ∈ ts, p.1 < 3^B) →
    s ((ts.map (fun p => p.1 * 3^p.2)).sum) ≤ ts.length * (2*B) := by
  intro ts h
  have key : ∀ ts : List (Nat × Nat), (∀ p ∈ ts, p.1 < 3^B) →
      (ts.map (fun p => s p.1)).sum ≤ ts.length * (2*B) := by
    intro ts
    induction ts with
    | nil => intro _; simp
    | cons p t ih =>
      intro h
      simp only [List.map_cons, List.sum_cons, List.length_cons]
      have hp := h p (by simp)
      have h1 := s_le_len3 p.1
      have h2 : len3 p.1 ≤ B := len3_le_iff.mpr hp
      have h3 := ih (fun q hq => h q (List.mem_cons_of_mem _ hq))
      rw [Nat.succ_mul]
      omega
  exact Nat.le_trans (s_sum_terms ts) (key ts h)

end IntegerComplexity.Atlas
