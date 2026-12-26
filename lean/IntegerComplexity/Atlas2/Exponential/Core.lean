import IntegerComplexity.Atlas2.Cubic

/-! Indexed seed products, in decreasing order of level. A partition assigns
each occurrence, including in the presence of equal constants, to one side. -/
namespace IntegerComplexity.Atlas.Exponential

structure Seed where
  k : Nat
  c : Nat
  hk : 0 < k
  unit : ¬3 ∣ c
  minimum : ∀ t, 0 < t → s c ≤ s (c*t)

def Seed.a (b : Seed) := 3^b.k + b.c

theorem Seed.cp (b : Seed) : 0 < b.c :=
  Nat.pos_of_ne_zero (fun h => b.unit (by rw [h]; simp))

theorem Seed.ap (b : Seed) : 1 < b.a := by
  unfold a
  have := pp b.k
  have := b.cp
  omega

theorem Seed.au (b : Seed) : ¬3 ∣ b.a := by
  have hd : 3 ∣ 3^b.k := by simpa using Nat.pow_dvd_pow 3 b.hk
  exact fun h => b.unit ((Nat.dvd_add_right hd).mp h)

theorem weight_pos {x : Nat} (h : 0 < x) : 0 < s x :=
  Nat.pos_of_ne_zero (fun he => absurd (s_eq_zero _ he) (Nat.ne_of_gt h))

abbrev Seeds := List Seed
def A : Seeds → Nat
  | [] => 1
  | b::l => b.a * A l
def lev : Seeds → Nat
  | [] => 0
  | b::l => b.k + lev l
def sig : Seeds → Nat
  | [] => 0
  | b::l => s b.c + sig l
def mass : Seeds → Nat
  | [] => 0
  | b::l => len3 b.c + mass l
def loss : Seeds → Nat
  | [] => 0
  | b::l => (if l = [] then 0 else s b.c) + loss l
def priceSum (l : Seeds) := 3*lev l + sig l
def span (l : Seeds) := lev l + l.length

variable {l p q r t u : Seeds} {b : Seed} {x y w v : Nat}

theorem Apos (l : Seeds) : 0 < A l := by
  induction l with
  | nil => exact Nat.zero_lt_one
  | cons b l ih => exact Nat.mul_pos (Nat.lt_trans Nat.zero_lt_one b.ap) ih

theorem Abig (h : l ≠ []) : 1 < A l := by
  cases l with
  | nil => contradiction
  | cons b l => exact Nat.lt_of_lt_of_le b.ap (Nat.le_mul_of_pos_right _ (Apos l))

theorem Aunit (l : Seeds) : ¬3 ∣ A l := by
  induction l with
  | nil => exact (by decide : ¬3 ∣ 1)
  | cons b l ih => exact fun hd => (three_mul hd).elim b.au ih

theorem Alev (l : Seeds) : 3^lev l ≤ A l := by
  induction l with
  | nil => simp [lev,A]
  | cons b l ih =>
    rw [lev,A,Nat.pow_add]
    exact Nat.mul_le_mul (Nat.le_add_right _ _) ih

theorem loss_lt (h : l ≠ []) : loss l < sig l := by
  induction l with
  | nil => contradiction
  | cons b l ih =>
    rw [loss,sig]
    by_cases hz : l = []
    · subst l; simpa [loss,sig] using weight_pos b.cp
    · rw [ite_eq_right hz]; exact Nat.add_lt_add_left (ih hz) _

theorem loss_le (l : Seeds) : loss l ≤ sig l := by
  by_cases h : l = []
  · simp [h,loss,sig]
  exact Nat.le_of_lt (loss_lt h)

/-- The left and right sublists inherit the order of the parent. -/
inductive Part : Seeds → Seeds → Seeds → Prop
  | nil : Part [] [] []
  | left {l p q : Seeds} (b : Seed) : Part l p q → Part (b::l) (b::p) q
  | right {l p q : Seeds} (b : Seed) : Part l p q → Part (b::l) p (b::q)

theorem Part.flip (d : Part l p q) : Part l q p := by
  induction d with
  | nil => exact .nil
  | left b _ ih => exact .right b ih
  | right b _ ih => exact .left b ih

theorem Part.all (l : Seeds) : Part l l [] := by
  induction l with
  | nil => exact .nil
  | cons b _ ih => exact .left b ih

theorem Part.sub (d : Part l p q) : p.Sublist l := by
  induction d with
  | nil => exact .slnil
  | left b _ ih => exact .cons_cons b ih
  | right b _ ih => exact .cons b ih

theorem Part.join (d : Part l p q) (e : Part q r t) :
    ∃ u, Part l u t ∧ Part u p r := by
  induction d generalizing r t with
  | nil => cases e; exact ⟨[], .nil, .nil⟩
  | left b _ ih =>
    obtain ⟨u,hu,hr⟩ := ih e
    exact ⟨_, .left b hu, .left b hr⟩
  | right b _ ih =>
    cases e with
    | left _ e =>
      obtain ⟨u,hu,hr⟩ := ih e
      exact ⟨_, .left b hu, .right b hr⟩
    | right _ e =>
      obtain ⟨u,hu,hr⟩ := ih e
      exact ⟨_, .right b hu, hr⟩

theorem Part.prod (d : Part l p q) : A l = A p * A q := by
  induction d with
  | nil => simp [A]
  | left b _ ih => rw [A,A,ih,Nat.mul_assoc]
  | right b _ ih => rw [A,A,ih,Nat.mul_left_comm]

theorem Part.stats (d : Part l p q) :
    l.length = p.length + q.length ∧ lev l = lev p + lev q ∧
    sig l = sig p + sig q ∧ mass l = mass p + mass q := by
  induction d with
  | nil => simp [lev,sig,mass]
  | left b _ ih | right b _ ih =>
    simp only [List.length_cons,lev,sig,mass]; omega

theorem Part.price (d : Part l p q) : priceSum l = priceSum p + priceSum q := by
  have := d.stats; unfold priceSum; omega

theorem Part.spans (d : Part l p q) : span l = span p + span q := by
  have := d.stats; unfold span; omega

theorem sub_stats (d : p.Sublist l) :
    span p ≤ span l ∧ sig p ≤ sig l ∧ mass p ≤ mass l ∧ lev p ≤ lev l := by
  unfold span
  induction d with
  | slnil => simp
  | cons _ _ ih | cons_cons _ _ ih =>
    simp only [List.length_cons,lev,sig,mass]; omega

def Spread (w : Nat) : Seeds → Prop
  | [] => True
  | b::l => 2 * span l + w ≤ b.k ∧ Spread w l

theorem Spread.sub (h : Spread w l) (d : p.Sublist l) : Spread w p := by
  induction d with
  | slnil => trivial
  | cons _ _ ih => exact ih h.2
  | cons_cons _ d ih =>
    have := sub_stats d
    exact ⟨by have := h.1; omega, ih h.2⟩

end IntegerComplexity.Atlas.Exponential
