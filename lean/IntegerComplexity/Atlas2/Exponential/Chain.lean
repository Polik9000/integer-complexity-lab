import IntegerComplexity.Atlas2.Exponential.Weight

namespace IntegerComplexity.Atlas.Exponential
variable {l p q r t : Seeds} {b : Seed} {x y z a w v W k B U : Nat}

variable {c f D : Nat}

/-- Unrolled D-recurrence. The value of a suffix is the sum of X's
weighted by preceding products. The final group is an ordinary step,
even when it contains no seed. Only the empty *tail after it* costs zero. -/
inductive Flow : Seeds → Nat → Nat → Nat → Prop
  | done : Flow [] 0 0 0
  | put {l p q : Seeds} {x y c f : Nat} :
      Part l p q → Flow q y c f → Flow l (x+A p*y) (s x+c) (loss p+f)

theorem Flow.scale (h : Flow l x c f) (v : Nat) : Flow l (3^v*x) c f := by
  induction h with
  | done => rw [Nat.mul_zero]; exact .done
  | @put l p q x y c f d _ ih =>
    rw [Nat.mul_add,Nat.mul_left_comm (3^v) (A p)]
    have hh := Flow.put (x := 3^v*x) d ih
    rwa [sp] at hh

theorem Flow.slack (h : Flow l x c f) : f ≤ sig l ∧ (l ≠ [] → f < sig l) := by
  induction h with
  | done => simp [sig]
  | @put l p q x y c f d _ ih =>
    have := d.stats
    have := loss_le p
    refine ⟨by omega, fun hn => ?_⟩
    by_cases h : p = []
    · have hq : q ≠ [] := by
        intro he; subst p; subst q; simp_all
      have := ih.2 hq; omega
    have := loss_lt h; omega

def coeff (l : Seeds) := (l.map Seed.c).prod

theorem coeff_cons (b : Seed) (l : Seeds) : coeff (b::l) = b.c*coeff l := rfl

theorem coeff_pos (l : Seeds) : 0 < coeff l := by
  induction l with
  | nil => exact Nat.zero_lt_one
  | cons b l ih => exact Nat.mul_pos b.cp ih

theorem Part.coeffs (d : Part l p q) : coeff l = coeff p * coeff q := by
  induction d with
  | nil => rfl
  | left b _ ih => rw [coeff_cons,coeff_cons,ih,Nat.mul_assoc]
  | right b _ ih => rw [coeff_cons,coeff_cons,ih,Nat.mul_left_comm]

theorem term_weight (hx : coeff p*x < 3^k) : s (A p*x) ≤ 2^p.length*(2*k) := by
  induction p generalizing x with
  | nil => simpa [A] using sl (k := k) (x := x) (by simpa [coeff] using hx)
  | cons b p ih =>
    rw [coeff_cons,Nat.mul_assoc] at hx
    have h1 := ih (Nat.lt_of_le_of_lt (Nat.le_mul_of_pos_left _ b.cp) hx)
    rw [Nat.mul_left_comm] at hx
    have h2 := ih hx
    rw [A,Nat.mul_assoc,Seed.a,Nat.add_mul,Nat.mul_left_comm b.c,List.length_cons,
      Nat.pow_succ,Nat.mul_right_comm]
    have h := sa (3^b.k*(A p*x)) (A p*(b.c*x))
    rw [sp] at h; omega

def factor (l : Seeds) := 2^l.length*(2*len3 (coeff l))

theorem prefix_bound (d : Part l p q) : s (A p) ≤ factor l := by
  have hd : coeff p ≤ coeff l := by rw [d.coeffs]; exact Nat.le_mul_of_pos_right _ (coeff_pos q)
  have he := term_weight (p := p) (x := 1) (k := len3 (coeff l))
    (by rw [Nat.mul_one]; exact Nat.lt_of_le_of_lt hd (lt_len3 _))
  rw [Nat.mul_one] at he
  exact Nat.le_trans he (Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide)
    d.sub.length_le))

theorem factor_pos (l : Seeds) : 0 < factor l := by
  unfold factor
  rw [len3_pos (coeff_pos l)]
  exact Nat.mul_pos (Nat.pow_pos (by decide)) (by omega)

theorem Part.losses (d : Part l p q) : loss p + loss q ≤ loss l := by
  induction d with
  | nil => simp [loss]
  | @left l p q b e ih | @right l p q b e ih =>
    by_cases hz : l = []
    · subst l; cases e; simp [loss]
    rw [loss,loss,ite_eq_right hz]
    split <;> omega

theorem Flow.losses (h : Flow l x c f) : f ≤ loss l := by
  induction h with
  | done => exact Nat.zero_le _
  | put d _ ih => exact Nat.le_trans (Nat.add_le_add_left ih _) d.losses

theorem prefix_sub (d : Part l p q) : s (A p - 1) + 1 ≤ factor l := by
  have h := Aunit p
  have hp := prefix_bound d
  have hu : A p % 3 ≠ 0 := fun he => h (Nat.dvd_of_mod_eq_zero he)
  rw [digit] at hp ⊢
  rw [show (A p - 1)/3 = A p/3 by omega]
  omega

