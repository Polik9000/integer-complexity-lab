import ICLCert.Sound
import ICLCert.KPilot.Core

/-!
# EXP-0006 pilot: soundness of the order-free table checker

Main theorem (`kcert_sound`): for **all** trees `G P` and all `N B`,

  `P.allB (primeChk P) = true → G.allB (claimChk G P) = true → finalOK G N B = true → LowerBound N B`.

The proofs are strong inductions on the *value* (`p` for primes, `m` for claims). They need no
order of records and no checker state: `primeChk P p …` looks up primes only below `p`, and
`claimChk G P m …` looks up claims only below `m` (`lbK G m`). Reused unchanged: `theoremC`,
`sumsFrom_sound`, `lowerBound_of_cube`, `selfFrom_sound`, `mem_divisorsOf`, `tdPrime_sound`,
`stripAll_sound`, `powMod_eq`, Mathlib's `lucas_primality`.
-/

namespace ICLCert.K
open IntegerComplexity ICLCert

namespace KTree

/-- `(k, a, b)` is an entry of the tree. -/
def Mem : KTree → Nat → Nat → Nat → Prop
  | leaf, _, _, _ => False
  | node k a b l r, k', a', b' => (k = k' ∧ a = a' ∧ b = b') ∨ Mem l k' a' b' ∨ Mem r k' a' b'
  | split _ l r, k', a', b' => Mem l k' a' b' ∨ Mem r k' a' b'

theorem find?_mem : ∀ (t : KTree) (key a b : Nat), t.find? key = some (a, b) → t.Mem key a b
  | leaf, _, _, _, h => by simp [find?] at h
  | node k a' b' l r, key, a, b, h => by
    simp only [find?] at h
    split at h
    · exact Or.inr (Or.inl (find?_mem l key a b h))
    · split at h
      · next hb =>
        simp only [Option.some.injEq, Prod.mk.injEq] at h
        obtain ⟨rfl, rfl⟩ := h
        exact Or.inl ⟨(Nat.eq_of_beq_eq_true hb).symm, rfl, rfl⟩
      · exact Or.inr (Or.inr (find?_mem r key a b h))
  | split p l r, key, a, b, h => by
    simp only [find?] at h
    split at h
    · exact Or.inl (find?_mem l key a b h)
    · exact Or.inr (find?_mem r key a b h)

theorem mem_toL : ∀ (t : KTree) (acc : List (Nat × Nat × Nat)) (e : Nat × Nat × Nat),
    e ∈ t.toL acc ↔ (t.Mem e.1 e.2.1 e.2.2 ∨ e ∈ acc)
  | leaf, acc, e => by simp [toL, Mem]
  | node k a b l r, acc, ⟨k', a', b'⟩ => by
    simp only [toL, mem_toL l, mem_toL r, List.mem_cons, Mem, Prod.mk.injEq]
    constructor
    · rintro (h | ⟨rfl, rfl, rfl⟩ | h | h)
      · exact Or.inl (Or.inr (Or.inl h))
      · exact Or.inl (Or.inl ⟨rfl, rfl, rfl⟩)
      · exact Or.inl (Or.inr (Or.inr h))
      · exact Or.inr h
    · rintro ((⟨rfl, rfl, rfl⟩ | h | h) | h)
      · exact Or.inr (Or.inl ⟨rfl, rfl, rfl⟩)
      · exact Or.inl h
      · exact Or.inr (Or.inr (Or.inl h))
      · exact Or.inr (Or.inr (Or.inr h))
  | split _ l r, acc, e => by
    simp only [toL, mem_toL l, mem_toL r, Mem]
    tauto

theorem allB_mem {f : Nat → Nat → Nat → Bool} (t : KTree) {k a b : Nat}
    (h : t.allB f = true) (hm : t.Mem k a b) : f k a b = true :=
  List.all_eq_true.mp h (k, a, b) ((mem_toL t [] _).mpr (Or.inl hm))

/-- Assembly lemma: the generated top-level proof is built from this. -/
theorem allB_split {f : Nat → Nat → Nat → Bool} {p : Nat} {l r : KTree}
    (hl : l.allB f = true) (hr : r.allB f = true) : (split p l r).allB f = true := by
  refine List.all_eq_true.mpr fun e he => ?_
  rcases (mem_toL _ [] e).mp he with (hm | hm) | hm
  · exact allB_mem l hl hm
  · exact allB_mem r hr hm
  · simp at hm

end KTree

/-- **Sub-chunking**: `l.all f` from its first `n` entries and the rest. The generator chains this
to check one table subtree in many small declarations (bounded kernel memory each). (A first version
dispatched slices with a `match` on the slice index; its elaboration hit `maxRecDepth`, EXP-0006.) -/
theorem all_of_take_drop {α : Type} (f : α → Bool) (n : Nat) (l : List α)
    (h1 : (l.take n).all f = true) (h2 : (l.drop n).all f = true) : l.all f = true := by
  rw [← List.take_append_drop n l, List.all_append, h1, h2]; rfl

/-! ## Primes: strong induction on `p` -/

def PValid (P : KTree) : Prop := ∀ p a b, P.Mem p a b → p.Prime

