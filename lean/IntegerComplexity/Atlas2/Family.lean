import IntegerComplexity.Atlas2.Onset
import IntegerComplexity.Atlas.Single

/-! Explicit seeds, explicit single prices, and the T0007 family.

* `seed_explicit`: `Factors.seed` with the onset `2*(3^(s c+H+4))^13 + 2*len3 c + 1`.
* `single_prices_explicit`: `Single.single_prices` with the onset
  `(3^(D+4))^13 + 2*len3 b + len3 a`, where `C a + s b ≤ D + 3*(len3 a - 1)`.
* `family_unstable`: for `c = Σ 3^eᵢ + 11` (exponents `≥ 3`, strictly increasing),
  `a = 3^ℓ + c`, `b = (a+1)/3`, `N = 3^k*a + b` is unstable with `C N - star N = r`,
  `K N = 1`, where `r = #exponents + 1`, for explicit thresholds on `ℓ` and `k`. -/
namespace IntegerComplexity.Atlas
variable {a b c k z D H G h : Nat}

/-- The pure path gives `C (3^k*a+b) ≤ 3k + star a + s b` once `k ≥ len3 b + (3^(D+2))^13`. -/
theorem pure_upper (ha : 0 < a) (hD : 3^(star a + s b) ≤ 3^D * a^3)
    (hk : len3 b + (3^(D+2))^13 ≤ k) : C (3^k*a+b) ≤ 3*k + (star a + s b) := by
  obtain ⟨R,m,t,ht,hR,hm,hw,hup⟩ := (pure a b).explicit ha
  have hm0 : 0 < m := by rw [hm] at ha; exact Nat.pos_of_mul_pos_right ha
  have hw' := Nat.le_trans hw hD
  rw [hm, Nat.mul_pow, Nat.mul_left_comm] at hw'
  have hst := Nat.le_of_mul_le_mul_left hw' (Nat.pow_pos (n := 3) hm0)
  have hK := K_bound hst ht
  exact hup k (by omega)

/-- An upper bound `C N ≤ 3k + z` with `3^z ≤ 3^D a^3` gives `DefectLe N D`. -/
theorem defect_upper (hD : 3^z ≤ 3^D * a^3) (hC : C (3^k*a+b) ≤ 3*k + z) :
    DefectLe (3^k*a+b) D := by
  unfold DefectLe
  apply Nat.le_trans (pm hC)
  rw [Nat.pow_add]
  have h1 := Nat.pow_le_pow_left (show 3^k*a ≤ 3^k*a+b by omega) 3
  rw [Nat.mul_pow, ← Nat.pow_mul, Nat.mul_comm k 3] at h1
  calc 3^(3*k) * 3^z ≤ 3^(3*k) * (3^D * a^3) := Nat.mul_le_mul_left _ hD
    _ = 3^D * (3^(3*k) * a^3) := Nat.mul_left_comm _ _ _
    _ ≤ 3^D * (3^k*a+b)^3 := Nat.mul_le_mul_left _ h1

theorem F_one (y : Nat) : F 1 y = s y := by
  have hl := (best 1 y).unit rfl
  have hh := (pure 1 y).bound
  rw [star_one, Nat.zero_add] at hh
  omega

theorem len3_one : len3 1 = 1 := by
  rw [len3_pos (by decide : 0 < 1), show (1:Nat)/3 = 0 by decide, len3_zero]

theorem pow13_mono {u v : Nat} (h : u ≤ v) : (3^u)^13 ≤ (3^v)^13 :=
  Nat.pow_le_pow_left (pm h) 13

