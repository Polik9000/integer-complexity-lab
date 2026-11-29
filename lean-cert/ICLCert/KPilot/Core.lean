import ICLCertCore
import IntegerComplexity.PoC.Checker

/-!
# EXP-0006 pilot: an order-free, table-based checker for kernel-only proofs (definitions only)

**Architecture D ("global table + induction on the value").** Instead of a stream of records whose
order carries the soundness argument, the certificate is two *fixed tables*:

* `G` — claims: entries `(m, j, fac)` meaning `‖m‖ > j`, with `fac` the packed prime factorization of `m`;
* `P` — primes: entries `(p, a, qs)`, a Pratt/Lucas record (or `p < 2^16`, checked by trial division).

Every entry is checked *against the whole table*, but every lookup made while checking the entry for
`m` (resp. `p`) is guarded to keys `< m` (resp. `< p`). Soundness is then a strong induction on the
value (`ICLCert.KPilot.Sound`), so **no record order, no checker state and no checkpoint** is
involved. The check of each table entry is independent of every other check, so the tables can be
cut into arbitrarily many subtrees, each checked in its own declaration (and module), in any order
and in parallel.

The tree is a BST built by an untrusted generator. Every node stores its own key, so a malformed
tree can only make lookups fail. `split` nodes carry no entry; they only route lookups and let the
generator cut the tree into separately named subtrees.

All functions are structurally recursive with explicit fuel, so the kernel can evaluate them.
Insufficient fuel only makes a check fail or a lower bound weaker.
-/

namespace ICLCert.K

inductive KTree where
  | leaf : KTree
  | node (k a b : Nat) (l r : KTree) : KTree
  | split (pivot : Nat) (l r : KTree) : KTree

namespace KTree

/-- BST lookup by comparisons (depth ≈ log₂ of the number of entries, not the key's bit length). -/
def find? : KTree → Nat → Option (Nat × Nat)
  | leaf, _ => none
  | node k a b l r, key =>
    match Nat.blt key k with
    | true => find? l key
    | false =>
      match Nat.beq key k with
      | true => some (a, b)
      | false => find? r key
  | split p l r, key =>
    match Nat.blt key p with
    | true => find? l key
    | false => find? r key

/-- In-order list of the entries, prepended to `acc`. -/
def toL : KTree → List (Nat × Nat × Nat) → List (Nat × Nat × Nat)
  | leaf, acc => acc
  | node k a b l r, acc => toL l ((k, a, b) :: toL r acc)
  | split _ l r, acc => toL l (toL r acc)

/-- Every entry satisfies `f`. Written as `List.all` over `toL` because EXP-0006 measured the
direct structural recursion over the tree (`f k a b && allB l && allB r`) to be ~7x slower in the
kernel for the same work. -/
def allB (f : Nat → Nat → Nat → Bool) (t : KTree) : Bool :=
  (toL t []).all fun e => f e.1 e.2.1 e.2.2

/-- Number of entries (for statistics only). -/
def size : KTree → Nat
  | leaf => 0
  | node _ _ _ l r => size l + size r + 1
  | split _ l r => size l + size r

end KTree

/-- Little-endian base-2^64 digits of `n` (at most `fuel` of them). -/
def unpack : Nat → Nat → List Nat
  | 0, _ => []
  | f + 1, n =>
    match Nat.beq n 0 with
    | true => []
    | false => Nat.land n 18446744073709551615 :: unpack f (Nat.shiftRight n 64)

/-- `q` is in the prime table. -/
def inP (P : KTree) (q : Nat) : Bool := (P.find? q).isSome

/-- Lower bound for `‖v‖` using only table entries with key `< bound`:
`max(proven(v) + 1, λ(v))` where the Selfridge search starts from a `log2`-based guess that is
itself checked (`3^r0 < v^3`), so it needs only a few steps. -/
def baseK (G : KTree) (bound v : Nat) : Nat :=
  match Nat.blt v bound with
  | true => (match G.find? v with | some (j, _) => j + 1 | none => 1)
  | false => 1

/-- Untrusted guess: binary search for the largest `r < hi` with `3^r < c` (uses only `pow` and `blt`,
which the kernel evaluates with GMP; `Nat.log2` is *not* kernel-accelerated, EXP-0006). -/
def guessK (c : Nat) : Nat → Nat → Nat → Nat
  | 0, lo, _ => lo
  | f + 1, lo, hi =>
    match Nat.ble hi (lo + 1) with
    | true => lo
    | false =>
      match Nat.blt (3 ^ ((lo + hi) / 2)) c with
      | true => guessK c f ((lo + hi) / 2) hi
      | false => guessK c f lo ((lo + hi) / 2)

/-- Jump to `λ(v)`: the guess `r0` is used only after checking `3^r0 < c` (Selfridge). -/
def startK (c base : Nat) : Nat :=
  match Nat.blt (3 ^ guessK c 9 0 512) c with
  | true => max base (guessK c 9 0 512 + 1)
  | false => base

def lbK (G : KTree) (bound v : Nat) : Nat :=
  selfFrom (v ^ 3) 16 (startK (v ^ 3) (baseK G bound v))

/-- Product rule over all divisors generated from the factorization. -/
def prodsK (lb : Nat → Nat) (m j : Nat) (f : List (Nat × Nat)) : Bool :=
  (divisorsOf f).all fun d =>
    !(decide (2 ≤ d) && decide (d * d ≤ m)) || decide (j < lb d + lb (m / d))

/-- Check one claim entry `(m, j, fac)` against the tables. Lookups only for keys `< m`. -/
def claimChk (G P : KTree) (m j fac : Nat) : Bool :=
  let f := pairs (unpack 64 fac)
  decide (2 ≤ m) && sortedLt (f.map (·.1)) && f.all (fun pe => inP P pe.1) && fprod f == m &&
    (decide (3 ^ j < m ^ 3) ||
      (IntegerComplexity.sumsFrom (lbK G m) m j m 1 && prodsK (lbK G m) m j f))

/-- Check one prime entry `(p, a, qs)`. Prime lookups only for `q < p`. -/
def primeChk (P : KTree) (p a qsp : Nat) : Bool :=
  if p < smallBound then tdPrime p
  else
    let qs := unpack 64 qsp
    sortedLt qs && qs.all (fun q => Nat.blt q p && inP P q) && stripAll (p - 1) qs == 1 &&
      powMod a (p - 1) p == 1 && qs.all (fun q => powMod a ((p - 1) / q) p != 1)

/-- The final comparison `B ≤ LB(N)` (all entries may be used). -/
def finalOK (G : KTree) (N B : Nat) : Bool := decide (B ≤ lbK G (N + 1) N)

end ICLCert.K
