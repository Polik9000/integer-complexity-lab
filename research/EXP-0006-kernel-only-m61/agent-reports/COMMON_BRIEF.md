# Common brief for EXP-0006 specialist agents (read fully before starting)

## Project
Repository: REPO (git, branch ccr-47a62b74-7qgnpd == main 44b35bf).
Read `CLAUDE.md` first (rules, evidence statuses). Integer complexity ||n|| = least number of 1s to write n with + , * and
parentheses. Target: N = 2^61 - 1 = 2305843009213693951. Known: ||N|| = 127. The upper bound is kernel-checked in Lean.
The lower bound `IntegerComplexity.LowerBound (2^61 - 1) 127` (i.e. ||N|| > 126) is checked in Lean **only via
`native_decide`** (`lean-cert/ICLCert/M61/Native.lean`), which adds a compiler-trust axiom. The project wants a proof of
`LowerBound (2^61 - 1) 127` that depends only on the Lean kernel and the standard axioms
`propext, Classical.choice, Quot.sound` (no `native_decide`/`Lean.ofReduceBool`, no `sorry`, no custom axiom, no `unsafe`,
no `implemented_by`/`extern` in anything the kernel must trust).

## Files you must read
- `lean-cert/ICLCertCore.lean` (executable checker, Init only), `lean-cert/ICLCert/Sound.lean` (soundness proof,
  `checkCert_sound`), `lean-cert/ICLCert/M61/{Native,Data,Negative}.lean`, `lean-cert/ICLCert/Test/*.lean`,
  `lean-cert/IntegerComplexity/{Basic,PoC/Selfridge,PoC/Checker}.lean`, `lean-cert/scripts/gen_lean_data.py`,
  `lean-cert/README.md`, `lean-cert/logs/*`
- `research/2026-11-25-certificate-architecture.md` (certificate spec, Theorem C)
- `research/EXP-0004-independent-proof-audit/` (README §7, lean-formalization-roadmap.md, adversarial-review.md)
- `RESULTS.md` (R-0007, R-0009, R-0010)

## Facts established so far (measured)
- Certificate (table-free; only ||1|| = 1 assumed): 3,068,111 records = 2,906,430 claims + 161,681 Pratt prime records,
  ~4.08 M sum-split checks and ~27.8 M product-split checks. Text data 98,141,241 bytes,
  SHA-256 of concatenated chunks a562ff007fb281efcd09baf0e427cdf14b7950836eddc704d5d3b8d8b7f56ce2.
- `native_decide` on the whole thing: ~110 s. Kernel (`decide +kernel`) single declaration: k=20 (1,302 records) 13.6 s,
  peak ~4.8 GB; k=24 (1,962 records) 34.6 s, 5.7 GB; k=30 (6,542 records) killed at >11.8 GB, still growing.
- Previous rough extrapolation: >= 34 CPU-hours for a kernel-only k=61 run, memory the real blocker.

## The question for this milestone
Design a *feasible* architecture for a kernel-only proof of `LowerBound (2^61 - 1) 127`. Candidate families the lead
named (you must evaluate them, and you are encouraged to propose others):
- A. Chunked checkpoint declarations: split the records into declarations, each establishing a verified intermediate
  checker state that the next consumes.
- B. Per-claim (or per-batch) theorems with explicit dependencies on earlier claims (a certificate dependency DAG).
- C. Alternative verified certificate formats / representations that reduce kernel work or memory while keeping a
  soundness theorem.
Do not assume the current checker implementation is the right formalization architecture.

## Rules for you
- Work independently. Form your own proposal before looking for anyone else's opinion. Identify weaknesses of your own
  proposal explicitly. Do not treat any other agent's agreement as evidence.
- Do NOT edit, commit, or push anything in the repository. Write your report to
  `SCRATCH/agents/<your-role>.md`.
  Scratch files go in `SCRATCH/agentwork/<your-role>/`.
- Every mathematical or technical claim in your report gets a status: PROVEN / MEASURED / LITERATURE (with exact source)
  / CONJECTURE / UNVERIFIED (e.g. "from memory of Lean internals"). Claims about Lean kernel internals recalled from
  memory are UNVERIFIED unless you checked them in the Lean 4.35 source or by an experiment.
- Lean is installed: `export PATH=$HOME/.elan/bin:$PATH` (Lean 4.35.0). `lean-cert/` is already built with Mathlib.
  You may compile files with `cd REPO/lean-cert && lake env lean /path/to/your/file.lean`
  (read-only use). **Never run `lake build` or `lake update` in the repository** (other agents use it concurrently).
  Core-only experiments (`import` nothing or only `ICLCertCore`) are preferred: they are fast.
  The Lean 4 source of the toolchain (incl. kernel C++ under src/kernel if shipped, and Init/*.lean) is at
  `ELAN_HOME/toolchains/leanprover--lean4---v4.35.0/` — check facts there rather than recalling them.
- **Resource limits (hard):** every Lean or heavy run must go through
  `flock SCRATCH/lean.lock python3 SCRATCH/runlimited.py WALL_S RSS_MB -- <cmd>` with WALL_S <= 600 and
  RSS_MB <= 6000. Your total CPU budget for experiments is 10 CPU-minutes. Record every MEASURE line you rely on.
  No network downloads. Do not generate the full k=61 data.
- Small real certificates exist: `lean-cert/data/certs/k{20,24,30,40}.jsonl.gz` (spec §4 format) and text chunks
  `lean-cert/data/k{20,24,30,40}/chunk_000.txt`.
- Your final answer (returned to the coordinator) should be a <= 400-word summary; the full detail goes in your report file.
</content>
</invoke>
