# EXP-0006 — perf-specialist report: how the Lean 4.35 kernel behaves on the lower-bound checker

Role: compiler and performance specialist. Repository untouched. Scratch files in
`SCRATCH/agentwork/perf-specialist/`. All Lean runs went through `flock … runlimited.py`.
Total experiment CPU about 3.5 CPU-minutes (sum of the MEASURE lines below, plus gdb overhead).

Status labels: MEASURED (my experiment; MEASURE line cited), SOURCE (checked in the shipped
toolchain sources, `.lean` files or exported binary symbols), CONJECTURE (estimate, basis given),
UNVERIFIED (recalled, not checked).

**Caveat on sources:** the toolchain ships **no kernel C++ source** (`src/lean/kernel/` is empty).
Facts about kernel internals therefore come from (a) the Lean-side sources (`Lean/AddDecl.lean`,
`Lean/Elab/Tactic/Decide.lean`, `Init/Prelude.lean`, `Lean/Meta/WHNF.lean`), (b) demangled symbols
of `libleanshared.so`, (c) gdb stack samples, and (d) black-box timing.

---

## 1. Kernel facts

### 1.1 GMP-accelerated `Nat` functions on literals
- SOURCE: `Init/Prelude.lean` docstrings say "overridden in both the kernel and the compiler" for
  `Nat.add`, `Nat.mul`, `Nat.pow`, `Nat.decEq`/`Nat.beq`, `Nat.ble` (`Nat.decLe`), `Nat.sub`;
  `Init/Data/Nat/Gcd.lean` for `Nat.gcd`. The kernel binary exports `type_checker::reduce_nat`,
  `reduce_bin_nat_op`, `reduce_bin_nat_pred`, `reduce_pow`, `reduce_shiftLeft`. It also contains the
  string "Nat.pow exponent is too big", so `reduce_pow` has a size guard. The elaborator's mirror
  (`Lean/Meta/WHNF.lean:1019-1032`) lists add, sub, mul, div, mod, pow, gcd, beq, ble, land, lor,
  xor, shiftLeft, shiftRight.
- MEASURED (`ops.lean`, 4000-bit operands, each check about 1 ms or less, all 10 theorems 5.2 ms in
  total): add, div, mod, gcd, beq, ble, land, `>>>`, `<<<` and `<` all run at GMP speed.
  MEASURE: wall=0.8s cpu=0.8s rss=1025MB.
- MEASURED: `Nat.log2` is **not** accelerated. `Nat.log2 (2^4000+…)` took 31 ms in the kernel,
  about 7.7 µs per bit, so it is unfolded step by step (`ops2.lean`). `Nat.sqrt` of an 8000-bit
  number took 100 ms (`ops3.lean`).
- SOURCE: Nats below 2^63 are unboxed scalars (`LEAN_MAX_SMALL_NAT = SIZE_MAX >> 1`, `lean.h:1615`).
  All 61-bit keys are therefore scalars. Only `m^3` and `3^j` become GMP objects.

### 1.2 How `decide +kernel` is elaborated
- SOURCE (`Lean/Elab/Tactic/Decide.lean:117-131`): `doKernel` builds the proof
  `of_decide_eq_true (h : decide p = true)` with `Eq.refl`, then calls `mkAuxLemma` with
  `Elab.async := false`. This adds an auxiliary theorem. The kernel then has to check
  `decide p ≡ true` by definitional unfolding (whnf / lazy delta).
- SOURCE + MEASURED: `mkAuxLemma` keeps a **per-module cache indexed by the statement's type**. Three
  theorems with an identical statement cost one kernel check (3.35 s, `VAc0x3.lean`, first version).
  Batch statements must differ, for example by carrying the batch index.
- The elaborator does not evaluate the instance (it does so only to diagnose a failure). The cost is
  pure kernel time.

### 1.3 Kernel caches and their lifetime
- SOURCE (symbols): `type_checker::state::state(environment const&)`; `type_checker::cache_success`
  and `cache_failure` (def-eq cache); an `unordered_map<expr,expr>` probed from `whnf_core`; infer
  functions with an `infer_only` flag. From memory, not checked: separate whnf_core, whnf and
  infer caches (two infer modes) and an equivalence manager, all held in the `state`. UNVERIFIED in
  detail.
