import ICLCert.Sound
import ICLCert.Data.K20

/-!
Proof-auditor experiment (EXP-0006): an ORDER-FREE, STATE-FREE soundness argument.

A certificate is a pair of payload tries (claims with factorisations, primes with Pratt data).
Each entry is checked *against the final, global tables* (no streaming state).
Well-foundedness comes from the values (every lookup made by `claimOK` is at a key `< m`;
Pratt lookups are restricted to `q < p` by one extra check), not from the record order.
-/

namespace ICLCert
open IntegerComplexity

inductive PTrie (α : Type) where
  | leaf : PTrie α
  | node (e : Option (Nat × α)) (l r : PTrie α) : PTrie α

namespace PTrie
variable {α : Type}

def proj (g : α → Nat) : PTrie α → Trie
  | leaf => .leaf
  | node e l r => .node (e.map fun ka => (ka.1, g ka.2)) (proj g l) (proj g r)

def Mem : PTrie α → Nat → α → Prop
  | leaf, _, _ => False
  | node e l r, k, a => e = some (k, a) ∨ Mem l k a ∨ Mem r k a

def entryOK (q : Nat → α → Bool) : Option (Nat × α) → Bool
  | some (k, a) => q k a
  | none => true

def allOK (q : Nat → α → Bool) : PTrie α → Bool
  | leaf => true
  | node e l r => entryOK q e && allOK q l && allOK q r

theorem allOK_mem (q : Nat → α → Bool) :
    ∀ (t : PTrie α) k a, allOK q t = true → Mem t k a → q k a = true
  | leaf, _, _, _, hm => hm.elim
  | node e l r, k, a, h, hm => by
    simp only [allOK, Bool.and_eq_true] at h
    rcases hm with he | hl | hr
    · subst he; exact h.1.1
    · exact allOK_mem q l k a h.1.2 hl
    · exact allOK_mem q r k a h.2 hr

/-- Composition of pieces: a node is OK iff its entry and both subtrees are OK. -/
theorem allOK_node (q : Nat → α → Bool) (e : Option (Nat × α)) (l r : PTrie α)
    (he : entryOK q e = true) (hl : allOK q l = true) (hr : allOK q r = true) :
    allOK q (node e l r) = true := by
  simp [allOK, he, hl, hr]

theorem find?_proj (g : α → Nat) :
    ∀ (t : PTrie α) key rem v, (proj g t).find? key rem = some v → ∃ a, Mem t key a ∧ g a = v
  | leaf, _, _, _, h => by simp [proj, Trie.find?] at h
  | node e l r, key, rem, v, h => by
    simp only [proj, Trie.find?] at h
    split at h
    · rcases e with _ | ⟨k, a⟩
      · simp at h
      · simp only [Option.map] at h
        split at h
        · next hk => subst hk; cases h; exact ⟨a, Or.inl rfl, rfl⟩
        · simp at h
    · split at h
      · obtain ⟨a, hm, hg⟩ := find?_proj g l key _ v h; exact ⟨a, Or.inr (Or.inl hm), hg⟩
      · obtain ⟨a, hm, hg⟩ := find?_proj g r key _ v h; exact ⟨a, Or.inr (Or.inr hm), hg⟩

end PTrie

/-! ## Local ("below m") versions of the existing lemmas -/

theorem lb_sound_of {claims : Trie} {v : Nat}
    (h : ∀ j, claims.find? v v = some j → LowerBound v (j + 1)) : LowerBound v (lb claims v) := by
  unfold lb
  apply selfFrom_sound
  apply LowerBound.max (lowerBound_one v)
  split
  · next j hj => exact h j hj
  · exact fun _ _ => Nat.zero_le _

theorem primeK_sound_of {primes : Trie} {q : Nat}
    (hq : ∀ v, primes.find? q q = some v → q.Prime) (h : primeK primes q = true) : q.Prime := by
  simp only [primeK, Bool.or_eq_true, Option.isSome_iff_exists, Bool.and_eq_true,
    decide_eq_true_eq] at h
  rcases h with ⟨v, hv⟩ | ⟨_, ht⟩
  · exact hq v hv
  · exact tdPrime_sound ht

