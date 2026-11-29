# EXP-0006 — Proof auditor report (role: `proof-auditor`)

Scope: soundness only, not performance. Repository read-only; scratch Lean file
`SCRATCH/agentwork/proof-auditor/Global.lean` (compiled with `lake env lean`, read-only use).

## 0. Bottom line

1. The existing chain `checkCert_sound` is sound and its statement means what the project says. Checked
   line by line (below). Axioms of `checkCert_sound`: `propext, Classical.choice, Quot.sound`
   (MEASURED, `logs/build_axioms.log`).
2. **Record order is not mathematically essential.** Every lookup that `claimOK` makes is at a value
   `< m` (Theorem C only needs `lb` sound below `m`), so strong induction on the *value* replaces the
   streaming order. Primes need one extra cheap check (`q < p` for every `q` in the Pratt list) for the
   same argument. I wrote and compiled this order-free, state-free soundness theorem
   (`lowerBound_of_global`, §3) — PROVEN (Lean, see §5 for the measurement).
3. With it, the weakest per-piece obligation is: *"every entry in my sub-tree is accepted by the rule
   checker when the rule checker consults the final global tables"*. No checkpoint state, no ordering,
   no dependency edges; pieces are independent and can be checked in any order (or in parallel).
   Composition is a tiny structural lemma (`allOK_split`), and coverage is enforced by the
   definitional structure of the global trie, not by a separate check.
4. Every soundness risk of a split architecture reduces to two rules: **(R1)** compose pieces *inside
   Lean* by proof terms whose types mention the same constants (never by a script, hash list or Bool
   computed elsewhere); **(R2)** the final theorem statement is the literal
   `LowerBound (2 ^ 61 - 1) 127` and `#print axioms` of that theorem shows only the three standard axioms.
   Skipped/reordered chunks, fuel and duplicate keys are *not* soundness risks in any of the designs
   below (they can only cause failure) — PROVEN by the universally quantified lemmas.

## 1. Audit of the existing chain

### 1.1 Definitions (`IntegerComplexity/Basic.lean`)
- `Expr ::= one | add e e | mul e e`; `eval`, `ones` (ones counts leaves). Parentheses are the tree
  structure. This is exactly the A005245 expression class (1, +, *, parentheses; no other constants, no
  subtraction, no concatenation). PROVEN (by inspection).
- `LowerBound n k := ∀ e, e.eval = n → k ≤ e.ones`, i.e. `k ≤ ‖n‖` for `n ≥ 1` (vacuous for `n = 0`,
  irrelevant here). `UpperBound n k := ∃ e, e.eval = n ∧ e.ones ≤ k`. `HasComplexity := UB ∧ LB`, i.e.
  `‖n‖ = k`. Correct. `LowerBound (2^61-1) 127` means `‖N‖ ≥ 127`, i.e. `‖N‖ > 126`, which together
  with the UB 127 gives `‖N‖ = 127`. PROVEN (by inspection).
- Nat subtraction in `2 ^ 61 - 1` is harmless (`2^61 ≥ 1`).

### 1.2 Mathematical lemmas (`PoC/Selfridge.lean`, `PoC/Checker.lean`)
- `Expr.selfridge : e.eval ^ 3 ≤ 3 ^ e.ones` via `emax` (E(k)) — proven, no gaps; `lowerBound_of_cube`
  (`3^j < m^3 → LowerBound m (j+1)`), `ones_gt_of_prod_cube` (Fact S). PROVEN (Lean, kernel-checked).
- `theoremC lb m j (hm : 2 ≤ m) (hlb : ∀ v < m, LowerBound v (lb v)) hs hp : LowerBound m (j+1)`.
  Induction on `e`. `add`: the smaller summand `x` satisfies `1 ≤ x`, `2x ≤ m`; inside the cut-off use
  `hs`, outside Fact S. `mul`: a factor of value 1 is handled by the induction hypothesis (this is
  why `‖1‖ = 1` and no table are needed); otherwise the smaller factor `d` has `2 ≤ d`, `d*d ≤ m`,
  `m % d = 0`, use `hp`. **Important for §2: `hlb` is only required for `v < m`** — every value it is
  applied to (`x`, `m-x`, `d`, `m/d`) is `< m`. PROVEN.
