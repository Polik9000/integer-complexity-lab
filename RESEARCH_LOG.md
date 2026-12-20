# RESEARCH LOG

Append-only. Newest entry at the bottom. Each entry: date, who (human lead / Claude Chat /
Claude Code / reviewer), what was done, findings with statuses, decisions, failures, next steps.

---

## 2026-11-25: Project bootstrap (Claude Code)

**Done**
- Inspected the environment: cloud container, Python 3.13, gcc 13, 4 cores, 15 GB RAM. GitHub
  is reachable through the connector as the lead's account; the `gh` CLI token there is invalid.
  Lean 4 v4.35.0 was installed from the GitHub release (the official Lean release host is blocked).
- Created the repository structure, CLAUDE.md (rules, evidence statuses), README, RESULTS,
  RESEARCH_QUESTIONS, BIBLIOGRAPHY, docs (workflow, GitHub plan, skills), templates.
- Implemented and tested: a strict expression parser, an exact ‖n‖ table (Python + C,
  cross-checked), a peel upper-bound search, a certificate format and verifier, and a Lean core with
  kernel-checked certificates (36 pytest tests pass, `lake build` OK).
- Vetted skills from 4 sources. Installed 3 third-party skills and wrote 4 project skills (docs/SKILLS.md).
- Wrote the Claude Chat project instructions and knowledge package (`claude-project/`).

**Benchmark re-validation** (details: research/2026-11-25-m61-benchmark-brief.md)
- The 127-ones claim comes from PR #4 on the GitHub board `math-market/integer-complexity-m61`
  (opened 2026-10-02, **open, not merged**). The board's baseline is 150. The "116" is
  ⌈3 log₃ N⌉, the generic lower bound.
- The PR #4 expression is valid: 127 ones, value 2^61 − 1. It was checked with our own parser and in the
  Lean kernel (no axioms). `COMPUTATIONALLY VERIFIED` + `FORMALLY VERIFIED` (R-0003).
- EXP-0001: our own peel search found an independent 127-ones expression in ~5 s (R-0005).
- No better bound found anywhere we looked. Status of ‖N‖: open in [116, 127].
- Sanity checks of the exact table against the literature all pass (R-0100, R-0101).

**Failures / notes**
- Peel searches with wider r but small d got worse (128–129). Recorded in research/failed-approaches.md.
- `oeis.org` and `release.lean-lang.org` are blocked from the cloud container.

**Proposed decision (awaiting the human lead)**
- Reframe the primary target from "beat 127" to **RQ-1: determine ‖2^61 − 1‖ exactly** (He's
  single-target algorithm), with RQ-3 (defect-based lower bounds) and RQ-2 (‖2^k − 1‖ table) as
  companions. The next step is reading He 2024 in full and Altman 2016/2019, then planning EXP-0002.
  No expensive computation until the plan is approved.

## 2026-11-25: Decision: primary research target (human lead)

