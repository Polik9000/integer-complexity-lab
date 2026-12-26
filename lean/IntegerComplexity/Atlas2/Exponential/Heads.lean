import IntegerComplexity.Atlas2.Exponential.Core

namespace IntegerComplexity.Atlas.Exponential
variable {l p q r t : Seeds} {b : Seed} {x y z a w v W k B U : Nat}

variable {H m u i : Nat}

/-- Lemma P(i) and the contrapositive of P(ii), with losses moved
to the other side so subtraction never truncates. -/
structure Head (H : Nat) (l : Seeds) : Prop where
  lower : priceSum l ≤ star (A l) + loss l
  cheap : ∀ u i, 1 < u → 1 < i → A l = u*i →
    star u + star i + loss l ≤ priceSum l + H →
    ∃ p q, Part l p q ∧ A p = u ∧ A q = i

def Ready (H : Nat) (l : Seeds) : Prop := ∀ t : Seeds, t.Sublist l → Head H t

theorem Head.empty (H : Nat) : Head H [] := by
  constructor
  · simp [priceSum,lev,sig]
  intro u i hu hi he _
  have := Nat.le_mul_of_pos_right u (show 0 < i by omega)
  rw [A] at he; omega

theorem Head.single (b : Seed) (hg : Gap b.a H)
    (hs : star b.a = 3*b.k+s b.c) : Head H [b] := by
  constructor
  · simp [priceSum,lev,sig,A,hs,loss]
  intro u i hu hi he h
  simp only [A,Nat.mul_one] at he
  have hh := hg u i hu hi he
  simp [priceSum,lev,sig,loss] at h
  omega

theorem Head.factor (h : Head H l) (hu : 1 < u) (hi : 0 < i) (e : A l = u*i)
    (hc : star u + star i + loss l ≤ priceSum l + H) :
    ∃ p q, Part l p q ∧ A p = u ∧ A q = i := by
  by_cases h1 : i = 1
  · subst i; rw [Nat.mul_one] at e
    exact ⟨_,_,Part.all l,e,rfl⟩
  exact h.cheap _ _ hu (by omega) e hc

/-- Stable lower bounds at all possible smaller factors of the old head. -/
theorem subbounds (a c : Nat) : Ev (fun k => ∀ i, i ≤ a → 0 < i →
    3*k+star i ≤ star ((3^k+c)*i)) := by
  apply Ev.finite (P := fun i k => 0 < i → 3*k+star i ≤ star ((3^k+c)*i))
  intro i _
  by_cases hi : 0 < i
  · obtain ⟨m,hm⟩ := stable_bound hi (c*i)
    exact ⟨m,fun k hk _ => by rw [Nat.add_mul]; exact (hm k hk).1⟩
  exact ⟨0,fun _ _ hp => absurd hp hi⟩