- `sumsFrom_sound` (fuel-indexed; stops at the first `x` out of the cut-off; completeness of the
  remaining range by monotonicity of `x(m-x)` on `x ≤ m/2`, `mul_sub_mono`). PROVEN.

### 1.3 `ICLCert/Sound.lean`
- `Trie.Valid P t`: every stored entry `(k,v)` anywhere in `t` satisfies `P k v`. Note: it says
  nothing about the trie being well-formed (keys at the right path, no duplicates). It does not need to.
  `find?` compares the stored key with the queried key (`if k = key`), so `find?_sound` gives
  `P key v` for the *queried* key. A malformed trie can only make look-ups fail. PROVEN.
- `insert_valid`: needs `P key v` and `hcomb` (for duplicates). For claims `comb = max`, valid
  because `max v' v` is one of the two valid values; for primes `comb = fun _ v => v`. Fuel 0 returns
  the trie unchanged (still Valid). PROVEN.
- `ClaimP k j := LowerBound k (j+1)`; `PrimeP k _ := k.Prime` (Mathlib `Nat.Prime`).
- `lb_sound`: `lb = selfFrom (v^3) 256 (max 1 (stored+1 | 0))`; `max` of sound bounds,
  `lowerBound_one`, Selfridge search sound for any fuel. PROVEN.
- `prodsOK_sound` + `mem_divisorsOf`: if all `p` in the factorisation are prime and `fprod f = m`, every
  divisor of `m` is in `divisorsOf f`. Duplicated or unsorted primes would only enlarge the list
  (`sortedLt` is a hygiene check, not used by the proof). PROVEN.
- `tdPrime_sound` (trial division via `minFac`), `strip_dvd`, `stripAll_sound` (needs every `q ∈ qs`
  prime), `powModAux_eq` (any fuel), `prattOK_sound` via Mathlib `lucas_primality`. PROVEN.
- `claimOK_sound`: `2 ≤ m`, primes known, `fprod f = m`, then Selfridge or (sums ∧ products) → Theorem C.
  PROVEN.
- `step_valid`, `run_valid`, `runChunks_valid`, `checkCert_sound`. PROVEN.

**Invariant maintained by the streaming checker** (exactly):
`State.Valid st := (∀ (k,j) stored in st.claims, LowerBound k (j+1)) ∧ (∀ (k,_) stored in st.primes, k.Prime)`.
It holds for `State.init = ⟨leaf, leaf⟩` trivially, and `step` preserves it (`step_valid`). Nothing
else (no ordering, no sortedness, no uniqueness, no well-formedness of the trie) is part of the
invariant.

**Facts the final theorem relies on**: `theoremC`, `sumsFrom_sound`, `lowerBound_of_cube` /
`Expr.selfridge`, `lowerBound_one`, `mem_divisorsOf` (Mathlib `Nat.dvd_mul`, `Nat.dvd_prime_pow`),
`tdPrime_sound` (Mathlib `Nat.minFac`), `lucas_primality` (Mathlib), `powMod_eq` (Mathlib `Nat.ModEq`),
`stripAll_sound`, `Trie.find?_sound`, `Trie.insert_valid`, plus the kernel evaluation of the single
Bool `checkCert (2^61-1) 127 chunks = true` (today by `native_decide`, which is the only non-kernel
step). Parser, generator, data order, fuel values: not relied on. PROVEN (by reading the proof terms'
structure; axioms MEASURED in `logs/build_axioms.log`).

Minor remarks (no soundness impact):
- `checkCert_sound` is stated for arbitrary `N B`; `Native.lean` instantiates it with literals
  `(2 ^ 61 - 1) 127` in the statement of `lowerBound_native` — correct (R2 satisfied).
- The trust base of `decide +kernel` includes the kernel's built-in `Nat` literal arithmetic
  (GMP-accelerated `Nat.add/mul/div/mod/pow/...`). UNVERIFIED in source: the kernel C++ source is not
  shipped in the toolchain directory (MEASURED: no `src/kernel`). This is standard kernel TCB, not an
  extra axiom, and it is the same for all designs below.
