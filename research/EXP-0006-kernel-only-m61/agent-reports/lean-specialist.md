# EXP-0006 — Lean formalization specialist report: a kernel-only proof of `LowerBound (2^61 - 1) 127`

Role: `lean-specialist`. Written 2026-11-28. Worked independently; did not read other agents' reports.
Nothing in the repository was edited. Scratch files: `SCRATCH/agentwork/lean-specialist/`.
Toolchain: Lean 4.35.0 (`eb6cafb7290e`), `lean` run directly on scratch files (core only, or importing the
already built core-only `ICLCertCore` / `IntegerComplexity.Basic` oleans). Every run went through `flock` +
`runlimited.py`. Total experiment CPU: about 290 s (budget 600 s).

Status labels: **MEASURED** (a run below, MEASURE line quoted), **PROVEN** (argument given here, not yet in Lean),
**CONJECTURE** (extrapolation / design claim with the reason), **UNVERIFIED** (recalled Lean internals, not checked).

---

## 0. Summary of the recommendation

Do not stream a checker state through declarations. **Guess the final state and verify it** (family D below):

* The whole certificate becomes **two literal tables** in the environment: a prime table `P` and a claim table `C`,
  each a balanced binary tree indexed by position (depth ≈ 22, not 61), each claim carrying the *indices* of the
  table entries it relies on ("hints").
* Each claim is checked **against the same fixed table**, never against an evolving state. Soundness is a
  **strong induction on the claimed value `m`**: every child value a claim consults (x, m−x, d, m/d) is `< m`,
  so the order of the records is irrelevant and no state is ever materialized or compared.
* Consequently every batch theorem `claimRange P nP C nC k i = true` is **independent of every other batch**:
  thousands of small `decide +kernel` declarations, spread over many modules that import only the core checker and
  the data module, built in parallel by lake; peak memory is bounded by the batch size, not by the certificate.
* Data enters through an **untrusted metaprogram** that reads text and calls `addDecl` with raw literals
  (kernel-checked for well-typedness; no compilation). The final theorem's statement does not mention the data,
  so any data is sound; the residual risk of meta code tampering with the environment is closed by replaying the
  build with `leanchecker` (present in the toolchain), optionally also `nanoda_bin` / `lean4lean`.

Prototype (`GT.lean`, ≈ 200 lines, core only, no proofs) checked the real k = 20 certificate completely and the
heaviest k = 30 claims in the kernel; the old single-declaration checker cannot do k = 30 in 11.8 GB.
Extrapolated full k = 61 cost: **≈ 15–20 CPU-hours unoptimized, ≈ 6–10 CPU-hours with the optimizations of §3.4,
i.e. a few hours wall-clock on 4 cores, a few GB per process** (CONJECTURE; the k = 30 → 61 extrapolation is the
main risk, see §5).

---

## 1. Facts checked first (kernel behaviour)

| # | Question | Result | Status / evidence |
|---|----------|--------|-------------------|
| K1 | Which `Nat` operations does the kernel evaluate with GMP on literals? | `+ - * / % ^`, `Nat.gcd`, `Nat.beq`, `Nat.ble`, `Nat.land`, `Nat.lor`, `Nat.xor`, `<<<`, `>>>`: all instant on 20 000–400 000-bit operands. | MEASURED (`E1.lean`, `E1d.lean`: three 400 000-bit theorems `sub/land/shiftRight` in 1.18 ms total kernel time; `MEASURE ... wall=0.2s cpu=0.2s`). |
| K2 | Is `Nat.log2` accelerated? | **No.** `Nat.log2 (2^400000) = 400000` by `decide +kernel` exceeded 3 GB in 2.3 s; `Nat.log2 (2^20000)` took ≈ 216 ms. | MEASURED (`E1c.lean`: `MEASURE status=KILLED_RSS>3000MB wall=2.3s`). So λ(v) must be computed by comparisons with powers of 3 (binary search, 9 steps) or supplied as a hint. |
| K3 | Does the kernel cache evaluation results across declarations? | **No.** Two identical theorems `big % 2 = big % 2 + 0` (`big` = 300 000-step loop) each cost ≈ 16 s (total CPU 32.9 s ≈ 2 × 16.5 s, single thread); `theorem t3 := t1` cost < 1 ms. Results are carried between declarations only as **theorem statements** (Props), never as evaluated values. | MEASURED (`E2.lean`: `type checking took 16.6s` / `32.8s` cumulative, `MEASURE wall=33.1s cpu=32.9s peak=3109MB`). Also matches the design of the C++ type checker (caches belong to one `type_checker` instance per declaration) — that part UNVERIFIED (the toolchain ships no kernel C++ source: `src/lean/kernel/` is empty). |
| K4 | Memory of a long kernel loop in one declaration | 300 000 trivial iterations → 3.1 GB peak (≈ 10 KB retained per iteration). Per-declaration caches are never freed during the declaration: this is why the streaming checker dies at k = 30. | MEASURED (E2). |
| K5 | Basic kernel speed | ≈ 40 µs per iteration of a trivial fuel loop; ≈ 37 µs per element of `List.all` with one `Nat.ble`. Raw `Nat.rec` was *slower* than the equation compiler's `brecOn` (2.49 s vs 1.25 s for 30 000 steps). | MEASURED (`E3.lean`, `E4_base.lean`). |
| K6 | Kernel parsing of `include_str` text | **Infeasible.** `ICLCert.parse` on a 3 KB, 183-line excerpt: "deep recursion" at default depth; with `maxRecDepth 1000000` killed at > 4 GB after 13.9 s. | MEASURED (`E5.lean`: `MEASURE status=KILLED_RSS>4000MB wall=13.9s`). 98 MB of text cannot go through the kernel as a `String`. |
| K7 | Elaborated `def` with literal data (`⟨m,j,[...],[...]⟩` source) | k = 30 (6 384 claims, 705 primes, 38 421 hints, 520 KB source): elaboration 14.7 s, compilation ≈ 7 s, **olean 75 MB**; hits `maxHeartbeats 200000` unless disabled. | MEASURED (`D30data.lean`). Linear extrapolation to 3.07 M records: ≈ 36 GB olean, hours of elaboration → infeasible. |
| K8 | Metaprogram data path (`addDecl` with raw `Expr` literals, no compilation) | Same k = 30 data: **1.1 s wall including `import Lean`, olean 3.18 MB** (24× smaller). The kernel checks each added definition for well-typedness. | MEASURED (`v2/Loader.lean`, `v2/M30.lean`: `MEASURE wall=1.1s cpu=1.1s`; `M30.olean` 3 182 008 bytes). |
| K9 | Axioms of a `decide +kernel` batch theorem | `'x' depends on axioms: [propext]` | MEASURED (`v2/T30.lean`). |
| K10 | Independent checkers in the toolchain | `bin/` contains `leanchecker`, `leanchecker-paranoid`, `lean4lean`, `nanoda_bin`, `leanexport`. | MEASURED (directory listing). Whether `nanoda_bin`/`lean4lean` implement the GMP `Nat` extension and how fast they are: UNVERIFIED. |

