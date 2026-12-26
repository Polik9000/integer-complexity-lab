import IntegerComplexity.Atlas2.Exponential.Paper

/-! The recurrence from T0049 in its original step variables.
The initial argument d represents D_prev + 1, so that D₀ = -1 is d = 0.
The final argument U is unshifted. Every step has X = 3^i T. Allowing
the positive i to vary freely also covers nondecreasing exponents. -/
namespace IntegerComplexity.Atlas.Exponential

inductive DChain : Seeds → Nat → Nat → Nat → Nat → Prop
  | last {l : Seeds} {d U i T : Nat} :
      0 < i → 0 < U → 3^i*T+d = A l*U+1 →
      DChain l d U (s T) (loss l)
  | peel {l p q : Seeds} {d D U i T c f : Nat} :
      Part l p q → p ≠ [] → 0 < i → 0 < D → 3^i*T+d = A p*D+1 →
      DChain q (D+1) U c f → DChain l d U (s T+c) (loss p+f)

variable {l p q : Seeds} {d D U i c f n h C₀ : Nat}

theorem DChain.end_pos (chain : DChain l d U c f) : 0 < U := by
  induction chain with
  | last _ hu _ => exact hu
  | peel _ _ _ _ _ _ ih => exact ih

/-- Telescoping the product factors preserves the entire digit sum. -/
theorem DChain.fold (chain : DChain l d U c f) :
    ∃ y, Flow l y c f ∧ y+d = A l*U+1 := by
  induction chain with
  | @last l d U i T hi hu e =>
    refine ⟨3^i*T,?_,e⟩
    simpa [sp] using Flow.put (x := 3^i*T) (Part.all l) Flow.done
  | @peel l p q d D U i T c f part _ _ _ e _ ih =>
    obtain ⟨y,flow,eq⟩ := ih
    refine ⟨3^i*T+A p*y,by simpa only [sp] using Flow.put (x := 3^i*T) part flow,?_⟩
    have he : y+D = A q*U := by omega
    rw [part.prod,Nat.mul_assoc,← he,Nat.mul_add]
    omega

/-- Z at any cut after a nonempty prefix. The second disjunct is the
cut immediately after the final step, with zero steps left to charge. -/
theorem Z_recurrence (hu : 0 < U) (hn : U < 3^n) (hp : 0 < h) (hc : 0 < C₀)
    (hl : coeff l < 3^h) (hs : Separated (gamma l.length h n C₀) l)
    (part : Part l p q) (hne : p ≠ []) {c₁ f₁ : Nat}
    (pre : DChain p 0 D c₁ f₁)
    (post : DChain q (D+1) U c f ∨ q = [] ∧ D = U ∧ c = 0 ∧ f = 0)
    (cheap : c₁+c ≤ C₀) :
    let v := paperPad l.length h C₀
    Windows v (starWidth l.length h n v) q D := by
  obtain ⟨x,front,eq⟩ := pre.fold
  rw [Nat.add_zero] at eq
  subst x
  rcases post with chain | ⟨rfl,rfl,rfl,rfl⟩
  · obtain ⟨y,back,e⟩ := chain.fold
    exact Z_cut hu hn hp hc hl hs part hne pre.end_pos front back (by omega) cheap
  · exact Z_cut hu hn hp hc hl hs part hne pre.end_pos front Flow.done (by simp [A]) cheap

/-- (N) for the D-recurrence, all orders. c includes the final s(T)
even for a residual product of one. f includes zero for that group. -/
theorem N_recurrence (hu : 0 < U) (hn : U < 3^n) (hp : 0 < h)
    (hl : coeff l < 3^h) (hr : 2 ≤ l.length)
    (hs : Separated (gamma l.length h n (s U+1+loss l)) l)
    (chain : DChain l 0 U c f) : s U+2+f ≤ c := by
  cases chain with
  | @last _ _ _ i T hi _ e =>
    have hne : l ≠ [] := by intro he; simp [he] at hr
    have hd : 3 ∣ 3^i := by simpa using Nat.pow_dvd_pow 3 hi
    have hh := theorem_N hu hn hp hl hr hs (Part.all l) hne Flow.done
      (x := 3^i*T) (by simpa using e) (Nat.dvd_mul_right_of_dvd hd T)
    simpa [sp] using hh
  | @peel _ p q _ D _ i T c f part hne hi _ e tail =>
    obtain ⟨y,flow,he⟩ := tail.fold
    have eq : y+D = A q*U := by omega
    have hd : 3 ∣ 3^i := by simpa using Nat.pow_dvd_pow 3 hi
    have hh := theorem_N hu hn hp hl hr hs part hne flow (x := 3^i*T)
      (by rw [part.prod,Nat.mul_assoc,← eq,Nat.mul_add]; omega)
      (Nat.dvd_mul_right_of_dvd hd T)
    rwa [sp] at hh

end IntegerComplexity.Atlas.Exponential
