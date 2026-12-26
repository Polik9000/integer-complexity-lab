import IntegerComplexity.Atlas2.Quadratic

/-!
# T0045: the shifted construction of T0040 and the prime `482·3^14 − 1`

* `shift_family` (T0040 Věta 1, integer form): if `3^h·A = a + 1` (`h ≥ 1`), `Gap a H` and
  `C a + 2 < star a + min (s A) (H+1)` (i.e. `Δ(a) + 2 < min(s(A), γ(a))` with `γ = H + 1`), then arbitrarily large
  `N = 3^k a + A` have `K N ≥ h` and `3^(star N)·a^3 < 3^(C a + 2)·N^3`, i.e. `δ_st(N) < δ(a) + 2`.
* `chk`, `chk_spec`, `prime_of_chk`: trial division by a balanced recursion, evaluated by the kernel
  (`decide +kernel`, no `native_decide`).
* `a482_prime`: `482·3^14 − 1 = 2305391057` is prime; `a482_C`: `C a ≤ 64` from the certificate
  `certificates/atlas2/ATLAS2-T0040-482x3P14m1.json`; `a482_star`: `star a ≥ 59`.
* `a482_family` (T0040 Důsledek 2): arbitrarily large `N` with `K N ≥ 14` and `3^(star N)·a^3 < 3^66·N^3`
  (`δ_st(N) < 66 − 3 log₃ a < 7.13`); `not_H0008'`: H-0008 (a) is false, via this prime.
-/

namespace IntegerComplexity.Atlas

/-! ### T0040 Věta 1 -/

/-- Variant of `K_of_columns` with the defect comparison `3^(star N)·a^3 < 3^z·N^3`. -/
theorem K_of_columns' {a b h z : Nat} (ha : 0 < a) (hb : 0 < b)
    (hlow : ∀ j, j < h → z + 1 ≤ F a (3^j*b)) (hup : F a (3^h*b) ≤ z) (X : Nat) :
    ∃ N, X ≤ N ∧ h ≤ K N ∧ 3^(star N) * a^3 < 3^z * N^3 := by
  obtain ⟨r, hr⟩ := trajectory ha b
  have hcol := hr (r + X) (by omega)
  refine ⟨3^(r+X)*a + b, ?_, ?_, ?_⟩
  · have h1 := le_pow3 (r+X)
    have h2 : 3^(r+X) ≤ 3^(r+X)*a := Nat.le_mul_of_pos_right _ ha
    omega
  · rcases Nat.lt_or_ge (K (3^(r+X)*a + b)) h with hK | hK
    · exfalso
      have e1 := attains (3^(r+X)*a + b)
      have e2 := star_le (3^(r+X)*a + b) h
      have e3 := hcol (K (3^(r+X)*a + b))
      have e4 := hcol h
      have e5 := hlow _ hK
      omega
    · exact hK
  · have e2 := star_le (3^(r+X)*a + b) h
    have e4 := hcol h
    have hs : star (3^(r+X)*a + b) ≤ 3*(r+X) + z := by omega
    have h1 := Nat.pow_le_pow_right (show 0 < 3 by decide) hs
    have h2 : (3^(r+X)*a)^3 < (3^(r+X)*a+b)^3 :=
      Nat.pow_lt_pow_left (by omega) (by decide)
    rw [Nat.mul_pow, ← Nat.pow_mul, Nat.mul_comm (r+X) 3] at h2
    calc 3^(star (3^(r+X)*a + b)) * a^3 ≤ 3^(3*(r+X) + z) * a^3 := Nat.mul_le_mul_right _ h1
      _ = 3^z * (3^(3*(r+X)) * a^3) := by rw [Nat.pow_add]; rw [Nat.mul_comm (3^(3*(r+X))) (3^z), Nat.mul_assoc]
      _ < 3^z * (3^(r+X)*a+b)^3 := Nat.mul_lt_mul_of_pos_left h2 (Nat.pow_pos (by decide))