- MEASURED: **nothing is reused across declarations, and the memory is released after each one.**
  Three different theorems, each running the same `run init [c0]`, took 3.27 s, 3.17 s and 3.16 s.
  Peak RSS was 1804 MB, the same as for one theorem (1797 MB). (`VAc0x3.lean`;
  MEASURE: wall=12.3s cpu=12.8s peak=1804MB.) So the caches live for one declaration.
- MEASURED (8 gdb stack samples during the k20 check, `samples.txt`): 4/8 samples were inside the
  `unordered_map<expr,expr>` lookup called from `whnf_core`. Of the other 4, one each was in
  `environment::get` (via `reduce_recursor` → `is_non_rec_structure`), `environment::find` (via
  `unfold_definition` → `is_delta`), `object_ref` destructor / `dec_ref`, and `instantiate` →
  `get_loose_bvar_range`. Interpretation (CONJECTURE): the time goes to many small whnf steps, and
  each step pays for cache probing on a table that only grows. Big-number arithmetic is not the cost.
- MEASURED: **memory grows linearly with kernel time inside one declaration, at about 0.12–0.14 GB
  per kernel-second.** Core-only k20 prefixes, with a 1.39 GB process baseline (data elaborated, no
  theorem; `VA0.lean`):
  | prefix | kernel s | peak RSS | RSS − baseline | GB / kernel-s |
  |---|---|---|---|---|
  | c0 (500 recs) | 3.4 | 1.80 GB | 0.41 | 0.12 |
  | c0+c1 (1000) | 7.63 | 2.38 GB | 0.99 | 0.13 |
  | all (1302) | 13.5 | 3.07 GB | 1.68 | 0.124 |
  | prototype B (§3) | 6.47 | 2.31 GB | 0.92 | 0.14 |
  The old numbers fit the same line. k24 (Mathlib import): 34.6 s → 5.7 GB. k30 was killed at
  11.8 GB after about 96 s. With a baseline of about 1.4 GB, 34.6 × 0.124 + 1.4 = 5.7 GB.
  CONJECTURE: every intermediate term reached by whnf stays in the caches until the declaration ends.

### 1.4 Parallelism
- SOURCE (`Lean/AddDecl.lean:156-176`): with `Elab.async` (the default on the command line) the
  kernel check runs as a task: `BaseIO.mapTask checkAct env.checked`. Each check is chained on the
  previous environment's `checked` task, so kernel checks inside one file are **sequential**.
- MEASURED: in `V1.lean` with async on, five theorems used cpu=4.0 s over wall=4.0 s, so there was
  no CPU parallelism inside one file. (The profiler's per-theorem times under async are misleading
  because they overlap. Use `set_option Elab.async false` to profile.)
- Separate modules are separate `lean` processes under `lake build`, so they can check in parallel.
  Lake's default job limit was not checked (UNVERIFIED). This machine has 4 cores and 15 GB RAM.

### 1.5 Literal data: elaboration, .olean size, loading
- SOURCE: `.olean` files are compacted regions loaded with `mmap` (`Lean/Environment.lean:1767-1796`).
  Read-only pages are shared between processes, but the pages a process touches count in its RSS.
- MEASURED: `ICLCert/Data/K20.olean` is **6.05 MB for 1302 records (about 4.6 KB per record)**,
  from 47.9 KB of source. The `List Rec` literal with `OfNat` numerals is about 100 times larger than
  the text. Linear extrapolation to 3.07 M records gives about 14 GB of .olean (CONJECTURE), which is
  not usable.
- MEASURED: a literal balanced BST of 1000 nodes (two numerals per node) gives a 350 KB `.olean`
  (about 0.3 KB per node) and elaborates in 74 ms (`W2.lean`). With a factor list per node
  (`Proto.lean`, 1224 nodes) elaboration takes 778 ms, about 0.64 ms per node. List and pair
  literals are the expensive part.
