import IntegerComplexity.Atlas.Blocks

namespace IntegerComplexity.Atlas
variable {a b k z q t y r u v w i j h g m S B e R T A H N W : Nat} {p : Events}

/-- A realization with a free last exponent. R,W are chosen before the
position T of the high block and the required factor and size penalties. -/
def Rich (p : Events) (m q : Nat) := ∀ N : Nat, ∃ W R : Nat, q ≤ R ∧ 3*R+N ≤ W ∧
  ∀ T H M : Nat, R ≤ T → ∃ a b : Nat, 0 < a ∧ 0 < b ∧ ¬3 ∣ b ∧ Ev (fun k =>
    let n := 3^k*a+b
    M < n ∧ ¬3 ∣ n ∧ Gap n H ∧ Follows n p m ∧ s n = W ∧
    ∃ A v, n = 3^T*A+block q v ∧ block q v < 3^R)

theorem Rich.obtainOne (hr : Rich p m q) (N : Nat) :
    ∃ W R : Nat, q ≤ R ∧ 3*R+N ≤ W ∧
    ∀ T H M : Nat, R ≤ T → ∃ n, M < n ∧ ¬3 ∣ n ∧ Gap n H ∧ Follows n p m ∧
      s n = W ∧ ∃ A v, n = 3^T*A+block q v ∧ block q v < 3^R := by
  obtain ⟨W,R,hq,hW,h⟩ := hr N
  refine ⟨W,R,hq,hW,fun T H M ht => ?_⟩
  obtain ⟨a,b,_,_,_,k,hk⟩ := h T H M ht
  exact ⟨_,hk k (Nat.le_refl _)⟩

theorem rich_nil (hq : 0 < q) (m : Nat) : Rich [] m q := by
  intro N
  let l := 3*q+N
  refine ⟨1+(l+(q+1)),q,by omega,by unfold l; omega,fun T H M ht => ?_⟩
  let c := 3^T*U l+block q 0
  have hlow : block q 0 < 3^q := by simpa [block] using (Uplus hq).1
  have hu : ¬3 ∣ c := prime_shift (by omega) (block_info hq 0).2.1 _
  have hs : s c = l+(q+1) := by
    unfold c
    rw [blocks _ (Nat.lt_of_lt_of_le hlow (pm ht)),Uweight,(block_info hq _).1,sz,Nat.zero_add]
  obtain ⟨t,h⟩ := seed c H hu
  refine ⟨1,c,by decide,by omega,hu,t+M+T+c+1,fun k hk => ?_⟩
  have hp := h k (by omega)
  have he := hp.2 0
  rw [Lzero] at he
  have := grow k
  dsimp only
  rw [Nat.mul_one]
  refine ⟨by omega,?_,hp.1,fun i => ?_,?_,3^(k-T)+U l,0,?_,hlow⟩
  · have := prime_shift (show 0 < k by omega) hu 1
    rwa [Nat.mul_one] at this
  · rw [hp.2,loss,he,Nat.add_zero]
  · have h1 := blocks 1 (show c < 3^k by omega)
    rw [Nat.mul_one,s1,hs] at h1
    exact h1
  · unfold c
    rw [Nat.mul_add,← Nat.pow_add,Nat.add_sub_of_le (by omega),Nat.add_assoc]

/-- Every sufficiently large target weight admits a residue choice.
Only three stable-seed thresholds must be met. -/
theorem targets (hh : 0 < h) (hq : 0 < q) (D : Nat) :
    ∃ N₀, ∀ R W N : Nat, 3*R+N+N₀ ≤ W →
    ∃ e z S : Nat, e ≤ 2 ∧ R < z ∧ 3*(z+1)+N ≤ W+S ∧ S+h = W+1 ∧
      let t := 3^z+residue h q e
      C t = star t ∧ S = 1+C t+D := by
  let P := fun e z => C (3^z+residue h q e) = star (3^z+residue h q e) ∧
    C (3^z+residue h q e) = 3*z+(h+2*e)
  have he : ∀ e, e ≤ 2 → Ev (P e) := by
    intro e he
    have hrs := residue_info hh hq he
    obtain ⟨t,ht⟩ := seed _ 0 hrs.2.2
    refine ⟨t,fun z hz => ?_⟩
    have h0 := (ht z hz).2 0
    have h1 := (ht z hz).2 (K (3^z+residue h q e))
    rw [Lzero,hrs.2.1] at h0
    rw [attains,hrs.2.1] at h1
    exact ⟨h0.trans h1.symm,h0⟩
  obtain ⟨t,ht⟩ := Ev.bound 2 he
  refine ⟨3*t+2*h+D+10,fun R W N hw => ?_⟩
  have hex : ∃ e z : Nat, e ≤ 2 ∧ W = 3*z+2*h+D+2*e := by
    let x := W-(2*h+D)
    by_cases h0 : x%3 = 0
    · exact ⟨0,x/3,by decide,by unfold x at *; omega⟩
    by_cases h1 : x%3 = 1
    · exact ⟨2,x/3-1,by decide,by unfold x at *; omega⟩
    exact ⟨1,x/3,by decide,by unfold x at *; omega⟩
  obtain ⟨e,z,he,eq⟩ := hex
  obtain ⟨hs,hc⟩ := ht e he z (by omega)
  refine ⟨e,z,W+1-h,he,by omega,by omega,by omega,hs,?_⟩
  omega


