import IntegerComplexity
open IntegerComplexity.Atlas
namespace Audit

-- R-0359. The original domain permits l = 0, es = [].
theorem impossible (G : Nat) (P : Nat → Nat → Nat) : ¬ L1StarAt G P := by
  intro h
  have bad := h [] 0 (by trivial) (by simp) (by trivial)
  change 3 * P 0 1 + C 12 + 3 ≤ C (3^(P 0 1)*12 + 4) at bad
  generalize P 0 1 = k at bad
  have hc : 6 ≤ C 12 := by
    have e := cube (n := 12) (by decide)
    apply Nat.le_of_not_gt
    intro hlow
    have h5 := pm (show C 12 ≤ 5 by omega)
    omega
  have eq : 3^k * 12 + 4 = 4 * (3^(k+1)+1) := by
    rw [Nat.pow_succ, Nat.mul_add, Nat.mul_comm 4 (3^k * 3)]
    omega
  rw [eq] at bad
  have := cm (a := 4) (b := 3^(k+1)+1) (by decide) (by omega)
  have := cu (n := 4) (by decide)
  have := pow_add_one_cost k
  omega

-- A formulation purely in terms of actual expression costs.
theorem drop_of_unstable {n : Nat} (u : Unstable n) :
    0 < n ∧ ∃ j, 0 < j ∧ C (3^j*n) < C n + 3*j := by
  obtain ⟨hn, hu⟩ := u
  have h := attains n
  have hp := price hn (K n)
  refine ⟨hn,K n,?_,by omega⟩
  apply Nat.pos_of_ne_zero
  intro e
  rw [e,Lzero] at h
  omega

theorem count :
    ∃ B : Nat, ∀ X ≥ B, ∃ l : List Nat, l.Nodup ∧
    (len3 X)^(len3 (len3 X) / 60 - 5) ≤ l.length^2 ∧
    ∀ n ∈ l, n ≤ X ∧ 0 < n ∧ ∃ j, 0 < j ∧ C (3^j*n) < C n + 3*j := by
  obtain ⟨B,hB⟩ := super_unstable
  refine ⟨B,fun X hX => ?_⟩
  obtain ⟨l,h1,h2,h3⟩ := hB X hX
  exact ⟨l,h1,h2,fun n hn => ⟨(h3 n hn).2,drop_of_unstable (h3 n hn).1⟩⟩

theorem progressions (q ρ L B : Nat) (hq : 0 < q) :
    ∃ M ≥ B, ρ ≤ M ∧ M % q = ρ % q ∧ ∀ i < L,
    0 < M+q*i ∧ ∃ j, 0 < j ∧ C (3^j*(M+q*i)) < C (M+q*i) + 3*j := by
  obtain ⟨m,hm,hr,h⟩ := unstable_runs_progression q ρ L (B+ρ) hq
  exact ⟨m,by omega,by omega,hr,fun i hi => drop_of_unstable (h i hi)⟩

theorem stableAP (q ρ L B : Nat) (hq : 0 < q) :
    ∃ M ≥ B, ρ ≤ M ∧ M % q = ρ % q ∧ ∀ i < L,
    0 < M+q*i ∧ ∀ j, C (3^j*(M+q*i)) = C (M+q*i) + 3*j := by
  obtain ⟨m,hm,hr,h⟩ := stable_runs_progression q ρ L (B+ρ) hq
  refine ⟨m,by omega,by omega,hr, fun i hi => ?_⟩
  obtain ⟨hn,he⟩ := h i hi
  refine ⟨hn,fun j => ?_⟩
  have := star_le (m+q*i) j
  have := price hn j
  have := scale hn j
  omega

-- No K or star in the target. An actual strict drop at or after h.
def Late (n h D : Nat) : Prop :=
  0 < n ∧ ∃ j ≥ h, C (3^j*n) < C (3^(j-1)*n)+3 ∧
    3^(C (3^j*n)) ≤ 3^(D+3*j)*n^3 ∧
    ∀ i ≥ j, C (3^i*n) + 3*j = C (3^j*n) + 3*i

theorem late {n h D : Nat} (hn : 0 < n) (hp : 0 < h) (hk : h ≤ K n)
    (hs : 3^(star n) ≤ 3^D*n^3) : Late n h D := by
  have he := price hn (K n)
  rw [attains] at he
  refine ⟨hn,K n,hk,?_,?_,?_⟩
  · have hlt : star n < L n (K n-1) := by
      apply Nat.lt_of_le_of_ne (star_le n _)
      intro e
      have := first e.symm
      omega
    have := price hn (K n-1)
    omega
  · rw [he,Nat.pow_add,Nat.pow_add,Nat.mul_right_comm (3^D)]
    exact Nat.mul_le_mul_right _ hs
  · intro i hi
    rw [price hn i,tail hn hi]
    omega

theorem nine (X : Nat) : ∃ n ≥ X, Late n 9 9 := by
  obtain ⟨n,hx,hk,hs⟩ := cubic_family 3 1 3 (X+1) (by decide) (by decide) (by decide) (by decide)
  exact ⟨n,by omega,late (by omega) (by decide) hk hs⟩

theorem cubic (t X : Nat) (ht : 1 ≤ t) :
    ∃ n ≥ X, Late n (t*(2*t+1)*(2*t)) (6*t+2) := by
  obtain ⟨n,hx,hk,hs,_⟩ := cubic_t2_two t (X+1) ht
  exact ⟨n,by omega,late (by omega) (Nat.mul_pos (Nat.mul_pos ht (by omega)) (by omega)) hk hs⟩

end Audit
#print axioms Audit.impossible
#print axioms Audit.count
#print axioms Audit.progressions
#print axioms Audit.stableAP
#print axioms Audit.nine
#print axioms Audit.cubic