**Decision:** The human lead approved reframing the primary target from "beat 127" to
**RQ-1: determine ‖2^61 − 1‖ exactly**. RQ-3 (defect-based lower bounds) and RQ-2 (a table of
exact ‖2^k − 1‖) are companions. RQ-4 ("fewer than 127 ones") is kept only as bounded side
experiments.
**Alternatives considered:** keep "beat 127" as the main goal (rejected: heuristic results only,
no endpoint; see brief §6).
**Also:** the lead approved publishing the repository as public `Polik9000/integer-complexity-lab`.
It was created and `main` was pushed on 2026-11-25.
**Next step:** a literature step: read He 2024 §3–4 in full and Altman 2016/2019, then write an
EXP-0002 plan (implementation and validation of He's single-target algorithm) for approval.

## 2026-11-25 (afternoon): RQ-1 literature step and exact pilot (Claude Code)

The lead asked for: He's algorithm and proofs studied in full, assumptions and costs verified,
alternatives explored, independent checks against literature, ≥ 2 alternative strategies, and an EXP plan
with CPU/RAM/risk estimates. No long or paid computation.

**Literature** (notes in `research/lit-He2024.md`, `research/lit-AltmanZelinsky2012.md`)
- He 2024: the single-target O(n^0.6154) bound is worst-case and driven by α ≤ 4.125. The finite-n use of
  the additive-part lemma needs the explicit inequality, which the paper leaves asymptotic. The code is public
  (GPL), uses the same budgeted-DFS idea, and reports no runtimes.
- Altman–Zelinsky 2012 Thm 1.6 (classification of δ < 1) gives **‖2^61−1‖ ≥ 117** with a short proof.
  We checked Thm 1.6 against our exact table for n ≤ 4·10⁸: exactly the 420 predicted numbers.

**Key insight.** With a verified upper bound U, any additive split x + y of n needs x·y ≤ 3^{(U−1)/3}.
For N with U = 127 that means x ≤ ~94. So an exhaustive budgeted search is tiny compared with
He's worst case.

**EXP-0002 (cheap, ~6 min CPU in total).** Implemented `algorithms/exact_single.py` with a written
correctness proof (`research/proof-exact-search.md`). Results:
- Matches the exact table on 314 values, and **all 38 published values of Iraids Table 3** (k ≤ 39).
- **‖2^61 − 1‖ = 127** (117 s), plus new values ‖2^k − 1‖ for 40 ≤ k ≤ 60.
- Status: `COMPUTATIONALLY VERIFIED`, **provisional**, because there is only one implementation.

**Blocked:** compiling and running He's GPL code as an independent replication was refused by the
sandbox's safety policy. We'll ask the lead for explicit approval. Not worked around.

**Plan:** `research/2026-11-25-rq1-strategy-and-exp0003-plan.md`. Four strategies (S1 independent
replication, S2 certificate plus independent checker, possibly in Lean, S3 defect theory, S4 He's interval
DP). EXP-0003 steps with cost and risk estimates. Interesting follow-ups: ‖2^64 − 1‖ (tests Iraids'
Observation 2, predicted 132), and the A(k) structure (RQ-9).

## 2026-11-25 (afternoon, cont.): EXP-0003 step 3, independent replication with He's code (Claude Code)

The lead approved building and running Q. He's GPL solver in the sandbox, by a decision card. We
built `hqztrue/integer_complexity@742e8c5` (`single.cpp`, unmodified) with a small Linux driver
(renames `main` and `_init`), and ran `calc_single(2^k − 1)` for k = 2..61.
**Result: 60/60 values agree with EXP-0002 (42 overlaps) and Iraids Table 3 (38 overlaps). ‖2^61 − 1‖ = 127.**
That took 17 s in total, 2.6 s for k = 61, about 45× faster than our Python search.

Reading the source showed that He's lower bound is stronger than Selfridge. It hard-codes the families of
defect < 1 and gives every other number one more. If that list were incomplete, the error could only make
values too large, so the agreement with our Selfridge-only search is still meaningful.

R-0007 and R-0201 move from "provisional: one implementation" to "two independent implementations". They are
not `PROVEN`. The certificate (step 2) and external review (RP-0002) remain.

## 2026-11-25 (afternoon, cont.): Lead's review of PR #2 and follow-up fixes (Claude Code)

The lead reviewed PR #2 and agrees with the conclusion: "strongly supported by two independent implementations".
The lead asked for four fixes, then for the certificate work. Done:
1. `run_he.sh` now **asserts** the upstream SHA-256, aborting with exit 2 on a mismatch (tested with a modified copy). It
   asserts again after the build.
2. PR description: removed the stale "provisional" wording.
3. `research/proof-exact-search.md`: a new status table. The Theorem is a *conditional* correctness theorem, and
   its proof is self-checked only. Nothing in the note is labeled `PROVEN` until RP-0002. We also wrote out
   the missing E(k) induction for Lemma 1 (previously TODO), with a new test of its inequalities for k ≤ 300.
4. Sensitivity run: He's code with the defect < 1 pruning switched off by a one-line patch to a copy
   (`he_naive_lb.patch`; upstream untouched). It gives the **same 60 values**, k = 61 in 3.58 s.

Decision recorded (lead): **don't extend the table to larger k** until the certificate architecture is specified.
Next: specify the certificate format and an independently implemented checker for 2^61 − 1.

## 2026-11-25 (afternoon, cont.): certificate architecture and the first lower-bound certificate (Claude Code)

The lead asked us to prioritize a certificate-producing search with an independent checker, and to keep larger k
on hold until the architecture is specified.
- **Spec:** `research/2026-11-25-certificate-architecture.md`. The claims are G(m, j) "‖m‖ > j", each with its full
  factorization and Pratt primality records. The checker recomputes every split itself, so no hints are needed (Theorem C).
  Trust base: Lemmas 1–2, Theorem C, the checker, and the table as a *lower* bound.
- **Table cross-check:** our C table and He's independent table (Fuller's algorithm, dumped via our driver) are
  byte-identical for n ≤ 10⁸ (SHA-256 34dbc4da…).
- **Implementation:** `certificates/lower/check_lower.py` (169 lines, stdlib only) and `algorithms/certificate_emit.py`.
  13 tests, including mutation tests.
- **Result:** the certificate for ‖2^61 − 1‖ > 126 has 1.12M records and is 13 MB gzip. It took 220 s to generate. The checker
  **accepted** it in 56 s. The same certificate with its root raised to > 127 is rejected.
- Status of R-0007: `COMPUTATIONALLY VERIFIED` with a checkable certificate. It is still **not `PROVEN`**, because there has been no
  external review of the checker and the proofs (RP-0002 is next) and no Lean version.
- We did not run anything for larger k.

## 2026-11-25 (evening): EXP-0004 independent proof audit (Claude Code + five subagents)

