import IntegerComplexity.Atlas2.Exponential.Core

namespace IntegerComplexity.Atlas.Exponential
variable {l p q r t : Seeds} {b : Seed} {x y z a w v W k B U : Nat}

/-- A binary tree of ternary blocks at the subset sums of the levels.
Shifting the entire number by v digits also allows blocks starting v
positions *before* a nonempty subset sum in the original number. -/
def Clean (w : Nat) : Seeds → Nat → Prop
  | [], x => len3 x ≤ w
  | b::l, x => ∃ h d, x = 3^b.k*h+d ∧ Clean w l h ∧ Clean w l d

theorem len_shift (k x : Nat) : len3 (3^k*x) ≤ k + len3 x := by
  apply len3_le_iff.mpr
  rw [Nat.pow_add]
  exact Nat.mul_lt_mul_of_pos_left (lt_len3 x) (pp k)

theorem Clean.mono (h : Clean w l x) (hw : w ≤ v) : Clean v l x := by
  induction l generalizing x with
  | nil => exact Nat.le_trans h hw
  | cons b l ih =>
    obtain ⟨i,j,e,hi,hj⟩ := h
    exact ⟨i,j,e,ih hi,ih hj⟩

theorem Clean.small (h : len3 x ≤ w) (l : Seeds) : Clean w l x := by
  induction l with
  | nil => exact h
  | cons b l ih =>
    have zero : ∀ t : Seeds, Clean w t 0 := by
      intro t
      induction t with
      | nil => simp [Clean]
      | cons c t hi => exact ⟨0,0,by simp,hi,hi⟩
    exact ⟨0,x,by simp,zero _,ih⟩

theorem Clean.bound (h : Clean w l x) : len3 x ≤ span l + w := by
  unfold span
  induction l generalizing x with
  | nil => simpa [Clean,lev] using h
  | cons b l ih =>
    obtain ⟨i,j,rfl,hi,hj⟩ := h
    have := ih hi
    have := ih hj
    have := len_shift b.k i
    have := len3_add (3^b.k*i) j
    rw [lev,List.length_cons]; omega

theorem Clean.scale (h : Clean w l x) (a : Nat) : Clean (len3 a + w) l (a*x) := by
  induction l generalizing x with
  | nil => exact Nat.le_trans (len3_mul _ _) (Nat.add_le_add_left h _)
  | cons b l ih =>
    obtain ⟨i,j,rfl,hi,hj⟩ := h
    exact ⟨_,_,by rw [Nat.mul_add,Nat.mul_left_comm],ih hi,ih hj⟩

theorem Clean.add (hx : Clean w l x) (hy : Clean w l y) : Clean (w+1) l (x+y) := by
  induction l generalizing x y with
  | nil =>
    simp only [Clean] at *
    have := len3_add x y; omega
  | cons b l ih =>
    obtain ⟨i,j,rfl,hi,hj⟩ := hx
    obtain ⟨m,n,rfl,hm,hn⟩ := hy
    exact ⟨_,_,by rw [Nat.mul_add]; omega,ih hi hm,ih hj hn⟩

theorem lift_prod (d : Part l p q) (h : Clean w q x) :
    Clean (mass p + w) l (A p*x) := by
  induction d generalizing x with
  | nil => simpa [A,mass] using h
  | @left l p q b _ ih =>
    have hi := ih h
    rw [A,mass,Nat.mul_assoc,Seed.a,Nat.add_mul]
    exact ⟨_,_,rfl,hi.mono (by omega),(hi.scale b.c).mono (by omega)⟩
  | @right l p q b _ ih =>
    obtain ⟨i,j,rfl,hi,hj⟩ := h
    exact ⟨_,_,by rw [Nat.mul_add,Nat.mul_left_comm],ih hi,ih hj⟩