theorem Flow.weight (h : Flow q y c f) (d : Part l p q) :
    s (A p*y) ≤ factor l*c := by
  induction h generalizing p with
  | done => simp
  | @put q r t x y c f e _ ih =>
    obtain ⟨u,du,eu⟩ := d.join e
    have h1 := ih du
    rw [eu.prod,Nat.mul_assoc] at h1
    have h2 := Nat.le_trans (sm (A p) x) (Nat.mul_le_mul_right _ (prefix_bound d))
    rw [Nat.mul_add,Nat.mul_add (factor l)]
    exact Nat.le_trans (sa _ _) (by omega)

/-- Global data that do not change as the prefix grows. -/
structure Layout (l : Seeds) (U v w W : Nat) : Prop where
  pos : 0 < U
  wide : Spread W l
  room : mass l + (v+w) + 3 ≤ W
  width : mass l + len3 U + 1 ≤ w

theorem Layout.omega_clean (h : Layout l U v w W) : Clean w l (A l*U+1) := by
  have hc := lift_prod (Part.all l) (x := U) (w := len3 U) (Nat.le_refl _)
  have ho : len3 1 ≤ mass l + len3 U := by
    have h1 := len3_mono (show 1 ≤ U from h.pos); omega
  exact (hc.add (.small ho _)).mono h.width

/-- An arbitrary summand with a cheap complement lies in the enlarged
windows. This avoids inferring support from a sum while ignoring carries. -/
theorem Layout.aligned (h : Layout l U v w W) (he : x+y = A l*U+1)
    (hc : s x + s y < 2*v) : Clean (v+w) l (3^v*x) := by
  apply addend h.omega_clean h.wide (by have := h.room; omega) (y := 3^v*y)
  · rw [← Nat.mul_add,he]
  · rwa [sp,sp]

theorem balance (d : Part l p q) (e : y+D = A q*U) :
    (A p*D+1)+A p*y = A l*U+1 := by
  rw [d.prod,Nat.mul_assoc,← e,Nat.mul_add]; omega

/-- Backwards step of Z. Only the original +1 is exceptional. The prefix
is nonempty here, so the high copy always removes that exception. -/
theorem back_step (h : Layout l U v w W) (d : Part l p q) (hn : p ≠ [])
    (e : x+D = y) (hy : Clean (v+w+mass q) q (3^v*y))
    (hz : Clean (v+w) l (3^v*(A p*D+1))) (hx : Clean (v+w) l (3^v*x)) :
    Clean (v+w+mass q) q (3^v*D) := by
  have hw := h.room
  have := d.stats
  have hh := h.width
  have eq : A p*(3^v*x)+3^v*(A p*D+1) = A p*(3^v*y)+3^v := by
    rw [← e,Nat.mul_add (3^v) (A p*D),Nat.mul_one,Nat.mul_add (3^v) x,
      Nat.mul_add (A p),Nat.mul_left_comm (3^v) (A p),Nat.add_assoc]
  obtain ⟨t,et,ht⟩ := compare_windows d h.wide (by omega) (hx.mono (by omega))
    (hz.mono (by omega)) hy (Nat.le_trans (len_pow _) (by omega)) (fun h => absurd h hn) eq
  rw [← e,Nat.mul_add] at et
  rwa [Nat.add_left_cancel et]