theorem primes_valid {P : KTree} (h : P.allB (primeChk P) = true) : PValid P := by
  intro p
  induction p using Nat.strong_induction_on with
  | _ p ih =>
  intro a b hm
  have hc := KTree.allB_mem P h hm
  unfold primeChk at hc
  split at hc
  · exact tdPrime_sound hc
  · next hbig =>
    simp only [Bool.and_eq_true, List.all_eq_true, beq_iff_eq, bne_iff_ne, ne_eq,
      Nat.blt_eq] at hc
    obtain ⟨⟨⟨⟨_, hq⟩, hstrip⟩, hpow⟩, hnot⟩ := hc
    have hp2 : 2 ≤ p := by simp only [smallBound] at hbig; omega
    have hqp : ∀ q ∈ unpack 64 b, q.Prime := fun q hq' => by
      obtain ⟨hlt, hin⟩ := hq q hq'
      simp only [inP, Option.isSome_iff_exists] at hin
      obtain ⟨⟨a', b'⟩, hf⟩ := hin
      exact ih q hlt a' b' (KTree.find?_mem P q a' b' hf)
    apply lucas_primality p (a : ZMod p)
    · rw [zmod_pow_eq_one_iff hp2, ← powMod_eq]; exact hpow
    · intro q hqprime hqdvd
      have hmem := stripAll_sound hqprime _ (p - 1) hqp hqdvd hstrip
      rw [Ne, zmod_pow_eq_one_iff hp2, ← powMod_eq]
      exact hnot q hmem

/-! ## Lower-bound function -/

theorem baseK_sound {G : KTree} {bound : Nat}
    (h : ∀ w, w < bound → ∀ j b, G.Mem w j b → LowerBound w (j + 1)) (v : Nat) :
    LowerBound v (baseK G bound v) := by
  unfold baseK
  split
  · next hb =>
    split
    · next j b' hf => exact h v (by simpa using hb) j b' (KTree.find?_mem G v j b' hf)
    · exact lowerBound_one v
  · exact lowerBound_one v

theorem startK_sound {v base : Nat} (h : LowerBound v base) :
    LowerBound v (startK (v ^ 3) base) := by
  unfold startK
  split
  · next hlt => exact LowerBound.max h (lowerBound_of_cube (by simpa using hlt))
  · exact h

theorem lbK_sound {G : KTree} {bound : Nat}
    (h : ∀ w, w < bound → ∀ j b, G.Mem w j b → LowerBound w (j + 1)) (v : Nat) :
    LowerBound v (lbK G bound v) :=
  selfFrom_sound v 16 _ (startK_sound (baseK_sound h v))

/-! ## Claims: strong induction on `m` -/

theorem prodsK_sound {lb : Nat → Nat} {m j : Nat} {f : List (Nat × Nat)}
    (hf : ∀ pe ∈ f, pe.1.Prime) (hm : fprod f = m) (h : prodsK lb m j f = true) :
    ∀ d, 2 ≤ d → d * d ≤ m → m % d = 0 → j < lb d + lb (m / d) := by
  intro d h2 hsq hmod
  have hmem : d ∈ divisorsOf f := mem_divisorsOf f hf d (hm ▸ Nat.dvd_of_mod_eq_zero hmod)
  unfold prodsK at h
  have := List.all_eq_true.mp h d hmem
  simp only [Bool.or_eq_true, Bool.not_eq_true', Bool.and_eq_false_iff, decide_eq_false_iff_not,
    decide_eq_true_eq] at this
  rcases this with (h' | h') | h'
  · omega
  · omega
  · exact h'

def GValid (G : KTree) : Prop := ∀ m j b, G.Mem m j b → LowerBound m (j + 1)

theorem claims_valid {G P : KTree} (hP : PValid P) (h : G.allB (claimChk G P) = true) :
    GValid G := by
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
  intro j b hm
  have hc := KTree.allB_mem G h hm
  unfold claimChk at hc
  simp only [Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq, beq_iff_eq] at hc
  obtain ⟨⟨⟨⟨hm2, _⟩, hall⟩, hprod⟩, hrest⟩ := hc
  rcases hrest with hcube | ⟨hs, hpr⟩
  · exact lowerBound_of_cube hcube
  · have hlb : ∀ v, v < m → LowerBound v (lbK G m v) :=
      fun v _ => lbK_sound (fun w hw j' b' hm' => ih w hw j' b' hm') v
    have hfp : ∀ pe ∈ pairs (unpack 64 b), pe.1.Prime := fun pe hpe => by
      have := List.all_eq_true.mp hall pe hpe
      simp only [inP, Option.isSome_iff_exists] at this
      obtain ⟨⟨a', b'⟩, hf⟩ := this
      exact hP _ a' b' (KTree.find?_mem P _ a' b' hf)
    apply theoremC (lbK G m) m j hm2 hlb
    · exact fun x hx => sumsFrom_sound (lbK G m) m j m 1 hs x hx
    · exact prodsK_sound hfp hprod hpr

/-! ## Final theorem -/

theorem final_sound {G : KTree} {N B : Nat} (hG : GValid G) (h : finalOK G N B = true) :
    LowerBound N B :=
  LowerBound.mono (lbK_sound (fun w _ j b hm => hG w j b hm) N) (of_decide_eq_true h)

/-- **Soundness of the order-free table certificate**, for all trees `G P` and all `N B`. -/
theorem kcert_sound {G P : KTree} {N B : Nat} (hP : P.allB (primeChk P) = true)
    (hG : G.allB (claimChk G P) = true) (hf : finalOK G N B = true) : LowerBound N B :=
  final_sound (claims_valid (primes_valid hP) hG) hf

end ICLCert.K
