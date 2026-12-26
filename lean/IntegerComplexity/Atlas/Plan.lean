import IntegerComplexity.Atlas.Insert

namespace IntegerComplexity.Atlas

abbrev Events := List (Nat × Nat)

inductive Valid : Events → Prop where
  | nil : Valid []
  | cons {h g : Nat} {p : Events} : 0 < h → 0 < g → Valid p → Valid ((h,g)::p)

/-- With m more insertions due, each size is inflated by 3m times its wait. -/
def loss : Events → Nat → Nat → Nat
  | [], _, _ => 0
  | (h,g)::p, m, i => if i < h then 0 else g+3*m*h+loss p m (i-h)

def last : Events → Nat → Nat
  | [], _ => 0
  | (h,_)::p, i => if i < h then 0 else h+last p (i-h)

def mass : Events → Nat → Nat
  | [], _ => 0
  | (h,g)::p, m => g+3*m*h+mass p m

def Follows (a : Nat) (p : Events) (m : Nat) :=
  ∀ i, C a = L a i + loss p m i

variable {p : Events} {a b k z q t y r u v w i j h g m S B : Nat}

theorem loss_zero (hp : Valid p) (m : Nat) : loss p m 0 = 0 := by
  cases hp with
  | nil => rfl
  | cons hh _ _ => rw [loss,ite_eq_left hh]

theorem loss_mono (p : Events) (m : Nat) (h : i ≤ j) : loss p m i ≤ loss p m j := by
  induction p generalizing i j with
  | nil => exact Nat.le_refl _
  | cons e p ih =>
    obtain ⟨r,g⟩ := e
    have := ih (i := i-r) (j := j-r) (by omega)
    rw [loss,loss]
    split <;> split <;> omega

theorem inflate (p : Events) (m i : Nat) :
    loss p (m+1) i = loss p m i + 3*last p i := by
  induction p generalizing i with
  | nil => rfl
  | cons e p ih =>
    obtain ⟨r,g⟩ := e
    rw [loss,loss,last,ih,Nat.mul_add 3 m,Nat.add_mul]
    split <;> omega

theorem endpoint (p : Events) (m i : Nat) :
    last p i ≤ i ∧ last p (last p i) = last p i ∧ loss p m (last p i) = loss p m i := by
  induction p generalizing i with
  | nil => simp [last,loss]
  | cons e p ih =>
    obtain ⟨r,g⟩ := e
    have ht := ih (i-r)
    by_cases h : i < r
    · simp [last,loss,h,show 0 < r by omega]
    · have h' : ¬r+last p (i-r) < r := by omega
      simp only [last,loss,ite_eq_right h,ite_eq_right h',Nat.add_sub_cancel_left]
      omega

theorem mass_tail (p : Events) (m : Nat) : Ev (fun i => loss p m i = mass p m) := by
  induction p with
  | nil => exact ⟨0,fun _ _ => rfl⟩
  | cons e p ih =>
    obtain ⟨r,g⟩ := e
    obtain ⟨n,hn⟩ := ih
    refine ⟨r+n,fun i hi => ?_⟩
    dsimp only
    rw [loss,ite_eq_right (by omega),mass,hn _ (by omega)]

theorem Follows.delta (hp : Follows a p m) (ha : 0 < a) : C a = star a + mass p m := by
  obtain ⟨i,hi⟩ := mass_tail p m
  have he := hp (i+K a)
  rw [tail ha (by omega),hi _ (by omega)] at he
  exact he

theorem records (ha : 0 < a) (hp : Follows a p (m+1)) (i : Nat) :
    C a = record a i + loss p m i := by
  obtain ⟨v,hv,he⟩ := record_at a i
  have hv' := hp v
  rw [inflate] at hv'
  have := price ha v
  have := (endpoint p m v).1
  have := loss_mono p m hv
  obtain ⟨hl,hl',hl''⟩ := endpoint p m i
  have hx := hp (last p i)
  rw [inflate,hl',hl''] at hx
  have := price ha (last p i)
  have := record_le hl a
  omega

theorem prepend (ha : 0 < a) (ht : 0 < t) (hu : ¬3 ∣ a)
    (hl : Large a t S B) (hst : C t = star t)
    (he : 3^h*b = a+t) (hs : s b = S) (hg : Gap a S)
    (hh : 0 < h) (hp : Follows a p (m+1))
    (hw : S = 1+C t+mass p (m+1)+(g+3*m*h)) :
    Ev (fun k => Follows (3^k*a+b) ((h,g)::p) m) := by
  obtain ⟨n,hn⟩ := insertion ha ht hu hl hst he hs hg
  refine ⟨n,fun k hk j => ?_⟩
  obtain ⟨h0,h1⟩ := hn k hk
  have hc := h0 0 hh
  rw [Lzero] at hc
  by_cases hj : j < h
  · rw [loss,ite_eq_left hj,h0 j hj]; omega
  obtain ⟨i,rfl⟩ := Nat.exists_eq_add_of_le (Nat.le_of_not_gt hj)
  have := hp.delta ha
  have := records ha hp i
  rw [loss,ite_eq_right hj,Nat.add_sub_cancel_left,h1]
  omega

/-- The event representation is complete, including the empty support. -/
theorem encode (d : Nat → Nat) (hd : FiniteSupport d) :
    ∃ p, Valid p ∧ ∀ i, loss p 0 (i+1) = loss p 0 i + d (i+1) := by
  obtain ⟨N,hN⟩ := hd
  induction N using Nat.strongRecOn generalizing d with
  | ind N ih =>
    by_cases h : ∃ j, 0 < j ∧ d j ≠ 0
    · obtain ⟨r,⟨hr,hrd⟩,hmin⟩ := least h
      have hrN : r ≤ N := Nat.le_of_not_gt fun q => hrd (hN r q)
      obtain ⟨p,hp,he⟩ := ih (N-r) (by omega) (fun i => d (r+i)) (fun j hj => hN _ (by omega))
      refine ⟨(r,d r)::p,.cons hr (Nat.pos_of_ne_zero hrd) hp,fun i => ?_⟩
      by_cases hi : i+1 < r
      · have hz : d (i+1) = 0 := by
          apply Classical.byContradiction
          intro hne
          have := hmin (i+1) ⟨by omega,hne⟩
          omega
        rw [loss,loss,ite_eq_left hi,ite_eq_left (show i < r by omega),hz]
      by_cases hi' : i < r
      · rw [loss,loss,ite_eq_right hi,ite_eq_left hi',show i+1 = r by omega,
          Nat.sub_self,loss_zero hp]
        omega
      obtain ⟨v,rfl⟩ := Nat.exists_eq_add_of_le (Nat.le_of_not_gt hi')
      rw [loss,loss,ite_eq_right hi,ite_eq_right hi',Nat.add_sub_cancel_left,
        show r+v+1-r = v+1 by omega,he,Nat.add_assoc r v 1]
      omega
    · refine ⟨[],.nil,fun i => ?_⟩
      have hz : d (i+1) = 0 := Classical.byContradiction fun q => h ⟨_,by omega,q⟩
      simp [loss,hz]

end IntegerComplexity.Atlas