/-- Explicit version of `Factors.seed`: the onset is exponential in `s c + H`
and linear in `len3 c`. -/
theorem seed_explicit (c H : Nat) (hu : ¬3 ∣ c) (k : Nat)
    (hk : 2*(3^(s c+H+4))^13 + 2*len3 c + 1 ≤ k) :
    Gap (3^k+c) H ∧ ∀ j, L (3^k+c) j = 3*k+s c := by
  have m1 := pow13_mono (show s c+2 ≤ s c+H+4 by omega)
  have m2 := pow13_mono (show s c+4 ≤ s c+H+4 by omega)
  have m3 := pow13_mono (show s c+H ≤ s c+H+4 by omega)
  have hD1 : 3^(star 1 + s c) ≤ 3^(s c) * 1^3 := by rw [star_one]; simp
  have hup := pure_upper (a := 1) (b := c) (D := s c) (k := k) (by decide) hD1 (by omega)
  have hdef := defect_upper hD1 hup
  rw [star_one, Nat.zero_add, Nat.mul_one] at hup
  have h1 := len3_one
  constructor
  · have hs : ∀ d f, 1 < d → d ≤ f → 3^k+c = d*f → star (3^k+c)+H < star d+star f := by
      intro d f hd hle he
      apply Nat.lt_of_not_ge
      intro hcon
      have := starC (3^k+c)
      obtain ⟨hdb,hda⟩ := sep_mul_log (a := 1) (b := c) (k := k) (q := k) (D := s c + H)
        (by omega) (by omega : 0 < d) hle (by rw [Nat.mul_one]; exact he.symm)
        (by rw [Nat.mul_one]; exact Nat.le_add_right _ _) (by omega)
      have h3 : ¬3 ∣ d := fun h => hu (Nat.dvd_trans h hdb)
      have := Nat.le_of_dvd (by decide : 0 < 1) (cancel3 h3 hda)
      omega
    intro d f hd hf he
    by_cases q : d ≤ f
    · exact hs d f hd q he
    rw [Nat.add_comm (star d)]
    exact hs f d hf (by omega) (he.trans (Nat.mul_comm _ _))
  · intro j
    have h := trajectory_explicit (s c) c 1 k (by decide) (by omega) hdef j
    rw [Nat.mul_one, F_one, sp] at h
    exact h

/-- Explicit version of `Single.single_prices`, for any `D` with
`C a + s b ≤ D + 3*(len3 a - 1)`. -/
theorem single_prices_explicit (D : Nat) (hh : 0 < h) (ha : 1 < a) (hu : ¬3 ∣ a) (hb : 0 < b)
    (he : 3^h*b = a+1) (hs : s b = G+2) (hg : Gap a (G+2)) (hst : C a = star a)
    (hD : C a + s b ≤ D + 3*(len3 a - 1))
    (hk : (3^(D+4))^13 + 2*len3 b + len3 a ≤ k) :
    ∀ j, L (3^k*a+b) j = 3*k+star a+2+(if j < h then G else 0) := by
  have hap : 0 < a := by omega
  have hlt : b < a := by simpa using before ha he (j := 0) hh
  have hp : Path a (3^h*b) (star a+2) := by
    have p := Path.times (u := a) (r := 0) (c := 1) (y := 1) hap hu
      (by simpa) (by decide) (pure 1 1)
    have h := Path.plus (x := 1) (by decide) p
    rw [Lzero,hst,star_one,s1,one,Nat.pow_zero,Nat.one_mul,Nat.mul_one] at h
    rw [he,Nat.add_comm a,show star a+2 = 1+(star a+(0+1)) by omega]
    exact h
  have hDa : 3^(star a + s b) ≤ 3^D * a^3 := by
    rw [← hst]
    have h1 := Nat.pow_le_pow_left (len3_lower hap) 3
    rw [← Nat.pow_mul] at h1
    calc 3^(C a + s b) ≤ 3^(D + 3*(len3 a - 1)) := pm hD
      _ = 3^D * 3^((len3 a - 1)*3) := by rw [Nat.pow_add, Nat.mul_comm 3]
      _ ≤ 3^D * a^3 := Nat.mul_le_mul_left _ h1
  have m1 := pow13_mono (show D+2 ≤ D+4 by omega)
  have hdef := defect_upper hDa (pure_upper hap hDa (k := k) (by omega))
  have hm := trajectory_explicit D b a k hap hk hdef
  intro j
  have hj := hm j
  have hupp := (pure a (3^j*b)).bound
  rw [sp,hs] at hupp
  have hh' := hm h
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

/-- `single_prices_explicit` with the canonical `D = C a + s b - 3*(len3 a - 1)`. -/
theorem single_prices_explicit' (hh : 0 < h) (ha : 1 < a) (hu : ¬3 ∣ a) (hb : 0 < b)
    (he : 3^h*b = a+1) (hs : s b = G+2) (hg : Gap a (G+2)) (hst : C a = star a)
    (hk : (3^(C a + s b - 3*(len3 a - 1)+4))^13 + 2*len3 b + len3 a ≤ k) :
    ∀ j, L (3^k*a+b) j = 3*k+star a+2+(if j < h then G else 0) :=
  single_prices_explicit _ hh ha hu hb he hs hg hst (by omega) hk

/-! ### The T0007 family -/