The lead asked for an independent, skeptical audit of ‖2^61 − 1‖ = 127 and a Lean roadmap, with independent agents
(math, implementation, adversarial, Lean, literature). The branch is `research/exp-0004-proof-audit`, based on `main`
`b7d85c9` (PR #4 merged). Record: `research/EXP-0004-independent-proof-audit/`.
- **Reproduction:** 54 tests pass. The EXP-0003 certificate regenerates byte-identically (except the header commit) and is
  accepted (4 min 13 s).
- **Mathematics:** no error found. Lemma 1, Fact S and Theorem C are now kernel-checked in Lean (PoC, no `sorry`), along with
  ‖1023‖ = 22 end to end (R-0008, `FORMALLY VERIFIED`). Lemma 2 is worded loosely about factors of 1 (fixed in the audit's
  write-up).
- **Checker bug F1 (critical for the tool, no effect on the result):** `check_lower.py` accepts false claims when a factor prime
  is a JSON float (demonstrated: ‖4·3^33‖ > 103). Three agents found it independently. The real certificates contain only
  integers. The checker was left unchanged as instructed; a strict xfail test documents the hole. Also found: m = 1 with T ≤ 0
  (M1), unbound verdict header fields (F2), and weak tests (mutants survive).
- **New:** a second, strict checker, and a **table-free certificate** (3,068,111 records, 31 MB gzip, only ‖1‖ = 1 assumed). Both
  checkers accept it. The 10⁸ table is no longer in the trust base.
- **Literature:** no published exact ‖2^k − 1‖ for k ≥ 40 and ~~no formalization of integer complexity~~ found (the formalization part is **corrected** in the next entry). The upper bound 127
  is not new (board PR #4; Iraids 2012 Thm 8). No priority claimed.
- **Status:** R-0007 stays `COMPUTATIONALLY VERIFIED`, not `PROVEN`.
- **Next (recommended):** harden `check_lower.py` (separate PR, needs the lead's OK); RP-0002; Lean M2/M3 (decide whether to use
  Mathlib); then `native_decide` (M5) and a plan for a kernel-only run (M6, ≈ 1–3 CPU-days, estimated).

## 2026-11-25 (late evening): EXP-0004 correction, prior Lean formalization (Claude Code)

An external audit forwarded by the lead found a prior public Lean formalization of integer complexity:
`BrettKnox/open-problems-lab`, `OpenProblemsLab/IntegerComplexity.lean`, commit `e899b51` (2026-08-20). It covers ‖n‖,
Selfridge's bound, ‖3^k‖ = 3k and ‖2^n‖ = 2n for n ≤ 9, plus defect and stability. We inspected its source (we did not build it).
Our claim "no formalization of integer complexity exists" is **retracted** in EXP-0004 (literature §6, README, disagreement
log D8). What remains, as "not found" only: Theorem C, a verified certificate checker, exact values that need more than
Selfridge's bound, and anything about 2^61 − 1. Process lesson recorded in `research/failed-approaches.md`.

## 2026-11-25 (night): EXP-0004 follow-up: reproduction, Lean with Mathlib, second independent review (Claude Code)

The lead asked for the follow-ups to the external audit (PR #5 stays a draft; nothing merged).
- **Novelty, corrected again.** An independent literature reviewer found google-deepmind/formal-conjectures (Lean definition of
  ‖n‖ and the split lemma, 2025-06-30) and facebookresearch/atlas-lean (Selfridge-type bounds, recursion, 2026). The primary agent
  read both at the stated commits. Literature §7; no priority is claimed for anything.
- **Checker hardening** is in a separate PR (#6, EXP-0005). This branch's certified checker is unchanged.
- **Reproduction.** `tools/run_tablefree.sh` from a clean checkout: 3,068,111 records, body byte-identical to the first run (only the
  header's commit field and gzip metadata differ); accepted by the version-1 checker, the strict checker and v2; the root raised
  to > 127 is rejected by the strict checker and v2.
- **Lean (`lean-cert/`, Mathlib v4.35.0).** Kernel-checked: checker soundness, divisor completeness, Pratt via `lucas_primality`,
  and ‖2^20 − 1‖ > 41, ‖2^24 − 1‖ > 49. ‖2^61 − 1‖ > 126 is checked **via `native_decide`** (≈ 100 s), rebuilt independently from
  the reproduced certificate. New R-0009 (`FORMALLY VERIFIED`) and R-0010 (`COMPUTATIONALLY VERIFIED`, native_decide).
- **Second review round** (math, programming/security, Lean, literature): no false certificate accepted, no mathematical error.
  Disagreements D9–D16 recorded. The brief given to the Lean builder had wrong values for ‖2^24 − 1‖, ‖2^30 − 1‖ and ‖2^40 − 1‖
  (from memory; D16); the repository's EXP-0002 values (50, 63, 82) were confirmed.
- R-0007 status unchanged (`COMPUTATIONALLY VERIFIED`); it gains evidence item (5).
## 2026-11-25 (late evening): EXP-0005, lower-bound checker hardened (Claude Code)

The lead asked for a separate PR that fixes the EXP-0004 audit findings in the checker, without touching
PR #5 (the audit stays a draft and documents version 1 as it was).
- `certificates/lower/check_lower.py` is now version 2. It accepts only exact `int` values (floats, `NaN`,
  `Infinity` and booleans are rejected). It rejects duplicate keys and extra fields. It requires `m ≥ 2` and
  `T ≥ 1`, and the last claim must be the target claim. The CLI must be given the expected target, claim and
  table SHA-256, and the header must match them. Every failure is a `REJECTED` verdict. The mathematical checks are unchanged.
- `tests/test_check_lower_hardening.py` has 72 tests: every exploit, a split-by-split battery, Pratt negatives
  that depend on the prime record, 14 source mutants (all killed) and the committed corpus of 39 audit certificates.
- Results (EXP-0005): all 38 known false or malformed certificates are rejected. Both genuine certificates for
  ‖2^61−1‖ > 126 are accepted with the expected statement pinned. The table-free certificate with its
  root raised to > 127 is rejected.
- `experiments/EXP-0003-independent-verification/run_cert.sh` now passes the expected statement and compares the
  verdict line exactly.
- R-0007 keeps its status (`COMPUTATIONALLY VERIFIED`). Version 2 still needs an independent review.
- (later the same night) An independent programming/security review of v2 found no accepted false certificate, but three unsound
  mutants that survived the tests and two short DoS inputs. Fixed: four new mutants killed (18 in total), battery extended,
  reject-only resource guards (p^e or partial product above m, more than 2^20 divisors), table sanity checks (c[1] = 1,
  c[v] ≤ 3·bitlen(v) − 2). The spec's Lemma 2 sentence (false as worded, found by the math reviewer) is corrected. Both genuine
  certificates are still accepted and the > 127 variant rejected. 135 tests pass.

## 2026-11-26: PR #6 merged; PR #5 brought up to date (Claude Code)

The lead merged PR #6 (checker v2). On the EXP-0004 branch, `main` was merged in; `tools/run_tablefree.sh` and
`tests/test_exp0004_strict_checker.py` now call `check_lower.py` with the expected statement (v2 CLI), and the strict
xfail that documented F1 became a normal test that passes. No other change; R-0007 unchanged.

## 2026-11-28: EXP-0006, design of a kernel-only proof of ‖2^61 − 1‖ > 126 (Claude Code + six subagents)

The lead asked for a feasible, independently challenged architecture for a kernel-only `LowerBound (2^61 - 1) 127`,
with bounded pilots only. Record: `research/EXP-0006-kernel-only-m61/`.
- **State verified first:** PRs #5 and #6 are merged (`main` = `44b35bf`). The table-free certificate was regenerated
  from committed files (body SHA-256 `ba70b22d…`, third time identical) and the Lean data hash `a562ff00…f56ce2` and all
  32 per-chunk hashes reproduced (also independently by the reproducibility reviewer).
- **Agents:** Lean, proof audit, mathematics, performance, adversarial, reproducibility/security; neutral brief, two
  rounds (independent proposals, then cross-challenge). Four of six independently proposed the same family.
- **Chosen: Architecture D** — claims and primes as fixed literal tables; each entry checked against the whole table with
  lookups guarded below its value; soundness by strong induction on the value (`ICLCert.K.kcert_sound`, kernel-checked).
  No record order, state or checkpoints; thousands of independent `decide +kernel` pieces. A (checkpoints) rejected
  (≥ 0.39 M live claims per boundary must be literal state); B kept only as a fallback.
- **Pilot, kernel only:** ‖2^20−1‖ ≥ 42, ‖2^30−1‖ ≥ 63 (the single-declaration check had died here at > 11.8 GB),
  ‖2^40−1‖ ≥ 82; axioms [propext, Classical.choice, Quot.sound]; k=20 re-checked by leanchecker, nanoda and con-leche.
  New R-0011 (`FORMALLY VERIFIED`).
- **Found along the way:** `Nat.log2` is not kernel-accelerated; tree recursion 7× slower than `List.all` over a
  flattened list; per-process RSS double-counts shared .olean pages (limiter now sums PSS).
- **Estimate for k=61 (CONJECTURE):** 18–30 CPU-h as piloted, ≈ 8–15 CPU-h with the cheap optimisations, ≤ ≈ 5 GB per
  process, ≈ 550 MB data olean; one independent re-check of similar cost. Exact workload: 1,664,219 claims, 15.9 M product
  splits, 161,681 Pratt records.
- **Security:** `#print axioms` alone is bypassable/forgeable (adversarial, measured); an `OfNat Nat 127` instance in a
  generated module swaps the statement past every checker — fixed by a pinned `Target` module importing only `Basic`
  (implemented; swap rejected). Lake does not rebuild on changed data files read at elaboration — fixed by a size+FNV
  guard in the loader (implemented). Our claim that a skipped assembly piece fails to type-check was **false** (proof
  auditor): it is silently re-evaluated (still sound); linter planned.
- **Budget:** pilots ≈ 35 CPU-min, slightly above the 30-min cheap guideline (killed/failed attempts); no k=61 kernel run.
- **Statuses:** R-0007 and R-0010 unchanged (`COMPUTATIONALLY VERIFIED`).
- **Next (recommended):** optimisations + generator linters, k=40 audit rehearsal (cheap); external review
  (`external-review-package.md`); then a written k=61 plan for the lead's explicit decision.

## 2026-11-29: EXP-0007, hardening Architecture D and the K40 audit rehearsal (Claude Code + five subagents)

The lead asked to make Architecture D production-ready for k = 61 without running k = 61. Record:
`research/EXP-0007-kpilot-hardening/`. Branch `research/exp-0007-hardening-k40` from main `a6c6c19` (verified).
- **K40 guard gap fixed:** regenerated with the stale-data guard; all 68 data files byte-identical; only `Data.lean` changed.
- **Generator 2.0.0:** strict validation derived from the producer (header, types, ranges, factorizations, Pratt,
  duplicates, end count, last claim), deterministic manifest, `SHA256SUMS` over everything; legacy output byte-identical.
  **Linter:** allow-list grammar, assembly completeness, cost budgets, `--regen`. **Loader:** guard mandatory, path
  whitelist, canonical decimals. 80 generator/linter tests.
- **Axioms:** `scripts/AxiomCheck.lean` (out of process) enforces exactly {propext, Classical.choice, Quot.sound}, pinned
  types, the pinned target's value/module/imports and definition fingerprints of `Basic`; negative controls rejected.
  **CI:** K30 required; whitelist and controls enforced; `leanchecker` over the CI closure; required `lean` context is now
  an aggregate of `lean-core` + `lean-cert` (branch protection not changed); manual `k40-audit` workflow.
- **K40 audit (MEASURED):** clean build 1,105 CPU-s (max 5.36 GB); `finalK40 : TargetK40`, exact axioms; `leanchecker`
  32/32 modules (1,415 CPU-s); 37 MB export accepted by **nanoda** (895 CPU-s) and **con-leche --jobs=1** (1,825 CPU-s);
  negative controls (statement swap, raised root claim, one-byte data change, planted axiom, sorry, wrong pins/target/
  fingerprint) all rejected for the expected reason. Failed first: AxiomCheck (script bug), `leanchecker` in one process
  (killed > 9.5 GB), con-leche with default jobs (killed > 9 GB) — each diagnosed and re-run once. Final script validated
  single-pass on K20; its one failure was a false positive in the new shadow-olean scan, fixed afterwards (not re-run in full).
- **Optimisation:** skip-on-hit `lbF` + cost-balanced leaves + `Checked` pieces (`kcertF_sound`, kernel-checked):
  K40F 703 vs 1,105 CPU-s (−36 %), 2.19 vs 5.36 GB (same session). Lazy per-pair test rejected (measured +69 %).
- **Agents:** two rounds, ≈ 45 findings, two successful audit bypasses against the EXP-0006 pipeline (elaborator rewrite
  of statements; kernel skip via `-D` option), both now caught; open: self-certifying pins without branch protection,
  same-name olean shadowing for in-process tools. Same model family: not external validation.
- **Statuses:** R-0007, R-0010 unchanged (`COMPUTATIONALLY VERIFIED`); R-0011 evidence extended (scope unchanged); new
  R-0012 (`FORMALLY VERIFIED`, optimised checker; K40F not replayed). k = 61 estimate stays `CONJECTURE`
  (≈ 11–20 CPU-h build with `lbF`, ≈ 25–70 CPU-h audited). **No k = 61 run, no k = 61 tables generated or loaded.**
- **Budget:** ≈ 2.5 CPU-h primary + ≈ 14 CPU-min agents (medium class, under the written plan `k40-audit-plan.md`).
- **Next (recommended):** independent external review (package ready; nobody contacted); with the lead's go-ahead, the
  full-depth heavy-claim measurement (k61-readiness §5); then a separate k = 61 execution plan for the lead's decision.

## 2026-12-10..14: EXP-0008, certified ‖2^k − 1‖ for k = 62..67 (Claude Code, no subagents)

The lead's prompt lifted the 2026-11-25 hold on k > 61 and approved ≤ 6 CPU-h. Record: `experiments/EXP-0008-mersenne-k62plus/`. Branch
`claude/exp-0008-mersenne-k62plus-fcs7gl` from `origin/main` (`21162a6`).
- **Premises checked:** PR #8 was already merged (so "do not base on it" holds only in the sense that nothing of EXP-0007 was touched); the push-allowed
  branch name differs from the prompt's; both in `BLOCKED.md` (B-1, B-2). `git push` was refused (403) until the lead reconnected GitHub (B-4, resolved).
- **Baseline:** pytest 222 passed; k = 61 regenerated with the parameterised driver: body SHA-256 `ba70b22d…9f59`, 3,068,111 records, tampered copy rejected at line 3068112: identical to EXP-0004.
- **Scaling (k = 55..61, all tools):** CPU of one certified k grows ≈ 1.30 per k (fit over 13 points; EXP-0004's 1.42 was too high), depends on A(k) (±30 %).
- **Results:** ‖2^k−1‖ = 128, 130, 132, 135, 137, 140 for k = 62..67, each with two agreeing implementations, a table-free certificate accepted by `check_lower.py` v2 and
  `check_lower_strict.py`, both rejecting the root-raised copy, and a `verify.py`-accepted expression (for k = 62, 64 the peel bound was not tight; the expression was rebuilt from the exact search).
  k = 68, 69: 141, 144 from the two solvers only (`CONJECTURE`, no certificate). K_max = 67; stop: the model predicted ≈ 87–97 CPU-min for k = 68 and ≈ 80 remained.
- **Observation:** ‖2^64−1‖ = 132 equals the Observation-2 value from our own plan note (source not re-read); Iraids' Cor. 2 bound is tight at k = 64..69 (H = Hamming weight, our reading).
- **Failures / incidents:** the background job was killed twice while the session was idle (k = 59 and 60 re-run from scratch; the lost partial runs are not in the totals; harness-managed background jobs fixed it). My first waiter script matched its own command line (killed). No disagreement, no rejection of a genuine certificate.
- **Budget:** ≈ 5 CPU-h of 6 (per-k sum 298 CPU-min + ≈ 3 CPU-min one-offs; the CPU of the two killed first attempts (k = 59 and 60) was not measured and is not in the rows; worst case ≈ 22 CPU-min, so the total is ≤ ≈ 5.4 CPU-h). RSS ≤ 1.2 GB. Disk ≈ 1.4 GB.
- **Statuses:** new R-0203..R-0206; R-0007, R-0010, R-0201, R-0202 unchanged.
- **Next:** see `BLOCKED.md` B-5 and the README's recommendation (faster checker before going beyond k ≈ 72).

## 2026-12-14: Iraids et al. 2012 read from the source; RP-0002 prepared; B-6 proposal (Claude Code)

Stacked on EXP-0008 (PR #9). No computation beyond seconds; nothing sent or published.
- **Source read:** arXiv:1203.6462v1 and the journal PDF (hashes in `research/lit-Iraids2012.md`). Cor. 2 defines H(n) verbatim as the
  binary Hamming weight, with ⌊log₂ n⌋. Our formula ⌊log₂ k⌋ + popcount(k) − 3 reproduces all 38 printed values of Table 3's bound column
  (script: compare against the column for n = 2..39; all equal). Observation 2: ‖2^(2^k) − 1‖ = 2·2^k + k − 2 "for all 0 ≤ k ≤ 5";
  so 132 for 2^64 − 1 is its k = 6 case. Two slips in the source: false at k = 0 as printed (‖1‖ = 1), and "Theorem 2" where Cor. 2 is meant.
- **Labels:** R-0206 superseded by R-0207 (k = 64 case of Observation 2 and Cor. 2 tightness at k = 64..67 `COMPUTATIONALLY VERIFIED` +
  `LITERATURE`; k = 68, 69 part `CONJECTURE`). New H-0003 (Observation 2 for all j ≥ 1, `CONJECTURE`). EXP-0008 README, RQ-2, RQ-9,
  BIBLIOGRAPHY, BLOCKED (B-5c resolved) and the 2026-11-25 plan note updated with dated notes. Full Cor. 2 tight set in k = 2..69:
  {2, 3, 4, 5, 8, 10, 11, 16, 17, 32, 33, 34, 64..69}.
- **Upper bounds re-checked** for k = 62..69 with `verify.py` and with an independent `ast`-based evaluator: all correct.
- **RP-0002** (`review-packages/RP-0002-mersenne-k62-69/`, flattened `RP-0002-mersenne-k62-69.md`): claims C1–C3, certificate reasoning,
  checkers inlined, data appendix with body hashes and expressions. Not sent; who reviews is the lead's decision.
- **B-6:** proposal `research/2026-12-14-b6-label-policy-proposal.md`: exact values from pruned searches need a lower-bound certificate for
  `COMPUTATIONALLY VERIFIED`; R-0201 k = 55..61 already have certificates (EXP-0008 scaling rows); recommended: certify k = 40..54
  (≈ 7 CPU-min, extrapolated). Not applied; R-0201 gains a note only.

## 2026-12-14: B-6 rule adopted, k = 40..54 certified (Claude Code)

The lead delegated both open decisions. (1) The label rule for pruned searches is now in CLAUDE.md §4: an exact value needs a
verified expression **and** an accepted lower-bound certificate (with a rejected tampered copy) for `COMPUTATIONALLY VERIFIED`.
Option (B) ran: `run_k.py` for k = 40..54 at commit `fc558be`; all 15 values equal EXP-0002/0003, both checkers accept, both reject
the tampered copies, `verify.py` accepts all expressions. CPU 13.7 CPU-min (+ ≈ 1 for tables; the estimate of 7 was low by ≈ 2×).
Rows: `experiments/EXP-0008-mersenne-k62plus/results_k40-54.jsonl`; certificates (≤ 3.2 MB) not committed. R-0201 now meets the
rule (status unchanged, evidence completed); R-0204 stays `CONJECTURE`. (2) RP-0002 stays unsent; a reviewer-profile note was added
(§8). The Claude Chat knowledge package is rebuilt from CLAUDE.md by `claude-project/build_knowledge_package.sh`; the uploaded copy
predates this rule.

## 2026-12-15: RP-0002 status and accuracy fixes (Claude Code)

Documentation only; no computation, no status change in RESULTS.md.
- RP-0002 was sent on 2026-12-14 to two researchers (names kept out of the repository until they agree). The README said
  "Not yet sent" and "nobody has been contacted"; both updated.
- §7 said the Lean checker had only been run for k = 61 via `native_decide`. Wrong: the kernel alone has checked certificates for
  k = 20, 24, 30, 40 (R-0009, R-0011, R-0012); k = 61 is `native_decide` only (R-0010). Corrected.
- §7 now also says that He's solver ran upstream in EXP-0008, i.e. with its defect < 1 list (Altman–Zelinsky 2012, Thm 1.6), while
  the Selfridge-only run covers k ≤ 61 (EXP-0003); and that the certificate is emitted by `ExactSearch` through a hook
  (`gen_table_free_cert.py`), so the generator is not separate from the solver (it stays untrusted).
- Flattened package regenerated with `review-packages/flatten.py` (same include list).

## 2026-12-18 · EXP-0009, Mersenne root structure, rank certificates and mixed digits

Started from main `3a50dea` after reviewing the Mersenne work through EXP-0008, the earlier audit and the status rules.
[Research report in Czech](research/2026-12-18-mersenne-rank-cs.md) · [reproducible protocol, measurements and digests](experiments/EXP-0009-mersenne-rank/) · [sources](BIBLIOGRAPHY.md).

- `de173ef` introduced the ranked search, binary replay and upper expressions. `29d7f44` added the construction tests. `8ba3c6d` added the one-sided closure checker and the short Lean proof. `9e4796a` checked the proposed digit moments by forward propagation. `fb81ddf` archived the main runs and added the Fermat witnesses.
- R-0208–R-0212. The two Cole factors cost 58 and 84. Both legacy checkers and both new checkers reject false raised bounds. Every optimal M67 root adds one, the predecessor is solid, and the M67 value stays 140. M68 and M69 move from `CONJECTURE` to `COMPUTATIONALLY VERIFIED` under B-6. The EXP-0008 historical checker metric remains unchanged. The six subproducts containing the seventh Fermat number have no saving. All exactness claims in this paragraph have computational status.
- R-0209. Lean verifies the short lower bounds 130 and 129 for M67 and its predecessor with only propext and Quot.sound. All eleven new upper expressions depend on no axioms. The Python lower checkers have no Lean proof of soundness. No change to the M61 kernel project.
- R-0213–R-0214. Separate Fibonacci terms require at least 1,488 ones. Positive pairings and modulus 134 failed to be competitive on M67. A preliminary fixed-defect approach had growing lists and was abandoned. An exploratory small-case assertion was discarded and replaced by full-set boundary comparisons. See [failed approaches](research/failed-approaches.md). Mixed exponent constructions give strict savings for 70..127. Proposed general arguments for repunit slope and [H-0004](hypotheses/H-0004-rare-tight-exponents.md) await review. H-0003 remains open.
- Rechecked the 18 lower body digests, witness regeneration, archived pins, seed controls, core Lean build, axiom report and kernel replay of both new modules. The existing Architecture D manifests, five linter regenerations and shared definitions matched. The unchanged separate Mathlib project was not rebuilt locally. No exact Mersenne search above 69, no release assets or submissions.

## 2026-12-19 · RQ-9, independent review of the D1 coefficient

[Audit in Czech](research/sparse-exponents/F-d1-audit/REPORT.md) · [Independent verifier](research/sparse-exponents/F-d1-audit/verify.py) · [Tests](tests/test_sparse_exponents_d1.py)

- Reviewed D1 at `6115634` in #16 and the separate D1 entry in synthesis E at `62d59f0` in #17. Commit `d34638f` reconstructs the D1 potential independently. All 20,160 local inequalities, the span 7.459621, and the numerical bounds for both routes are `COMPUTATIONALLY VERIFIED`. Eight tests passed. The old A potential fails at state 5 for 166/125.
- Both mathematical implications are `PROVEN` with that finite input. The quota method A works with the D1 witness. The original D1 proof also passes, including cycle independence, transfer of a fixed ordering to a digit, and conditioning on the exact weight. On the layer of 3r bits and weight r, the saving exceeds 2r/125 outside an exponentially small fraction.
- This review leaves the source branches and central statuses unchanged. No formal verification, new large exact search, or priority claim.

## 2026-12-19 · RQ-9 and H-0004 · Independent priority review G

- Reviewed [E at 62d59f0](https://github.com/Polik9000/integer-complexity-lab/commit/62d59f0ca8ad8e1309e49e47d6f2b5e417a49604). The [report](research/sparse-exponents/G-priority-review/REPORT.md) separates internal precedence in A and D2 from external priority. [Source checks](research/sparse-exponents/G-priority-review/SOURCES.md) give the weighted digit estimate as a consequence of Shmerkin's Theorem 1.11. No earlier sufficient exponent construction was identified. Priority remains `UNVERIFIED`.
- [G1 and G2](research/sparse-exponents/G-priority-review/FINITE.md) are implications from finite checks at 78c815b (`COMPUTATIONALLY VERIFIED`). Direct repricing fails in the specified residue model and on all 527 binary-ternary pairs. In a separate grid, 322 of 14,854 bases remain undecided. See [failed approaches](research/failed-approaches.md) for limitations.
- Replayed G and E's finite verifier. The Python suite passed 254 tests, including eight new checks. No change to a conjecture, a result status or an exact value. No submission or author contact.
- A final check located the original Mauduit–Sárközy Theorem 2 (1997). Subtracting the two word counts gives exponential precision for a fixed odd modulus on the target layer. The size restriction still excludes a linear number of base-D digits. The [literature record](research/sparse-exponents/G-priority-review/SOURCES.md) gives the calculation.

## 2026-12-19 · RQ-9 · Manuscript draft H

[Manuscript and package](papers/mersenne-binary-weight/README.md) · [Czech guide](papers/mersenne-binary-weight/guide-cs/PRUVODCE.md) · [Integration plan](papers/mersenne-binary-weight/INTEGRATION-PLAN.md)

- Verified the heads of #13–#19 against the requested SHAs (all match; all open). Started from #19 (`9edd72d`) and merged #14, #15, #16 and #18 as an integration rehearsal; the only conflict was this log. Applied E's checker patch to A's `certificate.py` and added a regression test that fails without the patch.
- Wrote a 10-page English LaTeX manuscript for the 166/125 result, using D1's proof path as audited by F (cycles + Chebyshev for the fixed block, exponential tilt for the digits). The quota route of A is a remark: same finite input, so not independent computational evidence. Proposition 3.2 is credited to Shmerkin's Thm 1.11 and not claimed as new.
- Wrote an independent exact checker `papers/mersenne-binary-weight/code/verify_drift.py`; it regenerates the D1 vector with the same SHA-256 as F (`dd1a01d7…`), checks all 20,160 inequalities with integer bit lengths, rejects four tampered copies and checks every constant of §5 (`COMPUTATIONALLY VERIFIED`). `trees.py` evaluates ~2,900 explicit trees for Lemmas 2.1–2.3.
- Added a Czech proof guide, a referee dossier, a human-review checklist, an AI-use record and a journal-policy check (INTEGERS requires author-written wording; LMS allows disclosed AI use incl. proofs). Theorem status unchanged: `PROVEN` from a `COMPUTATIONALLY VERIFIED` input by AI audits only; novelty `UNVERIFIED`. Nothing was sent to anyone; nothing merged.

## 2026-12-20 · RQ-9 · Manuscript H, revision 2 (internal review)

[Response to the review](papers/mersenne-binary-weight/REVIEW-RESPONSE.md) · [AI-use record](papers/mersenne-binary-weight/AI-USE.md) · [Integration plan](papers/mersenne-binary-weight/INTEGRATION-PLAN.md)

- Incorporated an internal ChatGPT review of `84f51d1` (not stored in the repository). It found no gap requiring a weaker statement; Theorem 1.1, Corollaries 1.2–1.3 and the coefficient 166/125 are unchanged. Fixed quantifiers (k ≥ 2; rarity of equality only for max(η, 41/125) ≤ h/n ≤ 1 − η), the cycle record in §5, the shared-higher-bits argument in §6, and the readings of Steinerberger, Shriver, Amano, Mauduit–Sárközy, de la Bretèche–Stoll–Tenenbaum and Zelinsky. Bibliography corrected against Crossref/arXiv where noted.
- Corrected the AI history: stages A–G ran in ChatGPT with Astra (per the project lead); D1 and D2 were phases of one conversation; the cycle route was audited directly only by F (and rewritten by H). The previous entry's wording "independent checker" means a separately written program; both checkers were written by AI.
- `trees.py` now uses explicit checks (valid under `python3 -O`) and compares division runs on u and Dq+u for all orderings (195,120 comparisons). `verify_drift.py` adds the checks 1/(6(b+1)) = 1/600066 < 10^-6 and c > 10^-6, the right-hand sides, the admissible-prime counts 15,290/4,639/231 and the s = 1590 example; the paper test pins these numbers (`COMPUTATIONALLY VERIFIED`).
- Removed notes on private correspondence from the public guide and checklist. CDM is not accepting submissions and the JIS moratorium continues (checked 20 Dec 2026). Statuses unchanged: theorem proved from a `COMPUTATIONALLY VERIFIED` input by AI checks only; novelty `UNVERIFIED`; no human review. Nothing merged, published or sent.

## 2026-12-20 · RQ-9 · Manuscript H, revision 3 (follow-up internal review)

[Response, section 7](papers/mersenne-binary-weight/REVIEW-RESPONSE.md)

- A second internal ChatGPT review of `0f276e0` (not stored in the repository) found no gap; Theorem 1.1, the corollaries, the proof path and 166/125 are unchanged. Clarified that Lemma 4.1 bounds the conditional expected step cost given the state (one transition from s = 1590 costs +0.183710), that the rarity statement concerns equality in the Balodis bound, the density types in the introduction, the largest-layer formula for both parities, Remark 5.3 (matrix Q, factor m in D) and the scope of the two checkers. Altman–Zelinsky 2012 pages 1093–1125 added (OpenAlex).
- Corrected the reversed inequality 1/600066 > 10^-6 in the code text; the paper test now pins the smallest-prime counts, the global minimal slack (38 at state 1590, p = 2) and runs `trees.py` under `python3 -O`. Reproduction commands no longer contain a placeholder. Dossier, checklist, guide, AI-use record and integration plan updated. Statuses unchanged; no human review; nothing merged, published or sent.
