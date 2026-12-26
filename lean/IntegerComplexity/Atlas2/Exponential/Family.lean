import IntegerComplexity.Atlas2.Exponential.Paths
import IntegerComplexity.Atlas2.Exponential.Constants

namespace IntegerComplexity.Atlas.Exponential
variable {l p q r t : Seeds} {b : Seed} {x y z a w v W k B U : Nat}

variable {H n m h E : Nat}

/-- Pick each new level after all lower levels, including the uniform
subproduct threshold from P. No bound on the number of constants. -/
theorem choose_levels (cs : List Nat) (hv : ∀ i ∈ cs, Valid i) (H W : Nat) :
    ∃ l : Seeds, l.map Seed.c = cs ∧ Spread W l ∧ Ready H l ∧
      (l ≠ [] → C (A l) ≤ priceSum l) := by
  induction cs with
  | nil =>
    refine ⟨[],rfl,trivial,?_,by simp⟩
    intro t ht; cases ht; exact Head.empty _
  | cons c cs ih =>
    obtain ⟨l,hl,hs,hr,hc⟩ := ih (fun i hi => hv i (by simp [hi]))
    have ok := hv c (by simp)
    obtain ⟨m,hm⟩ := lemma_P hr ok.1
    let b : Seed := ⟨m+2*span l+W+1,c,by omega,ok.1,ok.2⟩
    obtain ⟨hr',hb⟩ := hm b rfl (by dsimp [b]; omega)
    refine ⟨b::l,by rw [List.map_cons,hl],⟨by dsimp [b]; omega,hs⟩,hr',?_⟩
    intro _
    have pe : priceSum (b::l) = 3*b.k+s b.c+priceSum l := by
      unfold priceSum; rw [lev,sig]; omega
    rw [pe,A]
    by_cases hz : l = []
    · rw [hz,A,Nat.mul_one]; omega
    have := hc hz
    have := cm (Nat.lt_trans Nat.zero_lt_one b.ap) (Apos l)
    omega

theorem map_data (l : Seeds) : ((l.map Seed.c).map s).sum = sig l ∧
    ((l.map Seed.c).map len3).sum = mass l := by
  induction l with
  | nil => simp [sig,mass]
  | cons b l ih => simp only [List.map_cons,List.sum_cons,sig,mass,ih.1,ih.2]; trivial

theorem residue (hs : Spread W l) (hw : h ≤ W) :
    ∃ t, A l = 3^h*t+(l.map Seed.c).prod := by
  induction l with
  | nil => exact ⟨0,by simp [A]⟩
  | cons b l ih =>
    obtain ⟨t,ht⟩ := ih hs.2
    obtain ⟨u,hu⟩ := Nat.pow_dvd_pow 3 (show h ≤ b.k by have := hs.1; omega)
    refine ⟨u*A l+b.c*t,?_⟩
    rw [A,Seed.a,hu,Nat.add_mul,List.map_cons,List.prod_cons,
      Nat.mul_add (3^h),Nat.mul_assoc (3^h),Nat.mul_left_comm (3^h) b.c,Nat.add_assoc]
    rw [← Nat.mul_add b.c,← ht]

theorem wrap (hs : Spread W l) (hw : h ≤ W)
    (hu : U*(l.map Seed.c).prod+1 = 3^h) :
    ∃ b, 0 < b ∧ 3^h*b = A l*U+1 := by
  obtain ⟨t,ht⟩ := residue hs hw
  refine ⟨t*U+1,by omega,?_⟩
  rw [ht,Nat.add_mul,Nat.mul_add,Nat.mul_one,Nat.mul_assoc,Nat.add_assoc,
      Nat.mul_comm _ U,← hu]
  ac_rfl

theorem columns (ha : 0 < a) (hz : 3^z ≤ 3^E*a^3)
    (low : ∀ j, j < h → z+1 ≤ F a (3^j*x)) (high : F a (3^h*x) ≤ z) :
    Ev (fun k => h ≤ K (3^k*a+x) ∧ 3^star (3^k*a+x) ≤ 3^E*(3^k*a+x)^3) := by
  obtain ⟨m,hm⟩ := trajectory ha x
  refine ⟨m,fun k hk => ?_⟩
  let N := 3^k*a+x
  have hh := hm k hk h
  have he := star_le N h
  change L N _ = _ at hh
  constructor
  · change h ≤ K N
    apply Nat.le_of_not_gt; intro hlt
    have hf := hm k hk (K N)
    change L N _ = _ at hf
    rw [attains] at hf
    have := low _ hlt; omega
  · have hs : star N ≤ 3*k+z := by omega
    have hb := Nat.pow_le_pow_left (show 3^k*a ≤ 3^k*a+x by omega) 3
    rw [Nat.mul_pow,← Nat.pow_mul,Nat.mul_comm k 3] at hb
    apply Nat.le_trans (pm hs)
    rw [Nat.pow_add]
    exact Nat.le_trans (Nat.mul_le_mul_left _ hz) (by
      rw [Nat.mul_left_comm]; exact Nat.mul_le_mul_left _ hb)