theorem prattOK_sound_of {primes : Trie} {p a : Nat} {qs : List Nat}
    (hk : ∀ q ∈ qs, primeK primes q = true → q.Prime)
    (h : prattOK primes p a qs = true) : p.Prime := by
  unfold prattOK at h
  split at h
  · exact tdPrime_sound h
  · next hbig =>
    simp only [Bool.and_eq_true, List.all_eq_true, beq_iff_eq, bne_iff_ne, ne_eq] at h
    obtain ⟨⟨⟨⟨_, hq⟩, hstrip⟩, hpow⟩, hnot⟩ := h
    have hp2 : 2 ≤ p := by simp only [smallBound] at hbig; omega
    have hqp : ∀ q ∈ qs, q.Prime := fun q hq' => hk q hq' (hq q hq')
    apply lucas_primality p (a : ZMod p)
    · rw [zmod_pow_eq_one_iff hp2, ← powMod_eq]; exact hpow
    · intro q hqprime hqdvd
      have hmem := stripAll_sound hqprime qs (p - 1) hqp hqdvd hstrip
      rw [Ne, zmod_pow_eq_one_iff hp2, ← powMod_eq]
      exact hnot q hmem

theorem claimOK_sound_below {claims primes : Trie} (hp : primes.Valid PrimeP) {m j : Nat}
    {f : List (Nat × Nat)}
    (hc : ∀ v, v < m → ∀ j', claims.find? v v = some j' → LowerBound v (j' + 1))
    (h : claimOK claims primes m j f = true) : LowerBound m (j + 1) := by
  unfold claimOK at h
  simp only [Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq, beq_iff_eq] at h
  obtain ⟨⟨⟨⟨hm, _⟩, hall⟩, hprod⟩, hrest⟩ := h
  rcases hrest with hcube | ⟨hs, hpr⟩
  · exact lowerBound_of_cube hcube
  · apply theoremC (lb claims) m j hm (fun v hv => lb_sound_of (hc v hv))
    · rw [sumsLoop_eq] at hs
      exact fun x hx => sumsFrom_sound (lb claims) m j m 1 hs x hx
    · exact prodsOK_sound (fprod_mem_prime hp hall) hprod hpr

/-! ## Global obligations -/

abbrev CTrie := PTrie (Nat × List (Nat × Nat))   -- key m ↦ (j, factorisation of m)
abbrev PrTrie := PTrie (Nat × List Nat)          -- key p ↦ (a, qs)

def CTrie.tbl (t : CTrie) : Trie := t.proj (·.1)
def PrTrie.tbl (t : PrTrie) : Trie := t.proj (fun _ => 0)

/-- Pratt rule with the one extra (cheap) check `q < p` that makes value-induction work. -/
def prattOK' (primes : Trie) (p a : Nat) (qs : List Nat) : Bool :=
  qs.all (fun q => decide (q < p)) && prattOK primes p a qs

def primeQ (FP : PrTrie) : Nat → Nat × List Nat → Bool := fun p d => prattOK' FP.tbl p d.1 d.2
def claimQ (FT : CTrie) (FP : PrTrie) : Nat → Nat × List (Nat × Nat) → Bool :=
  fun m d => claimOK FT.tbl FP.tbl m d.1 d.2

theorem primes_sound (FP : PrTrie) (hP : FP.allOK (primeQ FP) = true) : FP.tbl.Valid PrimeP := by
  have key : ∀ p, ∀ d, FP.Mem p d → p.Prime := by
    intro p
    induction p using Nat.strong_induction_on with
    | _ p ih =>
      intro d hm
      have h := PTrie.allOK_mem _ FP p d hP hm
      simp only [primeQ, prattOK', Bool.and_eq_true, List.all_eq_true, decide_eq_true_eq] at h
      obtain ⟨hlt, hok⟩ := h
      refine prattOK_sound_of (fun q hq hk => primeK_sound_of (fun v hv => ?_) hk) hok
      obtain ⟨d', hm', _⟩ := PTrie.find?_proj _ FP q q v hv
      exact ih q (hlt q hq) d' hm'
  -- every stored entry of the projection is a stored entry of FP
  have gen : ∀ (t : PrTrie), (∀ k d, t.Mem k d → FP.Mem k d) → (t.proj fun _ => 0).Valid PrimeP := by
    intro t
    induction t with
    | leaf => intro _; trivial
    | node e l r ihl ihr =>
      intro hsub
      refine ⟨?_, ihl (fun k d h => hsub k d (Or.inr (Or.inl h))),
        ihr (fun k d h => hsub k d (Or.inr (Or.inr h)))⟩
      intro k v hv
      rcases e with _ | ⟨k', d⟩
      · simp at hv
      · simp only [Option.map, Option.some.injEq, Prod.mk.injEq] at hv
        obtain ⟨hk, _⟩ := hv
        subst hk
        exact key _ d (hsub _ d (Or.inl rfl))
  exact gen FP (fun _ _ h => h)

theorem claims_sound (FT : CTrie) (FP : PrTrie) (hP : FP.allOK (primeQ FP) = true)
    (hT : FT.allOK (claimQ FT FP) = true) : ∀ m d, FT.Mem m d → LowerBound m (d.1 + 1) := by
  have hpv := primes_sound FP hP
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro d hm
    have h := PTrie.allOK_mem _ FT m d hT hm
    refine claimOK_sound_below hpv (fun v hv j' hf => ?_) h
    obtain ⟨d', hm', hg⟩ := PTrie.find?_proj _ FT v v j' hf
    have := ih v hv d' hm'
    rw [← hg]; exact this

/-- **Composition theorem.** Target `N` and bound `B` are parameters; at use site they are
the literals of the statement. -/
theorem lowerBound_of_global (FT : CTrie) (FP : PrTrie) {N B : Nat}
    (hP : FP.allOK (primeQ FP) = true) (hT : FT.allOK (claimQ FT FP) = true)
    (hN : decide (B ≤ lb FT.tbl N) = true) : LowerBound N B := by
  refine LowerBound.mono (lb_sound_of (fun j hj => ?_)) (of_decide_eq_true hN)
  obtain ⟨d, hm, hg⟩ := PTrie.find?_proj _ FT N N j hj
  have := claims_sound FT FP hP hT N d hm
  rw [← hg]; exact this

/-! ## Tiny end-to-end test on the real k=20 certificate, split into separately checked pieces -/

def PTrie.ins {α} (comb : α → α → α) : Nat → PTrie α → Nat → α → Nat → PTrie α
  | 0, t, _, _, _ => t
  | f + 1, .leaf, key, v, rem =>
    if rem ≤ 1 then .node (some (key, v)) .leaf .leaf
    else if rem % 2 = 0 then .node none (ins comb f .leaf key v (rem / 2)) .leaf
    else .node none .leaf (ins comb f .leaf key v (rem / 2))
  | f + 1, .node e l r, key, v, rem =>
    if rem ≤ 1 then
      match e with
      | some (k, v') => if k = key then .node (some (key, comb v' v)) l r else .node (some (key, v)) l r
      | none => .node (some (key, v)) l r
    else if rem % 2 = 0 then .node e (ins comb f l key v (rem / 2)) r
    else .node e l (ins comb f r key v (rem / 2))

-- Untrusted builders (soundness does not depend on them).
def buildC : List Rec → CTrie → CTrie
  | [], t => t
  | .claim m j f :: rs, t => buildC rs (t.ins (fun a b => if a.1 ≤ b.1 then b else a) 256 m (j, f) m)
  | _ :: rs, t => buildC rs t
def buildP : List Rec → PrTrie → PrTrie
  | [], t => t
  | .prime p a qs :: rs, t => buildP rs (t.ins (fun _ b => b) 256 p (a, qs) p)
  | _ :: rs, t => buildP rs t

def recs20 : List Rec := ICLCert.Data.K20.chunks.flatten
def FT20 : CTrie := buildC recs20 .leaf
def FP20 : PrTrie := buildP recs20 .leaf

def PTrie.sub {α} : PTrie α → Bool → PTrie α
  | .leaf, _ => .leaf
  | .node _ l r, b => if b then r else l
def PTrie.root {α} : PTrie α → Option (Nat × α)
  | .leaf => none
  | .node e _ _ => e

theorem PTrie.allOK_split {α} (q : Nat → α → Bool) (t : PTrie α) :
    t.allOK q = (PTrie.entryOK q t.root && (t.sub false).allOK q && (t.sub true).allOK q) := by
  cases t <;> simp [PTrie.allOK, PTrie.root, PTrie.sub, PTrie.entryOK]

-- Three independently kernel-checked pieces for the claims, one for primes, one final check.
set_option maxRecDepth 100000
set_option profiler true
theorem pieceE : PTrie.entryOK (claimQ FT20 FP20) FT20.root = true := by decide +kernel
theorem pieceL : (FT20.sub false).allOK (claimQ FT20 FP20) = true := by decide +kernel
theorem pieceR : (FT20.sub true).allOK (claimQ FT20 FP20) = true := by decide +kernel
theorem pieceP : FP20.allOK (primeQ FP20) = true := by decide +kernel
theorem pieceN : decide (42 ≤ lb FT20.tbl (2^20 - 1)) = true := by decide +kernel
set_option profiler false

theorem k20_lb_global : LowerBound (2^20 - 1) 42 :=
  lowerBound_of_global FT20 FP20 pieceP
    (by rw [PTrie.allOK_split, pieceE, pieceL, pieceR]; rfl) pieceN

#print axioms k20_lb_global
#print axioms lowerBound_of_global
#eval (FT20.allOK (claimQ FT20 FP20), FP20.allOK (primeQ FP20), lb FT20.tbl (2^20-1))

end ICLCert
