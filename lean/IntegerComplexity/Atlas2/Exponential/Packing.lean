import IntegerComplexity.Atlas2.Exponential.Accounting

namespace IntegerComplexity.Atlas.Exponential
variable {l p q r t : Seeds} {b : Seed} {x y z a w v W k B U : Nat}

/-! A sum tree of depth at most j. The leaves are shifts of coefficients
≤ 3^L. Along a product, depths and coefficient bounds both add. -/
variable {m n j i t u D L M : Nat}

inductive Pack : Nat → Nat → Nat → Prop
  | atom {a k L j : Nat} : a ≤ 3^L → Pack (3^k*a) j L
  | add {x y j L : Nat} : Pack x j L → Pack y j L → Pack (x+y) (j+1) L

theorem Pack.const (h : x ≤ 3^L) (j : Nat) : Pack x j L := by
  simpa using Pack.atom (k := 0) (j := j) h

theorem Pack.widen (p : Pack n j L) (h : L ≤ M) : Pack n j M := by
  induction p with
  | atom ha => exact .atom (Nat.le_trans ha (pm h))
  | add _ _ h1 h2 => exact .add (h1 h) (h2 h)

theorem Pack.times_atom (p : Pack n j L) (ha : a ≤ 3^M) (k i : Nat) :
    Pack (3^k*a*n) (i+j) (M+L) := by
  induction p with
  | @atom b r L j hb =>
    rw [show 3^k*a*(3^r*b) = 3^(k+r)*(a*b) by rw [Nat.pow_add]; ac_rfl]
    exact .atom (by rw [Nat.pow_add]; exact Nat.mul_le_mul ha hb)
  | add _ _ h1 h2 =>
    rw [Nat.mul_add,← Nat.add_assoc]; exact .add h1 h2

theorem Pack.mul (p : Pack m i M) (q : Pack n j L) : Pack (m*n) (i+j) (M+L) := by
  induction p with
  | atom ha => exact q.times_atom ha _ _
  | add _ _ h1 h2 =>
    rw [Nat.add_mul,Nat.add_right_comm _ 1]; exact .add h1 h2

theorem Pack.weight (p : Pack n j L) : s n ≤ 2^j*(2*(L+1)) := by
  induction p with
  | @atom a k L j ha =>
    rw [sp]
    have h := sl (Nat.lt_of_le_of_lt ha (Nat.pow_lt_pow_right (by decide)
      (Nat.lt_succ_self L)))
    exact Nat.le_trans h (Nat.le_mul_of_pos_left _ (Nat.pow_pos (by decide)))
  | @add x y j L _ _ h1 h2 =>
    have := sa x y
    rw [Nat.pow_succ,Nat.mul_right_comm]; omega

/-- 24(D+2) covers both a whole small sum and the smaller summand
at each large sum. -/
def unitWidth (D : Nat) := 24*(D+2)
def cap (j L : Nat) := 2^j*(2*L)

structure Estimate (D n j t : Nat) : Prop where
  depth : Score n (D+2) (3^((D+1)*j))
  size : Score n 6 (2^t)
  pack : Pack n j (unitWidth D*t)
  val : n ≠ 3 → Reduced n → ∀ i, 3^i ∣ n → i ≤ cap j (unitWidth D*t)

theorem Estimate.small (hn : 0 < n) (hs : Score n 6 2) (hl : n ≤ unitWidth D) :
    Estimate D n 0 1 := by
  constructor
  · rw [Nat.mul_zero,Nat.pow_zero]; exact .base hn _
  · exact hs
  · rw [Nat.mul_one]; exact Pack.const (Nat.le_trans hl (Nat.le_of_lt (grow _))) _
  · intro _ _ i hd
    have := grow i; have := Nat.le_of_dvd hn hd
    simp [cap]; omega

theorem Estimate.three (D : Nat) : Estimate D 3 0 0 := by
  constructor
  · rw [Nat.mul_zero,Nat.pow_zero]; exact .base (by decide) _
  · rw [Nat.pow_zero]; exact .base (by decide) _
  · simpa using Pack.atom (a := 1) (k := 1) (j := 0) (L := 0) (by decide)
  · intro he; contradiction

