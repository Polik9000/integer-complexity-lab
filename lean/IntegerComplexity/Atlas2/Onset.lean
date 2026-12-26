import IntegerComplexity.Atlas2.Width
import IntegerComplexity.Atlas.Affine

/-! Explicit onset for the affine law.

`Affine.lean` proves `capture`, `affine`, `trajectory` only eventually (`Ev`).
Here the onset is explicit: under `DefectLe (3^k*a+b) D` (i.e. δ(N) ≤ D at that
single exponent k), the threshold is `f D + 2*len3 b + len3 a`. -/
namespace IntegerComplexity.Atlas
variable {x y k a b q d f D n j c z : Nat}

/-- `δ(N) ≤ D`, i.e. `C N ≤ 3 log₃ N + D`, in exponential form. -/
def DefectLe (N D : Nat) : Prop := 3^(C N) ≤ 3^D * N^3

theorem pow_conv {c : Nat} (h : 3^c ≤ 3^D * n^3) (hn : 0 < n) :
    3^(len3 n - 1) ≤ n ∧ c ≤ 3*(len3 n - 1) + D + 2 := by
  refine ⟨len3_lower hn, ?_⟩
  have hl := len3_pos hn
  have hlt : n < 3^(len3 n - 1 + 1) := by rw [show len3 n - 1 + 1 = len3 n by omega]; exact lt_len3 n
  have h3 := Nat.pow_lt_pow_left hlt (show 3 ≠ 0 by decide)
  rw [← Nat.pow_mul] at h3
  have h4 := Nat.lt_of_le_of_lt h (Nat.mul_lt_mul_of_pos_left h3 (pp D))
  rw [← Nat.pow_add] at h4
  apply Nat.le_of_not_gt
  intro hc
  have := pm (show D + (len3 n - 1 + 1)*3 ≤ c by omega)
  omega

theorem DefectLe.conv (h : DefectLe n D) (hn : 0 < n) :
    3^(len3 n - 1) ≤ n ∧ C n ≤ 3*(len3 n - 1) + D + 2 := pow_conv h hn

theorem pow_cancel {u v w : Nat} (h : 3^u * 3^v ≤ 3^u * w) : 3^v ≤ w :=
  Nat.le_of_mul_le_mul_left h (pp u)

theorem DefectLe.sum (h : DefectLe (x+y) D) (hx : 0 < x) (hxy : x ≤ y) (hn : 4 ≤ x+y)
    (hc : C (x+y) = C x + C y) : DefectLe y D := by
  have hg := gains hx hxy hn
  unfold DefectLe at *
  rw [hc, Nat.pow_add] at h
  apply pow_cancel (u := C x)
  apply Nat.le_trans h
  rw [Nat.mul_left_comm]
  exact Nat.mul_le_mul_left _ (by omega)

theorem DefectLe.prod (h : DefectLe (d*f) D) (hd : 0 < d)
    (hc : C (d*f) = C d + C f) : DefectLe f D := by
  unfold DefectLe at *
  rw [hc, Nat.pow_add, Nat.mul_pow] at h
  apply pow_cancel (u := C d)
  apply Nat.le_trans h
  rw [Nat.mul_left_comm]
  exact Nat.mul_le_mul_right _ (cube hd)

theorem DefectLe.scale (h : DefectLe n D) (hn : 0 < n) (i : Nat) : DefectLe (3^i*n) D := by
  unfold DefectLe at *
  apply Nat.le_trans (pm (Atlas.scale hn i))
  rw [Nat.pow_add, Nat.mul_pow, ← Nat.pow_mul, Nat.mul_comm i 3, Nat.mul_left_comm, Nat.mul_comm (3^C n)]
  exact Nat.mul_le_mul_left _ h