- Independent re-checkers ship with the toolchain: `bin/leanchecker`, `bin/leanchecker-paranoid`,
  `bin/lean4lean`, `bin/nanoda_bin` (MEASURED: present in `bin/`; their behaviour UNVERIFIED). For a
  multi-module split proof, re-checking the final `.olean` environment with one of them guards against
  tampered/ stale `.olean` files — recommended.

## 2. Is the record order essential? No.

Order is an artifact of streaming. The mathematically essential order is the **value** order:
- Claims: in `claimOK`, `lb claims` is evaluated at `x, m−x` (sum loop, `1 ≤ x`, `2x ≤ m`) and `d, m/d`
  (`2 ≤ d`, `d*d ≤ m`). The *soundness* proof only uses `lb` at those values, all `< m` (theoremC's
  hypothesis is `∀ v < m`). Whatever `lb` returns at other values (e.g. inside the `||` for `d = 1`
  or `d = m`) is irrelevant: it never enters a hypothesis of Theorem C. So a claim can be checked
  against *any* table, including one containing claims "proved later" or even itself; strong
  induction on `m` makes this circularity-free.
- Primes: `prattOK` uses `primeK primes q` for every `q ∈ qs`, and `stripAll_sound` needs *all* of
  them prime. A `q ≥ p` in `qs` is allowed by the current rule (harmless in streaming order). For a
  value-ordered argument add `qs.all (· < p)` (I call it `prattOK'`); real certificates satisfy it
  since `q ∣ p − 1`. (Alternative: prove a `stripAll` variant that only needs primality of `q ≤ n`;
  the extra Bool check is simpler.) Factor primes in claims use the primes table, which is proven
  valid first and does not depend on claims — two-stage induction.
- Completeness: a certificate that passes the streaming checker also passes the global check, because
  every rule test `j < lb x + lb y` is monotone in the table and the final table dominates every
  intermediate one (max-combine). CONJECTURE in general (easy argument, not formalized);
  MEASURED on k=20: global check returns `true` (§5).

## 3. Proposed cleanest composable argument (order-free, state-free) — PROVEN in Lean

File: `SCRATCH/agentwork/proof-auditor/Global.lean` (imports `ICLCert.Sound`, adds ~150 lines).

Data: two *payload tries*, `FT : PTrie (Nat × List (Nat × Nat))` (key `m` ↦ `(j, factorisation)`)
and `FP : PTrie (Nat × List Nat)` (key `p` ↦ `(a, qs)`). Their projections `FT.tbl`, `FP.tbl` are the
existing `Trie`s used for look-ups, so `lb`, `claimOK`, `primeK` are reused **unchanged**.

Per-entry rules: `claimQ FT FP m (j,f) := claimOK FT.tbl FP.tbl m j f`,
`primeQ FP p (a,qs) := qs.all (· < p) && prattOK FP.tbl p a qs`.

Theorem (compiled):
```lean
theorem lowerBound_of_global (FT : CTrie) (FP : PrTrie) {N B : Nat}
    (hP : FP.allOK (primeQ FP) = true) (hT : FT.allOK (claimQ FT FP) = true)
    (hN : decide (B ≤ lb FT.tbl N) = true) : LowerBound N B
```
Proof: `primes_sound` (strong induction on `p`, via `find?_proj` : a look-up in the projection returns
a stored entry) gives `FP.tbl.Valid PrimeP`; `claims_sound` (strong induction on `m`, using new
`claimOK_sound_below`, which is `claimOK_sound` with `theoremC`'s `∀ v < m` hypothesis) gives every
stored claim; final step `lb_sound_of` + `hN`.

**Per-piece obligation** (the weakest that composes): for a sub-tree `s` of `FT`,
`s.allOK (claimQ FT FP) = true` — every entry of `s`, checked against the *global* `FT, FP`.
Composition: `allOK_split : t.allOK q = (entryOK q t.root && (t.sub false).allOK q && (t.sub true).allOK q)`,
applied recursively down to the piece level (2^d pieces at depth d), plus the analogous pieces for `FP`.
Coverage is automatic: `FT` is one constant; pieces are its sub-terms, and the composition proof
rewrites `FT.allOK` into exactly those pieces — a missing piece leaves an unprovable goal.

Even weaker (abstract form, for any design): let `S` be any set of pairs `(m,j)`; require
`∀ (m,j) ∈ S, ∃ evidence, Theorem C's premises hold with lb := lbFrom S restricted to v < m`.
Then all of `S` is true by strong induction on `m`. The pieces only need to *jointly* cover `S`.

Weaknesses of my proposal (honest):
- Each piece's kernel check must look up the global `FT`/`FP`. If `FT` is a *computed* term (as in my
  k=20 test, `buildC recs`), every piece re-computes it (kernel has no cross-declaration cache —
  UNVERIFIED, from memory). For k=61, `FT`, `FP` must be **literal** constructor terms in the
  environment (generated data), so look-up is a path walk. Whether the kernel's defeq/whnf on a huge
  literal constant stays cheap and within memory is a *performance* question for the other agents
  (CONJECTURE that it is O(depth) per look-up).
