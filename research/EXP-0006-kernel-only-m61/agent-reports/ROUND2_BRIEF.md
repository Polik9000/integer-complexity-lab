# Round 2: cross-challenge (read after your own round-1 report is done)

All six round-1 reports are in this directory (`lean-specialist.md`, `proof-auditor.md`, `math-auditor.md`,
`perf-specialist.md`, `adversarial.md`, `repro-security.md`). Read the ones relevant to your role.

## Convergence after round 1 (NOT evidence of correctness)
Four reports independently proposed the same family: store the certificate as fixed literal tables (claims, primes),
check every entry against the whole table with lookups guarded to smaller values, soundness by strong induction on the
value (call it **Architecture D**). Differences between proposals: the lean specialist uses position-indexed trees with
per-claim index *hints*; the proof auditor uses a key trie; the perf specialist a balanced BST; the primary agent a BST
with `split` routing nodes. Families A (checkpoints) were rejected by all who analysed them; B (per-claim theorems) kept
as a fallback by the lean specialist.

## The primary agent's pilot (now in the repository, branch ccr-47a62b74-7qgnpd, not committed yet)
Files (read them): `lean-cert/ICLCert/KPilot/{Core,Sound,Load}.lean`, `lean-cert/scripts/gen_kpilot.py`,
`lean-cert/ICLCert/KPilot/K{20,30,40}.lean` (hand-written statements), generated `lean-cert/ICLCert/KPilot/Gen/K40/*`,
`lean-cert/scripts/sample_k61.py`.
- `kcert_sound : P.allB (primeChk P) = true → G.allB (claimChk G P) = true → finalOK G N B = true → LowerBound N B`
  for all trees. `claimChk G P m …` uses `lbK G m` (lookups only for keys < m); `primeChk P p …` requires `q < p` for
  every Pratt q. The tree is cut into subtree constants (`split` nodes at the top), each subtree's `allB` proved by its
  own `decide +kernel` declaration (or, for heavy subtrees, by slices joined with `all_of_take_drop`); the top is joined
  by `allB_split` proof terms (generated `Assembly.lean`).
- Data: `kdata_tree NAME "file"` (meta, `addDecl` of a raw-literal balanced BST). Factorisations and Pratt q lists are
  packed into one Nat each (base 2^64).
- Measured (all kernel-only, axioms exactly [propext, Classical.choice, Quot.sound]):
  k=20 16 s; **k=30** 126.5 CPU-s (4 modules, max process 3.9 GB; single-declaration run was killed at >11.8 GB);
  **k=40** `LowerBound (2^40-1) 82` ~14 CPU-min over 8 modules, max process 4.4 GB after slicing the heaviest chunks
  (24 claims per declaration; 260-claim declarations near m≈2^40 reached 8.9 GB and were killed).
  k=20 pilot re-checked by `leanchecker` (32.6 s), nanoda (whitelist hard error; 8057 decls OK) and con-leche (7337 OK).
  Negative control: a sampled k=61 claim with j raised by one is rejected.
- Findings along the way: `Nat.log2` is not kernel-accelerated (removed; replaced by a 9-step binary search on
  `3^r < c` whose result is verified before use); direct structural recursion over the tree (`f k a b && allB l && allB r`)
  was ~7x slower than `List.all` over an accumulator-flattened list for identical work; summing per-process RSS
  double-counts shared .olean pages (the limiter now sums PSS); each process importing `Lean` (needed by the loader)
  costs ~2.3 GB, which limits parallelism.
- Cost model fitted on 24 measured modules (8 k=40 modules + 16 k=61 sample bands): 0.53 s/module + 6.6 ms/claim
  + 3.4 ms/product split + 9.3 ms/Pratt record (sum-split coefficient not identifiable). Exact k=61 table workload
  (one entry per m, largest j): 1,664,219 claims, 2,545,842 sum splits, 15,916,550 product splits, 161,681 Pratt records
  (+ small primes). Model estimate: **≈18 CPU-hours of kernel time**; data olean ≈300 bytes/entry ≈ 550 MB.
  The k=61 sample was checked against a sub-table (depth ~11, not ~21); 8 claims per 4-bit band only.

## Your round-2 task
Attack the primary pilot and the other agents' proposals from your role's angle. Be concrete (file:line, a Lean
counterexample, a number). Say where you disagree with another agent and why. Budget: <= 3 CPU-minutes of experiments,
same limiter and lock rules as before; do not edit the repository. Append a section "## Round 2" to your own report file
and return a <= 300-word summary.
