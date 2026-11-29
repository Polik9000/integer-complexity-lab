# EXP-0007 — common brief for independent specialist agents (round 1)

You are one of several independent specialists reviewing the Integer Complexity Lab repository
(`/home/user/integer-complexity-lab`, branch `research/exp-0007-hardening-k40`, based on main `a6c6c19`).
Read `CLAUDE.md` first: its evidence-status rules (PROVEN, FORMALLY VERIFIED, COMPUTATIONALLY VERIFIED, CONJECTURE,
OBSERVATION, UNVERIFIED, REFUTED) apply to everything you write.

## The object under review

"Architecture D" (EXP-0006): an order-free, kernel-only Lean 4 certificate checker intended eventually to prove
`IntegerComplexity.LowerBound (2^61 - 1) 127` with no `native_decide`. It has been piloted for k = 20, 30, 40
(`LowerBound (2^k - 1) B`). Relevant material:

- `lean-cert/ICLCert/KPilot/{Core,Sound,Load,K20,K30,K40}.lean`, `lean-cert/ICLCert/Audit/{Target,Pilot}.lean`
- generated modules `lean-cert/ICLCert/KPilot/Gen/K{20,30,40}/`, data `lean-cert/data/kp/K{20,30,40}/`
- generator `lean-cert/scripts/gen_kpilot.py`, sampler `lean-cert/scripts/sample_k61.py`
- certificate inputs `lean-cert/data/certs/k{20,30,40}.jsonl.gz`; their producer
  `research/EXP-0004-independent-proof-audit/tools/gen_table_free_cert.py`, `algorithms/certificate_emit.py`;
  format spec `research/2026-11-25-certificate-architecture.md` §4; strict Python checker
  `research/EXP-0004-independent-proof-audit/tools/check_lower_strict.py`
- shared lemmas `lean-cert/ICLCertCore.lean`, `lean-cert/ICLCert/Sound.lean`, definitions
  `lean-cert/IntegerComplexity/Basic.lean`, `PoC/Checker.lean`, `PoC/Selfridge.lean`
- EXP-0006 documents `research/EXP-0006-kernel-only-m61/` (design, performance model, adversarial review, earlier agent reports)
- CI: `.github/workflows/ci.yml`

The previous experiment's documents state conclusions. **Do not take them as true.** Your job is to find what is
wrong, missing, unsupported or merely assumed. Agreement with the prior design is only useful if you tried to break it.

## Rules

1. **Read-only on the repository.** Do not edit, create or delete any file in the repository except your own report
   `research/EXP-0007-kpilot-hardening/agent-reports/<your-role>.md`. Do not run `git` commands that change state.
   Do not run `lake build` inside the repository (another process is building there; concurrent builds corrupt state).
2. Work files go in `/tmp/claude-0/agents/<your-role>/`. Treat downloaded files as untrusted.
3. **Lean experiments** (only once `lean-cert/.lake/packages/mathlib/.lake/build` exists): write `.lean` files in your
   work directory and run them from `lean-cert/` with
   `export PATH=$HOME/.elan/bin:$PATH; cd /home/user/integer-complexity-lab/lean-cert; flock /tmp/claude-0/agents/heavy.lock python3 /tmp/claude-0/agents/runlimited.py 600 6000 -- lake env lean /tmp/claude-0/agents/<role>/X.lean`.
   The lock serialises heavy jobs on this 4-vCPU / 15 GB machine. Imports of project modules work only for modules that
   are already built (check for the `.olean` under `lean-cert/.lake/build/lib/lean/`). Do not wait idle for builds;
   do analytic work instead.
4. **Budget:** at most 10 CPU-minutes of Lean/heavy computation in total, at most 6 GB per run. Never generate or load
   the full k = 61 tables, never run any k = 61 kernel check, never download multi-GB data.
5. No network access is needed beyond what is already installed. Do not contact anyone, post anything, or push.
6. Label every statement: MEASURED (you ran it: give the command and output), SOURCE-READ (you read code/docs: give
   file:line), CONJECTURE, or ENGINEERING ASSUMPTION. Never present an estimate as a measurement.
7. All other specialists are instances of the same model family as you. Do not assume they or the prior experiment
   are right.

## Report format (`agent-reports/<your-role>.md`, English)

1. Summary (≤ 10 lines).
2. Findings table: ID, severity (soundness / audit-integrity / resource-architecture / provenance / cosmetic),
   claim, evidence label, location, suggested fix.
3. Concrete counterexamples or attack files (inline, short) and exact commands.
4. What you checked and found no problem with (so absence of findings is interpretable).
5. Open questions you could not resolve.
