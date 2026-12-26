import IntegerComplexity.Atlas.Affine

/-! Full root labels for ordinary complexity. This module is independent
of the construction of the prescribed patterns. -/
namespace IntegerComplexity.Atlas
variable {a b k z d f x y r u c j : Nat}

theorem finite_prices (a b : Nat) :
    ∃ m, ∀ k, m ≤ k → ∀ c v, c ≤ a → v ≤ b → 0 < c →
      C (3^k*c+v) = 3*k+F c v := by
  let P := fun c v k => 0 < c → C (3^k*c+v) = 3*k+F c v
  have hh : ∀ c, c ≤ a → Ev (fun k => ∀ v, v ≤ b → P c v k) := by
    intro c _
    apply Ev.finite (P := P c)
    intro v _
    by_cases hc : 0 < c
    · obtain ⟨t,ht⟩ := affine hc v
      exact ⟨t,fun k hk _ => ht k hk⟩
    exact ⟨0,fun _ _ hp => False.elim (hc hp)⟩
  obtain ⟨m,hm⟩ := Ev.finite (P := fun c k => ∀ v, v ≤ b → P c v k) a hh
  exact ⟨m,fun k hk c v h1 h2 h3 => hm k hk c h1 v h2 h3⟩

def SumRoot (n x y : Nat) :=
  0 < x ∧ x ≤ y ∧ n = x+y ∧ C n = C x+C y
def ProductRoot (n d f : Nat) :=
  1 < d ∧ d ≤ f ∧ n = d*f ∧ C n = C d+C f

def SumLabel (a b k x y : Nat) :=
  0 < x ∧ ∃ v, b = x+v ∧ y = 3^k*a+v ∧ F a b = C x+F a v

def ProductLabel (a b k d f : Nat) :=
  1 < d ∧ ∃ r u c v : Nat, 0 < u ∧ ¬3 ∣ u ∧ d = 3^r*u ∧ a = u*c ∧ b = d*v ∧
    f = 3^(k-r)*c+v ∧ F a b = L u r+F c v

theorem roots (ha : 0 < a) (hb : 0 < b) :
    Ev (fun k =>
      (∀ x y, SumRoot (3^k*a+b) x y ↔ SumLabel a b k x y) ∧
      (∀ d f, ProductRoot (3^k*a+b) d f ↔ ProductLabel a b k d f)) := by
  obtain ⟨m,hm⟩ := finite_prices a b
  refine ⟨m+2*((3^(C a+b))^13+b)+a+b+4,fun k hk => ?_⟩
  have hh := hm k (by omega) a b (by omega) (by omega) ha
  have hs : ∀ x v, 0 < x → b = x+v →
      (SumRoot (3^k*a+b) x (3^k*a+v) ↔ F a b = C x+F a v) := by
    intro x v hx hv
    have := hm k (by omega) a v (by omega) (by omega) ha
    have := aff_le ha k v
    have := grow k
    unfold SumRoot
    omega
  have ht : ∀ r u c v, 0 < u → 1 < 3^r*u → a = u*c → b = 3^r*u*v →
      (ProductRoot (3^k*a+b) (3^r*u) (3^(k-r)*c+v) ↔ F a b = L u r+F c v) := by
    intro r u c v hu hd hac hbv
    have hcp : 0 < c := Nat.pos_of_mul_pos_left (show 0 < u*c by omega)
    have hca := Nat.le_mul_of_pos_left c hu
    have hvp : 0 < v := Nat.pos_of_mul_pos_left (show 0 < 3^r*u*v by omega)
    have hv := Nat.le_mul_of_pos_left v (pos hu r)
    have hdb := Nat.le_mul_of_pos_right (3^r*u) hvp
    have := grow r
    have := Nat.le_mul_of_pos_right (3^r) hu
    have hi := hm (k-r) (by omega) c v (by omega) (by omega) hcp
    have := grow (k-r)
    have := aff_le hcp (k-r) v
    have := price hu r
    have he := factor_id u c r (k-r) v
    rw [Nat.add_sub_of_le (by omega),← hac,← hbv] at he
    unfold ProductRoot
    omega
  constructor
  · intro x y
    constructor
    · rintro ⟨hx,hxy,he,hc⟩
      have hxb := sep_add ha (k := k) (b := b) (by omega) hx hxy he.symm (he ▸ hc)
      obtain ⟨v,hv⟩ := Nat.exists_eq_add_of_le hxb
      have hy : y = 3^k*a+v := by omega
      exact ⟨hx,v,hv,hy,(hs x v hx hv).mp (by unfold SumRoot; rw [← hy]; omega)⟩
    · rintro ⟨hx,v,hv,rfl,hc⟩
      exact (hs x v hx hv).mpr hc
  · intro d f
    constructor
    · rintro ⟨hd,hdf,he,hc⟩
      have := aff_cost ha k b
      have := starC d
      have := starC f
      obtain ⟨hdb,hda⟩ := sep_mul (D := C a+b) ha (k := k) (b := b)
        (by omega) (by omega) hdf he.symm (by omega)
      have := Nat.le_of_dvd hb hdb
      obtain ⟨r,u,hu,h3,rfl⟩ := strip (d := d) (by omega)
      obtain ⟨c,hac⟩ := cancel3 h3 (Nat.dvd_trans (Nat.dvd_mul_left u (3^r)) hda)
      obtain ⟨v,hbv⟩ := hdb
      have := grow r
      have := Nat.le_mul_of_pos_right (3^r) hu
      have hf : f = 3^(k-r)*c+v := by
        apply Nat.mul_left_cancel (pos hu r)
        rw [← he,← factor_id,Nat.add_sub_of_le (by omega),← hac,← hbv]
      refine ⟨hd,r,u,c,v,hu,h3,rfl,hac,hbv,hf,(ht r u c v hu hd hac hbv).mp ?_⟩
      rw [← hf]
      exact ⟨hd,hdf,he,hc⟩
    · rintro ⟨hd,r,u,c,v,hu,_,rfl,hac,hbv,rfl,hc⟩
      exact (ht r u c v hu hd hac hbv).mpr hc

end IntegerComplexity.Atlas