- Kernel type-checking of the data definitions themselves is negligible (a few ms).
- The M61 module stores data as `include_str` strings that the unverified parser reads. That is
  fine for `native_decide` but unsuitable for the kernel: the kernel would have to run `String`,
  `ByteArray` and the parser by unfolding (CONJECTURE, not measured). Kernel data must be `Expr`
  literals, ideally produced by a metaprogram with raw literals (`mkRawNatLit`) instead of the
  `OfNat` elaborator (untested).
- Mathlib import adds about 1.8 GB baseline RSS (k20: 4.8 GB with Mathlib against 3.07 GB core-only;
  MEASURED difference). Kernel-check modules should import only core and the checker. Apply
  `checkCert_sound` in a Mathlib module that only uses the finished theorems.

## 2. Why the current single-declaration check blows up

Operation counts per certificate, from a Python replica of `ICLCertCore`
(`py/count.py`, same control flow; MEASURED counts):

| k | records | sum splits | prod splits | lb calls | lb without a claim | trie levels walked (find) | insert levels | selfFrom iterations | td iterations | divisors |
|---|---|---|---|---|---|---|---|---|---|---|
| 20 | 1302 | 1,428 | 3,925 | 10,707 | 5,478 | 79,494 | 12,737 | 39,683 | 18,220 | 10,253 |
| 24 | 1962 | 2,164 | 8,107 | 20,543 | 9,862 | 177,379 | 23,110 | 98,066 | 43,103 | 19,913 |
| 30 | 6542 | 7,400 | 42,972 | 100,745 | 43,106 | 1,047,779 | 101,636 | 582,193 | 239,008 | 98,503 |
| 40 | 25933 | 28,037 | 353,762 | 763,599 | 228,610 | 10,226,449 | 485,059 | 4,574,779 | 1,029,885 | 756,803 |

Unit costs in the kernel (MEASURED micro-benchmarks, `V1`, `V4`, `V5`, `W`; core-only, async off):
- `selfFrom` iteration (`if 3^r < c`, structural recursion on fuel 256): **about 45–50 µs**.
  1000 calls × 38 iterations took 1.87 s; 200 calls × 116 iterations for v ≈ 2^61 took 1.15 s.
- The same loop with `Bool` primitives (`cond`, `Nat.blt`, `Nat.pow`) took 1.44 s (1.3× faster).
  Written with a raw `Nat.rec` it took **0.64 s (2.9× faster, about 17 µs per iteration)**.
- `tdLoop` iteration: **about 7.7 µs** (100 × 245 iterations, 189 ms). Trial division of every
  q < 2^16 factor is cheap: about 0.14 s at k20, about 1 % of the time.
- Trie level, with the trie **built inside the kernel by `insert`** and then looked up: **about 75 µs
  per level, find plus its share of insert**. 1000 keys of about 2^61 with 1000 lookups took 9.4 s;
  keys of about 2^20 took 3.1 s, so cost is proportional to depth.
- A literal balanced BST lookup (1000 keys of about 2^61, depth about 10) took **417 ms (structural)
  or 291 ms (raw `rec`) for 1000 lookups, about 25–40 µs per node**. That is 22–32× cheaper than the
  in-kernel-built depth-62 trie on the same keys.
- An empty `List.range'`/`all` loop costs about 40 µs per element.

Decomposition of the 13.5 s core-only k20 check (CONJECTURE: unit costs × counts):
- Trie, including the lazily built state: about 92 k levels × about 37 µs ≈ 3.4 s, about 25 %. This
  is a lower bound: the same lookups are about 3.7× cheaper in the BST prototype (§3).
- `selfFrom`: 39.7 k × about 45 µs ≈ 1.8 s, about 13 %. Variant VB replaced the search with
  bisection, which takes about 9 iterations always: 96 k iterations, 15.8 s (slower), which confirms
  about 41 µs per iteration.
- Trial division: about 0.14 s.
- The rest, about 8 s, is per-split and per-claim overhead: `Decidable` instance chains for `if`,
  `∧` and `decide`; `HAdd`/`HMul`/`OfNat` instance unfolding before `reduce_nat` fires; match
  compilation (`match_1` with motives); `brecOn`/`below` for every structural recursion (SOURCE:
  `#print` shows `selfFrom` and `Trie.find?` are `Nat.brecOn`/`Trie.brecOn` terms); list building in
  `divisorsOf` (`flatMap`/`map`); and state threading through `run`/`step`/`Option` matches.