/-- `uniform` with the hypothesis on `star n` instead of `C n`. -/
theorem uniform_star {D k : Nat} (hn : 3^k ≤ n) (hc : star n ≤ 3*k+D) :
    K n ≤ (3^D)^13 := by
  have hp := Nat.lt_of_lt_of_le (pp k) hn
  by_cases hk : K n = 0
  · omega
  obtain ⟨i,hi⟩ := Nat.exists_eq_succ_of_ne_zero hk
  have he : 3^(K n)*n = 3*(3^i*n) := by rw [hi, Nat.pow_succ', Nat.mul_assoc]
  have hr : Reduced (3^(K n)*n) := by
    intro t ht et
    rw [he] at et
    have := Nat.mul_left_cancel (by decide : 0 < 3) et
    subst t
    rw [price hp, attains, price hp, hi]
    have := star_le n i
    have hne : L n i ≠ star n := fun h => by have := first h; omega
    omega
  by_cases h : 3^(K n)*n = 3
  · have := grow (K n)
    have := Nat.le_mul_of_pos_right (3^K n) hp
    have hle : K n ≤ 1 := by
      apply Nat.le_of_not_gt; intro hh
      have hh' := pm (show 2 ≤ K n by omega)
      change 9 ≤ _ at hh'
      omega
    have := Nat.pow_pos (n := 13) (pp D)
    omega
  have hb := (defect (pos hp (K n))).2 h hr (K n) (Nat.dvd_mul_right _ _)
  rw [price hp, attains] at hb
  have := hb.unshift.limit hn hc
  omega

/-- The `K`-bound from an exponential bound on `star`. -/
theorem K_bound (h : 3^(star n) ≤ 3^D * n^3) (hn : 0 < n) : K n ≤ (3^(D+2))^13 := by
  obtain ⟨h1,h2⟩ := pow_conv h hn
  exact uniform_star h1 (by omega)

theorem pow_lt_len3 {r b : Nat} (h : 3^r ≤ b) : r < len3 b := by
  apply Nat.lt_of_not_ge
  intro hr
  have := Nat.lt_of_lt_of_le (lt_len3 b) (pm hr)
  omega

theorem len3_shift {r v b : Nat} (h : 3^r*v ≤ b) (hr : r ≤ len3 b) : len3 v + r ≤ len3 b := by
  have hv : len3 v ≤ len3 b - r := by
    apply len3_le_iff.mpr
    have hb := Nat.lt_of_le_of_lt h (lt_len3 b)
    rw [show len3 b = r + (len3 b - r) by omega, Nat.pow_add] at hb
    exact Nat.lt_of_mul_lt_mul_left hb
  omega

/-- The coefficient inherits the bound on `star` from a pure multiple. -/
theorem star_coeff (h : DefectLe (3^k*a) D) (ha : 0 < a) : 3^(star a) ≤ 3^D * a^3 := by
  have hs := star_scale ha k
  have h1 := Nat.le_trans (pm (starC (3^k*a))) h
  rw [hs, Nat.pow_add, Nat.mul_pow, ← Nat.pow_mul, Nat.mul_comm k 3, Nat.mul_left_comm, Nat.mul_comm (3^star a)] at h1
  exact pow_cancel h1

/-- `capture` with an explicit onset. -/
theorem capture_explicit (D b : Nat) : ∀ a k, 0 < a →
    2*(3^(D+2))^13 + 2*len3 b + len3 a ≤ k → DefectLe (3^k*a+b) D →
    ∃ z, Path a b z ∧ C (3^k*a+b) = 3*k+z := by
  induction b using Nat.strongRecOn with
  | ind b ih =>
  intro a k ha hk hN
  by_cases hz : b = 0
  · subst b
    rw [Nat.add_zero] at hN ⊢
    have hK := K_bound (star_coeff hN ha) ha
    exact ⟨_,.stop _,by rw [price ha,tail ha (by omega)]; omega⟩
  have hl := aff_le ha k b
  have := grow k
  have hb1 : 1 ≤ len3 b := by rw [len3_pos (by omega)]; omega
  have hM := Nat.pow_pos (n := 13) (pp (D+2))
  obtain ⟨hq,hD⟩ := hN.conv (aff_pos ha k b)
  obtain ⟨x,y,hx,hxy,hc,hr⟩ := root (n := 3^k*a+b) (by omega)
  rcases hr with he | ⟨hd,he⟩
  · have hxb := sep_add_log (D := D+2) (k := k) (b := b) (by omega) hq (by omega) hx hxy he.symm (he ▸ hc)
    obtain ⟨v,rfl⟩ := Nat.exists_eq_add_of_le hxb
    have hy : y = 3^k*a+v := by omega
    have hNy := DefectLe.sum (he ▸ hN) hx hxy (by omega) (he ▸ hc)
    rw [hy] at hNy
    have := len3_mono (show v ≤ x+v by omega)
    obtain ⟨z,p,hp⟩ := ih v (by omega) a k ha (by omega) hNy
    exact ⟨_,.plus hx p,by rw [hy] at hc; omega⟩
  · have := starC x
    have := starC y
    obtain ⟨hxb,hxa⟩ := sep_mul_log (D := D+2) (k := k) (b := b) (by omega) hx hxy he.symm hq (by omega)
    have hxb' := Nat.le_of_dvd (show 0 < b by omega) hxb
    have hNy := DefectLe.prod (he ▸ hN) hx (he ▸ hc)
    obtain ⟨r,u,hu,h3,rfl⟩ := strip hx
    have hrb : r < len3 b := pow_lt_len3 (Nat.le_trans (Nat.le_mul_of_pos_right _ hu) hxb')
    have hua := cancel3 h3 (Nat.dvd_trans (Nat.dvd_mul_left u (3^r)) hxa)
    obtain ⟨c,rfl⟩ := hua
    have hca := Nat.le_mul_of_pos_left c hu
    have hcp : 0 < c := Nat.pos_of_mul_pos_left ha
    obtain ⟨v,rfl⟩ := hxb
    have hv : 0 < v := Nat.pos_of_mul_pos_left (Nat.pos_of_ne_zero hz)
    have hvb : v < 3^r*u*v := by
      have := Nat.mul_lt_mul_of_pos_right hd hv
      omega
    have hsh := len3_shift (r := r) (v := v) (b := 3^r*u*v)
      (by rw [Nat.mul_assoc]; exact Nat.mul_le_mul_left _ (Nat.le_mul_of_pos_left v hu)) (by omega)
    have hlc := len3_mono hca
    obtain ⟨i,rfl⟩ := Nat.exists_eq_add_of_le (show r ≤ k by omega)
    rw [factor_id] at he
    have hy := Nat.mul_left_cancel hx he
    rw [← hy] at hNy
    obtain ⟨z,p,hp⟩ := ih v hvb c i hcp (by omega) hNy
    rw [factor_id, ← hy, price hu] at hc
    exact ⟨_,.times hu h3 hd hv p,by rw [factor_id]; omega⟩

theorem cube_L {u r : Nat} (hu : 0 < u) : u^3 ≤ 3^(L u r) := by
  have h := cube (pos hu r)
  rw [price hu, Nat.mul_pow, ← Nat.pow_mul, Nat.pow_add, Nat.mul_comm (3^L u r), Nat.mul_comm r 3] at h
  exact Nat.le_of_mul_le_mul_left h (pp _)

/-- `Path.upper` with an explicit onset: the offset carries `3^R`, and the
terminal coefficient `t` satisfies `m^3 * 3^(star t) ≤ 3^z` with `a = m*t`. -/
theorem Path.explicit (h : Path a b z) (ha : 0 < a) :
    ∃ R m t, 0 < t ∧ R ≤ len3 b ∧ a = m*t ∧ m^3 * 3^(star t) ≤ 3^z ∧
      ∀ k, R + K t ≤ k → C (3^k*a+b) ≤ 3*k+z := by
  induction h with
  | stop a =>
    refine ⟨0,1,a,ha,by omega,by simp,by simp,fun k hk => ?_⟩
    rw [Nat.add_zero, price ha, tail ha (by omega)]; omega
  | @plus a x y z hx p ih =>
    obtain ⟨R,m,t,ht,hR,hm,hw,hu⟩ := ih ha
    refine ⟨R,m,t,ht,Nat.le_trans hR (len3_mono (by omega)),hm,
      Nat.le_trans hw (pm (by omega)),fun k hk => ?_⟩
    rw [Nat.add_left_comm]
    have := ca hx (aff_pos ha k y)
    have := hu k hk
    omega
  | @times u c r y z hu _ _ hy p ih =>
    have hc : 0 < c := Nat.pos_of_mul_pos_left ha
    obtain ⟨R,m,t,ht,hR,hm,hw,hup⟩ := ih hc
    have hb : 3^r ≤ 3^r*u*y := by
      rw [Nat.mul_assoc]; exact Nat.le_mul_of_pos_right _ (Nat.mul_pos hu hy)
    have hsh := len3_shift (r := r) (v := y) (b := 3^r*u*y)
      (by rw [Nat.mul_assoc]; exact Nat.mul_le_mul_left _ (Nat.le_mul_of_pos_left y hu))
      (Nat.le_of_lt (pow_lt_len3 hb))
    refine ⟨r+R,u*m,t,ht,by omega,by rw [hm, Nat.mul_assoc],?_,fun k hk => ?_⟩
    · rw [Nat.mul_pow, Nat.mul_assoc, Nat.pow_add]
      exact Nat.mul_le_mul (cube_L hu) hw
    obtain ⟨i,rfl⟩ := Nat.exists_eq_add_of_le (show r ≤ k by omega)
    rw [factor_id]
    have := cm (pos hu r) (aff_pos hc i y)
    have := price hu r
    have := hup i (by omega)
    omega

theorem len3_pow_mul (j b : Nat) : len3 (3^j*b) ≤ j + len3 b := by
  apply len3_le_iff.mpr
  rw [Nat.pow_add]
  exact Nat.mul_lt_mul_of_pos_left (lt_len3 b) (pp j)

theorem shift_aff (j k a b : Nat) : 3^j*(3^k*a+b) = 3^(k+j)*a + 3^j*b := by
  rw [Nat.mul_add, ← shift, Nat.add_comm j k]

theorem L11 : L 1 1 = 0 := by
  have := cu (n := 3) (by decide)
  simp [L]; omega

/-- Tripling the offset never raises the optimal score. -/
theorem F_mono (a b j : Nat) : F a (3^j*b) ≤ F a b := by
  induction j with
  | zero => simp
  | succ j ih =>
    by_cases hb : b = 0
    · subst b; simp
    have hp := Path.times (r := 1) (u := 1) (c := a) (by decide) (by decide) (by decide)
      (Nat.mul_pos (pp j) (Nat.pos_of_ne_zero hb)) (best a (3^j*b))
    rw [L11, Nat.zero_add, Nat.one_mul, Nat.mul_one, Nat.pow_one, ← Nat.mul_assoc,
      ← Nat.pow_succ'] at hp
    exact Nat.le_trans hp.bound ih

theorem nine13 (D : Nat) : 3*(3^(D+2))^13 ≤ (3^(D+4))^13 := by
  rw [show D+4 = (D+2)+2 by omega, Nat.pow_add 3 (D+2) 2, Nat.mul_pow, Nat.mul_comm 3]
  exact Nat.mul_le_mul_left _ (show 3 ≤ (3^2)^13 by decide)

/-- The score of the coefficient side is bounded by the defect. -/
theorem score_bound (h : DefectLe (3^k*a+b) D) (ha : 0 < a) (hb : len3 b ≤ k)
    (hz : C (3^k*a+b) = 3*k+z) : 3^z ≤ 3^(D+2) * a^3 := by
  have hbk : b < 3^k := len3_le_iff.mp hb
  have h2 : 3^k*a+b ≤ 2*(3^k*a) := by have := Nat.le_mul_of_pos_right (3^k) ha; omega
  have h3 := Nat.pow_le_pow_left h2 3
  unfold DefectLe at h
  rw [hz, Nat.pow_add] at h
  rw [Nat.mul_pow, Nat.mul_pow, ← Nat.pow_mul, Nat.mul_comm k 3] at h3
  have h4 := Nat.le_trans h (Nat.mul_le_mul_left (3^D) h3)
  apply pow_cancel (u := 3*k)
  have e1 : 3^D * (2^3*(3^(3*k)*a^3)) = 8*(3^(3*k)*(3^D*a^3)) := by
    rw [show (2:Nat)^3 = 8 by rfl]; ac_rfl
  have e2 : 3^(3*k)*(3^(D+2)*a^3) = 9*(3^(3*k)*(3^D*a^3)) := by
    rw [Nat.pow_add, show (3:Nat)^2 = 9 by rfl]; ac_rfl
  rw [e1] at h4
  rw [e2]
  omega

/-- Upper half of every column, with an explicit onset. -/
theorem col_upper (h : DefectLe (3^k*a+b) D) (ha : 0 < a) (hb : len3 b + (3^(D+4))^13 ≤ k)
    (hz : C (3^k*a+b) = 3*k+z) (hF : F a b ≤ z) (j : Nat) :
    L (3^k*a+b) j ≤ 3*k + F a (3^j*b) := by
  have hs := score_bound h ha (by omega) hz
  obtain ⟨R,m,t,ht,hR,hm,hw,hup⟩ := (best a (3^j*b)).explicit ha
  have hm0 : 0 < m := by rw [hm] at ha; exact Nat.pos_of_mul_pos_right ha
  have hw' := Nat.le_trans hw (Nat.le_trans (pm (Nat.le_trans (F_mono a b j) hF)) hs)
  rw [hm, Nat.mul_pow, Nat.mul_left_comm] at hw'
  have hst := Nat.le_of_mul_le_mul_left hw' (Nat.pow_pos (n := 3) hm0)
  have hK := K_bound hst ht
  rw [show D+2+2 = D+4 by omega] at hK
  have hl := len3_pow_mul j b
  have hc := hup (k+j) (by omega)
  have hp := price (aff_pos ha k b) j
  rw [shift_aff] at hp
  omega

/-- Lower half of a column, from `capture_explicit` at the shifted exponent. -/
theorem col_lower (h : DefectLe (3^k*a+b) D) (ha : 0 < a)
    (hk : 2*(3^(D+2))^13 + j + 2*len3 b + len3 a ≤ k) :
    3*k + F a (3^j*b) ≤ L (3^k*a+b) j := by
  have hN := h.scale (aff_pos ha k b) j
  rw [shift_aff] at hN
  have hl := len3_pow_mul j b
  obtain ⟨z,p,hp⟩ := capture_explicit D (3^j*b) a (k+j) ha (by omega) hN
  have := p.bound
  have hq := price (aff_pos ha k b) j
  rw [shift_aff] at hq
  omega

/-- The affine law with an explicit onset depending only on `D`, `len3 b`, `len3 a`. -/
theorem affine_explicit (D b a k : Nat) (ha : 0 < a)
    (hk : (3^(D+4))^13 + 2*len3 b + len3 a ≤ k) (h : DefectLe (3^k*a+b) D) :
    C (3^k*a+b) = 3*k + F a b := by
  have h9 := nine13 D
  obtain ⟨z,p,hp⟩ := capture_explicit D b a k ha (by omega) h
  have hu := col_upper h ha (by omega) hp p.bound 0
  have hl := col_lower (j := 0) h ha (by omega)
  simp only [Lzero, Nat.pow_zero, Nat.one_mul] at hu hl
  omega

/-- All columns at once, with the same explicit onset. -/
theorem trajectory_explicit (D b a k : Nat) (ha : 0 < a)
    (hk : (3^(D+4))^13 + 2*len3 b + len3 a ≤ k) (h : DefectLe (3^k*a+b) D) :
    ∀ j, L (3^k*a+b) j = 3*k + F a (3^j*b) := by
  have h9 := nine13 D
  obtain ⟨z,p,hp⟩ := capture_explicit D b a k ha (by omega) h
  intro j
  have hu := col_upper h ha (by omega) hp p.bound j
  let V := (3^(D+2))^13
  by_cases hj : j ≤ V
  · have := col_lower (j := j) h ha (by omega)
    omega
  have hN := aff_pos ha k b
  obtain ⟨h1,h2⟩ := h.conv hN
  have hK := uniform (D := D+2) h1 (by omega)
  have hV := col_lower (j := V) h ha (by omega)
  have hmono := F_mono a (3^V*b) (j-V)
  rw [← Nat.mul_assoc, ← Nat.pow_add, show j-V+V = j by omega] at hmono
  rw [tail hN (show K _ ≤ V by omega)] at hV
  rw [tail hN (show K _ ≤ j by omega)] at hu ⊢
  omega

end IntegerComplexity.Atlas