theorem Gap.weaken (hg : Gap a H) (hle : S ≤ H) : Gap a S := by
  intro d f hd hf he
  have := hg d f hd hf he
  omega

theorem rich_step (hh : 0 < h) (hq : 0 < q)
    (ih : Rich p (m+1) (h+(q+3))) : Rich ((h,g)::p) m q := by
  intro N
  let D := mass p (m+1)+(g+3*m*h)
  obtain ⟨N₀,hN⟩ := targets hh hq D
  obtain ⟨W,R,hR,hW,hget⟩ := ih.obtainOne (N+N₀)
  obtain ⟨e,z,S,he,hz,hnew,hs,hst,hcost⟩ := hN R W N (by omega)
  let t := 3^z+residue h q e
  have ht : 0 < t := by unfold t; have := pp z; omega
  refine ⟨W+S,z+1,by omega,hnew,fun T H M hT => ?_⟩
  let size := 3^S+3^(S+W*S/2)*t+t
  obtain ⟨a,hsize,hu,hgap,hp,haW,A,v,ha,hv⟩ :=
    hget (h+T) (H+S) size (by omega)
  have hap : 0 < a := by omega
  have hl : Large a t S S := by
    unfold size at hsize
    have := pp S
    have := pos ht (S+W*S/2)
    exact ⟨by omega,by rw [haW]; omega,by omega,by omega⟩
  obtain ⟨v',hbound,heq,hsb⟩ := digits hh hq he hR hz hT hv A
  rw [← ha] at heq hsb
  let b := 3^T*A+block q v'
  have hb : ¬3 ∣ b := prime_shift (show 0 < T by omega) (block_info hq v').2.1 _
  have hbp : 0 < b := by omega
  have hbS : s b = S := by unfold b; omega
  have he' : 3^h*b = a+t := heq
  have hba : b < a := by simpa using before hl.lt he' (j := 0) hh
  have hscore : S = 1+C t+mass p (m+1)+(g+3*m*h) := by
    rw [Nat.add_assoc (1+C t)]
    exact hcost
  obtain ⟨m₁,hm₁⟩ := prepend hap ht hu hl hst he' hbS (hgap.weaken (by omega)) hh hp hscore
  obtain ⟨m₂,hm₂⟩ := transfer (H := H) hap hbp hb hba (by rw [hbS]; exact hgap)
  refine ⟨a,b,hap,hbp,hb,m₁+m₂+M+b+T+1,fun k hk => ?_⟩
  have := grow k
  have := aff_le hap k b
  exact ⟨by omega,prime_shift (by omega) hb a,hm₂ k (by omega),hm₁ k (by omega),
    by rw [blocks _ (by omega : b < 3^k),haW,hbS],
    3^(k-T)*a+A,v',by
      unfold b
      rw [Nat.mul_add (3^T),← shift,Nat.add_sub_of_le (by omega),Nat.add_assoc],hbound⟩

theorem construction (hp : Valid p) (m : Nat) (hq : 0 < q) : Rich p m q := by
  induction hp generalizing m q with
  | nil => exact rich_nil hq m
  | cons hh _ _ ih => exact rich_step hh hq (ih _ (by omega))

theorem theoremE : TheoremE := by
  intro d hd
  obtain ⟨p,hp,he⟩ := encode d hd
  obtain ⟨W,R,_,_,get⟩ := construction hp 0 (q := 1) (by decide) 0
  obtain ⟨a,b,ha,hb,hu,k₀,hk⟩ := get R 0 0 (by omega)
  refine ⟨a,b,k₀+1,ha,hb,by omega,hu,fun k h => ?_⟩
  obtain ⟨hn,_,_,hf,_⟩ := hk k (by omega)
  rw [Nat.mul_comm]
  refine ⟨hn,fun i => ?_⟩
  have := hf i
  have := hf (i+1)
  have := he i
  rw [price hn,price hn]
  omega

/-- Literal statement, independent of all auxiliary predicates. -/
theorem fixed_family (d : Nat → Nat) (hd : ∃ H, ∀ j, H < j → d j = 0) :
    ∃ a b k₀ : Nat, 0 < a ∧ 0 < b ∧ 0 < k₀ ∧ ¬3 ∣ b ∧
      ∀ k, k₀ ≤ k → ∀ j : Nat, 1 ≤ j →
        C (3^(j-1) * (a * 3^k + b)) + 3 = C (3^j * (a * 3^k + b)) + d j :=
  specification.mp theoremE d hd

theorem characterization (d : Nat → Nat) :
    FiniteSupport d ↔ ∀ N, ∃ n, N < n ∧ ¬3 ∣ n ∧ Realizes n d := by
  constructor
  · intro hd N
    exact witnesses (theoremE d hd) N
  · intro h
    obtain ⟨_,_,_,hr⟩ := h 0
    exact necessary hr

end IntegerComplexity.Atlas