/-- T0040 Věta 1 (integer form). -/
theorem shift_family {a A h H : Nat} (ha : 1 < a) (hh : 1 ≤ h) (hA : 3^h * A = a + 1) (hg : Gap a H)
    (hcond : C a + 2 < star a + min (s A) (H+1)) (X : Nat) :
    ∃ N, X ≤ N ∧ h ≤ K N ∧ 3^(star N) * a^3 < 3^(C a + 2) * N^3 := by
  have hA0 : 0 < A := by
    rcases Nat.eq_zero_or_pos A with e | e
    · rw [e, Nat.mul_zero] at hA; omega
    · exact e
  have h3 : ¬ 3 ∣ a := by
    intro hd
    have e : 3^h = 3 * 3^(h-1) := by rw [← Nat.pow_succ']; congr 1; omega
    rw [e, Nat.mul_assoc] at hA
    omega
  refine K_of_columns' (by omega) hA0 (fun j hj => ?_) ?_ X
  · have hlt : 3^j * A < a := by
      have e : 3^h = 3^j * 3^(h-j) := by rw [← Nat.pow_add]; congr 1; omega
      have e2 : 3^(h-j) = 3 * 3^(h-j-1) := by rw [← Nat.pow_succ']; congr 1; omega
      rw [e, e2] at hA
      have := pp (h-j-1)
      have h4 : 3^j * A * 3 ≤ a + 1 := by
        calc 3^j * A * 3 ≤ 3^j * A * 3 * 3^(h-j-1) := Nat.le_mul_of_pos_right _ this
          _ = a + 1 := by rw [← hA]; ac_rfl
      omega
    have hl := (best a (3^j*A)).gap_lower (by omega) hg hlt
    rw [sp] at hl
    omega
  · have hu := wrap_upper (U := 1) ha h3 (by decide)
    rw [hA, s1, Nat.one_mul] at *
    exact hu

/-! ### Trial division in the kernel -/

/-- `chk a d lo = true` iff no number in `[lo, lo + 2^d)` divides `a` (balanced, depth `d`). -/
def chk (a : Nat) (d : Nat) : Nat → Bool :=
  Nat.rec (motive := fun _ => Nat → Bool) (fun lo => a % lo != 0)
    (fun n ih lo => ih lo && ih (lo + 2^n)) d

theorem chk_spec {a : Nat} : ∀ (d lo : Nat), chk a d lo = true → ∀ i, i < 2^d → a % (lo + i) ≠ 0 := by
  intro d
  induction d with
  | zero =>
    intro lo h i hi
    have : i = 0 := by simp at hi; omega
    subst this
    change (a % lo != 0) = true at h
    simpa using h
  | succ n ih =>
    intro lo h i hi
    change (chk a n lo && chk a n (lo + 2^n)) = true at h
    have h' : chk a n lo = true ∧ chk a n (lo + 2^n) = true := by
      simpa using h
    rcases Nat.lt_or_ge i (2^n) with e | e
    · exact ih lo h'.1 i e
    · have := ih (lo + 2^n) h'.2 (i - 2^n) (by rw [Nat.pow_succ] at hi; omega)
      rwa [show lo + 2^n + (i - 2^n) = lo + i by omega] at this

theorem prime_of_small {a : Nat} (h1 : 1 < a) (hs : ∀ m, 2 ≤ m → m * m ≤ a → a % m ≠ 0) : IsPrime a := by
  refine ⟨h1, fun d hd => ?_⟩
  obtain ⟨e, he⟩ := hd
  have hd0 : 0 < d := by
    rcases Nat.eq_zero_or_pos d with z | z
    · rw [z, Nat.zero_mul] at he; omega
    · exact z
  have he0 : 0 < e := by
    rcases Nat.eq_zero_or_pos e with z | z
    · rw [z, Nat.mul_zero] at he; omega
    · exact z
  by_cases hd1 : d = 1
  · exact Or.inl hd1
  by_cases he1 : e = 1
  · subst he1; exact Or.inr (by omega)
  exfalso
  rcases Nat.le_total d e with hde | hde
  · have := hs d (by omega) (by rw [he]; exact Nat.mul_le_mul_left d hde)
    exact this (by rw [he]; exact Nat.mul_mod_right d e)
  · have := hs e (by omega) (by rw [he]; exact Nat.mul_le_mul_right e hde)
    exact this (by rw [he]; exact Nat.mul_mod_left d e)

theorem prime_of_chk {a d : Nat} (h1 : 1 < a) (hsq : a < (2 + 2^d) * (2 + 2^d)) (hc : chk a d 2 = true) :
    IsPrime a := by
  refine prime_of_small h1 (fun m hm hmm => ?_)
  have hlt : m < 2 + 2^d := by
    rcases Nat.lt_or_ge m (2 + 2^d) with e | e
    · exact e
    · have := Nat.mul_le_mul e e; omega
  have := chk_spec d 2 hc (m - 2) (by omega)
  rwa [show 2 + (m - 2) = m by omega] at this

/-! ### The prime `a = 482·3^14 − 1` (T0040 Důsledek 2) -/

theorem a482_eq : 3^14 * 482 = 2305391057 + 1 := by decide

theorem a482_chk : chk 2305391057 16 2 = true := by decide +kernel

theorem a482_prime : IsPrime 2305391057 :=
  prime_of_chk (by decide) (by decide) a482_chk

/-- The 64-ones expression of `certificates/atlas2/ATLAS2-T0040-482x3P14m1.json` (generated by
`algorithms.expression.to_lean`). -/
def e482 : Expr :=
  (.add .one (.mul (.add .one .one) (.mul (.add .one .one) (.mul (.add .one (.mul (.add (.add .one .one) .one) (.mul (.add (.add .one .one) .one) (.mul (.add (.add .one .one) .one) (.mul (.add (.add .one .one) .one) (.add (.add .one .one) .one)))))) (.add .one (.mul (.add .one .one) (.mul (.add .one .one) (.mul (.add .one .one) (.mul (.add (.add .one .one) .one) (.mul (.add .one (.mul (.add .one .one) (.add .one .one))) (.add .one (.mul (.add (.add .one .one) .one) (.mul (.add (.add .one .one) .one) (.mul (.add (.add .one .one) .one) (.mul (.add (.add .one .one) .one) (.mul (.add (.add .one .one) .one) (.mul (.add (.add .one .one) .one) (.mul (.add (.add .one .one) .one) (.mul (.add (.add .one .one) .one) (.add (.add .one .one) .one))))))))))))))))))))

theorem e482_eval : e482.eval = 2305391057 := by rfl
theorem e482_ones : e482.ones = 64 := by rfl

theorem a482_C : C 2305391057 ≤ 64 := C_le ⟨e482, e482_eval, Nat.le_of_eq e482_ones⟩

theorem a482_star : 59 ≤ star 2305391057 := by
  have h := cube_L (u := 2305391057) (r := K 2305391057) (by decide)
  rw [attains] at h
  rcases Nat.lt_or_ge (star 2305391057) 59 with e | e
  · exfalso
    have h2 : 3^(star 2305391057) ≤ 3^58 := Nat.pow_le_pow_right (by decide) (by omega)
    have h3 : 3^58 < 2305391057^3 := by decide
    omega
  · exact e

theorem s482 : s 482 = 10 := by
  rw [show 482 = 3*160+2 by rfl, low _ _ (by decide), show 160 = 3*53+1 by rfl, low _ _ (by decide),
    show 53 = 3*17+2 by rfl, low _ _ (by decide), show 17 = 3*5+2 by rfl, low _ _ (by decide),
    show 5 = 3*1+2 by rfl, low _ _ (by decide), s1]

/-- T0040 Důsledek 2: arbitrarily large `N` with `K N ≥ 14` and `3^(star N)·a^3 < 3^66·N^3`. -/
theorem a482_family (X : Nat) :
    ∃ N, X ≤ N ∧ 14 ≤ K N ∧ 3^(star N) * 2305391057^3 < 3^66 * N^3 := by
  have hC := a482_C
  have hst := a482_star
  have hcond : C 2305391057 + 2 < star 2305391057 + min (s 482) (9+1) := by
    rw [s482]; have : min 10 (9+1) = 10 := rfl; omega
  obtain ⟨N, hX, hK, hs⟩ := shift_family (by decide) (by decide) a482_eq (gap_prime a482_prime 9) hcond X
  refine ⟨N, hX, hK, Nat.lt_of_lt_of_le hs ?_⟩
  exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide) (by omega))