theorem cap_add (i j L M : Nat) : cap i L + cap j M ≤ cap (i+j) (L+M) := by
  unfold cap
  rw [Nat.mul_add 2 L,Nat.mul_add]
  exact Nat.add_le_add (Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide) (by omega)))
    (Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide) (by omega)))

theorem Estimate.product (px : Estimate D x i t) (py : Estimate D y j u)
    (hx : 0 < x) (hy : 0 < y) (hc : C (x*y) = C x+C y) :
    Estimate D (x*y) (i+j) (t+u) := by
  constructor
  · rw [Nat.mul_add,Nat.pow_add]; exact px.depth.product py.depth hc
  · rw [Nat.pow_add]; exact px.size.product py.size hc
  · rw [Nat.mul_add]; exact px.pack.mul py.pack
  · intro _ hr k hd
    obtain ⟨r,s,rfl,hrx,hsy⟩ := distribute hd
    have hc3 : 3 ≤ C 3 := leC (by decide) (lowerBound_of_cube (by decide : 3^2 < 3^3))
    have nx : x ≠ 3 := by
      intro he
      have := hr y hy (by rw [he])
      rw [hc,he] at this; omega
    have ny : y ≠ 3 := by
      intro he
      have := hr x hx (by rw [he,Nat.mul_comm])
      rw [hc,he] at this; omega
    have h1 := px.val nx (reduced_factor hx hy hc hr) r hrx
    rw [Nat.mul_comm x,Nat.add_comm (C x)] at hc
    rw [Nat.mul_comm x] at hr
    have h2 := py.val ny (reduced_factor hy hx hc hr) s hsy
    rw [Nat.mul_add]
    exact Nat.le_trans (Nat.add_le_add h1 h2) (cap_add _ _ _ _)


private theorem cap_next (j L M : Nat) (hm : 1 ≤ M) :
    2^j*(2*(L+1)) + 2*M ≤ cap (j+1) (L+M) := by
  have hp := Nat.pow_pos (a := 2) (n := j) (by decide)
  have he := Nat.le_mul_of_pos_left (2*M) hp
  have h1 := Nat.mul_le_mul_left (2^j) (show 2*(L+1) ≤ 2*(L+M) by omega)
  have h2 := Nat.mul_le_mul_left (2^j) (show 2*M ≤ 2*(L+M) by omega)
  unfold cap
  rw [Nat.pow_succ,Nat.mul_right_comm]
  omega

