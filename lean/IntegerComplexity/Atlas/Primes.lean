import IntegerComplexity.Atlas.Construction

/-! A direct proof of §9. Preserve a whole previous value modulo its square.
The new quotient is one modulo that value, so it contributes a new prime. -/
namespace IntegerComplexity.Atlas
variable {a b k n m r : Nat}

def IsPrime (p : Nat) := 1 < p ∧ ∀ d, d ∣ p → d = 1 ∨ d = p

def Many (n r : Nat) := ∃ ps : List Nat, ps.length = r ∧ ps.Nodup ∧
  ∀ p, p ∈ ps → IsPrime p ∧ p ∣ n

theorem divisor (hn : 1 < n) : ∃ p, IsPrime p ∧ p ∣ n := by
  obtain ⟨p,⟨hp,hd⟩,hmin⟩ := least (P := fun p => 1 < p ∧ p ∣ n) ⟨n,hn,Nat.dvd_refl _⟩
  refine ⟨p,⟨hp,fun d he => ?_⟩,hd⟩
  have := Nat.le_of_dvd (show 0 < p by omega) he
  by_cases q : 1 < d
  · have := hmin d ⟨q,Nat.dvd_trans he hd⟩
    omega
  have := Nat.pos_of_dvd_of_pos he (by omega)
  omega

theorem repeat_mod (hm : 0 < m) : ∃ i j : Nat, i < j ∧ 3^i % m = 3^j % m := by
  apply Classical.byContradiction
  intro h
  let f := fun i : Nat => 3^i % m
  have hn : ((List.range (m+1)).map f).Nodup := by
    apply List.pairwise_map.mpr
    exact List.pairwise_lt_range.imp fun {i j} hij he => h ⟨i,j,hij,he⟩
  have hs : (List.range (m+1)).map f ⊆ List.range m := by
    intro x hx
    obtain ⟨i,_,rfl⟩ := List.mem_map.mp hx
    exact List.mem_range.mpr (Nat.mod_lt _ hm)
  have := hn.length_le_of_subset hs
  simp at this
  omega

theorem period (hm : 0 < m) (hu : ¬3 ∣ m) : ∃ i t : Nat, 0 < i ∧ 0 < t ∧ 3^i = 1+m*t := by
  obtain ⟨j,l,hj,he⟩ := repeat_mod hm
  obtain ⟨i,rfl⟩ := Nat.exists_eq_add_of_le (Nat.le_of_lt hj)
  have hd : m ∣ 3^(j+i)-3^j := by
    have h1 := Nat.mod_add_div (3^j) m
    have h2 := Nat.mod_add_div (3^(j+i)) m
    have hh := Nat.dvd_sub (Nat.dvd_mul_right m (3^(j+i)/m)) (Nat.dvd_mul_right m (3^j/m))
    rwa [show 3^(j+i)-3^j = m*(3^(j+i)/m)-m*(3^j/m) by omega]
  rw [Nat.pow_add,show 3^j*3^i-3^j = 3^j*(3^i-1) by rw [Nat.mul_sub,Nat.mul_one]] at hd
  obtain ⟨t,ht⟩ := cancel3 hu hd
  have := grow i
  have hp : 0 < t := by by_cases h : t = 0; simp [h] at ht; omega; omega
  exact ⟨i,t,by omega,hp,by omega⟩

theorem extend (hn : 0 < n) (hr : Many n r) (ht : 0 < m) :
    Many (n+n*n*m) (r+1) := by
  have hp := Nat.mul_pos hn ht
  obtain ⟨p,hp',hd⟩ := divisor (n := 1+n*m) (by omega)
  obtain ⟨ps,hl,hnd,hps⟩ := hr
  have hnot : p ∉ ps := by
    intro h
    have h1 := (hps p h).2
    have := Nat.dvd_one.mp ((Nat.dvd_add_iff_left (Nat.dvd_mul_right_of_dvd h1 m)).mpr hd)
    have := hp'.1
    omega
  refine ⟨p::ps,by simp [hl],List.nodup_cons.mpr ⟨hnot,hnd⟩, fun q hq => ?_⟩
  rcases List.mem_cons.mp hq with rfl | h
  · exact ⟨hp',by simpa [Nat.mul_add,Nat.mul_assoc] using Nat.dvd_mul_left_of_dvd hd n⟩
  · obtain ⟨hq',hd'⟩ := hps q h
    exact ⟨hq',Nat.dvd_add hd' (Nat.dvd_mul_right_of_dvd (Nat.dvd_mul_right_of_dvd hd' _) _)⟩

theorem many_family (ha : 0 < a) (hb : ¬3 ∣ b) (hk : 0 < k) (r : Nat) :
    ∃ j, k ≤ j ∧ Many (3^j*a+b) r := by
  induction r with
  | zero => exact ⟨k,by omega,[],rfl,by simp,by simp⟩
  | succ r ih =>
    obtain ⟨j,hj,h⟩ := ih
    let n := 3^j*a+b
    have hn : 0 < n := aff_pos ha j b
    have hu : ¬3 ∣ n := prime_shift (show 0 < j by omega) hb a
    obtain ⟨i,t,hi,ht,e⟩ := period (Nat.mul_pos hn hn) (fun hd => (three_mul hd).elim hu hu)
    have he : 3^(i+j)*a+b = n+n*n*(t*(3^j*a)) := by
      rw [shift,e,Nat.add_mul,Nat.one_mul,Nat.mul_assoc (n*n)]
      unfold n
      omega
    exact ⟨i+j,by omega,by rw [he]; exact extend hn h (Nat.mul_pos ht (pos ha j))⟩

theorem many_primes (d : Nat → Nat) (hd : FiniteSupport d) (r N : Nat) :
    ∃ n, N < n ∧ ¬3 ∣ n ∧ Realizes n d ∧ Many n r := by
  obtain ⟨a,b,k,ha,_,hk,hu,h⟩ := theoremE d hd
  obtain ⟨j,hj,hm⟩ := many_family ha hu (k := k+N) (by omega) r
  have hr := h j (by omega)
  rw [Nat.mul_comm] at hr
  have := aff_le ha j b
  have := grow j
  exact ⟨3^j*a+b,by omega,prime_shift (by omega) hu a,hr,hm⟩

end IntegerComplexity.Atlas