/-- A family with `K N ≥ h` and `3^(star N)·a^3 < 3^E·N^3` refutes H-0008 (a) as soon as `3^(2E) ≤ 3^(h+2)·a^6`. -/
theorem not_H0008_of {a E h : Nat} (h1 : 1 ≤ h) (hfam : ∃ N, 2 ≤ N ∧ h ≤ K N ∧ 3^(star N) * a^3 < 3^E * N^3)
    (hbig : 3^(2*E) ≤ 3^(h+2) * (a^3 * a^3)) : ¬ H0008 := by
  intro hH
  obtain ⟨N, hX, hK, hs⟩ := hfam
  have hN : 0 < N := by omega
  have hU : Unstable N := by
    refine ⟨hN, ?_⟩
    rcases Nat.lt_or_ge (star N) (C N) with e | e
    · exact e
    · exfalso
      have h2 : L N 0 = star N := by rw [Lzero]; have := starC N; omega
      have := first h2
      omega
  have h8 := hH N (by omega) hU
  have e1 : N^6 = N^3 * N^3 := by rw [← Nat.pow_add]
  have e2 : 3^(2*star N) = 3^(star N) * 3^(star N) := by rw [← Nat.pow_add, Nat.two_mul]
  have e3 : 3^(2*E) = 3^E * 3^E := by rw [← Nat.pow_add, Nat.two_mul]
  rw [e1, e2] at h8
  rw [e3] at hbig
  have hK2 : 3^(h+2) ≤ 3^(K N + 2) := Nat.pow_le_pow_right (by decide) (by omega)
  have hsq := Nat.mul_self_lt_mul_self hs
  generalize 3^(star N) = u at *
  generalize N^3 = w at *
  generalize a^3 = v at *
  generalize 3^(h+2) = p at *
  generalize 3^(K N + 2) = q at *
  generalize 3^E = c at *
  have : p*(v*v)*(w*w) < p*(v*v)*(w*w) :=
    calc p*(v*v)*(w*w) ≤ q*(w*w)*(v*v) := by
          rw [Nat.mul_right_comm]; exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hK2)
      _ ≤ (u*u)*(v*v) := Nat.mul_le_mul_right _ h8
      _ = (u*v)*(u*v) := by ac_rfl
      _ < (c*w)*(c*w) := hsq
      _ = (c*c)*(w*w) := by ac_rfl
      _ ≤ p*(v*v)*(w*w) := Nat.mul_le_mul_right _ hbig
  exact Nat.lt_irrefl _ this

/-- H-0008 (a) refuted via the prime `482·3^14 − 1` (T0040 Důsledek 2, machine-checked). -/
theorem not_H0008' : ¬ H0008 := by
  refine not_H0008_of (a := 2305391057) (E := 66) (h := 14) (by decide) ?_ (by decide +kernel)
  obtain ⟨N, hX, hK, hs⟩ := a482_family 2
  exact ⟨N, hX, hK, hs⟩

end IntegerComplexity.Atlas