/-- `Σ 3^e` over a list of exponents. -/
def val : List Nat → Nat
  | [] => 0
  | e :: es => 3^e + val es

/-- Strictly increasing list of exponents, all `≥ m`. -/
def Asc : Nat → List Nat → Prop
  | _, [] => True
  | m, e :: es => m ≤ e ∧ Asc (e+1) es

theorem Asc.digits : ∀ (es : List Nat) (m : Nat), Asc m es →
    ∃ q, val es = 3^m*q ∧ s q = es.length
  | [], m, _ => ⟨0, by simp [val], by simp⟩
  | e :: es, m, ⟨hme, ha⟩ => by
    obtain ⟨q, hq, hs⟩ := Asc.digits es (e+1) ha
    obtain ⟨i, rfl⟩ := Nat.exists_eq_add_of_le hme
    refine ⟨3^i*(3*q+1), ?_, ?_⟩
    · rw [val, hq, Nat.pow_succ, Nat.pow_add]
      simp only [Nat.mul_add, Nat.mul_one]
      ac_rfl
    · rw [sp, low _ _ (by decide), hs]
      simp

theorem Asc.bound : ∀ (es : List Nat) (m M : Nat), Asc m es → m ≤ M →
    (∀ e ∈ es, e < M) → 2*val es + 3^m ≤ 3^M
  | [], m, M, _, hm, _ => by simp only [val]; have := pm hm; omega
  | e :: es, m, M, ⟨hme, ha⟩, _, hlt => by
    have he : e < M := hlt e (by simp)
    have ih := Asc.bound es (e+1) M ha (by omega) (fun x hx => hlt x (by simp [hx]))
    rw [Nat.pow_succ] at ih
    have := pm hme
    rw [val]
    omega

/-- `c = Σ 3^eᵢ + 11`: ternary digits `1` at each `eᵢ` and `102` at positions `2,1,0`. -/
def famc (es : List Nat) := val es + 11
/-- `r = #exponents + 1`. -/
def famr (es : List Nat) := es.length + 1
def fama (es : List Nat) (l : Nat) := 3^l + famc es
def famb (es : List Nat) (l : Nat) := (fama es l + 1)/3
def famN (es : List Nat) (l k : Nat) := 3^k*fama es l + famb es l

theorem s11 : s 11 = 3 := by
  rw [show (11:Nat) = 3*3+2 by rfl, low _ _ (by decide), show (3:Nat) = 3*1+0 by rfl,
    low _ _ (by decide), s1]
theorem s4 : s 4 = 2 := by
  rw [show (4:Nat) = 3*1+1 by rfl, low _ _ (by decide), s1]

