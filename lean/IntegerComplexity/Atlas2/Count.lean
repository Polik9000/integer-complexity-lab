import IntegerComplexity.Atlas2.Target
import IntegerComplexity.Atlas2.Family

/-! Counting unstable numbers: proof of `ManyUnstable` (statement in `Atlas2/Target.lean`).

For fixed `r`, take `r+1` exponents, one in each block `[3+iT, 3+(i+1)T)`, and fixed
`ℓ`, `k` just above the thresholds of `family_unstable`. This gives `T^(r+1)` distinct
unstable numbers `famN es ℓ k < 3^(k+ℓ+1)`; with `T ≈ len3 X / (8(r+1))` they are `≤ X`.
Distinctness: `famN es ℓ k` is strictly increasing in `val es`, and `val` is injective
on strictly increasing exponent lists. -/
namespace IntegerComplexity.Atlas

/-! ### Exponent lists, one exponent per block -/

/-- All lists `[m+t₀, m+T+t₁, …, m+(n-1)T+t_{n-1}]` with every `tᵢ < T`. -/
def blk (T : Nat) : Nat → Nat → List (List Nat)
  | _, 0 => [[]]
  | m, n+1 => (List.range T).flatMap (fun t => (blk T (m+T) n).map (fun u => (m+t) :: u))

