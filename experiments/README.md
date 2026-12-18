# Experiments

One directory per experiment: `EXP-NNNN-short-name/`. Number them sequentially and never reuse a number.

## Required contents of `EXP-NNNN-*/README.md`

1. **Header table:** ID, date, question (link the RQ/H), cost class, code paths, commit.
2. **Method:** enough detail to re-implement without reading the code.
3. **Reproduce:** the exact command(s). Prefer a `run.sh` that takes a work directory.
4. **Environment** of the recorded run: CPU, cores used, RAM, OS/container, compiler and Python versions.
5. **Results:** a table of raw outcomes with runtimes. Large output files are *not* committed.
   Record their size, SHA-256 and how to regenerate them.
6. **Conclusions with evidence statuses** (CLAUDE.md §4), and a "Not shown" line.
7. **Follow-ups.**

## Cost classes

| Class | Budget | Approval |
|-------|--------|----------|
| cheap | ≤ 30 min CPU, ≤ 2 GB RAM/disk | none, just record it |
| medium | ≤ 1 day CPU on one machine, ≤ 20 GB | written plan in the experiment README, and the human lead says go |
| large | anything bigger, paid or cloud infrastructure | plan + explicit approval, including cost |

Failed or inconclusive experiments are kept and recorded the same way.

## Index

| ID | Question | Result | Status |
|----|----------|--------|--------|
| [EXP-0001](EXP-0001-m61-benchmark-reproduction/) | Reproduce ‖2^61−1‖ ≤ 127 independently | 127 found in 5 s by peel search | done |
| [EXP-0002](EXP-0002-exact-mersenne-pilot/) | Exact ‖2^k−1‖, k ≤ 61 | ‖2^61−1‖ = 127 (replicated in EXP-0003) | done |
| [EXP-0003](EXP-0003-independent-verification/) | Independent verification (replication + certificate) | Step 3: He's code agrees on all 60 values k = 2..61. Step 2: the certificate for ‖2^61−1‖ > 126 is accepted by an independent checker | steps 2, 3 done; steps 1, 5, 6 planned |
| [EXP-0005](EXP-0005-checker-hardening/) | Harden the lower-bound checker after the EXP-0004 audit (F1, F2, M1, F3–F7) | Version 2 rejects all 38 known false or malformed certificates and accepts both genuine certificates for ‖2^61−1‖ > 126 | done |
| [EXP-0006](../research/EXP-0006-kernel-only-m61/) | Feasible architecture for a kernel-only Lean proof of ‖2^61−1‖ > 126 | Architecture D (order-free tables, induction on the value) chosen; kernel-only theorems for k = 20, 30, 40; k = 61 estimated 18–30 CPU-h, not run | design + pilot done; k = 61 awaiting review and the lead's decision |
| [EXP-0007](../research/EXP-0007-kpilot-hardening/) | Harden Architecture D (generator, loader, linter, axiom whitelist, CI) and rehearse the full audit on K40 | K40 guard gap fixed (data byte-identical); strict generator + manifest + linter; exact axiom/pinned-target check in CI; K40 audited end to end: clean build, 11/11 axiom/pin checks, `leanchecker` 32/32, nanoda accepts the export, all negative controls rejected; skip-on-hit checker benchmarked on K40. k = 61 not run | done; external review and the full-depth heavy-claim measurement are next (lead's decisions) |
| [EXP-0008](EXP-0008-mersenne-k62plus/) | Certified ‖2^k−1‖ for k > 61 (RQ-2, RQ-9) | k = 62..67 certified (128, 130, 132, 135, 137, 140; two implementations + certificate accepted by two checkers + rejected tampered copy + upper-bound expression); k = 68, 69 `CONJECTURE`: two implementations only (141, 144). ≈ 5 CPU-h; growth ≈ 1.3 per k | done; K_max = 67 (budget) |
| [EXP-0009](EXP-0009-mersenne-rank/) | Can structural bounds shorten certificates and constrain optimal roots? | M67 forced +1, Lean lower 130, M68 and M69 certified, six Fermat subproducts, digit and Zeckendorf tests | done, general arguments under review |
