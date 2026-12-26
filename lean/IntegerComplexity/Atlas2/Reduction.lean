import IntegerComplexity.Atlas2.Runs
import IntegerComplexity.Atlas.Results

/-! Conditional reductions to large counts of unstable numbers (T0034; T0025 Věta 2, T0032 Věta 1).

* `L1StarAt G P`: the one-point margin (L1*) of T0025, `C (a*3^k + b) ≥ 3k + C a + 3` at the single point `k = P ℓ r`,
  for every member `a = 3^ℓ + Σ 3^ℓᵢ + 11`, `b = (a+1)/3` of the T0007 family whose exponents (with the top one `ℓ`) have
  top exponent `ℓ ≥ 3` and consecutive gaps `≥ G`; here `r = famr es` is the number of powers of 3 in `a`.
* `triple_cost` (T0025 Lemma 1): `C (3 N) ≤ 3k + C a + 5`, from `3N = a(3^(k+1)+1) + 1`.
* `l1star_count`: if `ℓ + 1 ≤ P ℓ r` and `P ℓ r + ℓ + 1 ≤ A (ℓ+r)^d`, then for every `X` and `r'` with
  `A ((5G+2)(r'+1))^d < len3 X` there are `2^r'` distinct unstable numbers `≤ X`
  (so `#U(X) ≥ exp(c (log X)^(1/d))`).
* `l1star_power`: for the linear point `P ℓ r = c₁(r+1) + c₀(ℓ+1)` (`c₀ ≥ 1`) there are `A, B, X₀` with
  `X ≤ B * |l|^A` for a list `l` of distinct unstable numbers `≤ X`, i.e. `#U(X) ≥ (X/B)^(1/A)`. -/
namespace IntegerComplexity.Atlas

/-- Consecutive entries differ by at least `G`. -/
def GapsGe (G : Nat) : List Nat → Prop
  | [] => True
  | [_] => True
  | x :: y :: t => x + G ≤ y ∧ GapsGe G (y :: t)

/-- (L1*) of T0025 at the point `k = P ℓ r`, for ℓ ≥ 3 and gaps ≥ G. For es = [] the lower bound on ℓ is essential. -/
def L1StarAt (G : Nat) (P : Nat → Nat → Nat) : Prop :=
  ∀ (es : List Nat) (l : Nat), 3 ≤ l → Asc 3 es → (∀ e ∈ es, e < l) → GapsGe G (es ++ [l]) →
    3 * P l (famr es) + C (fama es l) + 3 ≤ C (famN es l (P l (famr es)))

/-! ### T0025 Lemma 1 -/

theorem pow_add_one_cost (k : Nat) : C (3^(k+1) + 1) ≤ 3*(k+1) + 1 := by
  have h := ca (pp (k+1)) (show 0 < 1 by decide)
  rw [power_cost (by omega), one] at h
  exact h

theorem triple_cost {es : List Nat} {M l : Nat} (hes : Asc 3 es) (hM : 3 ≤ M)
    (hlt : ∀ e ∈ es, e < M) (hl : M < l) (k : Nat) :
    C (3 * famN es l k) ≤ 3*k + C (fama es l) + 5 := by
  obtain ⟨-, -, -, hab, -, -, ha1, -, -, -⟩ := fam_info (l := l) hes hM hlt hl
  have e : 3 * famN es l k = fama es l * (3^(k+1) + 1) + 1 := by
    unfold famN
    rw [Nat.mul_add, hab, Nat.mul_add, Nat.mul_one, Nat.pow_succ]
    have : 3 * (3^k * fama es l) = fama es l * (3^k * 3) := by
      rw [Nat.mul_comm (3^k) 3, Nat.mul_comm (fama es l), Nat.mul_assoc]
    omega
  rw [e]
  have hp : 0 < 3^(k+1) + 1 := Nat.succ_pos _
  have h1 := ca (Nat.mul_pos (show 0 < fama es l by omega) hp) (show 0 < 1 by decide)
  have h2 := cm (show 0 < fama es l by omega) hp
  have h3 := pow_add_one_cost k
  rw [one] at h1
  omega

