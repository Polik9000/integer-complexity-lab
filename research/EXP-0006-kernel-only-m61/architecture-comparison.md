# EXP-0006 — Architecture comparison for a kernel-only `LowerBound (2 ^ 61 - 1) 127`

Inputs: six independent specialist reports (round 1 written without seeing the primary agent's preference; round 2
cross-challenge), the primary agent's pilot, and measurements in [performance-model.md](performance-model.md).
Agreement between agents is recorded as such, **not** as evidence; the evidence is the proofs and measurements cited.

## 0. Two facts that decide most of the comparison (MEASURED)

1. **The Lean 4.35 kernel reuses nothing across declarations.** Identical `decide +kernel` theorems each pay the full
   cost; caches are freed per declaration (perf specialist, Lean specialist, primary). So a result can be passed from
   one declaration to the next only as a *statement about a literal term*, never as "the value of a definition".
2. **Memory grows linearly with kernel time inside one declaration** (≈ 0.12–0.14 GB per kernel-second; perf
   specialist). So every declaration must be small (≈ 10–15 kernel-s), i.e. the k=61 check needs thousands of
   declarations, whatever the architecture.

## 1. Candidates

### A. Chunked checkpoint declarations (state threaded through declarations)

- **State:** the checker `State` = claims trie + primes trie after chunk *i*, as a **literal** `st_i` (fact 1).
- **Validity:** `theorem h_i : run st_{i-1} chunk_i = some st_i` by `decide +kernel` (needs `DecidableEq State`, a
  structural comparison of the produced trie with the literal), with `st_0 = State.init` written by hand.
- **Composition:** `State.Valid st_0`, `run_valid` gives `Valid st_i` by induction on *i*; the final `lb st_K N ≥ 127`.
- **Forgery:** sound *only if* each theorem's statement fixes both endpoint states (proof auditor). Asserting a state, or
  proving only `(run st c).isSome`, is unsound. States may be *pruned* (any subset of a valid state is valid; math
  auditor), which shrinks but does not remove the problem.
- **Cost:** ≈ 0.39 M live claims at every boundary for any K (math auditor, MEASURED on k=61), so ≥ K × 0.39 M literal
  entries plus a full comparison per checkpoint; sequential data dependency in the generator. All four agents who
  analysed it rejected it; no measurement favours it.

### B. Per-claim / per-batch theorems with a dependency DAG

- **Pieces:** `theorem c_m : LowerBound m (j+1)` (or a batch theorem `∀ e ∈ batch, …`) whose proof uses earlier
  theorems for the children it needs, passed as explicit hypotheses / an import list.
- **Ordering/completeness:** Lean forbids forward references, so dependency order is enforced by the elaborator
  (proof auditor). The hazard is *coverage*: an import that no earlier theorem proves would simply not type-check.
- **Cost:** 1.66 M theorems (or ≈ 10⁴ batches) with explicit dependency edges: 26.1 M edges, median 4 per claim, max
  9,214, one key used 147,886 times, median distance 457 k records (math auditor, MEASURED). For batches the per-chunk
  import lists are large (K = 256: up to 29,791 imports per chunk). Each import is a fact that must be matched against
  the batch's computation (a literal import table plus membership proofs). Lean specialist: viable fallback, serial-ish,
  large environment.

### C. Alternative certificate formats (same soundness theorem or a variant)

Considered (several agents): packed numbers (one `Nat` per factorization / Pratt list), balanced BST instead of a
61-level bit trie, raw `Expr.lit` data built by a metaprogram instead of elaborated source or kernel-side parsing,
λ/Selfridge hints checked by one comparison, position-index hints to the needed children (Lean specialist), raw
recursors instead of compiled structural recursion (perf specialist). Findings (MEASURED): kernel parsing of
`include_str` text is infeasible (> 4 GB for 3 KB, Lean specialist); elaborated literal data costs 75 MB olean at k=30 vs
3.2 MB for metaprogram data (Lean specialist); ≈ 300 B/entry with packing (primary); `Nat.log2` is not accelerated;
tree recursion is 7× slower than `List.all` over a flattened list. These are *representation* choices and combine with
any family; most of them were adopted in D.

