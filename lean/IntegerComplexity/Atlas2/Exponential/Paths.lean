import IntegerComplexity.Atlas2.Exponential.Heads
import IntegerComplexity.Atlas2.Exponential.Paper

namespace IntegerComplexity.Atlas.Exponential
variable {l p q r t : Seeds} {b : Seed} {x y z a w v W k B U : Nat}

variable {c f g H T : Nat}

/-- A sequence of peelings. The final T is included even at head one. -/
inductive Route : Seeds → Nat → Nat → Nat → Prop
  | last (l : Seeds) (x : Nat) : Route l x (s x) (loss l)
  | peel {l p q : Seeds} {T y v c f : Nat} :
      Part l p q → p ≠ [] → 0 < y → Route q y c f →
      Route l (T+3^v*(A p*y)) (s T+c) (loss p+f)

theorem Route.flow (h : Route l x c f) : Flow l x c f := by
  induction h with
  | last l x =>
    simpa using Flow.put (x := x) (Part.all l) Flow.done
  | @peel l p q T y v c f d _ _ _ ih =>
    rw [Nat.mul_left_comm (3^v) (A p)]
    exact .put d (ih.scale v)

def CC (l : Seeds) (x g : Nat) := ∀ c f, Route l x c f → g+f ≤ c

theorem below_wrap {n h : Nat} (hu : 0 < U) (hU : U < 3^n) (hp : 0 < h)
    (hc : coeff l < 3^h) (hl : 2 ≤ l.length)
    (hs : Separated (gamma l.length h n (s U+1+loss l)) l)
    (h : 3^k*x = A l*U+1) (hk : 0 < k) : CC l x (s U+2) := by
  have hd : 3 ∣ 3^k := by simpa using Nat.pow_dvd_pow 3 hk
  intro c f route
  cases route with
  | last =>
    have hn : l ≠ [] := by intro he; simp [he] at hl
    have hh := theorem_N hu hU hp hc hl hs (Part.all l) hn Flow.done
      (x := 3^k*x) (by simpa using h) (Nat.dvd_mul_right_of_dvd hd x)
    simpa using hh
  | @peel _ p q T y v c f d hn _ r =>
    rw [Nat.mul_add,← Nat.mul_assoc,← Nat.pow_add,
      Nat.mul_left_comm (3^(k+v)) (A p)] at h
    have hh := theorem_N hu hU hp hc hl hs d hn (r.flow.scale (k+v)) h
      (Nat.dvd_mul_right_of_dvd hd T)
    rwa [sp] at hh

/-- Lemma F in disjunctive form. Either a non-seed split already
pays for the full reserve (allowing all remaining losses), or there
is a route whose actual price is charged to the path. -/
theorem path_or_route (path : Path a y z) (ready : Ready H l)
    (ha : a = A l) (hx : x = T+3^w*y) :
    priceSum l + H ≤ s T+z+sig l ∨
    ∃ c f, Route l x c f ∧ priceSum l + c ≤ s T+z+f := by
  induction path generalizing l T w x with
  | stop a =>
    right
    have he : x = T := by simpa using hx
    have hl := (ready l (List.Sublist.refl _)).lower
    rw [ha,he]
    exact ⟨_,_,.last _ _,by omega⟩
  | @plus a t y z ht _ ih =>
    have h1 := ih ready ha (T := T+3^w*t) (w := w) (x := x)
      (by rw [hx,Nat.mul_add,Nat.add_assoc])
    have h2 := sa T (3^w*t)
    rw [sp] at h2
    have := sC ht
    rcases h1 with h1 | ⟨c,f,r,hr⟩
    · left; omega
    · exact .inr ⟨c,f,r,by omega⟩
  | @times u a k y z hu _ _ hy tail ih =>
    by_cases h1 : u = 1
    · subst u; rw [Nat.one_mul] at ha
      have hh := ih ready ha (T := T) (w := w+k) (x := x)
        (by rw [hx,Nat.mul_one,Nat.pow_add,Nat.mul_assoc])
      rcases hh with hh | ⟨c,f,r,hr⟩
      · left; omega
      · exact .inr ⟨c,f,r,by omega⟩
    have hap : 0 < a := by
      have hp := Apos l
      rw [← ha] at hp
      exact Nat.pos_of_mul_pos_left hp
    have hu' := star_le u k
    have hl := loss_le l
    by_cases cheap : star u + star a + loss l ≤ priceSum l + H
    · obtain ⟨p,q,d,hp,hq⟩ :=
        (ready l (List.Sublist.refl _)).factor (by omega) hap ha.symm cheap
      have hne : p ≠ [] := by intro e; rw [e,A] at hp; omega
      have hready : Ready H q := fun t ht => ready t (ht.trans d.flip.sub)
      have hsub := ih hready hq.symm (T := 0) (w := 0) (x := y) (by simp)
      rw [sz] at hsub
      have hlow := (ready p d.sub).lower
      rw [hp] at hlow
      have := d.price
      have := d.stats
      have := loss_le p
      rcases hsub with hsub | ⟨c,f,r,hr⟩
      · left; omega
      right
      have ex : x = T+3^(w+k)*(A p*y) := by
        rw [hx,hp,Nat.pow_add]; ac_rfl
      rw [ex]
      exact ⟨_,_,.peel d hne hy r,by omega⟩
    · have := tail.lower hap
      left; omega

theorem lemma_F (ready : Ready H l) (hh : g + sig l ≤ H) (h : CC l x g) :
    priceSum l + g ≤ F (A l) x := by
  have hp := path_or_route (best (A l) x) ready rfl (T := 0) (w := 0) (x := x) (by simp)
  rw [sz] at hp
  rcases hp with hp | ⟨c,f,r,hr⟩
  · omega
  have := h c f r; omega

end IntegerComplexity.Atlas.Exponential