So per split it costs about 2.5 ms core-only at k20 and about 3.2–3.4 ms at k24. It grows with k
because of deeper keys and longer `selfFrom` runs.

**Memory**: the kernel caches everything for the whole declaration (§1.3), so peak memory is
about 1.4 GB + 0.124 GB × kernel-seconds. A single declaration over the whole certificate cannot
fit. The 3.8 ms per split measured with Mathlib is mostly the kernel's per-reduction overhead of
about 1–5 µs per whnf step, multiplied by about 10–40 reductions per source-level operation. It is
not GMP arithmetic.

## 3. A micro-prototype of the better shape (measured)

`Proto.lean` (k20, 1224 distinct claims). The claims are stored once as a **literal balanced BST**.
A single `allT tbl tbl` walks every entry and checks it against the whole table. There is no state
threading and no in-kernel insert. The arithmetic is the same as `claimOK`, with `Bool` primitives
in the loops and structural recursion. (Pratt records and the final `lb N` check are omitted:
7 small primes at k20, negligible.)
- **6.47 s against 13.5 s** for the current checker on the same records (2.1× faster). Peak RSS
  2.31 GB. MEASURE: wall=8.7s cpu=8.6s.
- Soundness route (sketch, CONJECTURE until proved in Lean): every lookup in a claim check for `m`
  is for a value `< m` (sums: x ≤ m/2 and m − x < m; products: 2 ≤ d, d² ≤ m ⇒ d < m and m/d < m).
  Strong induction on `m` then shows that every table entry is a true lower bound, provided every
  entry the lookup can return is checked. Check by walking the tree itself, so the BST ordering
  invariant is not needed for soundness. Pratt records are handled the same way (q < p).
- Consequence: claims are **independent**. Any partition into declarations or modules is valid.
  Each batch theorem has the form `allIn tbl batch_i = true`. Batches can be checked in parallel
  modules, and no intermediate state has to be materialised as a literal. In contrast, family A
  (checkpointed state) would need a literal state of about 2.9 M entries in every checkpoint
  declaration, plus an O(size) comparison to establish `run S_i c_i = some S_{i+1}`. That is the
  wrong shape for this kernel.

## 4. Cost model and estimates (all CONJECTURE)

Basis: the unit costs in §2, the record counts in the brief (3.07 M records, about 4.08 M sum
splits, about 27.8 M product splits, so 31.9 M splits and about 64 M lb calls), and per-split costs
measured at k20 and k24.