- The literal trie is ~3 M nodes with factorisations; elaborating such a term is itself costly
  (performance, not soundness).
- `prattOK'` changes the rule (extra check). Must be regenerated/accepted on real data; on k=20 it
  passes (MEASURED).
- Requires the new lemmas `claimOK_sound_below`, `prattOK_sound_of`, `find?_proj` (written, compiled).

## 4. Obligations and pitfalls for each split architecture

### A. Checkpoint declarations (`S_0 = State.init`, `S_1, …, S_n` literal states)
- Piece i: `h_i : run S_i c_i = some S_{i+1}` (or a Bool `stepCheck S_i c_i S_{i+1} = true` with a
  proved `beq → eq` lemma; `Trie` has no `DecidableEq` today). Weakest equivalent obligation:
  `S_i.Valid → S_{i+1}.Valid`; the run-equality is one way to prove it.
- Compose: `run_valid` chained; `(S_n).Valid`; then `lb_sound` + `decide (127 ≤ lb S_n.claims N)`.
- Risks: (i) **state not pinned**: a piece proving only `(run S_i c_i).isSome` and the next piece
  consuming a separately supplied literal `S_{i+1}` — UNSOUND; the statement must equate/derive
  `S_{i+1}`. (ii) `S_0` must be `State.init` (or proven Valid), never a data literal "believed empty".
  (iii) both tries (claims *and* primes) are state; checkpointing only claims and re-supplying primes as
  data is unsound unless primes are separately proven Valid. (iv) composition must be by Lean terms;
  then skipped/reordered chunks or a chunk checked against a different state simply fail to type-check.
  (v) skipping chunks is *not* unsound: any Valid chain whose final state proves the bound is a proof.

### B. Per-claim / per-batch theorems with dependency edges
- Piece: `thm_m : LowerBound m (j_m + 1)` proved by `theoremC` with `lb` built from a local list
  `L_m = [(v, k_v)]` and a hypothesis bundle `∀ p ∈ L_m, LowerBound p.1 p.2` assembled from earlier
  theorem constants. Lean's environment forbids forward references, so the DAG is enforced by the
  elaborator/kernel; no invariant beyond the statement types is needed.
- Risks: dependency on "a claim proved later" is impossible without `axiom`/`sorry`/`opaque` tricks —
  caught by `#print axioms` on the final theorem. Batch form: `Valid batch_i` (List of pairs) with
  hypotheses `Valid batch_k`, k < i — same as Checker.lean's `Valid`.
- Overhead: ~2.9 M declarations or ~32 M dependency references (performance).

### C. Global order-free tables (my proposal, §3)
- Risks: (i) look-ups must go to the *same* `FT`/`FP` constants that the composition theorem uses — the
  per-piece statements mention them, so type-checking enforces this. (ii) the `q < p` check (or an
  equivalent lemma) is mandatory; without it the value induction for primes has a gap (cyclic Pratt
  lists `p ↔ q`). (iii) every *stored* entry must be checked, including unreachable/duplicate ones
  (`allOK` traverses all nodes, so it is).