theorem blocks_inj {i j m n : Nat} (e : 3^k*i+j = 3^k*m+n) (hj : j < 3^k)
    (hn : n < 3^k) : i = m ∧ j = n := by
  have he := congrArg (· % 3^k) e
  simp only [Nat.mul_add_mod,Nat.mod_eq_of_lt hj,Nat.mod_eq_of_lt hn] at he
  exact ⟨Nat.eq_of_mul_eq_mul_left (pp k) (by omega),he⟩

/-- A carry across a cut with v zero positions above it forces the
upper summands to pay for a run of v twos. This also accounts for the
borrow in the equivalent subtraction, without a digit-by-digit algorithm. -/
theorem no_carry {i j : Nat} (e : x+y = 3^k*(3^v*i)+j) (hj : j < 3^k)
    (hc : s x + s y < 2*v) :
    x/3^k + y/3^k = 3^v*i ∧ x%3^k + y%3^k = j := by
  have ex := Nat.div_add_mod x (3^k)
  have ey := Nat.div_add_mod y (3^k)
  have lx := Nat.mod_lt x (pp k)
  have ly := Nat.mod_lt y (pp k)
  by_cases h : x%3^k + y%3^k < 3^k
  · exact blocks_inj (by rw [Nat.mul_add]; omega) h hj
  have h1 : x/3^k + y/3^k + 1 = 3^v*i := by
    refine (blocks_inj (j := x%3^k + y%3^k - 3^k) (n := j) ?_ (by omega) hj).1
    rw [Nat.mul_add,Nat.mul_add,Nat.mul_one]; omega
  have hb := borrow (x := 1) (b := 0) (k := v) (a := i) (y := x/3^k + y/3^k)
    (by omega) (by decide)
  simp only [Nat.sub_zero, Nat.sub_self, sz, Nat.add_zero] at hb
  have := sa (x/3^k) (y/3^k)
  have := split x k
  have := split y k
  omega

theorem addend (h : Clean w l z) (hs : Spread W l) (hw : v+w ≤ W)
    (he : x+y = 3^v*z) (hc : s x + s y < 2*v) : Clean (v+w) l x := by
  induction l generalizing x y z with
  | nil =>
    rw [Clean] at h ⊢
    have := len3_mono (show x ≤ 3^v*z by omega)
    have := len_shift v z
    omega
  | cons b l ih =>
    obtain ⟨i,j,rfl,hi,hj⟩ := h
    rw [Nat.mul_add,Nat.mul_left_comm] at he
    have low : 3^v*j < 3^b.k := len3_le_iff.mp (by
      have := len_shift v j; have := hj.bound; have := hs.1; omega)
    obtain ⟨eh,el⟩ := no_carry he low hc
    have := split x b.k
    have := split y b.k
    exact ⟨_,_,(Nat.div_add_mod x _).symm, ih hi hs.2 eh (by omega),
      ih hj hs.2 el (by omega)⟩


theorem Alen (p : Seeds) : len3 (A p) ≤ span p + (mass p + 1) := by
  have he := lift_prod (Part.all p) (x := 1) (w := 1) (by
    rw [Clean]; exact len3_le_iff.mpr (by decide))
  simpa using he.bound

private theorem fits {m n h i f : Nat} (hm : len3 m ≤ i) (hn : len3 n ≤ f)
    (hh : len3 h ≤ i+f) (hs : i+f+1 ≤ k) : m*n+h < 3^k := by
  apply len3_le_iff.mp
  have := len3_mul m n; have := len3_add (m*n) h; omega

