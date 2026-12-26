import IntegerComplexity.Atlas2.Exponential.Chain

namespace IntegerComplexity.Atlas.Exponential
variable {l p q r t : Seeds} {b : Seed} {x y z a w v W k B U : Nat}

/-! Comparison with the stated spread in T0049, ZAROVNANI.md.
len3 (m-1) represents ceil(log₃ m) for m ≥ 1. -/
variable {n h C₀ c f D : Nat}

def width (l : Seeds) (U : Nat) := mass l+len3 U+1

def paperPad (r h C₀ : Nat) :=
  let M := 2^r*C₀
  let B := 2*M*(h+1)
  (C₀+B+1)/2+2+M*(h+2+len3 (M-1))

def starWidth (r h n v : Nat) := h+n+v+r*(h+v)+n

def gamma (r h n C₀ : Nat) :=
  let v := paperPad r h C₀
  starWidth r h n v+2*h+3*v+len3 r+4

def Separated (g : Nat) : Seeds → Prop
  | [] => True
  | b::l => 2*lev l+g ≤ b.k ∧ Separated g l

theorem Separated.sub (hs : Separated B l) (d : q.Sublist l) : Separated B q := by
  induction d with
  | slnil => trivial
  | cons _ _ ih => exact ih hs.2
  | cons_cons _ e ih =>
    have := sub_stats e
    exact ⟨by have := hs.1; omega, ih hs.2⟩

theorem Separated.spread (h : Separated B l) (hb : 2*l.length+W ≤ B) :
    Spread W l := by
  induction l with
  | nil => trivial
  | cons b l ih =>
    rw [List.length_cons] at hb
    exact ⟨by unfold span; have := h.1; omega, ih h.2 (by omega)⟩

theorem mass_bound (l : Seeds) : mass l + 1 ≤ len3 (coeff l)+l.length := by
  induction l with
  | nil => simp [mass,coeff,len3_pos (by decide : 0 < 1)]
  | cons b l ih =>
    rw [mass,coeff_cons,List.length_cons]
    have h1 := Nat.mul_le_mul (len3_lower b.cp) (len3_lower (coeff_pos l))
    rw [← Nat.pow_add] at h1
    have h2 := Nat.lt_of_le_of_lt h1 (lt_len3 _)
    have h3 : len3 b.c - 1 + (len3 (coeff l)-1) < len3 (b.c*coeff l) :=
      Nat.lt_of_not_ge (fun he => Nat.not_lt_of_ge (pm he) h2)
    omega

theorem paper_pad (hp : 0 < h) (hc : 0 < C₀) (hl : coeff l < 3^h) :
    5 ≤ paperPad l.length h C₀ ∧ factor l*C₀ < 2*paperPad l.length h C₀ := by
  let M := 2^l.length*C₀
  have hm : 0 < M := Nat.mul_pos (Nat.pow_pos (by decide)) hc
  have h1 : factor l*C₀ ≤ 2*M*(h+1) := by
    unfold factor M
    have := len3_le_iff.mpr hl
    have hh := Nat.mul_le_mul_left (2*(2^l.length*C₀))
      (show len3 (coeff l) ≤ h+1 by omega)
    exact Nat.le_trans (Nat.le_of_eq (by ac_rfl)) hh
  have h2 := Nat.le_mul_of_pos_left (h+2+len3 (M-1)) hm
  change 5 ≤ (C₀+2*M*(h+1)+1)/2+2+M*(h+2+len3 (M-1)) ∧
    factor l*C₀ < 2*((C₀+2*M*(h+1)+1)/2+2+M*(h+2+len3 (M-1)))
  omega

theorem paper_layout (hu : 0 < U) (hn : U < 3^n) (hp : 0 < h)
    (hc : 0 < C₀) (hl : coeff l < 3^h) (hs : Separated (gamma l.length h n C₀) l) :
    let v := paperPad l.length h C₀
    Layout l U v (width l U) (mass l+(v+width l U)+3) ∧
    v+width l U+mass l ≤ starWidth l.length h n v ∧ factor l*C₀ < 2*v := by
  let v := paperPad l.length h C₀
  obtain ⟨hv,hb⟩ := paper_pad hp hc hl
  have hr := Nat.mul_le_mul_left l.length (show 6 ≤ h+v by unfold v; omega)
  have := len3_le_iff.mpr hn
  have := len3_le_iff.mpr hl
  have := mass_bound l
  unfold v at hr
  refine ⟨⟨hu,hs.spread ?_,Nat.le_refl _,Nat.le_refl _⟩,?_,hb⟩
  · unfold gamma starWidth width; dsimp; omega
  · unfold starWidth width
    by_cases hz : l = []
    · rw [hz,mass,List.length_nil]; omega
    have hp' : 0 < l.length := Nat.pos_of_ne_zero (fun e => hz (List.eq_nil_of_length_eq_zero e))
    have hv' := Nat.mul_le_mul_left l.length hv
    have := Nat.le_mul_of_pos_left h hp'
    rw [Nat.mul_add] at hr ⊢
    omega