| item | current checker | prototype B (measured shape) | B + optimisations |
|---|---|---|---|
| per split, k20 | 2.5 ms (measured) | 1.2 ms (measured) | – |
| per split, k61 | 5–8 ms (deeper trie, longer `selfFrom`; growth seen from k20 to k24) | 2–2.5 ms (BST depth about 22 against 10 at k20) | 0.5–1 ms |
| per Pratt record | about 2–5 ms (powMod about 60 iterations × about 40 µs × (1+#q)) | same | same |
| bytes per record (.olean) | about 4.6 KB (measured, `List Rec`) | about 0.3–0.65 KB per table node (measured) | about 0.1–0.2 KB with raw literals / packed factor lists (untested) |
| memory per kernel-second | 0.124 GB/s (measured) | 0.14 GB/s (measured) | similar |
| **total kernel CPU, k=61** | **about 45–70 CPU-h**, single declaration impossible (TB of RAM) | **about 18–22 CPU-h** | **about 4–9 CPU-h** |

"Optimisations" means:
- (a) `selfFrom` replaced by a certificate hint for λ(v) checked with one GMP comparison
  (`3^(r−1) < v^3` ⇒ λ(v) ≥ r; a wrong hint only causes failure). This removes about 6 iterations ×
  45 µs per lb at k40 levels, more at k61.
- (b) Loops written over `Bool` primitives, with raw recursors (`Nat.rec`, `T.rec`) instead of
  `brecOn` (measured 2.9× on the loop). These definitions are kernel-only (`noncomputable`), so keep
  the compiled checker separate for `native_decide` and prove the two equal, or prove the raw one
  sound directly.
- (c) BST lookup (depth about 22) instead of the 62-level trie.
- (d) Raw literals and no `OfNat`/`HAdd` wrappers, so `reduce_nat` fires immediately.
- (e) Data produced by a metaprogram rather than by the term elaborator, which takes about 0.64 ms
  per node with factor lists: about 30 CPU-min for 2.9 M nodes if done naively.

**Chunk size for under 4 GB per process**: peak ≈ baseline (about 1.4 GB core-only) + mmapped table
pages touched (up to about 1 GB for a 2.9 M-node table at about 0.3 KB per node) + 0.13 GB ×
kernel-seconds. That allows **about 10–12 kernel-seconds per declaration**, roughly 5–10 k splits
(about 300–1000 claims at k61 densities) with B+opt, or about 2–5 k splits with prototype B. That
gives about 4–8 k batch declarations. Group them into about 50–100 modules so that lake can run 4
(this machine) or more processes in parallel. Within a module, declarations are checked
sequentially and memory is released between them (measured), so the module count governs
parallelism and the per-declaration size governs peak memory. Wall time ≈ CPU / cores, for example
about 1.5–2.5 h for B+opt on 4 cores (CONJECTURE).

## 5. Weaknesses and open points of this analysis
- Unit costs come from micro-benchmarks of 1000 elements. Cache-table growth may make per-step cost
  rise with declaration size (per-split cost rose from 2.5 ms to about 3.3 ms between k20 and k24).
  Small declarations limit that growth, but the k61 extrapolation could still be off by 2–3×.
- k61 per-split costs assume an average lookup depth and `selfFrom` length that I did not measure on
  k61 data (I was not allowed to generate it). Run `py/count.py` on one real k61 chunk to replace
  these guesses with counts.
- The cache mechanism is inferred from symbols, 8 stack samples and the linear memory law. It is not
  confirmed in kernel C++ source, which is not shipped.
- The soundness argument for the global-table design is a sketch, not a Lean proof.
- Pratt-record cost was not measured in the kernel. At k20 all primes are below 2^16. The estimate
  of about 2–5 ms is based on powMod iteration counts × about 40 µs.

## MEASURE lines relied on
```
ops      wall=0.8s  cpu=0.8s  peak=1025MB
ops2     wall=1.0s  cpu=0.8s  peak=944MB   (log2 31.1ms)
ops3     wall=1.0s  cpu=0.8s  peak=1204MB  (sqrt 100ms)
E0_k20   wall=14.9s cpu=15.2s peak=3024MB  (type checking 12.6s)
V1 sync  wall=4.2s  cpu=4.2s  peak=1555MB  (1.87s / 125ms / 1.15s / 189ms / 40.5ms)
V4       wall=13.7s cpu=13.6s peak=2773MB  (187ms / 3.1s / 9.4s / 164ms)
VA       wall=15.7s cpu=16.1s peak=3065MB  (13.5s)
VB       wall=18.1s cpu=18.8s peak=3372MB  (15.8s)
VA0      wall=2.8s  cpu=3.3s  peak=1387MB  (no theorem)
VAc0     wall=5.8s  cpu=6.4s  peak=1797MB  (3.4s)
VAc01    wall=10.3s cpu=10.7s peak=2383MB  (7.63s)
VAc0x3   wall=12.3s cpu=12.8s peak=1804MB  (3.27s / 3.17s / 3.16s)
V5       wall=11.1s cpu=10.9s peak=2432MB  (1.44s / 643ms / 8.17s)
W        wall=2.0s  cpu=1.9s  peak=1376MB  (417ms / 291ms)
W2 olean wall=1.0s  cpu=0.9s  peak=1304MB  (350,512 bytes)
Proto    wall=8.7s  cpu=8.6s  peak=2312MB  (6.47s)
sample   wall=21.0s cpu=16.6s peak=3058MB  (gdb, 8 samples)
```

## Round 2 (cross-challenge of the primary pilot's cost model; about 50 CPU-s of experiments)

Scratch: `SCRATCH/agentwork/perf-specialist/r2/`. I read `ICLCert/KPilot/{Core,Load}.lean`,
`Gen/K40/{Data,M_0000}.lean`, `k61.out`/`k61b.out`, and `lean-specialist.md` §cost.

### R2.1 New measurements
| file | what | result |
|---|---|---|
| `M1.lean` t1 | pilot `startK` (Core.lean:104-107) + `selfFrom`, **table hit** (base 78 ≥ λ = 76, v ≈ 2^40), 1000 calls | 610 ms → **0.57 ms per lb call** after subtracting the 41.5 ms loop (t0) |
| `M1.lean` t2 | same with the shortcut `match Nat.ble c (3^base) with \| true => base \| false => startK c base` | 101 ms → **0.06 ms per call (9.5× cheaper)** |
| `M1.lean` t3 | pilot `startK`, miss (base 1) | 624 ms → 0.58 ms per call |
| `M2.lean` t4 | guess computed once, 8-step bracket | 669 ms. No gain: the duplicate `guessK` at Core.lean:105/106 is already cached by the kernel |
| `smaps.sh` | `/proc/PID/smaps_rollup` 3.5 s into the same 1200-call kernel check: core-only module against `import ICLCert.KPilot.Gen.K20.Data` (which pulls in `import Lean`) | core: RSS 1008 MB, Private_Dirty 584 MB, Shared_Clean 419 MB. **Lean: RSS 2078 MB, Private_Dirty 595 MB**, Private_Clean 788 MB, Shared_Clean 695 MB |
MEASURE lines: M1 wall=2.4s cpu=2.2s; M2 cpu=1.5s; MemCore cpu=12.9s / 5.4s; MemLean cpu=13.5s / 5.8s.
All are MEASURED.

### R2.2 The "2.3 GB `import Lean` per process" finding is mostly accounting, not physical memory
MEASURED: `import Lean` adds about 1.07 GB of RSS but only **about 11 MB of anonymous (dirty) memory**.
The rest is clean, file-backed, mmapped `.olean` pages. CONJECTURE (standard Linux semantics, not
tested with 4 concurrent processes): those pages live in the page cache **once** for all concurrent
processes, and under pressure the kernel can drop and re-read them instead of OOM-killing. PSS
summed over a *single* process charges it the whole mapping. So the pilot's "limits parallelism"
conclusion overstates the cost. Avoiding `import Lean` in chunk modules is **not** a top
optimisation. I disagree with the primary here. Still to measure: run 4 chunk processes
concurrently and read total `MemAvailable` drop, not summed RSS or PSS.

Memory budget on 4 cores / 15 GB (CONJECTURE, built from measured parts): shared file pages once,
about 1.1 GB (Lean) + 0.55 GB (data olean) + core ≈ 2 GB. Per process: about 0.6 GB anonymous
baseline + 0.13 GB per kernel-second of the current declaration (round-1 law; memory is released
between declarations). With 2 GB reserve: (15 − 2 − 2)/4 ≈ 2.75 GB per process, so **about 15
kernel-seconds per declaration at most; plan for 8–10 s** given model error. Consistency check: the
pilot's 260-claim declarations that reached 8.9 GB imply about 50–60 kernel-seconds; its 24-claim
slices at 4.4 GB RSS (about 2.1 GB of it shared or baseline) imply about 15 s.

### R2.3 Is the linear model (0.53 s/module + 6.6 ms/claim + 3.4 ms/product split + 9.3 ms/Pratt) justified?
- **Linear in work: yes, if declarations are small.** Kernel cost per elementary step is roughly
  constant within a declaration. Growth of the ever-growing caches causes mild superlinearity:
  2.5 → 3.3 ms per split from 13 s to 35 s single declarations (round 1). A model fitted on
  similar-sized declarations transfers only if the k=61 chunks are the same size. They are, if the
  rule below is followed.
- **Depth bias (the shallower sub-table).** The k=61 sample was checked against a sub-table of
  depth about 11. The full G has 1.66 M entries (depth about 21) and P has about 0.16 M + small
  primes (depth about 18). Measured lookup cost is about 25–40 µs per BST node (round 1, `W.lean`).
  That adds about 10 levels × 2 lookups ≈ +0.6 ms per split, plus about 0.3 ms per factor lookup.
  Over 18.5 M splits that is about **+3 CPU-h**.
- **Sum-split coefficient was dropped.** The pilot calls it "not identifiable", so it is absorbed in
  the other terms. A sum split costs the same two `lbK` calls as a product split. If those calls are
  not in the per-claim term, add 2.55 M × about 3 ms ≈ **+2 CPU-h**.
- **Sampling.** 8 claims per 4-bit band cannot represent the heavy tail: deps per claim have 99th
  percentile 79 and maximum 9214 (`k61.out`). The model is linear in splits, so the tail matters
  only for memory: a 9214-lookup claim is about 10 s of kernel time and must be sliced.
- **The model hides the λ cost.** `lbK` costs about 0.57 ms per call (measured, M1) on top of the
  lookup. With about 37 M lb calls (2 × 18.5 M splits) that is **about 6 CPU-h, about one third of
  the 18 h**.
- Revised estimate for the pilot as written: **about 21–24 CPU-h** (CONJECTURE: 18 h + depth + sums).
  This agrees with my round-1 18–22 h and the lean specialist's 19 h. The three were derived
  independently; agreement is not proof.

### R2.4 Best optimisations, by measured payoff
1. **Skip the guess on table hits** (shortcut above). Measured 0.57 → 0.06 ms per hit. At least
   41 % of lookups need the claim (k61 stats: 21.47 M need_one + 2 × 2.33 M need_both of 63.7 M
   lookups). On the table workload that is about 15 M hits × 0.51 ms ≈ **−2 CPU-h**. Soundness is
   unchanged: `c ≤ 3^base` means `selfFrom` returns `base` anyway.
2. **λ hints for misses.** Add λ-only entries for the about 1.5 M looked-up keys that have no claim
   (3.18 M distinct lookup keys against 1.65 M needing a claim). The stored r is used only after the
   check `3^(r−1) < v^3`, so every lb becomes one find plus 1–2 GMP comparisons. Combined with item 1,
   about 37 M × 0.5 ms ≈ **−5 CPU-h**. The cost is a table of about 3.2 M entries (+1 level, about
   +450 MB of olean). Basis: t1/t2 (measured) × counts. Payoff CONJECTURE.
3. **Raw recursors / `List.all` everywhere for the inner loops** (`sumsFrom`, `divisorsOf`,
   `selfFrom`, `guessK`). Measured 2.9× on a `selfFrom` loop (round 1 V5). The pilot measured 7×
   for `List.all` against structural tree recursion. Overall CONJECTURE: 1.3–2×.
- Not recommended as a priority: avoiding `import Lean` (R2.2).
- With items 1–3: about **8–12 CPU-h**, about 3 h wall on 4 cores. My round-1 4–9 h was optimistic
  because it did not price the per-claim P lookups at depth 18. The lean specialist's 10 h is
  consistent.

### R2.5 Chunk-by-estimated-cost rule
- **Per-claim cost:** est(claim) = 6.6 ms + 3.4 ms·#prod + 3.4 ms·#sum + 0.3 ms·#factors, plus a
  depth correction of 0.03 ms × (depth − 11) per lookup. Re-fit on the first full-depth modules.
- **Packing:** pack claims greedily into declarations with Σest ≤ T = 8 s. Slice any claim with
  est > T (`all_of_take_drop` over its divisor list or sum range).
- **Pratt records:** 9.3 ms each, in their own declarations.
- **Modules:** group declarations into modules of equal estimated total (about 10–20 min each,
  so ≥ 32 modules for 4 workers). Schedule largest-first.
- **Safety cap:** a hard RSS cap per process; a declaration that hits it is re-sliced, not retried.
- **Validation:** after the first 4 modules, compare measured against estimated time per module.
  If the error is > 30 %, re-fit before continuing.
