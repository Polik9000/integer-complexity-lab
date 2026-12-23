import IntegerComplexity.Atlas.Primes
import IntegerComplexity.Atlas.Roots

namespace IntegerComplexity.Atlas

/-- An independent statement of the conclusion solely in terms of trees.
Both costs are attained minima. This type mentions no project cost function. -/
theorem tree_family (d : Nat → Nat) (hd : ∃ H, ∀ j, H < j → d j = 0) :
    ∃ a b k₀ : Nat, 0 < a ∧ 0 < b ∧ 0 < k₀ ∧ ¬3 ∣ b ∧
      ∀ k, k₀ ≤ k → ∀ j : Nat, 1 ≤ j →
        let n := a * 3^k + b
        ∃ e f : Expr, e.eval = 3^(j-1)*n ∧ f.eval = 3^j*n ∧
          (∀ x : Expr, x.eval = 3^(j-1)*n → e.ones ≤ x.ones) ∧
          (∀ y : Expr, y.eval = 3^j*n → f.ones ≤ y.ones) ∧
          e.ones+3 = f.ones+d j := by
  obtain ⟨a,b,k₀,ha,hb,hk,hu,h⟩ := fixed_family d hd
  refine ⟨a,b,k₀,ha,hb,hk,hu,fun k hle j hj => ?_⟩
  have hn : 0 < a*3^k+b := by omega
  obtain ⟨⟨e,he,hce⟩,hm⟩ := expression_min (pos hn (j-1))
  obtain ⟨⟨f,hf,hcf⟩,hn'⟩ := expression_min (pos hn j)
  exact ⟨e,f,he,hf,by rw [hce]; exact hm,by rw [hcf]; exact hn',
    by rw [hce,hcf]; exact h k hle j hj⟩

theorem zero_iff {n : Nat} (hn : 0 < n) : K n = 0 ↔ Delta n = 0 := by
  unfold Delta
  have := starC n
  constructor
  · intro h
    have := tail hn (j := 0) (by omega)
    rw [Lzero] at this
    omega
  · intro h
    have := first (show L n 0 = star n by rw [Lzero]; omega)
    omega

theorem pair_iff (h G : Nat) :
    (∀ N, ∃ n, N < n ∧ ¬3 ∣ n ∧ K n = h ∧ Delta n = G) ↔
      (h = 0 ∧ G = 0) ∨ (0 < h ∧ 0 < G) := by
  constructor
  · intro H
    obtain ⟨n,hn,_,hk,hd⟩ := H 0
    have := zero_iff hn
    omega
  · rintro (⟨rfl,rfl⟩ | ⟨hh,hg⟩)
    · intro N
      obtain ⟨n,hn,hu,hr⟩ := characterization (fun _ => 0) |>.mp ⟨0,fun _ _ => rfl⟩ N
      have hk := (last_iff hr 0).mpr (fun _ _ => rfl)
      have hk' : K n = 0 := by omega
      exact ⟨n,hn,hu,hk',(zero_iff hr.1).mp hk'⟩
    · exact pairs hh hg

theorem power_cost {i : Nat} (hi : 0 < i) : C (3^i) = 3*i := by
  have h3 : C 3 = 3 := Nat.le_antisymm (cu (by decide)) (leC (by decide) (lowerBound_of_cube (by decide : 3^2 < 3^3)))
  obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.ne_of_gt hi)
  have := scale (by decide : 0 < 3) j
  have hl := scale_lb (by decide : 0 < 1) (j+1)
  rw [Nat.mul_one] at hl
  rw [Nat.pow_succ] at hl ⊢
  omega

theorem one_case : C 1 = 1 ∧ star 1 = 0 ∧ K 1 = 1 ∧ Delta 1 = 1 := by
  have he : L 1 1 = star 1 := by
    unfold L
    rw [Nat.mul_one,power_cost (by decide),star_one]
  have hk := first he
  have hne : K 1 ≠ 0 := by
    intro h
    have hh := attains 1
    rw [h,Lzero,one,star_one] at hh
    contradiction
  exact ⟨one,star_one,by omega,by rw [Delta,one,star_one]⟩

end IntegerComplexity.Atlas