theorem fam_info {es : List Nat} {M l : Nat} (hes : Asc 3 es) (hM : 3 ≤ M)
    (hlt : ∀ e ∈ es, e < M) (hl : M < l) :
    s (famc es) = famr es + 2 ∧ ¬3 ∣ famc es ∧ len3 (famc es) ≤ M ∧
    3 * famb es l = fama es l + 1 ∧ s (famb es l) = famr es + 2 ∧
    ¬3 ∣ fama es l ∧ 1 < fama es l ∧ 0 < famb es l ∧
    len3 (fama es l) = l + 1 ∧ len3 (famb es l) = l := by
  obtain ⟨q, hq, hs⟩ := Asc.digits es 3 hes
  have hB := Asc.bound es 3 M hes hM hlt
  have hML := pm (show M ≤ l-1 by omega)
  have e27 : (3:Nat)^3 = 27 := rfl
  have e9 : (3:Nat)^2 = 9 := rfl
  have hl1 : 3^l = 3*3^(l-1) := by
    obtain ⟨t, rfl⟩ : ∃ t, l = t+1 := ⟨l-1, by omega⟩
    rw [Nat.pow_succ', Nat.add_sub_cancel]
  have hc : famc es = 3^3*q + 11 := by unfold famc; rw [hq]
  have ha : fama es l = 3^l + (3^3*q + 11) := by unfold fama; rw [hc]
  have hb : famb es l = 3^(l-1) + (3^2*q + 4) := by
    unfold famb; rw [ha, hl1, e27, e9]; omega
  rw [hq, e27] at hB
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [hc, blocks _ (by decide), hs, s11]; unfold famr; omega
  · rw [hc, e27]; omega
  · apply len3_le_iff.mpr; rw [hc, e27]; omega
  · rw [hb, ha, hl1, e27, e9]; omega
  · have h4 : 3^2*q + 4 < 3^(l-1) := by rw [e9]; omega
    have := blocks 1 h4
    rw [Nat.mul_one, s1, blocks _ (by decide), hs, s4] at this
    rw [hb, this]; unfold famr; omega
  · rw [ha, hl1, e27]; omega
  · rw [ha, e27]; omega
  · rw [hb]; omega
  · have h1 : l < len3 (fama es l) := pow_lt_len3 (by rw [ha]; omega)
    have h2 : len3 (fama es l) ≤ l+1 := by
      apply len3_le_iff.mpr; rw [ha, e27, Nat.pow_succ]; omega
    omega
  · have h1 : l-1 < len3 (famb es l) := pow_lt_len3 (by rw [hb]; omega)
    have h2 : len3 (famb es l) ≤ l := by
      apply len3_le_iff.mpr; rw [hb, hl1, e9]; omega
    omega

/-- The T0007 family: for `ℓ` and `k` past explicit thresholds, `N = 3^k*a + b` has
`L N 0 = L N 1 + r`, `L N j = L N 1` for `j ≥ 1`; hence `star N < C N`, `K N = 1`,
`Delta N = r`. Here `M ≥ 3` bounds all exponents, so `len3 c ≤ M`. -/
theorem family_unstable (es : List Nat) (M l k : Nat) (hes : Asc 3 es) (hM : 3 ≤ M)
    (hlt : ∀ e ∈ es, e < M)
    (hl : 2*(3^(2*famr es+8))^13 + 2*M + 1 ≤ l)
    (hk : (3^(2*famr es+8))^13 + 3*l + 1 ≤ k) :
    (∀ j, L (famN es l k) j = 3*k + star (fama es l) + 2 + (if j < 1 then famr es else 0)) ∧
    C (famN es l k) = L (famN es l k) 1 + famr es ∧
    star (famN es l k) = L (famN es l k) 1 ∧
    star (famN es l k) < C (famN es l k) ∧
    K (famN es l k) = 1 ∧ Delta (famN es l k) = famr es ∧
    star (fama es l) = 3*l + famr es + 2 := by
  have hM13 : M < l := by have := Nat.pow_pos (n := 13) (pp (2*famr es+8)); omega
  obtain ⟨hsc, hcu, hcl, h3b, hsb, hau, ha1, hb0, hla, hlb⟩ := fam_info hes hM hlt hM13
  have e1 : s (famc es) + (famr es + 2) + 4 = 2*famr es + 8 := by omega
  have hq := seed_explicit (famc es) (famr es + 2) hcu l (by rw [e1]; omega)
  change Gap (fama es l) (famr es + 2) ∧ ∀ j, L (fama es l) j = 3*l + s (famc es) at hq
  have h0 := hq.2 0
  rw [Lzero] at h0
  have ht := hq.2 (K (fama es l))
  rw [attains] at ht
  have hst : C (fama es l) = star (fama es l) := by omega
  have e2 : 2*famr es + 4 + 4 = 2*famr es + 8 := by omega
  have hP := single_prices_explicit (h := 1) (k := k) (2*famr es + 4) (by decide) ha1 hau hb0
    (by rw [Nat.pow_one]; exact h3b) hsb hq.1 hst (by omega) (by rw [e2, hla, hlb]; omega)
  change ∀ j, L (famN es l k) j = _ at hP
  have hr : 0 < famr es := by unfold famr; omega
  have hp0 := hP 0
  have hp1 := hP 1
  rw [Lzero, ite_eq_left (by decide)] at hp0
  rw [ite_eq_right (by decide)] at hp1
  have hsl := star_le (famN es l k) 1
  have hK := hP (K (famN es l k))
  rw [attains] at hK
  have hs1 : star (famN es l k) = L (famN es l k) 1 := by split at hK <;> omega
  have hK1 : K (famN es l k) ≤ 1 := first hs1.symm
  have hK0 : K (famN es l k) ≠ 0 := by
    intro h0
    have := attains (famN es l k)
    rw [h0, Lzero] at this
    omega
  refine ⟨hP, by omega, hs1, by omega, by omega, ?_, by omega⟩
  unfold Delta
  omega

/-- The hypotheses are satisfiable, e.g. exponents `[3,5,8]` (`r = 4`) with `M = 9`. -/
example : Asc 3 [3,5,8] ∧ ∀ e ∈ [3,5,8], e < 9 := ⟨by simp [Asc], by decide⟩

end IntegerComplexity.Atlas