### Cross-cutting soundness checklist
| Risk | A | B | C | Mitigation |
|---|---|---|---|---|
| state not tied to verified one | real | n/a | n/a | piece statement must produce the next state |
| skipped chunk | completeness only | completeness only | completeness only (goal unprovable) | — |
| reordered chunk | type error | impossible | irrelevant | compose in Lean |
| chunk vs. different state | type error | n/a | type error | statements name the constants |
| dependency on later claim | impossible | impossible | allowed, sound by value induction | `q<p` for primes |
| duplicated keys | sound (max) | sound | sound (each entry checked) | — |
| fuel | fails only | fails only | fails only | lemmas ∀ fuel |
| target/bound from data | real | real | real | statement literally `LowerBound (2 ^ 61 - 1) 127` |
| meta-level composition (script/hash) | real | real | real | never; compose by proof terms |
| `native_decide`, `sorry`, custom axiom, `opaque` | real | real | real | `#print axioms` final theorem; re-check with `leanchecker`/`lean4lean` |
| `implemented_by`/`extern` | irrelevant to kernel (kernel reduces the logical body) | | | UNVERIFIED from memory; avoid anyway |

## 5. Measurements
Command: `flock SCRATCH/lean.lock python3 SCRATCH/runlimited.py 600 6000 -- lake env lean SCRATCH/agentwork/proof-auditor/Global.lean`
(cwd `lean-cert`, Lean 4.35.0).

- `MEASURE status=ok rc=0 wall=16.1s cpu=16.4s peak_tree_rss=4208MB` (final version; a first version
  with one typo failed in 3.0 s / 3.1 GB and its `#eval` already printed `(true, true, 42)`).
- `#eval (FT20.allOK (claimQ FT20 FP20), FP20.allOK (primeQ FP20), lb FT20.tbl (2^20-1))` = `(true, true, 42)`:
  the real k=20 certificate passes the order-free global check including the new `q < p` test. MEASURED.
- Five separately kernel-checked pieces (`decide +kernel`): `pieceE` (root entry), `pieceL`, `pieceR`
  (left/right claim sub-trees), `pieceP` (primes), `pieceN` (final `42 ≤ lb`). Profiler "type checking
  took": 289 ms, 7.85 s, 12.9 s, 13.1 s, 13.4 s (per-declaration, apparently overlapping in wall time:
  sum ≈ 47 s vs. 16.1 s wall — Lean checks declarations in parallel; UNVERIFIED mechanism). MEASURED.
- Composition `k20_lb_global : LowerBound (2^20 - 1) 42 := lowerBound_of_global FT20 FP20 pieceP
  (by rw [PTrie.allOK_split, pieceE, pieceL, pieceR]; rfl) pieceN`.
  `#print axioms k20_lb_global` = `[propext, Classical.choice, Quot.sound]`;
  `#print axioms lowerBound_of_global` = same. MEASURED. So the order-free argument and piecewise
  composition are PROVEN (Lean, kernel only) for general `FT, FP, N, B`, and exercised end-to-end on k=20.
- Performance caveat confirmed: each piece took about as long as the whole single-declaration k=20 run
  (13.6 s), because `FT20`/`FP20` are *computed* (`buildC recs20`) and every piece re-builds them in the
  kernel. For k=61 the tables must be literal data constants (or a proven equality to a literal),
  otherwise splitting gains nothing. MEASURED (k=20) / CONJECTURE (k=61 extrapolation).
- CPU used by me: ~20 s total.

## 6. Recommendation to the coordinator
Adopt the *value-induction* formulation (C) as the soundness spine regardless of which data layout wins
on performance: it makes pieces independent, removes all checkpoint-state risks, and its composition
lemma is already compiled. If A is chosen for performance reasons instead, enforce R1/R2 and pin every
`S_{i+1}` in the piece statement. In all cases: final statement literal, `#print axioms` on it, and an
independent re-check of the final environment (`leanchecker`/`lean4lean`).

## Round 2

Scope: line-by-line audit of `lean-cert/ICLCert/KPilot/{Core,Sound,Load}.lean`, `Gen/K40/{Data,Assembly,M_0000,M_0007}.lean`,
`K{20,40}.lean`, compared with my `Global.lean` and with `lean-specialist.md` §2.D. Experiment: `SCRATCH/agentwork/proof-auditor/Neg2.lean`
(`MEASURE status=ok rc=1 wall=1.9s cpu=1.7s peak_tree_pss=2331MB`; the rc=1 comes from the deliberate negative test `bad3`).