### D. Order-free global tables + strong induction on the value (proposed independently by four agents)

- **Pieces:** literal tables G (claims) and P (primes) as balanced trees cut into named subtrees; one
  `decide +kernel` theorem per subtree or slice: "every entry here passes its check against the whole table".
- **Validity:** each claim check looks up only keys `< m`; each Pratt record requires `q < p`. `kcert_sound`
  (kernel-checked, pilot) proves `LowerBound N B` from the three Bool facts by strong induction on the value.
- **Composition:** structural join lemmas (`allB_split`, `all_of_take_drop`) assembled into proof terms. *Correction
  (proof auditor, round 2, MEASURED):* a missing, duplicated or mismatched piece **still type-checks** — the kernel then
  evaluates the missing part inside the join declaration by definitional unfolding. This cannot prove anything false (a
  subtree with a false entry is rejected the same way), but it can silently move a chunk's work into one huge
  declaration. Guard: lint that every piece is used exactly once, and a time/memory cap on join declarations.
- **Forgery / skipping / reordering:** nothing to forge (no state); order irrelevant; every entry a lookup can return is
  covered by `allB` (`find?_mem`, `allB_mem`).
- **Cost:** pieces independent ⇒ parallel; one copy of the data (≈ 550 MB olean predicted); ≈ 18 CPU-h kernel time
  estimated (range 15–30). Pilot: kernel-only k=20, 30, 40 proved.

Variants of D proposed by different agents (round 1):

| Variant | Lookup structure | Lookups | Proof status |
|---|---|---|---|
| Primary (pilot) | key BST + `split` routing, packed numbers | recomputed by the kernel (BST search) | full soundness proof, kernel-checked; k=20/30/40 run |
| Proof auditor | key trie (as in the current checker), data in the trie | recomputed | full soundness proof, kernel-checked (`Global.lean`); k=20 run with computed tables |
| Perf specialist | balanced BST | recomputed | prototype timing only; soundness CONJECTURE |
| Lean specialist | position-indexed trees + index hints per claim | given by hints, checked by one key comparison | statements type-check with `sorry`; proofs not written (2–4 days est.) |

## 2. Comparison

| Criterion | A checkpoints | B per-claim/batch | D tables (pilot) | D + index hints |
|---|---|---|---|---|
| Soundness argument | induction on chunk index; needs fixed endpoint states | induction on declaration order; coverage by type checking | **strong induction on value; no order, no state** | same as D, plus hint check |
| Can a piece be forged / skipped / reordered so that something false is proved? | yes, if a statement is weak (both states must be pinned) | no (forward refs impossible) | **no** (no state; a skipped piece is re-evaluated by the kernel, not assumed) | no |
| Literal data | K × (0.39 M – 2.9 M) entries | certificate + import tables | **one table (1.83 M entries)** | one table + hints |
| Parallel? | pieces yes, generation sequential | limited by DAG / imports | **fully** | fully |
| Kernel work vs. D | more (comparisons, larger states) | similar per claim + import matching | 1× (≈ 18 CPU-h est.) | ≈ 0.5–0.8× (Lean specialist est., not measured at k=40) |
| Implemented | no | no | **yes (k ≤ 40, kernel-only, independently re-checked at k=20)** | prototype without proofs |
| Main risk | size; state-pinning bugs | environment size, import bookkeeping | 15–30 CPU-h, memory tail, meta loader | more proof code; generator must match checker exactly |

## 3. Choice

**Implement D as piloted**, keeping the soundness theorem `kcert_sound` fixed, and treat index hints (Lean specialist)
and raw-recursor rewrites (perf specialist) as *optional optimisations* to be measured on k=40 before adoption: they
change `Core.lean` and need new proofs, while the measured gain is not yet known. Reasons: D is the only family with a
complete kernel-checked soundness proof and kernel-only results at k = 20, 30, 40; its soundness argument is the
simplest of all (no order, no state, no checkpoint); and its pieces are independent, which is what both the memory law
(fact 2) and the 4-core machine need. See [agent-disagreement-log.md](agent-disagreement-log.md) for the dissent.
