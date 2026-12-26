import IntegerComplexity.Atlas.Stable

/-!
# Atlas II, loop T0048: factors of a leader

`3^j*n` with `L n j = star n` is a *minimizer* for `n`; with `j = K n` it is the *leader* (first minimizer).

* `min_split`: if the cost of a minimizer splits as `C (3^v1*u1) + C (3^v2*u2)` with
  `n = 3^e*(u1*u2)` and `v1 + v2 = j + e` (a tight product `3^j*n = (3^v1*u1)*(3^v2*u2)`), then each factor
  is a minimizer for its own part: `L u1 v1 = star u1` and `L u2 v2 = star u2`. Applied repeatedly, every
  terminal factor `3^v*u` of a leader satisfies `δ(3^v u) = δ_st(u)` (T0048 Lemma 1 (c)).
* `leader_no_three`: a leader `3^(K n)*n` with `K n ≥ 1` is never a tight product `3*(3^(K n-1)*n)`
  (T0048 Lemma 1 (a)).
-/

namespace IntegerComplexity.Atlas

theorem min_split {n j v1 v2 u1 u2 e : Nat} (hu1 : 0 < u1) (hu2 : 0 < u2)
    (hn : n = 3^e*(u1*u2)) (hj : L n j = star n) (hv : v1 + v2 = j + e)
    (hC : C (3^j*n) = C (3^v1*u1) + C (3^v2*u2)) :
    L u1 v1 = star u1 ∧ L u2 v2 = star u2 := by
  have hu : 0 < u1*u2 := Nat.mul_pos hu1 hu2
  have hn0 : 0 < n := by rw [hn]; exact Nat.mul_pos (pp e) hu
  have h1 := price hn0 j
  rw [hj] at h1
  rw [price hu1, price hu2] at hC
  have hs : star n = star (u1*u2) + 3*e := by rw [hn]; exact star_scale hu e
  have hm := star_mul hu1 hu2
  have a1 := star_le u1 v1
  have a2 := star_le u2 v2
  omega

theorem leader_no_three {n : Nat} (hn : 0 < n) (hK : 0 < K n) :
    C (3^(K n)*n) < 3 + C (3^(K n - 1)*n) := by
  apply Nat.lt_of_not_ge
  intro h
  have p1 := price hn (K n)
  have p2 := price hn (K n - 1)
  rw [attains] at p1
  have hle : L n (K n - 1) ≤ star n := by omega
  have heq : L n (K n - 1) = star n := Nat.le_antisymm hle (star_le n _)
  have := first heq
  omega

end IntegerComplexity.Atlas

#print axioms IntegerComplexity.Atlas.min_split
#print axioms IntegerComplexity.Atlas.leader_no_three