### R2.1 Verdict on the pilot
The soundness chain `kcert_sound` is **sound** (PROVEN: compiled in the repository build, and I re-read every line). It is the
same argument as my `lowerBound_of_global`, made slightly *stronger*. The points:

1. **Lookups are guarded as claimed.**
   - `baseK G bound v` (Core.lean:86-89) uses the table only if `Nat.blt v bound`. In `claimChk` the bound is `m`
     (Core.lean:122, `lbK G m`). So even a lookup at `v ≥ m` returns 1. This guard is *explicit in the code*: unlike my
     Global.lean, it does not rely only on theoremC applying `lb` below `m`. `lbK_sound` (Sound.lean:139) needs the claim
     invariant only for `w < bound`, and `claims_valid` (Sound.lean:174-175) feeds it the strong-induction hypothesis. PROVEN.
   - In `primeChk` (Core.lean:129) every q must pass `Nat.blt q p && inP P q`. PROVEN to suffice (`primes_valid`, Sound.lean:107-111).
   - The factor-prime lookup `inP P pe.1` in `claimChk` (Core.lean:120) is unguarded. That is correct: `P` is validated
     completely first (`PValid`), and `P` does not depend on `G`.
   - `find?` (Core.lean:38-50) returns an entry only after `Nat.beq key k`, so `find?_mem` (Sound.lean:29) yields `Mem` for the
     *queried* key. Wrong pivots or a non-BST order can only make lookups miss. PROVEN.
2. **`allB` is complete over all entries.** `mem_toL` (Sound.lean:47-65) is an *iff* proved for all three constructors
   (`leaf`, `node`, `split`), and `toL (split _ l r)` visits both children. `allB_mem` therefore covers every `Mem` entry,
   including duplicates and keys that `find?` cannot reach. PROVEN.
3. **`finalOK` with bound `N+1` is sound.** `final_sound` (Sound.lean:187-189) applies `lbK_sound` with the *unrestricted*
   `GValid`, so any bound is sound. `N+1` only makes the entry for `N` itself usable. PROVEN.
4. **Fuel and packing only cause failure.** `unpack 64`, `pairs`, `guessK 9`, `selfFrom 16` and `sumsFrom … m` (fuel m):
   - a truncated factorisation must still satisfy `fprod f == m`;
   - a truncated q list must still give `stripAll … == 1`;
   - the guess is used only after `3^r0 < c` is checked (`startK_sound`).
   PROVEN.
5. **The loader (Load.lean) is untrusted.** `addDecl (.defnDecl … safety := .safe)` is checked by the kernel, and
   `partial def build` is meta code that only decides which tree a constant denotes. The `split` constants in `Data.lean`
   are `noncomputable def`. This affects only the compiler; the kernel still unfolds them (UNVERIFIED from memory, but
   consistent with the build: `decide +kernel` on them succeeds). Reproducibility caveat: paths are relative
   (`"data/kp/K40/G_0000.txt"`), so the build depends on the working directory. This is not a soundness issue.
6. **The statements are right.** `K40.lean` states literally `LowerBound (2 ^ 40 - 1) 82`. `G` and `P`
   are inferred from the types of `G_all` and `P_all`; `N` and `B` come from the statement. Rule R2 is satisfied.

### R2.2 Assembly and slicing — a correction to my round-1 claim (and to the lean specialist's)
In round 1 I wrote that "a missing piece leaves an unprovable goal". The lean specialist wrote that "a missing batch makes
`claimRange_append` fail to typecheck". **Both statements are false as written.** MEASURED in `Neg2.lean`:
- `bad2 : (split 4 A Bt).allB f = true := allB_split (p := 4) hA hA` (subtree `Bt` never proved by its own piece) is
  **accepted**, with axioms `[propext, Classical.choice, Quot.sound]`.
- `badL : L.all g = true := all_of_take_drop _ 2 _ s0 s2` (middle slice `s1` skipped) is **accepted**.
- A wrong pivot (`p := 7` for a tree built with pivot 4) is accepted, because `toL` ignores the pivot.
- `bad3`, where the skipped subtree contains a *false* entry, is **rejected** ("Application type mismatch").