/-- (L1*) at a member gives instability (T0025 Lemma 1). -/
theorem l1star_unstable {es : List Nat} {M l k : Nat} (hes : Asc 3 es) (hM : 3 ≤ M)
    (hlt : ∀ e ∈ es, e < M) (hl : M < l) (h : 3*k + C (fama es l) + 3 ≤ C (famN es l k)) :
    Unstable (famN es l k) := by
  obtain ⟨-, -, -, -, -, -, -, hb0, -, -⟩ := fam_info (l := l) hes hM hlt hl
  have hN : 0 < famN es l k := by unfold famN; omega
  refine ⟨hN, ?_⟩
  have h1 := star_le (famN es l k) 1
  have h2 := price hN 1
  have h3 := triple_cost hes hM hlt hl k
  rw [Nat.pow_one] at h2
  omega

/-! ### The members used for counting: one exponent `G*(3+2i+tᵢ)`, `tᵢ ∈ {0,1}`, per block -/

theorem Asc.scale {G : Nat} (hG : 1 ≤ G) : ∀ (u : List Nat) (m : Nat), Asc m u → Asc (G*m) (u.map (G * ·))
  | [], _, _ => trivial
  | e :: u, m, ⟨h1, h2⟩ => by
    refine ⟨Nat.mul_le_mul_left G h1, ?_⟩
    have := Asc.scale hG u (e+1) h2
    refine Asc.weaken ?_ this
    show G * e + 1 ≤ G * (e + 1)
    rw [Nat.mul_add, Nat.mul_one]; omega

theorem gaps_scale {G : Nat} : ∀ (u : List Nat) (m U : Nat), Asc m u → (∀ e ∈ u, e < U) →
    G*m ≤ G*U → GapsGe G (u.map (G * ·) ++ [G*U])
  | [], _, _, _, _, _ => trivial
  | [e], m, U, ⟨_, _⟩, hlt, _ => by
    have := hlt e (by simp)
    show G*e + G ≤ G*U ∧ True
    refine ⟨?_, trivial⟩
    have := Nat.mul_le_mul_left G (show e+1 ≤ U by omega)
    rw [Nat.mul_add, Nat.mul_one] at this; exact this
  | e :: f :: u, m, U, ⟨_, h2⟩, hlt, _ => by
    obtain ⟨hf, h3⟩ := h2
    have ih := gaps_scale (f :: u) (e+1) U ⟨hf, h3⟩ (fun x hx => hlt x (List.mem_cons_of_mem _ hx))
      (Nat.mul_le_mul_left G (by have := hlt f (by simp); omega))
    show G*e + G ≤ G*f ∧ GapsGe G (List.map (G * ·) (f :: u) ++ [G*U])
    refine ⟨?_, ih⟩
    have := Nat.mul_le_mul_left G (show e+1 ≤ f by omega)
    rw [Nat.mul_add, Nat.mul_one] at this; exact this

theorem map_scale_inj {G : Nat} (hG : 1 ≤ G) : ∀ u v : List Nat, u.map (G * ·) = v.map (G * ·) → u = v
  | [], [], _ => rfl
  | [], _ :: _, h => by simp at h
  | _ :: _, [], h => by simp at h
  | a :: u, b :: v, h => by
    simp only [List.map_cons, List.cons.injEq] at h
    have hab : a = b := Nat.eq_of_mul_eq_mul_left (by omega) h.1
    rw [hab, map_scale_inj hG u v h.2]

/-- Family members for the count: `es = G·u`, `u ∈ blk 2 3 n`, top exponent `ℓ = G(3+2n)+1`. -/
def redList (G n k : Nat) : List Nat :=
  (blk 2 3 n).map (fun u => famN (u.map (G * ·)) (G*(3+2*n)+1) k)

