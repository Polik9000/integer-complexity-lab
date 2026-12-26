import IntegerComplexity.Atlas2.Exponential.Core

namespace IntegerComplexity.Atlas.Exponential
variable {l p q r t : Seeds} {b : Seed} {x y z a w v W k B U : Nat}

variable {c n m h : Nat}

def Valid (c : Nat) := (¬3 ∣ c) ∧ ∀ t, 0 < t → s c ≤ s (c*t)

/-- Fold high digits down modulo 3^h-1, retaining a *positive*
representative even when the ordinary remainder would be zero. -/
theorem fold_weight (hh : 0 < h) (hd : c ∣ 3^h-1) (hx : 0 < x)
    (hc : c ∣ x) : ∃ y, 0 < y ∧ y < 3^h ∧ c ∣ y ∧ s y ≤ s x := by
  induction x using Nat.strongRecOn with
  | ind x ih =>
    by_cases small : x < 3^h
    · exact ⟨x,hx,small,hc,Nat.le_refl _⟩
    have hg : 1 < 3^h := Nat.one_lt_pow (by omega) (by decide)
    have ht : 0 < x/3^h := Nat.div_pos (by omega) (pp h)
    have eq : x = (3^h-1)*(x/3^h) + (x/3^h+x%3^h) := by
      have := Nat.div_add_mod x (3^h)
      have := Nat.le_mul_of_pos_left (x/3^h) (pp h)
      rw [Nat.sub_mul,Nat.one_mul]; omega
    have hl := Nat.mul_pos (Nat.sub_pos_of_lt hg) ht
    have hd' := (Nat.dvd_add_right (Nat.dvd_mul_right_of_dvd hd (x/3^h))).mp
      (eq ▸ hc : c ∣ (3^h-1)*(x/3^h) + (x/3^h+x%3^h))
    obtain ⟨y,hy,hy',hd'',hs⟩ := ih _ (by omega) (by omega) hd'
    refine ⟨y,hy,hy',hd'',Nat.le_trans hs ?_⟩
    exact Nat.le_trans (sa _ _) (Nat.le_of_eq (split x h).symm)

theorem rep_period (n m : Nat) : 3^(m*n)-1 = rep n m * (3^n-1) := by
  have h := qTail_spec n m
  rw [qTail_rep] at h
  have he : 3^n-1 = 2*qOnes n := by have := qOnes_spec n; omega
  rw [← h,he,Nat.add_sub_cancel]; ac_rfl

/-- Lemma R, simultaneously for the doubled first seed and all later seeds. -/
theorem lemma_R (hn : 0 < n) (hm : 0 < m) (ha : a = 1 ∨ a = 2) :
    Valid (a * rep n m) := by
  have hu : ¬3 ∣ a*rep n m := by
    intro hd
    have he := Nat.mod_eq_zero_of_dvd hd
    rw [Nat.mul_mod,rep_mod hn hm] at he
    rcases ha with rfl | rfl <;> contradiction
  refine ⟨hu, ?_⟩
  intro t ht
  have hd : a*rep n m ∣ 3^(m*n)-1 := by
    rw [rep_period,Nat.mul_comm a]
    apply Nat.mul_dvd_mul_left
    have := qOnes_spec n
    rcases ha with rfl | rfl
    · exact Nat.one_dvd _
    · exact ⟨qOnes n, by omega⟩
  have hpos : 0 < a*rep n m := Nat.pos_of_ne_zero (fun he => hu (by rw [he]; simp))
  obtain ⟨y,hy,hsmall,⟨d,rfl⟩,hs⟩ := fold_weight (Nat.mul_pos hm hn) hd
    (Nat.mul_pos hpos ht) (Nat.dvd_mul_right _ _)
  have hdp : 0 < d := Nat.pos_of_mul_pos_left hy
  rw [Nat.mul_comm a,Nat.mul_assoc] at hsmall hs
  have he : rep n m * (a*d) ≤ rep n m * (3^n-1) := by
    rw [← rep_period]; omega
  have hr : 0 < rep n m := Nat.pos_of_mul_pos_left hpos
  have had := Nat.le_of_mul_le_mul_left he hr
  have h1 : a*d < 3^n := by have := pp n; omega
  rw [rep_s_mul h1,Nat.mul_comm (rep n m) a] at hs
  apply Nat.le_trans _ hs
  rcases ha with rfl | rfl
  · rw [Nat.one_mul,rep_s hn,Nat.one_mul]
    exact Nat.le_mul_of_pos_right _ (weight_pos hdp)
  · rw [← qTail_rep,qTail_s hn,Nat.mul_comm 2]
    exact Nat.mul_le_mul_left _ (two_le_s_two_mul hdp)

def more (n : Nat) : List Nat → List Nat
  | [] => []
  | q::qs => more (q*n) qs ++ [rep n q]

/-- q₁ and the remaining radices are given in increasing order of
level. The resulting list of constants is in decreasing order. -/
def constants (n m : Nat) (qs : List Nat) := more (m*n) qs ++ [qTail n m]

theorem more_spec (hn : 0 < n) (qs : List Nat) (hq : ∀ i ∈ qs, 0 < i) :
    (more n qs).length = qs.length ∧ ((more n qs).map s).sum = qs.sum ∧
    (3^n-1)*(more n qs).prod + 1 = 3^(n*qs.prod) ∧
    (∀ i ∈ more n qs, Valid i) ∧ 0 < qs.prod := by
  induction qs generalizing n with
  | nil => simp [more,Nat.sub_add_cancel (pp n)]
  | cons q qs ih =>
    have hq' := hq q (by simp)
    obtain ⟨hl,hw,hp,hv,hpos⟩ := ih (Nat.mul_pos hq' hn)
      (fun i hi => hq i (by simp [hi]))
    rw [more]
    refine ⟨by simp [hl],by simp [hw,rep_s hn,Nat.add_comm],?_,?_,by
      rw [List.prod_cons]; exact Nat.mul_pos hq' hpos⟩
    · rw [List.prod_append,List.prod_singleton,List.prod_cons,
        show n*(q*qs.prod) = q*n*qs.prod by ac_rfl,← hp,rep_period n q]
      ac_rfl
    · intro i hi
      simp only [List.mem_append,List.mem_singleton] at hi
      rcases hi with hi | rfl
      · exact hv _ hi
      · simpa using lemma_R hn hq' (a := 1) (.inl rfl)

theorem constants_spec (hn : 0 < n) (hm : 0 < m) (qs : List Nat)
    (hq : ∀ i ∈ qs, 0 < i) :
    (constants n m qs).length = qs.length+1 ∧
    ((constants n m qs).map s).sum = 2*m+qs.sum ∧
    qOnes n*(constants n m qs).prod+1 = 3^(n*m*qs.prod) ∧
    (∀ i ∈ constants n m qs, Valid i) ∧ 0 < n*m*qs.prod := by
  obtain ⟨hl,hw,hp,hv,hpos⟩ := more_spec (Nat.mul_pos hm hn) qs hq
  unfold constants
  refine ⟨by simp [hl],by simp [hw,qTail_s hn,Nat.add_comm],?_,?_,
    Nat.mul_pos (Nat.mul_pos hn hm) hpos⟩
  · rw [List.prod_append,List.prod_singleton,Nat.mul_comm n m,← hp,← qTail_spec n m,
      Nat.add_sub_cancel]; ac_rfl
  · intro i hi
    simp only [List.mem_append,List.mem_singleton] at hi
    rcases hi with hi | rfl
    · exact hv _ hi
    · rw [qTail_rep]; exact lemma_R hn hm (.inr rfl)

end IntegerComplexity.Atlas.Exponential