The mechanism: the defeq check (elaborator, then kernel) may *evaluate* both sides to `true`. The omitted part is then
checked inside the assembly declaration itself.
- **Soundness is not affected.** The kernel still checked every entry, so the theorem is true (PROVEN by the kernel's acceptance).
- **Coverage accounting is affected.** "Every subtree was proved by its own piece" is *not* guaranteed by type checking.
- **Cost accounting is affected.** A buggy generator could silently push a whole chunk's work into an assembly
  declaration. At k=61 that could blow the memory limit of that declaration, which is a failure, not a false proof.
- **Recommendation:** an untrusted lint that checks each `*_all`/`*_sN` name appears exactly once in the assembly, plus a
  per-declaration timing check (an assembly declaration should take milliseconds).

The real slicing in `Gen/K40/M_0007.lean` is correct:
- slices `s0..s9` are `(drop 24)^i |>.take 24`, and the last slice `s10` is `(drop 24)^10` with no `take`, so it is
  *the whole rest*;
- the chain `all_of_take_drop _ 24 _ s0 (… s10)` therefore covers the list exactly;
- `Assembly.lean` mirrors `Data.lean`'s `split` tree node for node (spot-checked: GT*, PT*, `G := GT`, `P := PT`).

Even a wrong chain could not be unsound (see above).

### R2.3 KPilot (key BST + explicit guard) versus the lean specialist's index-hint design
- **Mathematically the two are the same**: per-entry checks against a global table, plus strong induction on the value.
  Neither has an ordering or state risk.
- **The KPilot argument is smaller and safer *today*.** `Sound.lean` is 196 lines, compiled, axioms checked, and reuses
  `theoremC`, `mem_divisorsOf` and Lucas unchanged. Its lemmas are `find?_mem`, `mem_toL`, `allB_mem` and `allB_split`,
  plus two inductions.
- **The hint design adds proof obligations that are only stated with `sorry`** (lean-specialist.md "statements
  type-checked … with sorry"):
  - `useHint_sound` and `pairOK_sound`, which thread an `Option (List Nat)` of hints through both loops; this replaces
    `sumsFrom_sound`/`prodsK_sound` with new, more complex loop lemmas;
  - `claimRange_spec`/`_append`, which need index arithmetic;
  - `get_zero`, and the `nC` guard, which must be the same in `ClaimsValid`, `useHint` and `lowerBound_of_entry`.
  None of these is unsound in principle. The index guard `h < nC` together with the key check `e.m = a` plays the role
  of `find?`'s `beq`. But the design has more surface (CONJECTURE: 2–4 days of proof, the lean specialist's own estimate).
- **Disagreement (minor):** the lean specialist's "a missing batch makes … fail to typecheck" is wrong, as shown in R2.2.
  The missing batch is evaluated inside the assembly instead, which is sound but costly.
- **Recommendation.** Keep the KPilot spine. If hints are wanted for performance, add them only as an *alternative lookup
  function* with the same contract as `find?`: `getAt t i key = some (a,b) → t.Mem key a b`, where position `i` is a hint
  and the stored key is compared. The proof then changes only in `baseK_sound`, and the loop lemmas stay unchanged. The
  λ hint (C5) is equally local: check `3^(r-1) < v^3`, as `startK` already does.

### R2.4 Remaining soundness-relevant caveats (none blocking)
- **Trusted base: GMP-accelerated kernel Nat operations.** The pilot uses `Nat.land`, `Nat.shiftRight`, `pow`, `blt`
  and `beq`. UNVERIFIED in source, since no kernel C++ source is shipped. The re-checks by `leanchecker`, nanoda and
  con-leche reported by the coordinator are independent evidence for k=20 only. Re-run them on the final k=61 environment.
- **The k=61 sample says nothing about the full table.** It was checked against a sub-table, which bears on completeness
  (will the full table pass?), not on soundness.
- **Monotonicity argument (my round-1 CONJECTURE).** If streaming-valid data passes the global check, a table holding one
  entry per m with the largest j passes too. This is still unformalized, and it matters only for completeness.