theorem Head.insert (h : Head H l) (hl : l ≠ []) (b : Seed)
    (hk : 2*((3^(priceSum l+H))^13+b.c*A l)+A l+b.c*A l ≤ b.k)
    (hb : ∀ i, i ≤ A l → 0 < i → 3*b.k+star i ≤ star (b.a*i)) :
    Head H (b::l) := by
  have hp := Apos l
  have pe : priceSum (b::l) = 3*b.k+s b.c+priceSum l := by
    unfold priceSum; rw [lev,sig]; omega
  have le : loss (b::l) = s b.c+loss l := by rw [loss,ite_eq_right hl]
  constructor
  · rw [pe,le,A]
    have := h.lower
    have := hb (A l) (Nat.le_refl _) hp
    omega
  have small : ∀ u v, 1 < u → u ≤ v → A (b::l) = u*v →
      star u + star v + loss (b::l) ≤ priceSum (b::l) + H →
      ∃ p q, Part (b::l) p q ∧ A p = u ∧ A q = v := by
    intro u v hu huv he hc
    rw [pe,le] at hc
    have h3 : ¬3 ∣ u := fun h3 => Aunit (b::l) (by rw [he]; exact Nat.dvd_mul_right_of_dvd h3 v)
    have ee : u*v = 3^b.k*A l + b.c*A l := by rw [← he,A,Seed.a,Nat.add_mul]
    obtain ⟨_,hd⟩ := sep_mul (D := priceSum l+H) hp hk (by omega) huv ee (by omega)
    obtain ⟨i,hi⟩ := cancel3 h3 hd
    have hip : 0 < i := by
      by_cases h : i = 0
      · simp [h] at hi; omega
      omega
    have hil : i ≤ A l := by rw [hi]; exact Nat.le_mul_of_pos_left i (by omega)
    have hv : b.a*i = v := by
      apply Nat.mul_left_cancel (show 0 < u by omega)
      rw [← he,A,hi,Nat.mul_left_comm]
    have hbi := hb i hil hip
    rw [hv] at hbi
    obtain ⟨p,q,d,hp,hq⟩ := h.factor hu hip hi (by omega)
    exact ⟨p,b::q,.right b d,hp,by rw [A,hq,hv]⟩
  intro u i hu hi e hc
  by_cases hh : u ≤ i
  · exact small u i hu hh e hc
  obtain ⟨p,q,d,hp,hq⟩ := small i u hi (by omega) (by rw [e,Nat.mul_comm]) (by omega)
  exact ⟨q,p,d.flip,hq,hp⟩

theorem finite_sublists (P : Seeds → Nat → Prop)
    (h : ∀ t : Seeds, t.Sublist l → Ev (P t)) :
    Ev (fun k => ∀ t : Seeds, t.Sublist l → P t k) := by
  induction l generalizing P with
  | nil =>
    obtain ⟨m,hm⟩ := h [] .slnil
    exact ⟨m,fun k hk t ht => by cases ht; exact hm k hk⟩
  | cons b l ih =>
    obtain ⟨m,hm⟩ := ih P (fun t ht => h _ (.cons b ht))
    obtain ⟨n,hn⟩ := ih (fun t k => P (b::t) k) (fun t ht => h _ (.cons_cons b ht))
    refine ⟨m+n, fun k hk t ht => ?_⟩
    cases ht with
    | cons _ e => exact hm k (by omega) _ e
    | cons_cons _ e => exact hn k (by omega) _ e

/-- One threshold for every subproduct of the old list. The order of
quantifiers allows the next level to depend on all earlier choices. -/
theorem lemma_P (h : Ready H l) {c : Nat} (hc : ¬3 ∣ c) :
    ∃ m, ∀ b : Seed, b.c = c → m ≤ b.k →
      Ready H (b::l) ∧ C b.a = 3*b.k+s b.c := by
  obtain ⟨m,hm⟩ := seed c H hc
  let P := fun t k => 2*((3^(priceSum t+H))^13+c*A t)+A t+c*A t ≤ k ∧
    ∀ i, i ≤ A t → 0 < i → 3*k+star i ≤ star ((3^k+c)*i)
  have he : ∀ t : Seeds, t.Sublist l → Ev (P t) := by
    intro t _
    obtain ⟨n,hn⟩ := subbounds (A t) c
    exact ⟨n+2*((3^(priceSum t+H))^13+c*A t)+A t+c*A t,
      fun k hk => ⟨by omega,hn k (by omega)⟩⟩
  obtain ⟨n,hn⟩ := finite_sublists P he
  refine ⟨m+n, fun b hb hk => ?_⟩
  obtain ⟨hg,hs⟩ := hm b.k (by omega)
  rw [← hb] at hg hs
  have cs := hs 0
  rw [Lzero] at cs
  refine ⟨?_,cs⟩
  intro t ht
  cases ht with
  | cons _ e => exact h _ e
  | @cons_cons u _ _ e =>
    by_cases hz : u = []
    · subst u
      exact Head.single b hg (by
        have := hs (K b.a); change L b.a _ = _ at this
        rwa [attains] at this)
    have hh := hn b.k (by omega) u e
    unfold P at hh; rw [← hb] at hh
    exact (h u e).insert hz b hh.1 hh.2

end IntegerComplexity.Atlas.Exponential