theorem redList_nodup (G n k : Nat) (hG : 1 ≤ G) : (redList G n k).Nodup := by
  unfold redList List.Nodup
  apply List.pairwise_map.mpr
  refine List.Pairwise.imp_of_mem ?_ (blk_nodup 2 3 n)
  intro u v hu hv hne he
  obtain ⟨hu1, -, -⟩ := blk_mem 2 3 n u hu
  obtain ⟨hv1, -, -⟩ := blk_mem 2 3 n v hv
  have h1 := Asc.weaken (show 3 ≤ G*3 by omega) (Asc.scale hG u 3 hu1)
  have h2 := Asc.weaken (show 3 ≤ G*3 by omega) (Asc.scale hG v 3 hv1)
  exact hne (map_scale_inj hG u v (famN_inj _ _ h1 h2 he))

theorem redList_length (G n k : Nat) : (redList G n k).length = 2^n := by
  unfold redList; rw [List.length_map, blk_length]

/-- Each listed number is a member with the hypotheses of `L1StarAt`, and is `< 3^(k+ℓ+1)`. -/
theorem redList_mem (G n k : Nat) (hG : 1 ≤ G) (hk : G*(3+2*n)+1 ≤ k) :
    ∀ N ∈ redList G n k, ∃ es, N = famN es (G*(3+2*n)+1) k ∧ Asc 3 es ∧
      (∀ e ∈ es, e < G*(3+2*n)) ∧ GapsGe G (es ++ [G*(3+2*n)+1]) ∧ famr es = n+1 ∧
      N < 3^(k + (G*(3+2*n)+1) + 1) := by
  intro N hN
  obtain ⟨u, hu, rfl⟩ := List.mem_map.mp hN
  obtain ⟨hu1, hu2, hu3⟩ := blk_mem 2 3 n u hu
  have hA := Asc.weaken (show 3 ≤ G*3 by omega) (Asc.scale hG u 3 hu1)
  have hlt : ∀ e ∈ u.map (G * ·), e < G*(3+2*n) := by
    intro e he
    obtain ⟨x, hx, rfl⟩ := List.mem_map.mp he
    have := hu2 x hx
    exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  have hgap0 := gaps_scale (G := G) u 3 (3+2*n) hu1 (fun x hx => by have := hu2 x hx; omega)
    (Nat.mul_le_mul_left G (by omega))
  -- raise the top exponent by one: gaps only grow
  have hgap : GapsGe G (u.map (G * ·) ++ [G*(3+2*n)+1]) := by
    have key : ∀ (w : List Nat) (T : Nat), GapsGe G (w ++ [T]) → GapsGe G (w ++ [T+1]) := by
      intro w
      induction w with
      | nil => intro T _; trivial
      | cons x w ih =>
        intro T h
        cases w with
        | nil => exact ⟨by have := h.1; omega, trivial⟩
        | cons y w' => exact ⟨h.1, ih T h.2⟩
    exact key _ _ hgap0
  have hM : 3 ≤ G*(3+2*n) := by have := Nat.mul_le_mul_left G (show 3 ≤ 3+2*n by omega); omega
  obtain ⟨-, -, -, -, -, -, -, -, hla, hlb⟩ :=
    fam_info (l := G*(3+2*n)+1) hA hM hlt (by omega)
  refine ⟨u.map (G * ·), rfl, hA, hlt, hgap, by unfold famr; rw [List.length_map, hu3], ?_⟩
  have h1 := lt_len3 (fama (u.map (G * ·)) (G*(3+2*n)+1))
  rw [hla] at h1
  have h2 := lt_len3 (famb (u.map (G * ·)) (G*(3+2*n)+1))
  rw [hlb] at h2
  have h4 := pm hk
  have h3 : 3^k*(fama (u.map (G * ·)) (G*(3+2*n)+1) + 1) ≤ 3^k*3^(G*(3+2*n)+1+1) :=
    Nat.mul_le_mul_left _ (Nat.succ_le_of_lt h1)
  rw [Nat.mul_add_one, ← Nat.pow_add] at h3
  rw [show k + (G*(3+2*n)+1) + 1 = k + (G*(3+2*n)+1+1) by omega]
  unfold famN
  omega

/-! ### The counting reduction -/