Consequences for any design: (i) every declaration starts with empty caches, so a checkpoint can only pass a
**Prop** forward; (ii) whatever a later declaration must *read* has to be a **literal term in the environment**;
(iii) per-declaration memory must be kept small by making declarations small; (iv) data must not go through the
elaborator or through kernel string parsing.

---

## 2. The candidate families, concretely

Notation: `Rec`, `State`, `step`, `run`, `checkCert`, `State.Valid`, `run_valid`, `checkCert_sound` are the
existing definitions in `lean-cert/ICLCertCore.lean` / `ICLCert/Sound.lean`.

### 2.A Chunked checkpoint declarations (streaming state)

Declarations, for chunks `c₀ … c_{K−1}`:

```lean
def S₀ : State := State.init
def S₁ : State := <literal trie>          -- materialized by the generator
...
theorem step_i : run S_i c_i = some S_{i+1} := by decide +kernel   -- needs DecidableEq State (Trie)
theorem valid_{i+1} : S_{i+1}.Valid := run_valid S_i c_i valid_i step_i
theorem final : LowerBound (2^61-1) 127 :=
  LowerBound.mono (lb_sound valid_K.1 _) (by decide +kernel : 127 ≤ lb S_K.claims (2^61-1))
```

*What the kernel computes in `step_i`:* the whole chunk (as today) **plus a full structural comparison of the
computed trie with the literal `S_{i+1}`**. With `DecidableEq`/Bool equality the comparison walks every node of
`S_{i+1}`: O(|state|) per checkpoint, O(K·n) in total — for K = 3 000 and n = 3 M entries × 61-level paths,
≈ 10¹⁰ node visits ≈ 10⁵–10⁶ s. CONJECTURE (cost model K5).

