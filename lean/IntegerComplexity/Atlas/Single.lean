import IntegerComplexity.Atlas.Factors

namespace IntegerComplexity.Atlas
variable {a b k z d f x y r u c j h G : Nat}

theorem s_pos (hx : 0 < x) : 0 < s x := by
  induction x using Nat.strongRecOn with
  | ind t ih =>
    rw [digit]
    by_cases h : t < 3
    · omega
    have := ih (t/3) (by omega) (by omega)
    omega

theorem pow3dvd (hk : 0 < k) (a : Nat) : 3 ∣ 3^k*a :=
  Nat.dvd_mul_right_of_dvd (Nat.pow_dvd_pow 3 (show 1 ≤ k by omega)) a

theorem prime_shift (hk : 0 < k) (hu : ¬3 ∣ b) (a : Nat) : ¬3 ∣ 3^k*a+b :=
  fun h => hu ((Nat.dvd_add_iff_right (pow3dvd hk a)).mpr h)

theorem before (ht : x < a) (he : 3^h*b = a+x) (hj : j < h) : 3^j*b < a := by
  have hh := Nat.mul_le_mul_right b (pm (show j+1 ≤ h by omega))
  rw [Nat.pow_succ',Nat.mul_assoc,he] at hh
  omega

theorem full_low (p : Full a (3^j*b) z) (hu : ¬3 ∣ a) (hb : 0 < b) (hlt : b < a) :
    a ≤ 3^j*b ∧ star a+2 ≤ z := by
  obtain ⟨r,v,y,w,q,hy,he,hz,hw,hq⟩ := p
  have ha := Nat.le_mul_of_pos_left a (pp (r+v))
  have := Nat.le_mul_of_pos_right (3^(r+v)*a) hy
  have hw' : 0 < w := by
    apply Nat.pos_of_ne_zero
    intro e
    rw [e,Nat.add_zero,Nat.mul_comm _ a,Nat.mul_assoc] at he
    have := Nat.le_of_dvd hb (cancel3 hu ⟨_,he⟩)
    omega
  have := star_le a v
  have := s_pos hy
  have := cp hw'
  omega


def U : Nat → Nat
  | 0 => 0
  | i+1 => 3*U i+1

theorem Uweight (i : Nat) : s (U i) = i := by
  induction i with
  | zero => exact sz
  | succ i ih => rw [U,low _ _ (by decide),ih]

theorem Uunit (i : Nat) : ¬3 ∣ U (i+1) := by rw [U]; omega

/-- Seed for §5, independently of the multi-event insertion rule. -/
theorem single_seed (hh : 0 < h) (G : Nat) :
    ∃ a b, 1 < a ∧ ¬3 ∣ a ∧ 0 < b ∧ ¬3 ∣ b ∧ 3^h*b = a+1 ∧ s b = G+2 ∧
      Gap a (G+2) ∧ C a = star a := by
  let B := U (G+1)
  have hB : ¬3 ∣ B := Uunit G
  have hp : 0 < B := by omega
  let c := 3^h*B-1
  have hc : ¬3 ∣ c := by have := pow3dvd hh B; have := pos hp h; unfold c; omega
  obtain ⟨m,hm⟩ := seed c (G+2) hc
  let i := m+B+1
  let a := 3^(h+i)+c
  let b := 3^i+B
  have hi : B < 3^i := by have := grow i; unfold i at *; omega
  have he : 3^h*b = a+1 := by
    unfold a b c
    rw [Nat.mul_add,Nat.pow_add 3 h i]
    have := pos hp h
    omega
  have hs : s b = G+2 := by
    have := blocks 1 hi
    rw [Nat.mul_one,s1] at this
    unfold b
    rw [this,show s B = G+1 from Uweight _]
    omega
  have hq := hm (h+i) (by unfold i; omega)
  change Gap a (G+2) ∧ ∀ j, L a j = 3*(h+i)+s c at hq
  have h0 := hq.2 0
  rw [Lzero] at h0
  have ht := hq.2 (K a)
  rw [attains] at ht
  have ha : 1 < a := by have := grow (h+i); unfold a; omega
  have hu : ¬3 ∣ a := by have := pow3dvd hh b; omega
  have hb : ¬3 ∣ b := by
    have := prime_shift (show 0 < i by unfold i; omega) hB 1
    rwa [Nat.mul_one] at this
  exact ⟨a,b,ha,hu,by unfold b; omega,hb,he,hs,hq.1,by omega⟩

theorem single_prices (hh : 0 < h) (ha : 1 < a) (hu : ¬3 ∣ a) (hb : 0 < b)
    (he : 3^h*b = a+1) (hs : s b = G+2) (hg : Gap a (G+2)) (hst : C a = star a) :
    Ev (fun k => ∀ j, L (3^k*a+b) j = 3*k+star a+2+(if j < h then G else 0)) := by
  have hap : 0 < a := by omega
  have hlt : b < a := by simpa using before ha he (j := 0) hh
  have hp : Path a (3^h*b) (star a+2) := by
    have p := Path.times (u := a) (r := 0) (c := 1) (y := 1) hap hu
      (by simpa) (by decide) (pure 1 1)
    have h := Path.plus (x := 1) (by decide) p
    rw [Lzero,hst,star_one,s1,one,Nat.pow_zero,Nat.one_mul,Nat.mul_one] at h
    rw [he,Nat.add_comm a,show star a+2 = 1+(star a+(0+1)) by omega]
    exact h
  obtain ⟨m,hm⟩ := trajectory hap b
  refine ⟨m,fun k hk j => ?_⟩
  have hj := hm k hk j
  have hupp := (pure a (3^j*b)).bound
  rw [sp,hs] at hupp
  have hh' := hm k hk h
  have := hp.bound
  have hlow : star a+2+(if j < h then G else 0) ≤ F a (3^j*b) := by
    rcases paths (best a (3^j*b)) hap hg with p | p | p
    · rw [sp,hs] at p
      split <;> omega
    · split <;> omega
    · have hq := full_low p hu hb hlt
      split
      · next h => have := before ha he h; omega
      · omega
  split
  · next h => rw [ite_eq_left h] at hlow; omega
  · next h =>
      have := anti (aff_pos hap k b) (show _ ≤ j by exact Nat.le_of_not_gt h)
      rw [ite_eq_right h] at hlow
      omega

def pulse (h G j : Nat) := if j = h then G else 0

theorem single (hh : 0 < h) (G : Nat) : Family (pulse h G) := by
  obtain ⟨a,b,ha,hu,hb,h3,he,hs,hg,hst⟩ := single_seed hh G
  obtain ⟨m,hm⟩ := single_prices hh ha hu hb he hs hg hst
  refine ⟨a,b,m+1,by omega,hb,by omega,h3,fun k hk => ?_⟩
  rw [Nat.mul_comm]
  have hp := aff_pos (a := a) (by omega) k b
  refine ⟨hp,fun i => ?_⟩
  have hi := hm k (by omega)
  rw [price hp,price hp,hi,hi]
  unfold pulse
  split <;> split <;> split <;> omega

theorem witnesses {d : Nat → Nat} (hf : Family d) (N : Nat) :
    ∃ n, N < n ∧ ¬3 ∣ n ∧ Realizes n d := by
  obtain ⟨a,b,m,ha,hb,hm,hu,h⟩ := hf
  let k := N+m
  have he := h k (by unfold k; omega)
  rw [Nat.mul_comm] at he
  have := grow k
  have := aff_le ha k b
  exact ⟨_,by show N < 3^k*a+b; unfold k at *; omega,prime_shift (by unfold k; omega) hu a,he⟩

theorem pulse_total (hh : 0 < h) (G : Nat) : total (pulse h G) h = G := by
  have hf : ∀ i, i < h → total (pulse h G) i = 0 := by
    intro i hi
    induction i with
    | zero => rfl
    | succ i ih =>
      rw [total,ih (by omega),pulse,ite_eq_right (by omega)]
  cases h with
  | zero => omega
  | succ h => rw [total,hf _ (by omega),pulse,ite_eq_left rfl,Nat.zero_add]

theorem pairs (hh : 0 < h) (hg : 0 < G) (N : Nat) :
    ∃ n, N < n ∧ ¬3 ∣ n ∧ K n = h ∧ Delta n = G := by
  obtain ⟨n,hn,hu,hr⟩ := witnesses (single hh G) N
  have hk : K n ≤ h := (last_iff hr _).mpr (fun j hj => by rw [pulse,ite_eq_right (by omega)])
  have hge : h ≤ K n := by
    apply Nat.le_of_not_gt
    intro hh'
    have hz := (last_iff hr _).mp (Nat.le_refl (K n)) h hh'
    rw [pulse,ite_eq_left rfl] at hz
    omega
  exact ⟨n,hn,hu,by omega,(saving hr hk).trans (pulse_total hh G)⟩

theorem unbounded (N : Nat) : ∃ n, N < n ∧ ¬3 ∣ n ∧ N < K n ∧ N < Delta n := by
  obtain ⟨n,hn,hu,hk,hd⟩ := pairs (h := N+1) (G := N+1) (by omega) (by omega) N
  exact ⟨n,hn,hu,by omega,by omega⟩

end IntegerComplexity.Atlas