theorem factor_mono (d : Part l p q) : factor p ≤ factor l := by
  have he : coeff p ≤ coeff l := by rw [d.coeffs]; exact Nat.le_mul_of_pos_right _ (coeff_pos q)
  exact Nat.mul_le_mul (Nat.pow_le_pow_right (by decide) d.sub.length_le)
    (Nat.mul_le_mul_left _ (len3_mono he))

/-- Unshifted version of Clean. The empty subset starts at 0, and a
nonempty subset with largest element b starts at b.k-v plus the
subset sum of its smaller elements. -/
def Windows (v w : Nat) : Seeds → Nat → Prop
  | [], x => len3 x ≤ w
  | b::l, x => ∃ i j, x = 3^(b.k-v)*i+j ∧ Clean w l i ∧ Windows v w l j

theorem unshift (hs : Separated B q) (hb : v ≤ B)
    (hx : Clean w q (3^v*x)) : Windows v w q x := by
  induction q generalizing x with
  | nil => exact Nat.le_trans (len3_mono (Nat.le_mul_of_pos_left x (pp v))) hx
  | cons b q ih =>
    obtain ⟨i,j,e,hi,hj⟩ := hx
    have hk : v ≤ b.k := by have := hs.1; omega
    have hh : 3^b.k*i = 3^v*(3^(b.k-v)*i) := by
      rw [← Nat.mul_assoc,← Nat.pow_add,Nat.add_sub_of_le hk]
    rw [hh] at e
    have hd : 3^v ∣ 3^v*(3^(b.k-v)*i)+j := e ▸ Nat.dvd_mul_right _ _
    obtain ⟨z,rfl⟩ := (Nat.dvd_add_right (Nat.dvd_mul_right _ _)).mp hd
    rw [← Nat.mul_add] at e
    exact ⟨i,z,Nat.mul_left_cancel (pp _) e,hi,ih hs.2 hj⟩

/-- Theorem Z for the original Γ₀. Cut the relaxed chain at any t ≥ 1.
The prefix value is A(P)D+1, the suffix has value A(S)U-D. Every
prefix and suffix is folded separately, including cuts at the end.
The width is precisely w_* in the original coordinates. -/
theorem Z_cut (hu : 0 < U) (hn : U < 3^n) (hp : 0 < h)
    (hc : 0 < C₀) (hl : coeff l < 3^h) (hs : Separated (gamma l.length h n C₀) l)
    (d : Part l p q) (hne : p ≠ []) (hd : 0 < D)
    {c₁ f₁ : Nat} (pre : Flow p (A p*D+1) c₁ f₁) (post : Flow q y c f)
    (he : y+D = A q*U) (cheap : c₁+c ≤ C₀) :
    let v := paperPad l.length h C₀
    Windows v (starWidth l.length h n v) q D := by
  obtain ⟨lay,hw,hb⟩ := paper_layout hu hn hp hc hl hs
  have h1 := pre.weight (Part.all p).flip
  rw [A,Nat.one_mul] at h1
  have h2 := Nat.le_trans h1 (Nat.mul_le_mul_right _ (factor_mono d))
  have h3 := Nat.mul_le_mul_left (factor l) cheap
  rw [Nat.mul_add] at h3
  have hz := theorem_Z lay post d hne hd he (by omega)
  have := d.stats
  apply unshift (hs.sub d.flip.sub) _ (hz.1.mono (by omega))
  unfold gamma; dsimp; omega

/-- N* under the original Γ₀(C₀) with C₀ = n+1+loss l.
The residual X is included unconditionally. -/
theorem theorem_N (hu : 0 < U) (hn : U < 3^n) (hp : 0 < h)
    (hl : coeff l < 3^h) (hr : 2 ≤ l.length)
    (hs : Separated (gamma l.length h n (s U+1+loss l)) l)
    (d : Part l p q) (hne : p ≠ []) (flow : Flow q y c f)
    (eq : x+A p*y = A l*U+1) (hx : 3 ∣ x) :
    s U+2+(loss p+f) ≤ s x+c := by
  obtain ⟨lay,_,hb⟩ := paper_layout hu hn hp (by omega) hl hs
  exact theorem_N_at lay hr hb d hne flow eq hx

end IntegerComplexity.Atlas.Exponential