*Escape hatch:* prove `step_i` by `rfl`/defeq instead of Bool equality and make `S_{i+1}` a persistent structure
whose unchanged subtrees are the *same constants* as in `S_i`, hoping the kernel's defeq checker short-circuits on
pointer/constant equality. Then each checkpoint materializes (#inserts × depth) new nodes: ≈ 3 M × 61 ≈ 1.9·10⁸ trie
nodes in the environment (tens of GB of olean at the ≈ 450 B/record measured in K8), and success depends on the
lazy-delta heuristics. CONJECTURE / UNVERIFIED.

*Soundness lemmas:* only the existing `run_valid`, `lb_sound` and a `DecidableEq Trie` (or `Trie.beq` with
`beq_iff_eq`).

*Parallelism:* the `step_i` theorems do not depend on each other's proofs, only on the literal states, so they
are parallel once all states are materialized; the `valid_i` chain is cheap.

*Verdict:* materialization (the state at every checkpoint) and the state comparison make A the worst family.
Its one good idea — carry `Valid` as a Prop — is kept in D, with **one** checkpoint: the final state, guessed.

### 2.B Per-claim (or per-batch) theorems with a dependency DAG

```lean
-- one theorem per claim, emitted in increasing m
theorem cl_95324 : LowerBound 95324 33 :=
  claim_rule 95324 32 [(2,2),(23831,1)] ⟨pr_2, pr_23831⟩       -- primality of the factors: earlier theorems
    [(1,1),(95323,32),(2,2),(47662,31), …]                      -- (value, bound) list for every child used
    ⟨lowerBound_one 1, cl_95323, two_lb, cl_47662, …⟩            -- proofs: references to earlier theorems
    (by decide +kernel)                                          -- enumerates children, checks bounds, j < la+lb
```

Soundness lemma (local, no table at all):

```lean
def AllLB : List (Nat × Nat) → Prop
  | [] => True
  | (v, k) :: r => LowerBound v k ∧ AllLB r
theorem claim_rule (m j : Nat) (f : List (Nat × Nat)) (hf : ∀ pe ∈ f, pe.1.Prime)
    (lbs : List (Nat × Nat)) (hl : AllLB lbs) (h : checkLocal m j f lbs = true) : LowerBound m (j + 1)
theorem prime_rule (p a : Nat) (qs : List Nat) (hq : ∀ q ∈ qs, q.Prime) (h : prattLocal p a qs = true) : p.Prime
```

`checkLocal` enumerates the sum splits and divisor pairs exactly as `claimOK` does, but reads child bounds from the
short local list `lbs` (default: Selfridge λ). *Kernel work per claim:* the arithmetic of the checks, a scan of a
≈ 10-element list per child, and type inference of the referenced constants (constant types are read from the
environment: no re-evaluation, K3). It removes the global-table lookups (≈ 45 % of the kernel time in the D
prototype, §3.3).

*Costs:* ≈ 3.07 M declarations (2.9 M claims + 161 k primes). Each must be **after** all its children ⇒ module
imports form (essentially) a chain ordered by m; lake cannot build the chain in parallel. Inside one module Lean
4.35 checks theorem bodies asynchronously, which could restore parallelism, but whether `addDecl` from a
metaprogram gets that is UNVERIFIED. Environment with 3 M constants: per-constant overhead (name, `ConstantInfo`,
olean entries) plus the proof terms (≈ 32 M child references) ⇒ a larger environment than D (CONJECTURE: 2–3×), and
every module in the chain must import (map + hash-index) all earlier constants (CONJECTURE: seconds per module × thousands of modules).
The elaborator cannot produce 3 M declarations (K7); a metaprogram must.

*Batch variant:* `theorem batch_k : AllLB [(m₁, j₁+1), …, (m_L, j_L+1)]`. A child reference then needs
`AllLB.get batch_k pos`, whose type is only defeq to `LowerBound v k` after the kernel reduces the position in the
list — a lookup of the same cost as D's, plus the DAG ordering. No gain over D.

*Verdict:* B is a clean, simple and viable fallback (no induction lemma, smallest per-check kernel cost), but it is
serial (or depends on async addDecl), multiplies declarations by ≈ 1 000 and needs the biggest environment.

### 2.C Alternative representations (orthogonal to A/B/D)

| ID | Change | Effect | Status |
|----|--------|--------|--------|
| C1 | Kernel-friendly code: `cond (Nat.ble a b)` / `Nat.beq` instead of `if a ≤ b` / `decide` / `==` | −15 % kernel time on k = 20 (12.0 s → 10.2 s cumulative) | MEASURED (`GT.lean` vs `GT2.lean` on `D20.lean`) |
| C2 | Raw-literal `Expr` via `addDecl` instead of elaborated source | olean 75 MB → 3.2 MB, load 22 s → 1 s at k = 30 | MEASURED (K7, K8) |
| C3 | Index-keyed balanced tree instead of value-keyed trie | depth ≈ log₂(2.9 M) ≈ 22 instead of bitlen(m) ≈ 61 | PROVEN (by construction); cost per level ≈ 50 µs MEASURED |
| C4 | Hints: the certificate names the entry index for each child that needs a proven claim; children covered by λ need no data | 0.77 hints per check at k = 30 (38 421 hints / 50 372 checks); 30 % of checks need none, 63 % one, 8 % two | MEASURED (`py/stats.py`, `py/gen_gt.py`) |
| C5 | λ hints: supply r and check one inequality `3^(r−1) < v^3` instead of a 9-step search | saves ≈ 0.35 ms of 0.4 ms per λ (two per check) | CONJECTURE (from K5 and E4_lam: 0.44 ms per λ) |
| C6 | Cheapest justification per pair: the generator picks, per side, "1" (free), λ (one check) or a claim (one lookup) | avoids computing two λ's and a lookup when one side alone suffices | CONJECTURE |
| C7 | Pack each record into one Nat literal (fields and hint list in base 2²²/2⁶⁴; decoded with `%`, `/`, `>>>`, `&&&`, all GMP) | data ≈ 0.3–0.5 GB instead of ≈ 1.5–2 GB; decoding ≈ 20 GMP ops/record (< 0.5 ms) | CONJECTURE |
| C8 | `include_str` + kernel parsing | infeasible | MEASURED (K6) |

### 2.D (proposed) Global verified table, induction on the value, independent batches

#### Data (all literal; produced by the untrusted generator + loader)

```lean
inductive Tree (α : Type) | leaf | node (e : α) (l r : Tree α)
def Tree.get : Tree α → Nat → Option α            -- index i ≥ 1; bit i%2 picks the child, i/2 continues
structure PE where p a : Nat; qs : List Nat          -- qs = indices (in P) of the primes of p−1
structure CE where m j : Nat; f : List (Nat × Nat); hs : List Nat   -- f = (prime index, exponent); hs = claim-table hints
-- added by the loader with addDecl (raw literals, `.abbrev` hints, never compiled):
def M.P : Tree PE := …     def M.nP : Nat := 161681 + #small + 1
def M.C : Tree CE := …     def M.nC : Nat := 2906430 + 1
```

#### Executable checks (prototype `GT2.lean`, structural recursion only)

* `lam v` — least r with v³ ≤ 3^r by binary search (`lamSearch`, fuel 10), then **checked**: returns r only if
  `3^(r−1) < v³`, else 1.
* `primeOf P nP i` — `P.get i`'s p, only if `i < nP`.
* `primeOK P nP e` — `p < 2^16`: trial division; otherwise the Pratt/Lucas test of `ICLCertCore.prattOK` with the
  q's read from the table **and required `q < p`** (needed for the induction).
* `useHint C nC h a b la lb` — if `h < nC` and `C.get h = some e`: raise `la` to `e.j+1` if `e.m = a`, and `lb` if
  `e.m = b` (both when `a = b`).
* `pairOK C nC j a b hs` — `j < λ(a)+λ(b)`, else consume ≤ 2 hints; returns the remaining hints.
* `sums` / `prods` — the sum cut-off loop and the divisor loop over `divisorsOf f`, threading the hint list.
* `claimOK P nP C nC e` — `2 ≤ m`, factor primes from the table, `fprod f = m`, then cube shortcut or sums + prods.
* `primeRange P nP k i`, `claimRange P nP C nC k i` — `k` consecutive table entries from index `i`.

#### Declarations

```lean
-- batch theorems: independent of each other; ~3 000 of them (1 000 claims each), ~80 prime batches
theorem pb_0001 : primeRange M.P M.nP 2000 1 = true := by decide +kernel
theorem cb_0001 : claimRange M.P M.nP M.C M.nC 1000 1 = true := by decide +kernel
theorem cb_0002 : claimRange M.P M.nP M.C M.nC 1000 1001 = true := by decide +kernel
…
-- assembly (cheap: only literal-index arithmetic is reduced)
theorem primes_valid : PrimesValid M.P M.nP :=
  primesValid_of (primeRange_spec (primeRange_append … pb_0001 pb_0002 …))
theorem claims_valid : ClaimsValid M.C M.nC :=
  claimsValid_of primes_valid (claimRange_spec (claimRange_append … cb_0001 cb_0002 …))
theorem root : (M.C.get 2906430).map (fun e => (e.m, e.j)) = some (2305843009213693951, 126) := by decide +kernel
theorem lowerBound_kernel : IntegerComplexity.LowerBound (2 ^ 61 - 1) 127 :=
  lowerBound_of_entry claims_valid (by decide) root (le_refl _)
```

#### How validity is carried

Nothing evaluated is carried. Batch theorems are Props about fixed constants (`M.P`, `M.C`); the assembly only
uses their **types**. The only thing the next declaration "reads" is the environment (the literal tables), which
every declaration shares by reference (the data olean is memory-mapped; the kernel delta-unfolds `M.C` to its
stored value and walks it lazily, so a batch touches only the paths it looks up). K3 shows nothing else could be
carried.

#### Soundness lemmas (statements type-checked in Lean with `sorry`: `st/Stmt.lean`, MEASURED to elaborate)

```lean
def PrimesValid (P : Tree PE) (nP : Nat) : Prop := ∀ i, i < nP → ∀ e, P.get i = some e → IsPrime e.p
def ClaimsValid (C : Tree CE) (nC : Nat) : Prop := ∀ i, i < nC → ∀ e, C.get i = some e → LowerBound e.m (e.j + 1)
def ClaimsValidBelow (C : Tree CE) (nC b : Nat) : Prop :=
  ∀ i, i < nC → ∀ e, C.get i = some e → e.m < b → LowerBound e.m (e.j + 1)

theorem Tree.get_zero (t : Tree α) : t.get 0 = t.get 1                       -- proved (cases; rfl)
theorem lam_sound (v : Nat) : LowerBound v (lam v)
theorem useHint_sound (hC : ClaimsValidBelow C nC b) (ha : a < b) (hc : c < b)
    (hla : LowerBound a la) (hlc : LowerBound c lc) :
    LowerBound a (useHint C nC h a c la lc).1 ∧ LowerBound c (useHint C nC h a c la lc).2
theorem pairOK_sound (hC : ClaimsValidBelow C nC b) (ha : a < b) (hc : c < b)
    (h : pairOK C nC j a c hs = some hs') : ∃ la lc, LowerBound a la ∧ LowerBound c lc ∧ j < la + lc
theorem claimOK_sound (hP : PrimesValid P nP) (hC : ClaimsValidBelow C nC e.m)
    (h : claimOK P nP C nC e = true) : LowerBound e.m (e.j + 1)
theorem primeOK_sound (hP : ∀ i, i < nP → ∀ e', P.get i = some e' → e'.p < e.p → IsPrime e'.p)
    (h : primeOK P nP e = true) : IsPrime e.p
theorem primeRange_spec (h : primeRange P nP k i = true) :
    ∀ i', i ≤ i' → i' < i + k → ∃ e, P.get i' = some e ∧ primeOK P nP e = true
theorem claimRange_spec (h : claimRange P nP C nC k i = true) :
    ∀ i', i ≤ i' → i' < i + k → ∃ e, C.get i' = some e ∧ claimOK P nP C nC e = true
theorem claimRange_append (h1 : claimRange P nP C nC a i = true)
    (h2 : claimRange P nP C nC b (i + a) = true) : claimRange P nP C nC (a + b) i = true
theorem primesValid_of (h : ∀ i, 1 ≤ i → i < nP → ∃ e, P.get i = some e ∧ primeOK P nP e = true) :
    PrimesValid P nP                                              -- strong induction on e.p
theorem claimsValid_of (hP : PrimesValid P nP)
    (h : ∀ i, 1 ≤ i → i < nC → ∃ e, C.get i = some e ∧ claimOK P nP C nC e = true) :
    ClaimsValid C nC                                              -- strong induction on e.m
theorem lowerBound_of_entry (hC : ClaimsValid C nC) (hi : i < nC)
    (h : (C.get i).map (fun e => (e.m, e.j)) = some (N, j)) (hB : B ≤ j + 1) : LowerBound N B
```

(`IsPrime` is a core-only stand-in for the experiment; the real development uses Mathlib's `Nat.Prime` as
`ICLCert.Sound` does.) Proof of `claimsValid_of` (PROVEN, on paper): strong induction on `n` of
`∀ i < nC, ∀ e, C.get i = some e → e.m = n → LowerBound e.m (e.j+1)`. Index 0 is reduced to 1 by `get_zero`;
for `1 ≤ i < nC` the hypothesis gives `claimOK … e = true`; the induction hypothesis is exactly
`ClaimsValidBelow C nC e.m`; `claimOK_sound` finishes. Inside `claimOK_sound` every consulted child is `< m`:
`1 ≤ x`, `2x ≤ m` ⇒ `x, m−x < m`; `2 ≤ d`, `d·d ≤ m` ⇒ `d < m`, `m/d < m`. The rest reuses `theoremC`,
`sumsFrom_sound`-style loop lemmas, `mem_divisorsOf`, `lowerBound_of_cube` and `prattOK_sound` (Lucas) from
`ICLCert.Sound` essentially unchanged. Estimated effort: 2–4 days on top of `ICLCert.Sound` (CONJECTURE).
Duplicate claims for the same m, records in any order, unused records: all harmless (PROVEN: validity is per entry).

#### Why this is sound even though the table is "guessed"

The induction does not need the table to be what the checker would have computed; it only needs every entry to
pass `claimOK` against the table, where `claimOK` consults only entries for smaller values. A wrong entry fails its
own batch. A missing batch makes `claimRange_append` fail to typecheck. The statement mentions only `2^61 − 1`
and `127`.

---

## 3. Materialization, data paths, trust boundary, measured costs

### 3.1 What must be literal

| Family | Literal terms | Size for 3.07 M records |
|--------|---------------|-------------------------|
| A (streaming) | every checkpoint state (trie keyed by m, 61 levels) + the records | O(n × depth) new trie nodes ≈ 1.9·10⁸ if persistent-shared; otherwise K full states: **infeasible** (CONJECTURE) |
| B (per claim) | records + 3.07 M declarations + ≈ 32 M child references in proof terms | ≈ 2–3× D (CONJECTURE) |
| D (preferred) | one prime tree (≈ 168 k nodes), one claim tree (2.9 M nodes), hints (≈ 0.77 per check ⇒ ≈ 25 M small Nats) | ≈ 450 B/record measured at k = 30 ⇒ **≈ 1.5–2 GB olean**; ≈ 0.3–0.5 GB with C7 packing (CONJECTURE) |

### 3.2 Data paths and trust

| Path | Speed / size | What the kernel checks | Trust boundary |
|------|--------------|------------------------|----------------|
| Elaborated source (`def C : Tree CE := .node ⟨…⟩ …`) | k = 30: 14.7 s elab + 7 s compile, 75 MB (MEASURED). Not viable at 3 M. | well-typedness of the elaborated term | kernel only; the elaborator is untrusted (its output is checked) |
| `include_str` + kernel parser | infeasible (MEASURED, K6) | everything, including parsing | kernel only (smallest boundary, but unusable) |
| **Metaprogram → `addDecl` with raw `Expr`** (recommended) | k = 30: 1.1 s, 3.2 MB (MEASURED). | well-typedness of every added definition; all claims via the batch theorems | kernel only **for the declarations**; but the meta code runs with full privileges inside the Lean process and could in principle modify the environment without the kernel (e.g. unchecked additions — UNVERIFIED whether such an API is reachable in 4.35). **Close it** with (1) `#print axioms lowerBound_kernel` (must be ⊆ {propext, Classical.choice, Quot.sound}); (2) replaying the whole import closure of the final module with `leanchecker` (re-typechecks every declaration from the .oleans, re-running all `decide +kernel` checks: doubles the CPU); (3) optionally an independent kernel (`nanoda_bin`, `lean4lean`) — UNVERIFIED that they handle GMP `Nat` and this size. |
| Generator (Python: tables, hints, indices) | ≈ minutes | nothing (untrusted) | outside the trust base: bad data only fails a batch |

The final theorem is proved in a module that imports the checker, the soundness file, the data module and the
batch modules. No `native_decide`, `ofReduceBool`, `implemented_by`/`extern` in anything the kernel evaluates: the
checker uses only `Nat` primitives and structural recursion (the kernel's GMP extension is part of the kernel).

### 3.3 Prototype measurements (family D, `GT2.lean`)

| Run | Content | Kernel / wall | Peak RSS | Status |
|-----|---------|---------------|----------|--------|
| `D20.lean` (elaborated data) | full k = 20: 194 primes, 1 295 claims (5 353 checks), 4 batches + root | 10.2 s cumulative type checking, 12.7 s wall incl. data elaboration | 1.17 GB | MEASURED; all accepted. Old checker: 13.6–16.1 s, ≈ 4.8 GB. |
| `E4_get` | 1 000 `C.get` at k = 30 (depth ≈ 13) | 0.66 ms per lookup (≈ 50 µs per level) | 0.6 GB | MEASURED |
| `E4_lam` | 1 000 `lam` of 30-bit values | 0.40 ms per λ | 0.56 GB | MEASURED |
| `E4_claim` | claims 6 285–6 384 of k = 30 (incl. the root, 596 checks) | 0.91 s ⇒ **1.5 ms per check** | 0.66 GB | MEASURED |
| `T30` (raw-literal data) | same 100 claims; all 705 primes | 1.3 s; 4.2 s | 2.1 GB (incl. `import Lean`, 1.56 GB baseline) | MEASURED |
| `T30b` | claims 5 385–6 384 of k = 30 (1 000 heaviest claims, 9 526 checks) in **one** declaration | 14.4 s ⇒ **1.51 ms per check** | 3.54 GB (baseline `import M30` alone: 1.41 GB) | MEASURED |
| `D30s.lean` | 2 × 400 claims at k = 30 + elaborated data | 52.8 s wall total, of which ≈ 22 s data | 2.2 GB | MEASURED. Old single-declaration checker on k = 30: killed at 11.8 GB. |

§3.3a — Scaling within one declaration (MEASURED, `T30b` vs `E4_claim`): 100 claims → 1.53 ms/check,
1 000 claims → 1.51 ms/check, so time is **linear in batch size** (no superlinear cache effect at this size).
Memory grows ≈ 2.1 GB per 1 000 claims (≈ 220 KB retained per check: K4 again). At k = 61 (≈ 11 checks/claim)
batches of 250–500 claims keep each process at ≈ 1–2 GB above the data baseline; ≈ 6 000–12 000 batch theorems.
`MEASURE status=ok rc=0 wall=15.0s cpu=15.0s peak=3540MB cmd='lean T30b.lean'`; baseline
`MEASURE status=ok rc=0 wall=0.6s cpu=0.6s peak=1406MB cmd='lean T30c.lean'`.

Per-check cost at k = 30 ≈ 1.5 ms = (0.77 hints × 0.66 ms) + (2 × 0.40 ms λ) + ≈ 0.2 ms loop/arithmetic.

### 3.4 Extrapolation to k = 61 (CONJECTURE)

Inputs: 31.9 M checks (4.08 M sum + 27.8 M product), 2.9 M claims, 161 681 Pratt records.

* lookups: depth 22 instead of 13 ⇒ ≈ 1.1 ms each; at 0.77 per check ⇒ 0.85 ms/check
* λ: 0.8 ms/check (two binary searches)
* loop and arithmetic: ≈ 0.2 ms/check
* ⇒ ≈ 1.85 ms × 31.9 M ≈ **59 000 s ≈ 16 CPU-h** for the checks
* per-claim overhead (entry fetch + ≈ 3 factor lookups in P, depth 18): ≈ 3 ms × 2.9 M ≈ 2.4 CPU-h
* Pratt: ≈ 6 powMods of 61-bit numbers × ≈ 64 squarings × ≈ 8 µs × 6 ops ≈ 20 ms/record ⇒ ≈ 0.9 CPU-h
* **Total ≈ 19 CPU-h unoptimized**; with C5 + C6 (λ checks instead of searches, cheapest justification) ≈ 0.8 ms/check
  ⇒ ≈ 7 + 2.4 + 0.9 ≈ **10 CPU-h**; on 4 cores ≈ 3–5 h wall. Replay with `leanchecker` doubles it.
* Memory: ≈ 2 GB per 1 000-claim batch at k = 30 (§3.3a) ⇒ use 250–500-claim batches at k = 61; data olean mapped once
  (shared page cache across lake workers).

---

## 4. Preferred architecture and justification

**Family D with C1, C2, C3, C4, and (after a pilot) C5–C7.**

Layout:

```
ICLCert/GT/Defs.lean       core only: Tree, PE, CE, lam, primeOK, claimOK, ranges (≈ 200 lines, GT2.lean style)
ICLCert/GT/Sound.lean      Mathlib: the lemmas of §2.D (reuses theoremC, mem_divisorsOf, prattOK_sound pieces)
ICLCert/GT/Loader.lean     meta (untrusted): text → raw Expr → addDecl
ICLCert/GT/M61/Data.lean   `#gt_load "data/k61gt/P.txt" "data/k61gt/C.txt"`  (generated text, not committed; SHA-256 recorded)
ICLCert/GT/M61/B_0000..B_0299.lean   each: import Defs + Data (NOT Mathlib), ≈ 10 batch theorems of 1 000 claims
ICLCert/GT/M61/Final.lean  import Sound + all B_*; assembly; `lowerBound_kernel`; #print axioms
```

Justification:
1. **No state is materialized or compared** (vs A); the certificate is materialized exactly once.
2. **Order-independence** by induction on the value: batches are independent ⇒ parallel lake build, bounded
   memory per process, restartable, and any failing batch pinpoints the bad records.
3. **Small trust base:** kernel + three standard axioms (measured `[propext]` for a batch); data, generator and
   loader are untrusted; replay with `leanchecker` closes the meta-code gap.
4. **Measured, not only estimated, on real certificates:** complete k = 20 and the heaviest k = 30 claims pass in the
   kernel with ≈ 1.5 ms/check and sub-GB batch memory; the streaming checker cannot do k = 30 in 11.8 GB.
5. Reuses the existing mathematics (`theoremC`, divisor completeness, Lucas) and the existing certificate's claim set;
   only the generator gains a hint pass and a table layout.

## 5. Weaknesses of the preferred design (honest list)

1. **Extrapolation risk (biggest).** k = 30 → 61 is ×450 in records and ×630 in checks; I measured only k ≤ 30.
   Per-level lookup cost, hints per check and per-claim factor counts at k = 61 are assumptions. A pilot on k = 40
   (data exists) and a sampled k = 61 batch (a few thousand records from the real certificate, with a full table
   loaded) are needed before any plan (CLAUDE.md rule 11).
2. **Global-table lookups dominate** (≈ 45 % of check time) and cost ≈ 50 µs per tree level. B avoids them but pays
   with serialization and 3 M declarations.
3. **Big data module** (≈ 1.5–2 GB olean unpacked, CONJECTURE). Every batch process maps it; disk and page cache
   must hold it. Packing (C7) helps but adds decoding code and lemmas.
4. **Meta-code trust gap** of the `addDecl` path; needs `leanchecker` replay (doubling CPU) to be closed fully.
   `import Lean` in the data module adds ≈ 1 GB baseline RSS per process (MEASURED: 1.56 GB for `Loader`).
5. **New proof obligations:** the strong-induction lemma and the hint-threading loop lemmas (`sums`, `prods`,
   `pairOK`) are not written; statements type-check (`st/Stmt.lean`) but proofs are estimates (2–4 days).
6. **Per-declaration memory ≈ 220 KB per check** (MEASURED) bounds the batch size; `claimRange` nests `&&` over the
   batch; batches of 1 000 passed (§3.3a); larger
   batches may hit "deep recursion" (seen in K6) — keep batches moderate.
7. **The generator must reproduce the checker's λ and divisor order exactly** to place hints; any mismatch only
   causes failures (found and fixed two such bugs during the prototype: divisor order with ≥ 3 primes, and
   `a = b` pairs), never false acceptance — but it is engineering risk.
8. **Prototype ≠ product:** `GT.lean` has no proofs, uses a core stand-in for primality and was run on scratch
   files, not in `lean-cert/`.

## 6. Files (scratch, not in the repository)

- `SCRATCH/agentwork/lean-specialist/GT.lean` (prototype v1), `GT2.lean` = `v2/GT.lean` (Bool-style, measured)
- `SCRATCH/agentwork/lean-specialist/py/gen_gt.py` (untrusted generator: tables, hints, Lean source and text),
  `py/stats.py`, `py/count.py`
- `SCRATCH/agentwork/lean-specialist/v2/Loader.lean` (raw-literal `addDecl` loader), `v2/M30.lean`, `v2/T30*.lean`
- `SCRATCH/agentwork/lean-specialist/st/Stmt.lean` (lemma statements, `sorry`)
- `SCRATCH/agentwork/lean-specialist/E1*.lean`, `E2.lean`, `E3.lean`, `E4_*.lean`, `E5.lean`, `D20.lean`, `D30s.lean`

## 7. MEASURE lines relied on

```
E1d (sub/land/shr on 400000-bit):  MEASURE status=ok rc=0 wall=0.2s cpu=0.2s  (type checking 1.18ms total)
E1c (Nat.log2 2^400000):           MEASURE status=KILLED_RSS>3000MB rc=-9 wall=2.3s cpu=2.3s
E2 (cross-declaration caching):    MEASURE status=ok rc=0 wall=33.1s cpu=32.9s peak_tree_rss=3109MB (t1 16.6s, t2 32.8s cumulative)
E3 (loop styles, 30000 steps):     MEASURE status=ok rc=0 wall=2.8s cpu=2.7s (brecOn 1.25s, Nat.rec 2.49s)
D20 (GT2, full k=20):              MEASURE status=ok rc=0 wall=12.7s cpu=12.6s peak_tree_rss=1165MB
D30s (2x400 claims k=30 + elab):   MEASURE status=ok rc=0 wall=52.8s cpu=52.6s peak_tree_rss=2222MB
D30data (elaborated data only):    elaboration took 14.7s; olean 75,483,656 bytes
E4_base/get/lam/claim:             type checking 36.6ms / 658ms / 437ms / 912ms
E5 (kernel parse 3 KB):            MEASURE status=KILLED_RSS>4000MB rc=-9 wall=13.9s cpu=13.9s
Loader / M30 (raw-literal data):   MEASURE wall=0.9s / wall=1.1s cpu=1.1s peak 1598MB; M30.olean 3,182,008 bytes
T30 (100 claims; 705 primes):      type checking 1.3s / 5.46s cumulative; MEASURE wall=6.2s cpu=6.1s peak 2096MB; axioms [propext]
T30b (1000 claims, 9526 checks):   type checking 14.4s; MEASURE status=ok rc=0 wall=15.0s cpu=15.0s max_single_proc_rss=3540MB
T30c (import M30 only):            MEASURE status=ok rc=0 wall=0.6s cpu=0.6s max_single_proc_rss=1406MB
```

## Round 2 (2026-11-28, after reading ROUND2_BRIEF.md and the primary's pilot code)

Experiments this round: ≈ 15 CPU-s (files in `SCRATCH/agentwork/lean-specialist/r2/`, `py/side.py`).

### R2.1 Position-indexed tables with hints, or a key BST without hints? I now recommend the key BST, with one change

The hints in my design save table lookups. I measured how many lookups the primary's BST needs if the per-pair
test is just made **lazy**:
`j < λa+λb  ||  j < λa + LB(b)  ||  j < LB(a) + LB(b)`, looking up the larger side `b` first.
Python replay of the real certificates (`py/side.py`, MEASURED):

| cert | checks | primary `lbK` (2 lookups per check, always) | lazy λ-first, larger side first | my index hints |
|------|--------|------|------|------|
| k=30 | 50,372 | 100,744 (2.00/check) | 41,096 (**0.82**/check) | 38,421 (0.76/check) |
| k=40 | 381,799 | 763,598 (2.00/check) | 339,116 (**0.89**/check) | not run |

So without any hint data the lazy test makes ≈ 92% as few lookups as hints do. Hints would also cost:
- about 14–25 M extra numbers in the data;
- an exact copy, inside the generator, of the checker's λ and divisor order (I hit two such bugs in round 1);
- index aliasing (`get 0 = get 1`);
- a new soundness proof.

The primary's key BST already has a soundness proof (`kcert_sound`). **Decision: implement the primary's key BST at k=61, and add the lazy λ-first test in `claimChk`.**
Its soundness is unchanged (every `LB` is still `lbK`). Expected effect: about 2.3× fewer lookups. Lookups are the largest
cost of a check: in round 1 a lookup cost ≈ 50 µs per tree level (MEASURED). Per-check memory falls too, which matters because memory is what forced the 24-claim slices.

Position tree versus BST: both have depth ≈ log₂ n ≈ 21 at 1.66 M entries. The BST does 1–2 `Nat.blt`/`beq` per level,
my tree does `ble`, `% 2` and `/ 2`. There is no structural advantage either way (CONJECTURE).

**Caveat on the primary's 18 CPU-h estimate.** The k=61 sample bands were checked against a sub-table of depth ≈ 11.
The real table has depth ≈ 21, and the primary makes 2 lookups per check. So the lookup share of the 3.4 ms per product split
should roughly double. I estimate ≈ 25 CPU-h for the code as it stands (CONJECTURE). The lazy test would bring that to roughly
13–15 CPU-h (CONJECTURE). One k=61 band against a full-depth table should be measured before the plan is written.

### R2.2 `import Lean` in the data module can be avoided: MEASURED with the 4.35 module system

Setup:
- Loader file `L.lean`: `module`, `public import Lean`, `public meta section`, and an elab command that calls
  `addDecl (forceExpose := true) <| .defnDecl {…}`.
- Data file `D.lean`: `module`, `meta import L`, `public section`, then the command.
- Consumers: a checking file that imports `D`, once as a `module` and once as a plain non-module file.

| consumer | result | peak RSS |
|----------|--------|----------|
| non-module `import D` (`U.lean`) | works | **1,543 MB** (loads all of Lean) |
| `module` + `import D`, without `forceExpose` | **fails**: "Reduction got stuck at big.length.beq 1000". In module mode a definition added without `forceExpose` is exported as an *axiom* (`Lean/AddDecl.lean:118-121`), so the kernel cannot see its value | — |
| `module` + `import all D` | works | 778 MB |
| **`module` + `import D`, with `forceExpose := true`** | works, `does not depend on any axioms` | **295 MB** |
| non-module final file importing a `module` batch theorem (`F2.lean`) | `#print axioms` is correct (theorems exported from modules are not reported as axioms) | 1,354 MB |

Consequences:
- The primary's measured ≈ 2.3 GB per process for `import Lean` can be cut to ≈ 0.3 GB baseline.
- For that to work, every file in the chain must be a `module`: `ICLCertCore`, `IntegerComplexity.PoC.Checker`, `KPilot/Core.lean`,
  `Data` and the `M_*` files. MEASURED: `module` + `import ICLCertCore` gives "cannot import non-`module` ICLCertCore from `module`".
- Their definitions need `@[expose]` (or `public section` with exposed bodies) so that the kernel can unfold them in importers. Without that, the importer sees them as axioms and the reduction gets stuck, as in the second row above.
- The Mathlib-side `Sound.lean` and the final theorem file can stay non-module; one process loading Lean there is fine.
- Trust is unchanged. The meta code only runs when `D` is built, and `leanchecker` replay is still the backstop.

### R2.3 Review of the primary's code (kernel performance and maintainability)

1. **`Load.lean:47-49` and `:75-79`:** `addDecl` without `forceExpose`. This is harmless today (the files are not modules), but it breaks silently once
   they are switched to modules (R2.2). Use `addDecl (forceExpose := true)`.
2. **`.abbrev` hints / no compilation:** the setup is correct. `addDecl` never compiles, so the data definition is
   effectively noncomputable, and the `noncomputable def …split…` lines in `Data.lean` are fine.
   - Hints only steer the kernel's lazy delta in defeq. They do not stop `whnf` from unfolding.
   - One risk: if an `allB_split` type in `Assembly.lean` ever fails to match syntactically, `.abbrev` lets the kernel unfold the data
     constant first and re-run `allB` on it. That would be a slow, expensive success, not a fast error.
   - `.regular 0` (or `.opaque` for the leaf data) would make a mismatch cheap to diagnose. UNVERIFIED which one the kernel prefers; minor.
3. **`Core.lean:105-107` `startK`:** the term `guessK c 9 0 512` appears twice. Write
   `startK' c base r` and call it with `r := guessK …`, so that the result is shared through one argument.
   - `lbK` (`:109`) likewise passes `v ^ 3` twice.
   - Whether the kernel's whnf cache merges the duplicates: UNVERIFIED.
   - A small, safe fix.
4. **`Core.lean:113-123` (`prodsK`, `claimChk`) and `primeChk`:** these use `decide (…≤…)`, `if p < smallBound`, `==`/`!=` on `Nat`
   (through `instBEqOfDecidableEq`, i.e. `Nat.decEq`), `max` and `sortedLt` with `decide`.
   - In round 1, switching to `Nat.ble`/`Nat.beq`/`cond` gave −15 % (MEASURED, k=20).
   - `KTree.find?` already uses `Nat.blt`/`Nat.beq`, which is good.
5. **No laziness in `lbK` (`:108`):** every split does 2 BST lookups (`baseK`) even when λ alone settles it. This is the main
   performance item (R2.1).
6. **`gen_kpilot.py` slicing (lines ≈ 100-112):**
   - Slice *i* is stated on `(toL c []).drop n … .drop n`, nested *i* times, so every slice declaration walks the whole chunk again. That is quadratic in the slices per chunk.
   - A sliced module also imports `ICLCert.KPilot.Sound` (Mathlib) only to get `all_of_take_drop`, which adds GBs to exactly the heaviest processes.
   - Fix: cut the heavy key ranges into smaller `kdata_tree` leaves (the BST can be cut anywhere, and `allB_split` already joins the pieces). Or move `all_of_take_drop` into a core-only lemma file.
7. **Memory per declaration:** 24 claims near 2^40 needed 4.4 GB, while my 1,000-claim k=30 batch needed 2.1 GB above baseline.
   Per-check memory (≈ 220 KB, MEASURED in round 1) times checks per claim drives this. Items 5 and 6 and R2.2 attack it directly.
   Cutting leaves by **number of splits** instead of claim count would balance the declarations.
8. **Fine:**
   - one entry per m with the largest j;
   - base-2^64 packing, decoded with `land`/`shiftRight` (both GMP in the kernel, MEASURED in round 1);
   - every node stores its own key;
   - `q < p` is required in `primeChk`;
   - `allB` is built on `toL`+`List.all` (their 7× measurement agrees with my K5 observation that the loop form matters).

### R2.4 Where I disagree with others / correct myself
- I drop my position-indexed tables and hints in favour of the key BST plus lazy lookups (R2.1). Index hints are not worth their data and their coupling to the generator.
- I disagree with treating 18 CPU-h as the planning number until one band has been measured at full table depth (R2.1).
- I still hold family B only as a fallback.