theorem Estimate.add (py : Estimate D y j t) (hx : 0 < x) (hxy : x ≤ y)
    (hy : 12*(D+2) ≤ y) (hc : C (x+y) = C x+C y) (hb : DefectLe (x+y) D) :
    Estimate D (x+y) (j+1) (t+1) := by
  have hl := tight_sum_small hx hxy hb hc
  have hw : len3 x ≤ unitWidth D := by unfold unitWidth; omega
  constructor
  · rw [Nat.mul_succ,Nat.add_comm ((D+1)*j),Nat.pow_add]
    exact py.depth.add hc (large_addition hx hxy (by omega) hy)
  · rw [Nat.pow_succ']; exact py.size.tick hc hx hxy (by omega)
  · rw [Nat.mul_succ]
    exact .add (.const (Nat.le_of_lt (len3_le_iff.mp (by omega))) _) (py.pack.widen (by omega))
  · intro _ _ i hi
    obtain ⟨a,ha⟩ := hi
    have hh := sum_bridge (H := a) (L := 0) (β := i) ha hx
    have := py.pack.weight
    rw [Nat.mul_succ]
    have := cap_next j (unitWidth D*t) (unitWidth D) (by unfold unitWidth; omega)
    omega

/-- Compress an optimal expression. No classification or covering
theorem for numbers of small defect is assumed. -/
theorem estimate (hn : 0 < n) (hb : DefectLe n D) : ∃ j t, Estimate D n j t := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases h : n ≤ 3
    · rcases (show n = 1 ∨ n = 2 ∨ n = 3 by omega) with rfl | rfl | rfl
      · exact ⟨_,_,.small hn (by unfold Score; rw [one]; decide) (by unfold unitWidth; omega)⟩
      · have h2 : C 2 = 2 := Nat.le_antisymm (cu hn)
          (leC hn (lowerBound_of_cube (by decide : 3^1 < 2^3)))
        exact ⟨_,_,.small hn (by unfold Score; rw [h2]; decide) (by unfold unitWidth; omega)⟩
      · exact ⟨_,_,.three _⟩
    obtain ⟨x,y,hx,hxy,hc,hr⟩ := root (n := n) (by omega)
    have hy : 0 < y := by omega
    rcases hr with rfl | ⟨hx2,rfl⟩
    · by_cases large : 12*(D+2) ≤ y
      · obtain ⟨j,t,py⟩ := ih y (by omega) hy (hb.sum hx hxy (by omega) hc)
        exact ⟨_,_,py.add hx hxy large hc hb⟩
      have hh := (Score.base hy 6).tick hc hx hxy (by omega)
      exact ⟨_,_,.small hn hh (by unfold unitWidth; omega)⟩
    · have hby := hb.prod hx hc
      have hbx : DefectLe x D := by
        rw [Nat.mul_comm x] at hb
        rw [Nat.mul_comm x,Nat.add_comm (C x)] at hc
        exact hb.prod hy hc
      obtain ⟨i,t,px⟩ := ih x (by have := Nat.mul_lt_mul_of_pos_left (by omega : 1 < y) hx; omega) hx hbx
      obtain ⟨j,u,py⟩ := ih y (by have := Nat.mul_lt_mul_of_pos_right hx2 hy; omega) hy hby
      exact ⟨_,_,px.product py hx hy hc⟩


def envelope (D : Nat) := 2^(D+1)*(2*(unitWidth D*(12*D)+1))

theorem envelope_pos (D : Nat) : 1 ≤ envelope D := by
  unfold envelope; exact Nat.mul_pos (Nat.pow_pos (by decide)) (by omega)

theorem weight_and_valuation (hn : 0 < n) (hb : DefectLe n D) :
    s n ≤ envelope D ∧ (n ≠ 3 → Reduced n → ∀ i, 3^i ∣ n → i ≤ envelope D) := by
  obtain ⟨j,t,p⟩ := estimate hn hb
  have hj := p.depth.count hn hb
  have ht := Nat.mul_le_mul_left (unitWidth D) (p.size.size hn hb)
  have he : 2^j*(2*(unitWidth D*t+1)) ≤ envelope D :=
    Nat.mul_le_mul (Nat.pow_le_pow_right (by decide) hj) (by omega)
  refine ⟨Nat.le_trans p.pack.weight he,?_⟩
  intro h3 hr i hdiv
  exact Nat.le_trans (p.val h3 hr i hdiv)
    (Nat.le_trans (Nat.mul_le_mul_left _ (by omega)) he)

/-- A finite form of the base-two upper estimate in R-0358. This
uses only the arithmetic of optimal expressions, also for n = 1. -/
theorem upper_integer (hn : 0 < n) (hb : 3^star n ≤ 3^D*n^3) :
    K n ≤ envelope D := by
  by_cases hk : K n = 0
  · omega
  have hm := pos hn (K n)
  by_cases he : 3^K n*n = 3
  · have := Nat.le_mul_of_pos_right (3^K n) hn
    have := envelope_pos D
    apply Nat.le_of_not_gt; intro h
    have hh := pm (show 2 ≤ K n by omega)
    change 9 ≤ _ at hh; omega
  have hd : DefectLe (3^K n*n) D := by
    unfold DefectLe
    rw [price hn,attains,Nat.pow_add,Nat.mul_pow,← Nat.pow_mul,Nat.mul_comm (K n) 3]
    exact Nat.le_trans (Nat.mul_le_mul_right _ hb) (Nat.le_of_eq (by ac_rfl))
  have hr : Reduced (3^K n*n) := by
    intro t ht et
    obtain ⟨j,hj⟩ := Nat.exists_eq_succ_of_ne_zero hk
    have H : 3^K n*n = 3*(3^j*n) := by rw [hj,Nat.pow_succ',Nat.mul_assoc]
    have heq := Nat.mul_left_cancel (by decide : 0 < 3) (et.symm.trans H)
    subst t
    rw [price hn,attains,price hn]
    have := star_le n j
    have hne : L n j ≠ star n := fun h => by have := first h; omega
    omega
  exact (weight_and_valuation hm hd).2 he hr _ (Nat.dvd_mul_right _ _)

end IntegerComplexity.Atlas.Exponential