theorem l1star_count {G A d : Nat} {P : Nat → Nat → Nat} (hG : 1 ≤ G) (hL : L1StarAt G P)
    (hP1 : ∀ l r, l + 1 ≤ P l r) (hP2 : ∀ l r, 1 ≤ r → P l r + l + 1 ≤ A * (l + r)^d) :
    ∀ X n, A * ((5*G+2)*(n+1))^d < len3 X →
      ∃ lst : List Nat, lst.Nodup ∧ lst.length = 2^n ∧ ∀ N ∈ lst, Unstable N ∧ N ≤ X := by
  intro X n hX
  obtain ⟨l, hl⟩ : ∃ l, l = G*(3+2*n)+1 := ⟨_, rfl⟩
  obtain ⟨k, hk⟩ : ∃ k, k = P l (n+1) := ⟨_, rfl⟩
  have hkl : l + 1 ≤ k := by rw [hk]; exact hP1 l (n+1)
  refine ⟨redList G n k, redList_nodup G n k hG, redList_length G n k, ?_⟩
  intro N hN
  obtain ⟨es, rfl, hA, hlt, hgap, hr, hsz⟩ := redList_mem G n k hG (by omega) N hN
  rw [← hl] at hgap hsz ⊢
  have hM : 3 ≤ G*(3+2*n) := by have := Nat.mul_le_mul_left G (show 3 ≤ 3+2*n by omega); omega
  have hL' := hL es l (by omega) hA (fun e he => by have := hlt e he; omega) hgap
  rw [hr, ← hk] at hL'
  refine ⟨l1star_unstable hA hM hlt (by omega) hL', ?_⟩
  -- size: k + l + 1 ≤ A (l + n + 1)^d ≤ A ((5G+2)(n+1))^d ≤ len3 X - 1
  have h1 := hP2 l (n+1) (by omega)
  rw [← hk] at h1
  have h2 : l + (n+1) ≤ (5*G+2)*(n+1) := by
    rw [hl, Nat.add_mul, Nat.mul_assoc]
    have : G*(3+2*n) ≤ 5*(G*(n+1)) := by
      rw [show 5*(G*(n+1)) = G*(5*n+5) by rw [Nat.mul_left_comm, Nat.mul_add, Nat.mul_one]]
      exact Nat.mul_le_mul_left G (by omega)
    omega
  have h3 : A*(l + (n+1))^d ≤ A*((5*G+2)*(n+1))^d :=
    Nat.mul_le_mul_left A (Nat.pow_le_pow_left h2 d)
  have hX0 : 0 < X := by
    apply Nat.pos_of_ne_zero; intro e; rw [e, len3_zero] at hX; omega
  have h4 := len3_lower hX0
  have h5 : 3^(k + l + 1) ≤ 3^(len3 X - 1) := pm (by omega)
  omega