/-- Theorem Z at any cut, together with the telescoping estimate for
the suffix. D is the actual difference, in the unscaled coordinates.
No assumption on the order, or on carries in any individual step. -/
theorem theorem_Z (h : Layout l U v w W) (flow : Flow q y c f)
    (d : Part l p q) (hn : p ≠ []) (hd : 0 < D) (e : y+D = A q*U)
    (cheap : s (A p*D+1) + factor l*c < 2*v) :
    Clean (v+w+mass q) q (3^v*D) ∧ s U + sig q ≤ c + s D := by
  induction flow generalizing p D with
  | done =>
    simp only [A,Nat.one_mul,Nat.zero_add] at e
    subst D
    refine ⟨?_,by simp [sig]⟩
    rw [Clean]; have := h.width; have := len_shift v U; omega
  | @put q r t x y c f part flow ih =>
    obtain ⟨u,du,eu⟩ := d.join part
    have hu : u ≠ [] := by
      intro he
      have := eu.stats.1; rw [he,List.length_nil] at this
      exact hn (List.eq_nil_of_length_eq_zero (by omega))
    have h1 := Nat.mul_pos (Apos r) hd
    rw [part.prod,Nat.mul_assoc] at e
    have hlt : y < A t*U :=
      Nat.lt_of_mul_lt_mul_left (a := A r) (by omega)
    obtain ⟨E,hE⟩ := Nat.exists_eq_add_of_le (Nat.le_of_lt hlt)
    have hEpos : 0 < E := by omega
    rw [hE,Nat.mul_add] at e
    have ee : x+D = A r*E := by omega
    have sum : A u*E+1 = A p*D+1 + A p*x := by
      rw [eu.prod,Nat.mul_assoc,← ee,Nat.mul_add]; omega
    have hcost : s (A u*E+1)+factor l*c < 2*v := by
      have := Nat.le_trans (sm (A p) x) (Nat.mul_le_mul_right _ (prefix_bound d))
      have := sa (A p*D+1) (A p*x)
      rw [sum]; rw [Nat.mul_add] at cheap; omega
    obtain ⟨hc,hs⟩ := ih du hu hEpos hE.symm hcost
    have hy := lift_prod part hc
    rw [Nat.mul_left_comm (A r),show mass r+(v+w+mass t) = v+w+mass q by
      have := part.stats; omega] at hy
    have hbal := balance du hE.symm
    rw [sum] at hbal
    have hrest := flow.weight du
    have hz : Clean (v+w) l (3^v*(A p*D+1)) := by
      rw [Nat.add_assoc] at hbal
      apply h.aligned hbal
      have := Nat.le_trans (sm (A p) x) (Nat.mul_le_mul_right _ (prefix_bound d))
      have := sa (A p*x) (A u*y)
      rw [Nat.mul_add] at cheap; omega
    have hx : Clean (v+w) l (3^v*x) := by
      have heq : x + ((A p - 1)*x + (A p*D+1+A u*y)) = A l*U+1 := by
        have hp := Apos p
        rw [← hbal,Nat.sub_mul,Nat.one_mul]
        have := Nat.le_mul_of_pos_left x hp; omega
      apply h.aligned heq
      have := sa ((A p - 1)*x) (A p*D+1+A u*y)
      have := sa (A p*D+1) (A u*y)
      have hsm' := Nat.mul_le_mul_right (s x) (prefix_sub d)
      rw [Nat.add_mul,Nat.one_mul] at hsm'
      have := sm (A p-1) x
      rw [Nat.mul_add] at cheap; omega
    refine ⟨back_step h d hn ee hy hz hx, ?_⟩
    have sl := h.wide.sub d.flip.sub
    have room := h.room
    have := d.stats; have := part.stats
    have hg := gain part sl hc (by omega) (pos hEpos v)
    rw [Nat.mul_left_comm (A r),sp,sp,← ee] at hg
    have := sa x D; omega


/-- (N) for all relaxed chains. Even divisibility by three is needed
only for the first summand. The residual group can be empty. -/
theorem theorem_N_at (h : Layout l U v w W) (hl : 2 ≤ l.length)
    (budget : factor l*(s U+1+loss l) < 2*v)
    (d : Part l p q) (hn : p ≠ []) (flow : Flow q y c f)
    (eq : x+A p*y = A l*U+1) (hx : 3 ∣ x) :
    s U+2+(loss p+f) ≤ s x+c := by
  have hs := h.wide
  have hp := Abig hn
  have hh := d.stats
  rw [d.prod,Nat.mul_assoc] at eq
  have hlt : y < A q*U := by
    apply Nat.lt_of_not_ge
    intro he
    rcases Nat.eq_or_lt_of_le he with he | he
    · rw [he] at eq
      rw [show x = 1 by omega] at hx
      contradiction
    · have h1 := Nat.mul_le_mul_left (A p) he
      rw [Nat.mul_succ] at h1; omega
  obtain ⟨D,hD⟩ := Nat.exists_eq_add_of_le (Nat.le_of_lt hlt)
  have hd : 0 < D := by omega
  rw [hD,Nat.mul_add] at eq
  have ex : x = A p*D+1 := by omega
  have hsl := flow.slack
  have := loss_le p
  apply Nat.le_of_not_gt
  intro hbad
  have hb : s (A p*D+1)+factor l*c < 2*v := by
    have := flow.losses
    have := d.losses
    have hm := Nat.mul_le_mul_left (factor l) (show s x+c ≤ s U+1+loss l by omega)
    have := Nat.le_mul_of_pos_left (s x) (factor_pos l)
    rw [Nat.mul_add (factor l) (s x) c] at hm
    rw [← ex]; omega
  obtain ⟨hc,ht⟩ := theorem_Z h flow d hn hd hD.symm hb
  have room := h.room
  have hv := h.width
  have e : A p*(3^v*D)+3^v = 3^v*x := by rw [ex,Nat.mul_add,Nat.mul_one,Nat.mul_left_comm]
  by_cases hm : 2 ≤ p.length
  · have hg := gain_many (v := v) d hs hc (by omega) (by omega) hm (pos hd _)
    rw [e,sp,sp] at hg
    have := loss_lt hn
    omega
  have hg := gain_one (v := v) d hs hc (by omega) (by omega) hn
  rw [e,sp,sp] at hg
  have hq : q ≠ [] := by intro he; simp [he] at hh; omega
  have hp1 : loss p = 0 := by
    cases p with
    | nil => contradiction
    | cons b p =>
      rw [List.length_cons] at hm
      rw [List.eq_nil_of_length_eq_zero (show p.length = 0 by omega)]
      simp [loss]
  have := hsl.2 hq
  omega

end IntegerComplexity.Atlas.Exponential