theorem blk_length (T : Nat) : ∀ m n, (blk T m n).length = T^n
  | _, 0 => rfl
  | m, n+1 => by
    simp [blk, List.length_flatMap, blk_length T (m+T) n, List.map_const', Nat.pow_succ, Nat.mul_comm]

theorem Asc.weaken : ∀ {m m' : Nat} {es : List Nat}, m ≤ m' → Asc m' es → Asc m es
  | _, _, [], _, _ => trivial
  | _, _, _ :: _, h, ⟨h1, h2⟩ => ⟨Nat.le_trans h h1, h2⟩

theorem blk_mem (T : Nat) : ∀ m n es, es ∈ blk T m n →
    Asc m es ∧ (∀ e ∈ es, e < m + n*T) ∧ es.length = n
  | m, 0, es, h => by
    simp only [blk, List.mem_singleton] at h
    subst h
    exact ⟨trivial, by simp, rfl⟩
  | m, n+1, es, h => by
    simp only [blk, List.mem_flatMap, List.mem_range, List.mem_map] at h
    obtain ⟨t, ht, u, hu, rfl⟩ := h
    obtain ⟨h1, h2, h3⟩ := blk_mem T (m+T) n u hu
    refine ⟨⟨Nat.le_add_right _ _, Asc.weaken (by omega) h1⟩, ?_, by simp [h3]⟩
    intro e he
    rw [Nat.succ_mul]
    rcases List.mem_cons.mp he with rfl | he
    · omega
    · have := h2 e he
      omega

theorem blk_nodup (T : Nat) : ∀ m n, (blk T m n).Nodup
  | _, 0 => by simp [blk]
  | m, n+1 => by
    unfold blk List.Nodup
    apply List.pairwise_flatMap.mpr
    refine ⟨fun t _ => ?_, ?_⟩
    · exact List.pairwise_map.mpr
        ((blk_nodup T (m+T) n).imp (fun h e => h (List.cons.inj e).2))
    · refine (List.nodup_range (n := T)).imp ?_
      intro t₁ t₂ h x hx y hy e
      obtain ⟨u, -, rfl⟩ := List.mem_map.mp hx
      obtain ⟨v, -, rfl⟩ := List.mem_map.mp hy
      have := (List.cons.inj e).1
      omega

/-! ### `val` is injective on strictly increasing lists -/

theorem val_ne (e d q q' : Nat) : 3^e + 3^(e+1)*q ≠ 3^(e+d+1) + 3^(e+d+1+1)*q' := by
  intro h
  have h1 : 3^(e+d+1) = 3^(e+1)*3^d := by
    rw [show e+d+1 = (e+1)+d by omega, Nat.pow_add]
  have h2 : 3^(e+d+1+1) = 3^(e+1)*3^(d+1) := by
    rw [show e+d+1+1 = (e+1)+(d+1) by omega, Nat.pow_add]
  rw [h1, h2, Nat.mul_assoc, ← Nat.mul_add] at h
  have hm := congrArg (· % 3^(e+1)) h
  simp only [Nat.add_mul_mod_self_left, Nat.mul_mod_right] at hm
  have hP : 3^(e+1) = 3*3^e := Nat.pow_succ'
  have := pp e
  rw [Nat.mod_eq_of_lt (by omega)] at hm
  omega

theorem val_inj : ∀ (es es' : List Nat) (m : Nat), Asc m es → Asc m es' →
    val es = val es' → es = es'
  | [], [], _, _, _, _ => rfl
  | [], e' :: _, _, _, _, h => by simp only [val] at h; have := pp e'; omega
  | e :: _, [], _, _, _, h => by simp only [val] at h; have := pp e; omega
  | e :: u, e' :: u', _, ⟨_, h2⟩, ⟨_, h2'⟩, h => by
    obtain ⟨q, hq, -⟩ := Asc.digits u (e+1) h2
    obtain ⟨q', hq', -⟩ := Asc.digits u' (e'+1) h2'
    simp only [val] at h
    have hee : e = e' := by
      rcases Nat.lt_trichotomy e e' with hlt | heq | hgt
      · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt hlt
        rw [hq, hq'] at h
        exact absurd h (val_ne e d q q')
      · exact heq
      · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt hgt
        rw [hq, hq'] at h
        exact absurd h.symm (val_ne e' d q' q)
    subst hee
    rw [val_inj u u' (e+1) h2 h2' (by omega)]

theorem famN_lt {es es' : List Nat} (l k : Nat) (h : val es < val es') :
    famN es l k < famN es' l k := by
  unfold famN famb fama famc
  have h1 : 3^k*(3^l + (val es + 11)) < 3^k*(3^l + (val es' + 11)) :=
    Nat.mul_lt_mul_of_pos_left (by omega) (pp k)
  omega

theorem famN_inj {es es' : List Nat} (l k : Nat) (h1 : Asc 3 es) (h2 : Asc 3 es')
    (h : famN es l k = famN es' l k) : es = es' := by
  apply val_inj es es' 3 h1 h2
  rcases Nat.lt_trichotomy (val es) (val es') with h' | h' | h'
  · have := famN_lt l k h'; omega
  · exact h'
  · have := famN_lt l k h'; omega

/-! ### The list of unstable numbers -/

/-- The numbers `famN es ℓ k` for `es ∈ blk T 3 (r+1)`. -/
def famList (r T l k : Nat) : List Nat := (blk T 3 (r+1)).map (fun es => famN es l k)

theorem famList_length (r T l k : Nat) : (famList r T l k).length = T^(r+1) := by
  unfold famList
  rw [List.length_map, blk_length]

theorem famList_nodup (r T l k : Nat) : (famList r T l k).Nodup := by
  unfold famList List.Nodup
  apply List.pairwise_map.mpr
  refine List.Pairwise.imp_of_mem ?_ (blk_nodup T 3 (r+1))
  intro a b ha hb hne he
  exact hne (famN_inj l k (blk_mem T 3 (r+1) a ha).1 (blk_mem T 3 (r+1) b hb).1 he)

theorem famList_mem (r T l k : Nat)
    (hl : 2*(3^(2*(r+2)+8))^13 + 2*(3 + (r+1)*T) + 1 ≤ l)
    (hk : (3^(2*(r+2)+8))^13 + 3*l + 1 ≤ k) :
    ∀ n ∈ famList r T l k, Unstable n ∧ n < 3^(k+l+1) := by
  intro n hn
  obtain ⟨es, hes, rfl⟩ := List.mem_map.mp hn
  obtain ⟨ha, hlt, hlen⟩ := blk_mem T 3 (r+1) es hes
  have hr : famr es = r + 2 := by unfold famr; omega
  have hf := family_unstable es (3 + (r+1)*T) l k ha (by omega) hlt
    (by rw [hr]; exact hl) (by rw [hr]; exact hk)
  have hMl : 3 + (r+1)*T < l := by omega
  obtain ⟨-, -, -, -, -, -, -, hb0, hla, hlb⟩ := fam_info ha (by omega) hlt hMl
  have h1 := lt_len3 (fama es l)
  rw [hla] at h1
  have h2 := lt_len3 (famb es l)
  rw [hlb] at h2
  have h3 : 3^k*(fama es l + 1) ≤ 3^k*3^(l+1) := Nat.mul_le_mul_left _ (Nat.succ_le_of_lt h1)
  rw [Nat.mul_add_one, ← Nat.pow_add] at h3
  have h4 := pm (show l ≤ k by omega)
  refine ⟨⟨?_, hf.2.2.2.1⟩, ?_⟩
  · unfold famN; omega
  · rw [show k+l+1 = k+(l+1) by omega]
    unfold famN
    omega

/-! ### The counting theorem -/

theorem many_unstable : ManyUnstable := by
  intro r
  obtain ⟨A, hA⟩ : ∃ A, A = (3^(2*(r+2)+8))^13 := ⟨_, rfl⟩
  obtain ⟨B, hB⟩ : ∃ B, B = 9*A + 31 := ⟨_, rfl⟩
  obtain ⟨D, hD⟩ : ∃ D, D = 8*(r+1) := ⟨_, rfl⟩
  have hD0 : 0 < D := by omega
  refine ⟨(B + 2*D)^(r+1), 3^(B+D), Nat.pow_pos (by omega), ?_⟩
  intro X hX
  have hX0 : 0 < X := Nat.lt_of_lt_of_le (pp _) hX
  obtain ⟨W, hW⟩ : ∃ W, W = len3 X := ⟨_, rfl⟩
  have hWB : B + D < W := by
    apply Nat.lt_of_not_ge
    intro h
    have := len3_le_iff.mp (hW ▸ h)
    omega
  obtain ⟨T, hT⟩ : ∃ T, T = (W - B)/D := ⟨_, rfl⟩
  have hT1 : 0 < T := by rw [hT]; exact Nat.div_pos (by omega) hD0
  have hTD : T*D ≤ W - B := by rw [hT]; exact Nat.div_mul_le_self _ _
  have hTD' : W - B < T*D + D := by rw [hT]; exact Nat.lt_div_mul_add hD0
  obtain ⟨P, hP⟩ : ∃ P, P = (r+1)*T := ⟨_, rfl⟩
  have hDP : T*D = 8*P := by rw [hD, hP, Nat.mul_left_comm, Nat.mul_comm T]
  obtain ⟨l, hl⟩ : ∃ l, l = 2*A + 2*(3 + P) + 1 := ⟨_, rfl⟩
  obtain ⟨k, hk⟩ : ∃ k, k = A + 3*l + 1 := ⟨_, rfl⟩
  refine ⟨famList r T l k, famList_nodup r T l k, ?_, ?_⟩
  · rw [famList_length, ← hW, ← Nat.mul_pow]
    apply Nat.pow_le_pow_left
    have e1 := Nat.le_mul_of_pos_right B hT1
    have e2 : D ≤ T*D := Nat.le_mul_of_pos_left D hT1
    rw [Nat.add_mul, Nat.mul_assoc, Nat.mul_comm D T]
    omega
  · intro n hn
    obtain ⟨hu, hn3⟩ := famList_mem r T l k (by omega) (by omega) n hn
    refine ⟨hu, ?_⟩
    have h1 := pm (show k+l+1 ≤ len3 X - 1 by omega)
    have h2 := len3_lower hX0
    omega

end IntegerComplexity.Atlas