/-- R-0399, Theorem R. The existential seed list and offset are fixed
before the universal quantifier over k. The tail of the radix list need
only be nonempty and positive, and can contain ones. -/
theorem theorem_R (hn : 0 < n) (hm : 0 < m) (qs : List Nat) (hne : qs ≠ [])
    (hq : ∀ i ∈ qs, 0 < i) :
    ∃ (l : Seeds) (b : Nat), l.map Seed.c = constants n m qs ∧ 0 < b ∧
      3^(n*m*qs.prod)*b = A l*qOnes n+1 ∧
      Ev (fun k => n*m*qs.prod ≤ K (3^k*A l+b) ∧
        3^star (3^k*A l+b) ≤ 3^(2*m+qs.sum+n+1)*(3^k*A l+b)^3) := by
  obtain ⟨hl,hw,hc,hv,hpos⟩ := constants_spec hn hm qs hq
  let cs := constants n m qs
  let U := qOnes n
  let h := n*m*qs.prod
  let M := (cs.map len3).sum
  let H := n+2+(2*m+qs.sum)
  let W := M+(2^cs.length*(2*(M+1))*(s U+2+(2*m+qs.sum))+1+(M+len3 U+1))+3
  obtain ⟨l,he,hs,hr,hcost⟩ := choose_levels cs hv H (W+h)
  have he' : l.length = cs.length := by rw [← he,List.length_map]
  have hlen : 2 ≤ l.length := by
    change cs.length = _ at hl
    have : 0 < qs.length := by cases qs <;> simp_all
    omega
  have hl' : l ≠ [] := by intro e; simp [e] at hlen
  have hsig : sig l = 2*m+qs.sum := by rw [← (map_data l).1,he]; exact hw
  have hmass : mass l = M := by rw [← (map_data l).2,he]
  have hspace : spacing l U (s U+2) = W := by
    unfold spacing width pad factor
    rw [hsig,hmass,he']
  have down : ∀ t : Seeds, Spread (W+h) t → Spread W t := by
    intro t
    induction t with
    | nil => exact fun _ => trivial
    | cons b t ih => exact fun h => ⟨by have := h.1; omega,ih h.2⟩
  have hw' : Spread (spacing l U (s U+2)) l := hspace.symm ▸ down l hs
  obtain ⟨b,hb,hb'⟩ := wrap hs (Nat.le_add_left h W)
    (U := U) (by rw [he]; exact hc)
  refine ⟨l,b,he,hb,hb',?_⟩
  let z := priceSum l+n+1
  have hu : 0 < U := qOnes_pos hn
  have su : s U = n := qOnes_s n
  apply columns (z := z) (Apos l)
  · have hz : z = (2*m+qs.sum+n+1)+lev l*3 := by unfold z priceSum; omega
    rw [hz,Nat.pow_add,Nat.pow_mul]
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (Alev l) _)
  · intro j hj
    have e : 3^(h-j)*(3^j*b) = A l*U+1 := by
      rw [← Nat.mul_assoc,← Nat.pow_add,Nat.sub_add_cancel (show j ≤ h by unfold h; omega),hb']
    have hcc := below_wrap hu hlen hw' e (by unfold h; omega)
    have hlow := lemma_F hr (by unfold H; omega) hcc
    rw [su] at hlow
    unfold z; omega
  · change F (A l) (3^h*b) ≤ z
    rw [hb',Nat.mul_comm (A l) U]
    have := wrap_upper (Abig hl') (Aunit l) hu
    have := hcost hl'
    unfold z; omega


theorem threes (k : Nat) :
    (List.replicate k 3).prod = 3^k ∧ (List.replicate k 3).sum = 3*k := by
  induction k with
  | zero => simp
  | succ k ih => simp [List.replicate_succ,ih.1,ih.2,Nat.pow_succ',Nat.mul_succ,Nat.add_comm]

/-- Corollary E with explicit witnesses. -/
theorem exponential_family (r X : Nat) (hr : 2 ≤ r) :
    ∃ N, X ≤ N ∧ 1 < N ∧ 3^r ≤ K N ∧ 3^star N ≤ 3^(3*r+3)*N^3 := by
  obtain ⟨l,b,_,hb,_,k,hk⟩ := theorem_R (n := 3) (m := 1) (by decide)
    (by decide) (List.replicate (r-1) 3)
    (by intro h; have := congrArg List.length h; rw [List.length_replicate,List.length_nil] at this; omega)
    (by intro i hi; rw [(List.mem_replicate.mp hi).2]; decide)
  have he := hk (k+X+1) (by omega)
  rw [(threes _).1,(threes _).2,Nat.mul_one,← Nat.pow_succ',
      show (r-1).succ = r by omega,
      show 2*1+3*(r-1)+3+1 = 3*r+3 by omega] at he
  have := Nat.le_mul_of_pos_right (3^(k+X+1)) (Apos l)
  have := grow (k+X+1)
  exact ⟨_,by omega,by omega,he⟩

theorem integer_budget (D X : Nat) (hd : 9 ≤ D) :
    ∃ N, X ≤ N ∧ 1 < N ∧ 3^(D/3-1) ≤ K N ∧ 3^star N ≤ 3^D*N^3 := by
  obtain ⟨N,hN,hp,hk,he⟩ := exponential_family (D/3-1) X (by omega)
  exact ⟨N,hN,hp,hk,Nat.le_trans he (Nat.mul_le_mul_right _ (pm (by omega)))⟩

end IntegerComplexity.Atlas.Exponential