/-- Conditional on the margin at the linear point of T0025: `#U(X) ≥ (X/B)^(1/A)`. -/
theorem l1star_power {G c₀ c₁ : Nat} (hG : 1 ≤ G) (hc : 1 ≤ c₀)
    (hL : L1StarAt G (fun l r => c₁*(r+1) + c₀*(l+1))) :
    ∃ A B X₀ : Nat, 0 < A ∧ ∀ X, X₀ ≤ X →
      ∃ lst : List Nat, lst.Nodup ∧ X ≤ B * lst.length^A ∧ ∀ N ∈ lst, Unstable N ∧ N ≤ X := by
  -- P l r + l + 1 = c₁(r+1) + (c₀+1)(l+1) ≤ 2(c₁+c₀+1)(l+r) for r ≥ 1
  obtain ⟨A₀, hA₀⟩ : ∃ A₀, A₀ = 2*(c₁+c₀+1) := ⟨_, rfl⟩
  have hP1 : ∀ l r, l + 1 ≤ c₁*(r+1) + c₀*(l+1) := by
    intro l r; have := Nat.mul_le_mul_right (l+1) hc; omega
  have hP2 : ∀ l r, 1 ≤ r → c₁*(r+1) + c₀*(l+1) + l + 1 ≤ A₀ * (l + r)^1 := by
    intro l r hr
    rw [Nat.pow_one, hA₀]
    have e1 : c₁*(r+1) ≤ c₁*(2*(l+r)) := Nat.mul_le_mul_left _ (by omega)
    have e2 : c₀*(l+1) ≤ c₀*(2*(l+r)) := Nat.mul_le_mul_left _ (by omega)
    have e3 : 2*(c₁+c₀+1)*(l+r) = c₁*(2*(l+r)) + c₀*(2*(l+r)) + 2*(l+r) := by
      rw [Nat.mul_comm 2 (c₁+c₀+1), Nat.mul_assoc, Nat.add_mul, Nat.add_mul, Nat.one_mul]
    omega
  have hcount := l1star_count (A := A₀) (d := 1) hG hL hP1 hP2
  obtain ⟨E, hE⟩ : ∃ E, E = A₀*(5*G+2) := ⟨_, rfl⟩
  have hE1 : 1 ≤ E := by
    rw [hE]; exact Nat.mul_pos (by rw [hA₀]; omega) (by omega)
  refine ⟨2*E, 9^E, 3^(2*E+1), by omega, fun X hX => ?_⟩
  have hX0 : 0 < X := Nat.lt_of_lt_of_le (pp _) hX
  obtain ⟨W, hW⟩ : ∃ W, W = len3 X := ⟨_, rfl⟩
  have hW1 : 2*E+1 < W := by
    apply Nat.lt_of_not_ge; intro h
    have := len3_le_iff.mp (hW ▸ h)
    omega
  obtain ⟨n, hn⟩ : ∃ n, n = (W-1)/E - 1 := ⟨_, rfl⟩
  have hq : 2 ≤ (W-1)/E := by
    apply (Nat.le_div_iff_mul_le hE1).mpr; omega
  have hnE : E*(n+1) ≤ W - 1 := by
    rw [hn, show (W-1)/E - 1 + 1 = (W-1)/E by omega]
    exact Nat.mul_div_le (W-1) E
  have hnE2 : W ≤ E*(n+2) := by
    rw [hn, show (W-1)/E - 1 + 2 = (W-1)/E + 1 by omega]
    have := Nat.lt_div_mul_add (a := W-1) hE1
    rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm]; omega
  have hlt : A₀*((5*G+2)*(n+1))^1 < len3 X := by
    rw [Nat.pow_one, ← Nat.mul_assoc, ← hE, ← hW]; omega
  obtain ⟨lst, hnd, hlen, hmem⟩ := hcount X n hlt
  refine ⟨lst, hnd, ?_, hmem⟩
  -- X < 3^W ≤ 3^(E(n+2)) = 9^E (3^E)^n ≤ 9^E (4^E)^n = 9^E (2^n)^(2E)
  have h1 : X < 3^W := hW ▸ lt_len3 X
  have h2 : 3^W ≤ 3^(E*(n+2)) := pm hnE2
  have h3 : 3^(E*(n+2)) = 9^E * (3^E)^n := by
    calc 3^(E*(n+2)) = 3^(E*n) * 3^(2*E) := by rw [Nat.mul_add, Nat.pow_add, Nat.mul_comm E 2]
      _ = (3^E)^n * (3^2)^E := by rw [Nat.pow_mul, Nat.pow_mul]
      _ = 9^E * (3^E)^n := by rw [show (3:Nat)^2 = 9 by rfl, Nat.mul_comm]
  have h4 : (3^E)^n ≤ (4^E)^n := Nat.pow_le_pow_left (Nat.pow_le_pow_left (by decide) E) n
  have hx : 2*(E*n) = n*(2*E) := by rw [Nat.mul_comm n (2*E), Nat.mul_assoc]
  have h5 : (4^E)^n = (2^n)^(2*E) := by
    calc (4^E)^n = 4^(E*n) := (Nat.pow_mul 4 E n).symm
      _ = 2^(2*(E*n)) := by rw [show (4:Nat) = 2^2 by rfl, ← Nat.pow_mul]
      _ = (2^n)^(2*E) := by rw [← Nat.pow_mul, hx]
  rw [hlen]
  have h6 := Nat.mul_le_mul_left (9^E) h4
  rw [h5] at h6
  omega

end IntegerComplexity.Atlas