/-- Eliminate a prefix P. At a level belonging to P the high copy
cancels the constant a (the scaled +1). At other levels compare both
halves. Thus no negative coefficient of E-X can hide behind a borrow. -/
theorem compare_windows (d : Part l p q) (hs : Spread W l)
    (hw : mass p + w + 3 ≤ W) (hx : Clean w l x) (hz : Clean w l z)
    (he : Clean w q y) (ha : len3 a ≤ w) (h0 : p = [] → a = 0)
    (eq : A p*x+z = A p*y+a) : ∃ t, y = x+t ∧ Clean w q t := by
  induction d generalizing x y z a with
  | nil =>
    rw [h0 rfl,A,Nat.one_mul,Nat.one_mul,Nat.add_zero] at eq
    exact ⟨z,eq.symm,hz⟩
  | @left l p q b d ih =>
    obtain ⟨i,j,rfl,hi,hj⟩ := hx
    obtain ⟨u,v,rfl,hu,hv⟩ := hz
    have hk := hs.1
    have hm := d.spans
    rw [mass] at hw
    have hxy : 3^b.k*i+j ≤ y+a := by
      apply Nat.le_of_mul_le_mul_left _ (Apos (b::p))
      rw [Nat.mul_add _ y a]
      have := Nat.le_mul_of_pos_left a (Apos (b::p))
      omega
    have hlt : y+a < 3^b.k := len3_le_iff.mp (by
      have := he.bound; have := len3_add y a; omega)
    have hzero : i = 0 := by
      apply Classical.byContradiction; intro ht
      have := Nat.le_mul_of_pos_right (3^b.k) (Nat.pos_of_ne_zero ht)
      omega
    rw [hzero,Nat.mul_zero,Nat.zero_add] at eq ⊢
    have hl := len3_mul b.c (A p)
    have hl' := Alen p
    have h1 : b.c*A p*j+v < 3^b.k :=
      fits (i := span l + mass p + len3 b.c + 1) (f := span l + w)
        (by omega) hj.bound (by have := hv.bound; omega) (by omega)
    have h2 : b.c*A p*y+a < 3^b.k :=
      fits (i := span l + mass p + len3 b.c + 1) (f := span l + w)
        (by omega) (by have := he.bound; omega) (by omega) (by omega)
    rw [A,Seed.a,Nat.add_mul,Nat.add_mul,Nat.add_mul _ _ y,
      Nat.mul_assoc (3^b.k),Nat.mul_assoc (3^b.k)] at eq
    have h3 : 3^b.k*(A p*j+u)+(b.c*A p*j+v) = 3^b.k*(A p*y)+(b.c*A p*y+a) := by
      rw [Nat.mul_add]; omega
    exact ih hs.2 (by omega) hj hu he (a := 0) (by simp) (fun _ => rfl)
      (by rw [Nat.add_zero]; exact (blocks_inj h3 h1 h2).1)
  | @right l p q b d ih =>
    obtain ⟨i,j,rfl,hi,hj⟩ := hx
    obtain ⟨u,v,rfl,hu,hv⟩ := hz
    obtain ⟨m,n,rfl,hm,hn⟩ := he
    have hk := hs.1
    have ha' := Alen p
    have hsp := d.spans
    have h1 : A p*j+v < 3^b.k :=
      fits (i := span p + (mass p + 1)) (f := span l + w)
        ha' hj.bound (by have := hv.bound; omega) (by omega)
    have h2 : A p*n+a < 3^b.k :=
      fits (i := span p + (mass p + 1)) (f := span l + w)
        ha' (by have := hn.bound; omega) (by omega) (by omega)
    rw [Nat.mul_add,Nat.mul_add (A p) _ n,Nat.mul_left_comm (A p) (3^b.k),
      Nat.mul_left_comm (A p) (3^b.k)] at eq
    have h3 : 3^b.k*(A p*i+u)+(A p*j+v) = 3^b.k*(A p*m)+(A p*n+a) := by
      rw [Nat.mul_add]; omega
    obtain ⟨e1,e2⟩ := blocks_inj h3 h1 h2
    obtain ⟨h,hh,hc⟩ := ih hs.2 hw hi hu hm (a := 0) (by simp) (fun _ => rfl)
      (by rw [Nat.add_zero]; exact e1)
    obtain ⟨f,hf,fc⟩ := ih hs.2 hw hj hv hn ha h0 e2
    exact ⟨3^b.k*h+f,by rw [hh,hf,Nat.mul_add]; omega, h,f,rfl,hc,fc⟩

end IntegerComplexity.Atlas.Exponential
