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

## 2026-12-23: Atlas II loop T0001 — density of unstable numbers: question, literature, censored data (Claude Code)

Branch `research/loop` (from `main` 3a50dea), draft PR #32; loop control in `master-coordinator/projects/integer-complexity-lab/loop/`.
- **Literature (read in the sources, BIBLIOGRAPHY updated with PDF hashes):** Altman's dissertation Q 5.1.11 / 6.5.1, Integers 18
  (2018) A45 §2.4 Question 2 and Thm 9; Shriver v2 Thm 2.1 (upper bounds only); Altman–Arias de Reyna v6 (text search: nothing on
  density). The "around 3 %" is empirical (n ≤ 3^15, variable horizon, lower bounds only); reconstructed as 3.75 % of n ≤ 3^14.
- **Proved (elementary):** U = ⊔ 3^i V_i and d(U) = 1 ⇔ K → ∞ in density on 3 ∤ m (R-0300); inheritance through tight products
  (R-0301). **Refuted:** closure of U under multiples (299 ∈ U, 598 ∉ U by Altman Thm 9(2); R-0302).
- **EXP-0011:** C(1..4·10⁹) built (540 CPU-s) and checked by an independent full recurrence verifier (638 CPU-s) (R-0303).
  Predictions P1–P6 for the new blocks were committed before the run (54457d8, scoring script b14c887); all six passed.
  Fixed-horizon block shares rise through b = 29 with shrinking increments (R-0305, H-0005 `OBSERVATION`). Thm 9(2) certifies
  stability for < 0.01 % of large blocks, so the data give lower bounds only. By-product: K(217697) ≥ 8 (R-0304).
- **Failures / incidents:** `/usr/bin/time` missing (first run exit 127, replaced by a Python wrapper); a 128-bit overflow in the
  exact δ < δ(107) test for C > 65 and a too short block array were found and fixed **before** the 4·10⁹ run (outputs at 4·10⁸
  byte-identical after the fix).
- **Budget:** ≈ 25 CPU-min in total, peak RSS 5.1 GiB, 4 GB scratch (not committed).

## 2026-12-23: Atlas II loop T0002 — positive lower density? Precise no-go for bounded-level certificates (Claude Code)

- **Proved (R-0306):** a certificate of instability or stability whose lower bounds guarantee defect ≤ λ exists only for n with
  δ_st(n) < λ (≤ λ for stability), and #{n ≤ X : δ_st(n) < s} = O_s((log X)^{⌊s⌋+1}) (finite covering by low-defect polynomials
  + the first-attainment bound K(n) ≤ V(δ_st(n)), n ≠ 1). All methods known to give exact C on infinite sets (low-defect
  classification, the affine recurrence of Theorem E, Altman Thm 9) have bounded level; so no density statement follows from them.
- **Refutation attempt caught a slip:** my first version said K(n) ≤ V(δ_st(n)) for all n; false at n = 1 (V(0) = 0 < K(1) = 1).
  Fixed before the result; counting unaffected.
- **Dead ends recorded** in `research/failed-approaches.md`: counting via Prop. 4.3 of Altman–Arias de Reyna v6 (exceptional set
  small only in order type), countable unions of affine families (thresholds polynomial in (ab)^c, c ≈ 18–20).
- **Exploratory (OBSERVATION):** P(d_1 > 0) for 3 ∤ n depends mainly on the defect standardized within the block; for b ≥ 22 the
  curves coincide up to 2^30; block mean defect +0.20 per doubling, sd 0.740 → 0.788.
- Outcome C (precise no-go). No computation beyond ≈ 2 CPU-min.

## 2026-12-23: corrections after review T0001 (Claude Code)

- **O1 (mandatory):** H-0005 as first written (increment bands for 14 ≤ b ≤ 29) is **REFUTED** by its own training data
  (increments 0.033, 0.233, 0.361, 0.074 for b = 14→18 at H = 1). Replaced by the true statement: monotone for 12 ≤ b ≤ 29
  (H = 1) and 12 ≤ b ≤ 27 (H = 2), bands only from b = 19. Hazard monotonicity restated with exact ranges and counts.
  P1–P6 unaffected.
- **O2–O4:** the high-school summary now says that the percentages are for numbers not divisible by 3; progress times
  were already corrected to commit times; the "8–9 %" extrapolation was removed from summaries.

## 2026-12-23: Atlas II loop T0003 — explicit witness sizes (Claude Code)

- **Finding:** every threshold of the affine recurrence (manuscript Lemma 3.1, Prop. 3.2, Cor. 3.3, Lemma 4.2) is controlled by
  a bound Λ on the defect of the node and by log(ab); the manuscript's D = C(a) + C(b) made each stage of Theorem E's
  construction exponential in the previous coefficient (tower of height ≈ R + 2). New Theorem A with explicit κ(Λ,a,b) (R-0308),
  Lemma 2.2′ (K(n) ≤ V(δ_st(n)), n ≠ 1).
- **Consequences:** single drop: log₂ log₃ w ≤ (2G+2h+3)/e + O(log) (R-0309); every pattern: log₂ log₂ log₃ w ≤ R + 9.33 h + O(log)
  (R-0310). Lower bound exponential in Δ only (R-0311). The method cannot go below a double exponential (digit separation needs
  k > 2^{Λ/e}; ∏(3^{k_i}+1) shows a digit-sum bound must be ≥ 2^r at defect r).
- **Exact minima** (R-0312): least n with first drop at step h ≤ 8 and with d_1 ≥ G ≤ 5; new: d_1(536522243) = 5.
- **Checks:** three slips found in my own refutation pass; independent subagent review of Theorem A and the single-drop bound:
  accept with minor corrections (six, all applied in 0ceb1d3). Theorem E′ reviewed by me only.

## 2026-12-23: Atlas II loop T0004 — least witnesses with two-sided bounds (Claude Code)

- Method: lower bounds from prefix minima (no censoring: a prefix of length K+m is visible for every n ≤ N/3^{K+m}); upper
  bounds from the least n whose whole pattern is decided by Altman A45 Thm 9(2); for Δ also Thm 9(3) (δ_st ≥ δ(2049) for
  unstable n ≠ 1). `witnesses.c` over the 4·10⁹ table, 80 CPU-s.
- Exact: w((2)) = 683, w((3)) = 166571, least n with Δ = 2 is 683 (R-0313). Bounds: w((0,1)) and min{K = 2} in [3019, 3641].
  Only 557,107 of 1.33·10⁹ numbers are decided, so everything else has lower bounds only; these agree with Altman's Table 1.
- H-0006 (OBSERVATION): minima grow single-exponentially. Not done: Altman's Algorithm 8 for individual candidates (cost unknown).

## 2026-12-23: Atlas II loop T0006 — orders of K_max and D_max (Claude Code)

- Upper bounds improved by inserting Konyagin–Oganesyan Thm 1 (all n: ‖n‖ ≤ C_avg ln n + o): D_max(N) ≤ (0.5552 + o(1)) log₃ N,
  K_max(N) ≤ N^{3.27+o(1)} (R-0314; previously 1.7549 log₃ N and N^{10.33}). Lower bounds with explicit constant e/2 from T0003.
- Barrier (R-0315): separation-based constructions cannot give D_max beyond e·log₂ log₃ N; ours reach e/2.
- Data (R-0316): finite record lower bounds; D_max(N) ≳ 0.24 log₃ N empirically (H-0007, OBSERVATION).
- Outcome B: gap in order unchanged (log log vs log for Δ, log log vs a power for K).

## 2026-12-23: Atlas II loop T0007 — super-polylogarithmically many unstable numbers (Claude Code)

- Lemma 1: any stable a, 3 ∤ a, with b = (a+1)/3^h, 3 ∤ b, s(b) ≥ 3 and γ(a) > s(b) gives a single drop s(b) − 2 at step h
  for a3^k + b, k ≥ κ_B(a,b) (Prop. 4.3 of the manuscript without the special shape of a).
- With Theorem A of T0003 the thresholds are linear: a = Σ 3^{ℓ_i} + 11 needs only ℓ_r ≥ A_r + 5ℓ_{r−1}, k ≥ A′_r + 5ℓ_r.
  Hence #U(X) ≫_r (log X)^{r+1} and, letting r grow like 0.077 ln ln X, #U(X) ≥ exp((0.0773 − ε)(ln ln X)²) (R-0317).
- The defect of the witnesses is ≈ θ e log₂ log₃ N, at the barrier of R-0307; the count is not (factor 2 in the exponent).
- Red team: independent subagent re-derived Lemma 1 from the path calculus before reading the proof, checked thresholds for
  r = 1..7, 3000 random tuples for distinctness, and 80/80 small stable coefficients; accept with minor corrections (applied, 3b01f57).

## 2026-12-23: Atlas II loop T0005 — iterated complexity (Claude Code)

- The reviewer's idea t_k = s(t_{k−1}) is already in OEIS A117618 (Alekseyev 2024, no proof); we give the proof (R-0318).
- s(m) for m ≤ 72 from the 4·10⁹ table agrees with A005520's 46 data terms. New bounds 2^{683/3} ≤ t_6 ≤ 2·3^{227} (A117618 records
  only t_6 ≥ 8.7·10¹¹); nothing submitted anywhere. Order log* n + O(1), elementary. Recommendation: close track F.

## 2026-12-23: Atlas II loop T0008 (self) — the exp((log log X)²) order is exact for separation methods (Claude Code)

- Elementary skeleton count: every n with δ(n) ≤ s is 3^k ∏(x_i + y_i) recursively with at most s/e sum nodes and small summands
  x ≤ 2·3^{s/3}; so #{n ≤ X : δ(n) ≤ s} ≤ (s/e+1)(8·3^{s/3})^{s/e}(log₃X+1)^{s/e+1}, uniform in s (R-0319).
- With R-0307 (certified n have δ < e log₂ log₃ n): separation-certifiable numbers ≤ exp((1.524+o(1))(ln ln X)²); T0007 gives
  exp((0.077−ε)(ln ln X)²) unstable ones among them. Sanity check against the 4·10⁸ table (`lowcount.c`).

## 2026-12-23: Atlas II loop T0010 (self) — is K linear in the defect? (Claude Code)

- Data to 4·10⁸: terminal factors divisible by 3 have ν₃ ≤ 6, maxima at the leaders of K-records. Registered H-0008
  (K(n) ≤ 2δ_st(n) − 2, n ≠ 1) with two tests before running them; both passed on the 4·10⁹ table (R-0321).
- Proven (R-0320): a terminal 3^v w′ forces a drop of w′ exactly at step v; the two forms of H-0008 are equivalent.
  No proof of H-0008: the case of a terminal leader 3^K n does not reduce.

## 2026-12-23: renumbering (Claude Code)

- My self task "T0010 (self)" (entry above, terminal valuations, H-0008) is renumbered **T0013** because the reviewer had
  created T0010 (Lean) a few minutes earlier; the folder is now `research/atlas2/T0013-terminal-valuation/`. Content unchanged.

## 2026-12-23: Atlas II loop T0012 — red team of Theorem A, T0007, T0008 and Theorem E′ (Claude Code)

- Three independent subagents in fresh contexts (no access to reviews or opposition sections; each wrote its own verdict
  before reading our text): (A) re-derived Theorem A and Corollary B from the PR #30 manuscript: hold, Corollary B loose
  (3V instead of 4V, L(b) redundant); (B) re-derived T0007 Lemmas 1–3, the counting and T0008 Theorem 1: hold;
  (C) checked Theorem E′ step by step against §5–§7 with explicit numbers for seven patterns: holds after minor
  corrections, constants unchanged.
- Corrections applied (T0003 §4: integer m, Λ_i + H_i < W_R − 1, equation reference (30), α_0; T0007: lower-bound wording
  of the low-defect count marked UNVERIFIED, log₃(c_r + 1); T0008: S_sep defined by k ≥ κ_B, n = 1 and the edge 2 → 1,
  0.155 → 0.1546) together with the mandatory review corrections for T0002, T0004, T0005, T0006.
- New: the log b part of the onset threshold is necessary with coefficient ≥ 2 (R-0322).

## 2026-12-23: Atlas II loop T0011 — beyond the separation barrier (Claude Code)

- Mapped where the exponential in the separation method comes from. Proven: the digit-weight bound is necessarily
  exponential (3^{2^r} − 1), so weight arguments cannot shrink the width; the γ-margin is genuinely exponential for c = 1
  (γ(3^{2^r} + 1) ≤ r − 1); three general no-go results (trivial bound, no arithmetic progression in U, level-s methods).
- Reduced the sum part of separation to a cost inequality (Lemma 6) and registered it as H-0009 before a held-out test;
  the test passed (0 violations on 20,447 pairs). Conditional theorem: linear thresholds would give #U(X) ≥ X^c (R-0326).
- Directions 1 and 2 of the task (non-constructive averages, inheritance through tight products) hit the same obstacle
  (Věta 3); data recorded as observations. No unconditional improvement of #U(X).

## 2026-12-23: Atlas II loop T0009 (self) — Altman's Algorithm 8 on undecided witnesses (Claude Code)

- Read and built Altman's `lowdefect` (Haskell, outside the repository); calibrated on 107 and 683. In 15-minute runs it
  decided 1787, 3643, 10929 (all drops (3,1), (5,1), (4,1)), giving w((0,0,1)) = 1787, w((0,0,0,1)) = 10929,
  w((0,0,0,0,1)) = 3643 (R-0327, CONJECTURE under B-6 with table lower bounds). 14513, 3019, 38249 (δ_st ≥ 3.8) did not
  finish; run time grows steeply with δ_st. EXP-0012: a single 2-hour run on 3019 (decides w((0,1))).

## 2026-12-24: Atlas II loop T0014 — linear separation (Claude Code)

- Proved H-0009 for all a with δ_st(a) < 1 + 12δ(2) − ε_k (≈ 2.25), from Altman–Zelinsky Thm 5.1 (read verbatim from
  arXiv:1207.4841) plus a finite check of 20 candidates (R-0328). For c ≤ 3 a violation is a tight sum a3^k = (a3^k − c) + c.
- Found and proved the opposite for the whole programme: 3^k + (3^m − 1 − 3^j) = (3^m − 1)(3^j R + 1) gives
  ‖3^k + b‖ < 3k + F(1, b) up to k ≈ 2^{s(b)−2} (R-0329). The onset of the affine recurrence is necessarily exponential in
  the defect; hypothesis (L1) of T0011 is refuted; Theorem A's exponential is sharp up to the constant in the exponent.
- The literal product part of separation also fails in the data (R-0330).

## 2026-12-24: Atlas II loop T0010 — Lean formalization of #U(X) ≥ c (log X)^{r+1} (Claude Code)

- Copied the F3 Lean library (PR #29, 3d8bf16) unchanged and added `lean/IntegerComplexity/Atlas2/` (964 lines, core
  Lean 4.35.0): logarithmic-width separation, explicit Theorem A / Corollary B, explicit Lemma C(ii), Lemma 1 of T0007,
  the T0007 family, and the counting theorem `many_unstable` with its statement in a separate file `Target.lean` (R-0331,
  FORMALLY VERIFIED; axioms propext, Classical.choice, Quot.sound). The parts were written by subagents in a scratch
  copy and rebuilt and checked here before each commit.

## 2026-12-24: EXP-0012 (Altman Algorithm 8 on 3019) did not finish (Claude Code)

- Stopped at the 2-hour background limit without output; w((0,1)) stays in [3019, 3641]. Recorded in the experiment README.

## 2026-12-24: correction to T0014 after an independent-context red team (Claude Code)

- The counterexample of R-0329 has a = 1, while hypothesis (L1) of T0011 assumes a ≥ 2, 3 ∤ a, 3 ∤ b. So only the
  a = 1 version of (L1) is refuted; (L1) itself and the route of T0011 Věta 7 are open. The earlier log entry and the first
  T0014 text overstated this. Corrected in the T0014 README, RESULTS (R-0326, R-0328, R-0329), H-0009, T0011 and
  RESEARCH_QUESTIONS. The sharpness of Theorem A (for a = 1) stands: f(Λ) ≥ 2^{Λ−1} − O(Λ). Věta 3 is also
  FORMALLY VERIFIED (Lean `dip`).

## 2026-12-24: Atlas II loop T0015 — checkable certificates of stable complexity (Claude Code)

- Wrote (via subagents, from the papers only, not from Altman's unlicensed code) an independent construction of good
  coverings S_k of B_{kδ(2)} (Altman 2015 Thm 4.10 with sound pruning; S_34 = 8,280 pairs in ~12 s), Algorithm 7 of A45 in
  two forms, and a certificate checker that always rebuilds the covering. Validated against AZ2012 Thm 5.1, all leaders
  below 4·10⁹, and Altman's own output.
- Certificates accepted: C_*(n) for 1787, 3643, 10929 (agreeing with Altman's program), and new 3019, 14513, 38249, 249779;
  tampered copies rejected. Consequences: w((0,1)) = 3019, w((0^5,1)) = 38249, w((0^6,1)) = 249779; least n with K = k for
  k = 2..7. R-0327 upgraded, R-0332 new (both conditional on cited literature and on the pruning lemmas, to be reviewed).

## 2026-12-24: Atlas II loop T0016 — (L1) fails for every fixed a ≥ 2 (Claude Code)

- Lower bound F(a,b) ≥ C_*(a) + s(b)/σ(a) (σ(a) = max digit sum of a divisor) by induction over paths; with the identity
  (3^m − 1)(a3^jR + 1) = a3^k + b it gives dips up to k ≈ 2^{2m/σ(a)} for every fixed a ≥ 2 (R-0333). So hypothesis (L1)
  of T0011 is refuted in its universal form; only the T0007-family version (b = (a+1)/3) remains open. Data for the T0007
  family (ℓ ≤ 12, r ≤ 3) show slow convergence with dips (observation).

## 2026-12-24: Atlas II loop T0017 — sharp constant (Claude Code)

- The exponent 1/e in s(n) ≤ 2^{δ(n)/e} is forced by n = 2 for any constant-free bound, so the manuscript's induction cannot
  give a better separation width (R-0334). Registered H-0010 (s(n) ≤ 2^{δ(n)+3}); its pre-registered falsification test on
  2.28 million structured numbers passed (max 2.392). If true, the onset would be 2^{Λ+O(log Λ)}, matching R-0329.
  No progress on a polynomial bound for ν₃ of terminal factors.

## 2026-12-24: Atlas II loop T0018 (self) — certified exact minima (Claude Code)

- Independent-context red team G checked the pruning rules of the T0015 covering construction: all sound; R-0332 now
  conditional only on the cited literature and the table.
- Batch certificates (one build of S_2..S_40, both Algorithm-7 implementations): 23 exact pattern minima from T0004, least
  n with Δ = 3 narrowed to {98999, 103319, 166571} and with Δ = 4 to [590399, 4721323] (R-0335). The remaining cases need
  S_41..S_44 (EXP-0013).

## 2026-12-24: EXP-0013 — coverings S_41..S_43 (Claude Code)

- Run 1 hit the virtual-memory limit (the 4 GB mmap counts); run 2 with 12 GB virtual: S_43 = 129,294 pairs in 1100 s, six
  certificates in 1594 s (about 2.1 CPU-h). All ACCEPT: the least n with Δ = 3 is 166571; four more exact pattern minima
  (27 of 31 in T0004). R-0336.

## 2026-12-24: Atlas II loop T0019 — summary draft and red team H (Claude Code)

- Draft internal summary `papers/atlas2/main.md` (English) and Czech overview `PREHLED.md`; not for publication.
  While drafting, seven inconsistencies between RESULTS.md and the notes were found and fixed (`e47cc99`).
- Independent-context red team H (same model) found 11 overclaims and 12 imprecisions in the draft, all fixed. Two concerned
  RESULTS.md: R-0322 ("no threshold free of Λ" overstated; reworded) and R-0329 (FV label limited to the Lean inequalities).
  Negative controls at covering levels 40–43, missing so far for R-0332/R-0335/R-0336, are run as EXP-0013 run 3.

## 2026-12-24: Atlas II loop T0020 — second implementation; EXP-0013 runs 3–4 (Claude Code)

- An independent second implementation of the coverings and Algorithm 7 (fresh context, same model, written from the papers
  without reading the first; T0020) agrees everywhere: identical leader coverage of S_34 below 4·10⁹, all 8 T0015
  certificates and all T0018 batch items, false claims rejected. Labels of R-0327, R-0332, R-0335, R-0336 now say "two
  independent implementations".
- EXP-0013 run 3: negative controls at covering levels 40–43 all rejected, as predicted (gap found by red team H closed).
- EXP-0013 run 4 and T0020: C_*(217697) = 39, so the least n with K(n) = 8 is 217697 (R-0337).

## 2026-12-24: Atlas II loop T0021 — (L1) for the T0007 family (Claude Code)

- For fixed r the family's onset is already linear in ℓ by Theorem A; (L1) for the family is about the dependence on r.
- New Lean file `Atlas2/DipsPrime.lean`: F(a,b) = C_*(a) + s(b) when a has no proper divisors and b < a (`F_prime`), and dips
  from any factorization D·R + 1 = 3^M, including odd D (`dipG`) (R-0338, FORMALLY VERIFIED).
- A 47-digit prime member of the family (ℓ = 98, r = 72) has dips up to k ≈ 3.4·10¹⁵, so (L1) restricted to the family fails
  for all constants with 84.11 c₁ + 99.56 c₀ ≤ 3.4·10¹⁵ (R-0339, COMPUTATIONALLY VERIFIED hypotheses of the Lean theorem;
  certificates ATLAS2-T0021-N99/N393). H-0011 (pre-registered linear onset) refuted by this member. The member has no gap
  between ℓ and ℓ_(r−1), so Věta 7 of T0011 (gapped members) is not affected; its version of (L1) stays open.
- Partial obstruction for gapped members (R-0340), only for B < 3^y; all 104 found identities have B ≥ 3^y.
- Independent-context red team I (same model): all claims hold; fixed a rounding slip (84.11), the R-0339 label, the R-0340
  wording and missing records. Dip scan EXP-0014 (H-0011 T1) reported separately.

## 2026-12-24: Atlas II loop T0022 — weight bound (Claude Code)

- R-0341: s(n) ≤ 2^{δ(n)+2.39267} for every n with δ(n) < 43δ(2), via the coverings S_43 (both implementations) and a
  region-splitting bound; essentially sharp (table maximum 2.391885 at 2^15(3^10+1)). H-0010 thus holds on an infinite set.
- R-0342: H-0010 ⇒ Theorem A with threshold 2^{Λ+O(log Λ)} (base 2 exact with R-0329); unconditional explicit threshold of
  order 2^{Λ+O(1)} for Λ < 3.61.
- Independent-context red team J (same model): all claims hold; suggested the refinement from 2.69 to 2.393 and fixed the
  label of the infinite statement, the dependency on the T0020 pruning rules, and min(κ, κ_H). EXP-0015 recorded.

## 2026-12-24: Atlas II loop T0024 (self) — H-0008 on a range via coverings (Claude Code)

- R-0344: K(n) ≤ 2δ_st(n) − 2 for every unstable n ≠ 1 with δ_st(n) < 43δ(2) (so K ≤ 7 there), by the region method of T0022
  applied to ν₃ of the stable leader; spurious violations at non-efficient points were removed only with explicit cheaper
  expressions. Coverings of both implementations; independent-context red team K: sound (exact re-check, fuzzing).

## 2026-12-24: Atlas II loop T0023 — least Δ = 4 with S_44 (Claude Code)

- EXP-0016: S_44 (179 701 pairs) and certificates for all n < 1081079: Δ ≤ 3 everywhere; least n with Δ = 4 in
  [1081079, 4721323] (R-0345). The second implementation confirms the level-43/44 items. A full decision needs level 53
  (≈ 110 CPU-h), not attempted; per the tightened strategy rule, no further level increases for single numbers.

## 2026-12-24: Atlas II loop T0025 — X^c via a one-point margin (Claude Code)

- R-0346: T0011 Věta 7 needs only (L1*): C(a3^k + b) ≥ 3k + C(a) + 3 at one k per member (3N = a(3^(k+1)+1) + 1 bounds L₁);
  (L2_G) is unnecessary.
- H-0012 (threshold ℓ + 6, pre-registered) refuted by EXP-0017 (16 violations, certificate); all violations have
  k < ℓ + ℓ_(r−1) and small top gaps (crossing factor 3^(ℓ_1)+1). H-0013 (threshold ℓ + ℓ_(r−1)) passed a fresh
  pre-registered test (EXP-0018) with a power check. Proving (L1*) needs a new lower-bound method (defect ≈ r + 5).

## 2026-12-24: Atlas II loop T0026 — H-0010 in general (Claude Code)

- Outcome C (R-0348): a general proof of H-0010 would imply ‖2^k‖ ≥ 3k log₃2 + log₂ s(2^k) − 3, an improvement of Selfridge's
  bound for powers of two not found in the sources read; the separated-regime lemma shows that only constant nodes contribute
  and that "+β" bounds are not closed under products; 2^15 is the extremal constant (2.3918). No counterexample.

## 2026-12-24: Atlas II loop T0027 (self) — defects of S-units (Claude Code)

- R-0349: for every finite set of primes P, the {P ∪ 3}-units of defect < D are 3^j times finitely many numbers (Altman's
  covering + Evertse–Schlickewei–Schmidt); hence ‖2^a 3^b‖ − 3log₃(2^a 3^b) → ∞ as a → ∞ (ineffective). Not found in the
  sources read. Red team M: correct; citation of Thm 4.10 and coefficient wording fixed.

## 2026-12-24: Atlas II loop T0028 (self) — doubled constant (Claude Code)

- R-0350: #U(X) ≥ exp((δ(2)/ln 2 − ε)(ln ln X)²), twice the constant of R-0317: instability needs only the one-sided margin
  C(N) ≥ 3k + C(a) + 3, obtained from Theorem A by contradiction with Λ = δ(a) + 2, and only γ(a) ≥ 3. Red team N: correct;
  the comparison with the barrier R-0319 was re-scoped (that barrier is for numbers certified by Corollary B).

## 2026-12-24: Atlas II loop T0029 (self) — superpolylog count in Lean (Claude Code)

- New Lean file `Atlas2/SuperCount.lean`: `super_unstable` proves #U(X) ≥ exp((1/(120 ln 3) − o(1))(ln ln X)²) (stated as
  (len3 X)^(len3(len3 X)/60 − 5) ≤ |l|²), by the construction of `many_unstable` with r growing like log₃ log₃ X (R-0351).

## 2026-12-24: Atlas II loop T0030 (self) — long runs in U and in S (Claude Code)

- R-0352: U and the set S of stable numbers both contain arbitrarily long runs of consecutive integers, so both have upper
  Banach density 1 and lower Banach density 0 and neither is syndetic. Unstable runs from the T0007 family with offsets
  b + i (cheap triple a(3^(k+1)+1) + 3i + 1, lower bound from Theorem A by contradiction); stable runs 3^k + b from
  Corollary B with F(1, ·) = s. Qualitative form machine-checked (Lean `unstable_runs`, `stable_runs`).
- R-0353: longest certified-unstable run below 4·10⁹/3 has length 22 (from 169 866 667).
- Red team O: no mathematical error; fixes to the data description (3 of the 22 drop only at step 2), to the list of first
  runs and to `runs.c` (open run at the end), and the remark that the stable part is qualitatively immediate.

## 2026-12-24: Atlas II loop T0032 (reviewer task, was T0030) — H-0013 not proven (Claude Code)

- Outcome B. R-0354: a polynomial threshold for the one-point margin (L1*) would already give #U(X) ≥ exp(c(log X)^(1/d));
  barrier for absolute certificates (explicit lower bounds would need explicit numbers with proven defect of order
  (ln X)^(c/2)); (L1*) for r = 1. The remaining obstruction (bridging the zero block of N by carry chains, relative
  accounting needed) is described as analysis only. Red team P fixed the d = 1 case of the counting, the n = 1 case of the
  barrier, a wrong chain identity and unsupported sentences in the analysis.

## 2026-12-24: Atlas II loop T0033 (self) — runs inside progressions (Claude Code)

- R-0355: every progression ρ + qℕ contains arbitrarily long runs of consecutive terms in U and in S; a one-line corollary of
  R-0352 (a run of qL consecutive integers contains L consecutive terms of each class), machine-checked in Lean. A first
  draft proved it by a direct construction, which was unnecessary and has been replaced.

## 2026-12-24: Atlas II loop T0031 (reviewer task) — weight bound and effective defect growth (Claude Code)

- R-0356: s(n) ≤ 2^(δ+1)(δ+2)²(14.5 + 2.53 log₂(δ+2)) for all n, from Altman's building-up covering (degree ≤ k−1, explicit
  bounded constants). H-0010 holds up to a factor polynomial in δ; base 2 is sharp.
- R-0357: effective growth ‖2^a 3^b‖ − 3log₃(2^a 3^b) ≥ (1 − o(1)) log₂ log a via Stewart; δ of ternary repunits is Θ(log m).
  The weaker e·log₂ N₃ bound already followed from the manuscript's Lemma 2.1; T0026 and T0027 missed this simple route.
- R-0358: Theorem A with threshold 2^(Λ+O(log Λ)) unconditionally (onset base exactly 2); K(n) ≤ n^(0.3503+o(1)).
- Red team Q: correct; wording, dependency labels, explicit threshold and UNVERIFIED marks for Stewart's effectivity fixed.

## 2026-12-24: Atlas II loop T0034 (reviewer task) — Lean conditional reductions (Claude Code)

- R-0359: Lean `Reduction.lean`: `L1StarAt G P` (the one-point margin (L1*) of T0025) implies #U(X) ≥ X^c for the linear
  point (`l1star_power`) and #U(X) ≥ exp(c (log X)^(1/d)) for a polynomial point (`l1star_count`); `triple_cost` is
  T0025 Lemma 1. Build passes, standard axioms. Fixes the exact target statement for H-0013.

## 2026-12-24: Atlas II loop T0035 (reviewer task) — preparing the weight bound (Claude Code)

- R-0360: W1 with verbatim sources; full-table scan finds exactly the 36 leaders with δ < 1 predicted by AZ2012 Thm 1.6; Lean
  `s_terms_bound` (combinatorial last step of R-0356). Stewart's original is not accessible here; the effective input is
  Bugeaud–Kaneko Cor. 1.5 (read in the source). Red team Q had already run when the subagent limit reset early.

## 2026-12-24: Atlas II loop T0036 (self) — shift transfer (Claude Code)

- R-0361: a representation carrying a3^k in one variable gives C(a3^k+b) ≥ 3k + F(a,b) at every k (shift + Theorem A at
  large k); above k = 3ℓ + O(r² log r) efficiency leaves only one big variable unless the monomials bridge the zero block.
  So (L1*) violations above a polynomial threshold need either F(a,b) ≤ C(a)+2 or a long bridge. The bottleneck moves to
  the stability and gap of sparse a with constant gaps. Red team R: fixes to the e* = ∞ clause, a borrowed threshold, the
  1.3 constant, the bridge count and the link to the count (exp(c√(log X / log log X)) if all obstacles were removed).

## 2026-12-24: Atlas II loop T0037 (reviewer task) — conditions (A) and (B) of T0036 (Claude Code)

- Outcome C for (A), informal obstruction for (B). R-0362: for r ≥ 19 the weight bound gives Δ(a) ≤ r − 1, so only divisor
  paths can cause (A); for prime a it is excluded; in general it reduces to a relative inequality about the dense cofactors
  a/d. Carry lemma for tight sums. Data at ℓ ≤ 19: cheap-looking factorizations are common (small-size effect). The natural
  block-additivity candidate for (B) is false. Red team S fixed an arithmetic slip (r ≥ 39 → r ≥ 19 after the fix), the
  prefix cost, the data counting, a wrong citation and the (BA) claim.

## 2026-12-24: Atlas II loop T0038 (reviewer task) — papers/atlas2 brought up to R-0362 (Claude Code)

- `papers/atlas2/main.md`: new Section 2.4 (table of every formally verified Atlas II theorem with file, row and axioms, from
  a fresh `lake build` and `CheckAxioms.lean`); R-0353/R-0355 in 2.3; Section 4.5 rewritten with R-0356–R-0358, R-0360 and the
  corrections of T0022/T0026 (R-0357 effectivity via Bugeaud–Kaneko, R-0349 label as in RESULTS); Section 8 restructured: 8.1 the
  route to X^c (R-0346, R-0354, R-0359, H-0013, R-0361, R-0362, what is open), 8.2 H-0008 in general; stale constants (0.0773,
  N^3.27) pointed to R-0350/R-0358; Appendix A to R-0362.
- `papers/atlas2/PREHLED.md` (Czech overview): same content in short form, new Section 1a (Lean table), fixed the stale claim
  that (L2_G) is still needed (R-0346 says it is not). Nothing sent anywhere.

## 2026-12-24: Atlas II loop T0039 (reviewer task) — members without small divisors, (A) and counting (Claude Code)

- Task `…/loop/tasks/T0039.md`. Output `research/atlas2/T0039-rough-members/` (README in Czech, scripts `mu_data.py`,
  `mu_exact.py`, `stab_data.py` with outputs, `red-team/`). Lean `lean/IntegerComplexity/Atlas2/SubCount.lean`.
- New bound F(a,b) ≥ C_*(a) + min(s(b), 1 + μ(a) + γ(a)) with the arithmetic μ(a) (R-0363): in a divisor path the prefix T
  satisfies d | 3T − 1, so its cost is at least μ(a), and the remaining offset costs at least C_*(a/d) + 1 (Lemma 1a). (A) is
  excluded when Δ(a) ≤ min(r−1, μ(a)+γ(a)−2).
- Step 1 as proposed fails: roughness does not bound the prefix (s(T) = 1 when d | 3^m − 1), and Theorem W does not bound Δ of a
  divisor. Exact obstruction: with only Δ ≤ r − 1 one needs μ ≥ r + 1, for which roughness is necessary, not sufficient.
- Step 2: equidistribution of block-family members mod fixed Q (Fourier, cos(π/Q)^n error) and the fixed-y sieve; local
  obstruction p | n + 14 confirmed (G = 4, n = 11).
- Step 3: Lean `l1star_count_sub` (R-0364) and the conditional count exp(c (log X)^(1/3)).
- Red team T (independent-context AI check, same model): theorems correct (brute force for a < 1200); seven corrections applied
  (roughness ≤ ℓ+1 is forced by μ ≥ 2; argument for "step 1 fails"; 3(c) obstruction stronger; μ cap wording; sampling without
  replacement; instability gap is twofold; wording of not-(B)). Verdict Outcome C. Nothing sent anywhere.

## 2026-12-24: Atlas II loop T0040 (reviewer task) — H-0008 refuted (Claude Code)

- Task `…/loop/tasks/T0040.md`. Output `research/atlas2/T0040-K-general/` (README in Czech, scripts and outputs, `red-team/`),
  certificates `certificates/atlas2/ATLAS2-T0040-*.json`, new hypothesis H-0014.
- Step 1 was already answered: K ≤ 2^(δ_st + O(log)) is R-0358.
- New shifted construction (R-0365): for a ≡ −1 (mod 3^h) with Δ(a) + 2 < min(s((a+1)/3^h), γ(a)), N = a·3^k + (a+1)/3^h
  has K(N) ≥ h and δ_st(N) < δ(a) + 2. Found by looking at the tight sums of the extremal terminal factors in the table
  (all of the form 1 + y with y ending in a run of 2s).
- The prime a = 482·3^14 − 1 (64 ones, s(482) = 10) gives K ≥ 14 with δ_st < 7.13: **H-0008 is REFUTED** (both forms).
  It is the only certifiable violation with a ≤ 4·10⁹.
- Family a_m = (2·3^m − 4)·3^(3m−1) − 1 with δ(a_m) < 3.142 + E(m−1) (R-0366): proved primes for m = 5, 7, 18, 155, 295
  (elementary N+1 test with F = 3^(3m−1)), none other for m ≤ 1400; up to K ≥ 884 with δ_st < 16.11. Infinitely many primes
  (H-0014, CONJECTURE) would make K exponential in δ_st along a sequence.
- Red team U (independent-context AI check, same model): no mathematical error; fixes applied (a constant 1.141 → 1.142,
  m ≥ 3 in Věta 3(b), δ_st → ∞ in the conditional corollary, conditional wording, Lean names for the dependencies, missing
  outputs and H-0014 file). Suggested next step: Lean formalization of the refutation. papers/atlas2 updated (6.2, 8.2,
  open items) and PREHLED. Nothing sent anywhere.

## 2026-12-24: Atlas II loop T0042 (reviewer task) — Lean: the μ-bound of T0039 (Claude Code)

- Task `…/loop/tasks/T0042.md`. Output `lean/IntegerComplexity/Atlas2/MuBound.lean`, note `research/atlas2/T0042-lean-mu/`.
- `Path.mu_lower` / `F_mu_lower` (T0039 Věta 1), `Path.one_lower` (Lemma 1a), `muGe_two` (Lemma 2b, the direction used),
  `muGe_prime`, `gap_prime`. `FORMALLY VERIFIED` (R-0367): `lake build` 38 jobs, `CheckAxioms` without sorryAx, axioms
  propext, Classical.choice, Quot.sound. The paper proof splits a path into prefix, shifts and first divisor; the Lean
  proof instead carries the accumulated prefix T (b = T + 3^w·y) through the induction on `Path`.
- Done while red team V (T0041) was running. Nothing sent anywhere.

## 2026-12-24: Atlas II loop T0043-self (own task) — Lean: Lemma 2 and the path theorem of T0041 (Claude Code)

- Own task (queue empty apart from T0041, whose red team was still running). `lean/IntegerComplexity/Atlas2/Bridge.lean`,
  note `research/atlas2/T0043-lean-bridges/`.
- `FORMALLY VERIFIED` (R-0368): Lemma 1 (b) (`sum_bridge`), Lemma 2 (`prod_inherit`, `prod_block`, `prod_bridge`), Věta 4 in
  structural form without thresholds (`path_or_bridge`: a `Path` certificate or a bridge node Z' ≤ Z with δ(Z') ≤ δ(Z)),
  `F_of_no_bridge`, and Důsledek 5 relative to digit-sum bounds (`F_of_digit_bounds`: s(n) ≤ S for δ(n) ≤ D and
  s(x)s(y) ≤ S₂ for δ(x)+δ(y) ≤ D give the threshold W ≥ S₂ + S + D + α + len3 H + 5; with Věta W this is the paper's
  2^(D+2ψ(D)) shape; the uniform corollary `F_of_digit_bound` with S₂ = S² gives only 2^(2D+2ψ(D))).
- `lake build` 39 jobs, no sorryAx. Nothing sent anywhere.

## 2026-12-24: Atlas II loop T0041 (reviewer task) — long bridges (B): the precise obstruction (Claude Code)

- Task `…/loop/tasks/T0041.md` (high). Note `research/atlas2/T0041-bridges/` (Czech), pre-registration `PREREG.md`
  (T41 committed 4652965 and T41b 52ca29a before the runs). Outcome C.
- Proved (R-0369): Lemma 1 (sums, generalizing T0037 Lemma 3), Lemma 2 (products: inherit iff u ∣ H, else periodic block with
  s(u)s(y) ≥ 2W − 2⌈log₃u⌉), Lemma 3 (defects), Věta 4 (path theorem: inheriting steps are exactly `Path` steps, else one
  conversion node (S) or (P)), Důsledek 5 (threshold shape of R-0358, not better). Lean structural form in T0043-self (R-0368).
- Conditional (R-0370): relative additivity (RA)/(RP) with θ(W) = 5log₂(log₂W+2) in the heads gives (L1*) at a linear
  threshold (Věta 6), and with a polynomial share of good block members #U(X) ≥ X^c (Důsledek 7). (RA)/(RP) hold for bounded
  δ_st and fail for dense heads (a_m). Open question RQ-17. No new hypothesis file: the evidence for (RA)/(RP) is too weak.
- Data (R-0371): T41 P1 passes, P2 fails; T41b Q1 passes, Q2/Q2′/Q3 fail (all at W ≤ 4). Pre-registered rule "violation
  refutes" was logically wrong (δ_st^obs is an upper bound); Q3 is recorded as "not confirmed". The tests measured the
  pre-registered form; θ, the regime restriction and the factorization class were added after the tests.
- Red team V (independent-context AI check, same model; notes in `red-team/`): mathematics correct, re-derived and checked
  exhaustively; 5 moderate and 8 minor issues, all about evidence handling and Důsledek 7 details. All fixed (sections
  „Oponentura“ and „Oprava po oponentuře“): the "overestimated δ_st^obs" excuse withdrawn, pre-registered meaning of Q2 and
  the departure from the decision rule stated, all post-hoc changes listed, (RP) regime doubled, `good` with l ≥ 4.
- Compute under 3 CPU-min total. Nothing sent anywhere.

## 2026-12-24: Atlas II loop T0044 (reviewer task) — K vs δ_st without primes: an unconditional quadratic family (Claude Code)

- Task `…/loop/tasks/T0044.md` (high). Note `research/atlas2/T0044-quadratic-K/` (Czech), Lean
  `lean/IntegerComplexity/Atlas2/Quadratic.lean`. Outcome A for the minimal goal (K/δ_st → ∞ unconditionally); the
  superpolynomial goal is not met.
- `FORMALLY VERIFIED` (R-0372): for n, q ≥ 1 there are arbitrarily large N with K(N) ≥ qn and δ_st(N) ≤ 2q+n+2 (seed head
  a = 3^ℓ + 3^(qn) + 2Σ_{i<q}3^(in) with Gap a (n+1), wrap 3^(qn)·b = ((3^n−1)/2)·a + 1). Key new lemma `F_gen_lower`: the
  gap lower bound for offsets above the coefficient, where a path may peel off a whole multiple of a; the extra digit 3^(qn)
  forces every peeling to cost ≥ n+2 (no power of 3 among (cm+1)/3^i). With n = 2q: K ≥ (δ_st − 2)²/8.
- `FORMALLY VERIFIED` (R-0373): `not_linear` (no K ≤ c·δ_st) and `not_H0008` (H-0008 (a) refuted again, now without R-0308
  and without a prime certificate). Axioms propext, Classical.choice, Quot.sound; no sorry, no native_decide.
- `PROVEN` (R-0374): carry bound s(T) + s(a′)s(y) ≥ 2h+1, so the one-wrap scheme with seed heads is at most quadratic; the
  general version is `CONJECTURE`. Barrier analysis for prime/μ/digit-sum routes recorded in the note. Heuristic next step:
  heads that are products of seeds (degree r+1, possibly 2^(0.53 δ_st)).
- Brute-force check of the arithmetic step (n ≤ 5, q ≤ 4; 1356 peelings, 0 violations; control without the 3^(qn) digit
  fails in all 12 sets), under 0.1 s. Nothing sent anywhere.

## 2026-12-24: Atlas II loop T0045 (reviewer task) — Lean: T0040 Věta 1 and the prime 482·3^14 − 1 (Claude Code)

- Task `…/loop/tasks/T0045.md` (normal). `lean/IntegerComplexity/Atlas2/ShiftPrime.lean`, note
  `research/atlas2/T0045-lean-h0008/` (Czech). Outcome A.
- `FORMALLY VERIFIED` (R-0375): `shift_family` (T0040 Věta 1 in integer form), `a482_prime` (kernel trial division with a
  balanced recursion of depth 16, `decide +kernel`; tampered inputs 48017·47659 and 2305391059 rejected), `a482_C` (C(a) ≤ 64
  from the T0040 certificate), `a482_star` (C_*(a) ≥ 59), `a482_family` (K ≥ 14, δ_st < 7.13), `not_H0008'`. Trial division
  instead of a Pratt certificate: no Mathlib, and a ≈ 2.3·10⁹ needs only 2^16 divisions.
- H-0008 now has two independent formal refutations (T0044 without primes, T0045 via the T0040 prime). Module compiles in
  about 4 s. Nothing sent anywhere.

## 2026-12-24: Atlas II loop T0044 — red team and fixes (Claude Code)

- Red team (independent-context AI check, same model; phase-1 notes written before reading the note, in
  `research/atlas2/T0044-quadratic-K/red-team/`): Věta 1 correct, Lean formalization complete and faithful, statements of
  `quad_family`, `not_linear`, `H0008` checked; second independent brute force of the arithmetic step (n ≤ 8, q ≤ 5,
  54 270 peelings, 0 violations). No serious issues, 2 moderate, 10 minor.
- Fixed: M1 — the reach of Tvrzení 3 was overstated in summaries (including my entry above: "is at most quadratic"); correct
  wording: lemma `PROVEN`, consequence `PROVEN` only under assumptions (i) a single wrap with 3 ∤ T attains the minimal column,
  (ii) seed-type head; the general version is `CONJECTURE` (README, RQ-15, paper). M2 — the μ-barrier argument had a gap
  (Věta W bounds δ, not Δ); corrected threshold μ ≥ Δ + 2 − γ, with trivial γ ≥ −δ_st this is μ ≥ δ(a) + 2 → ∞. Minor:
  δ_st(N) → ∞ labelled `PROVEN` (not formalized), Věta W in the form ω(log₂ s), R-0358 status, K_max(D) defined, reproduce
  block, Lean docstring "≥", consistency with R-0344, idealized heuristic constant, tightness observation.


## 2026-12-25: Atlas II loop T0046-self (own task) — unconditional cubic family for K vs δ_st (Claude Code)

- Own task `…/loop/tasks/T0046-self.md` (from the next-step proposal of T0044). `lean/IntegerComplexity/Atlas2/Cubic.lean`,
  note `research/atlas2/T0046-product-heads/` (Czech). Outcome A for "beat the quadratic barrier unconditionally"; the
  superpolynomial goal is not reached.
- `FORMALLY VERIFIED` (R-0376, R-0377): heads a = (3^ℓ1 + c1)(3^ℓ2 + c2) with tails of weights 2q1 and q2 whose product
  c1·c2 = 2(1 + 3^n + … ) has weight 2q1q2 and satisfies U·c1c2 + 1 = 3^h. `cubic_family`: K(N) ≥ q1·q2·n with
  δ_st(N) ≤ 2q1+q2+n+1 (conditions 3q1+1 ≤ q2, q2+1 ≤ 2q1n); `cubic_t`: K ≥ 9t³+3t², δ_st ≤ 8t+2; `not_quadratic`: no
  bound K ≤ c·δ_st². Standard axioms only, no sorry, module builds in seconds.
- Method: relative gap of the product head (`prod_head`, the `transfer` argument with the gap of a1), two-level path lower
  bound (`F_two_lower`, cases: whole peel, peel a1 then a2, peel a2 then a1, other factorization), digit-sum structure of the
  peeled remainders (`zfull`), block/borrow argument when a2 is peeled first (`blockA5`). The conditions on q1, q2 come from
  the two pure peel orders and from peeling a1 then a2.
- Why it escapes R-0374: the head's defect is additive while the wrap sees a multiplicative weight, so assumption (ii) of
  R-0374 fails; this also refutes the version "K < (δ_st + O(1))²/8 for all N" (the R-0374 conjecture with s(a) − δ_st(a) is
  consistent).
- Sanity check (independent Python, < 1 s): construction identities and the `zfull` digit formula for n ≤ 4, q1 ≤ 2, 1475
  instances, all OK. The path lower bound itself is checked only by Lean (the numbers are astronomically large).
- Next step proposed: r factors with nested tails (quasi-polynomial K if the peel-order conditions generalize). Nothing sent
  anywhere.

## 2026-12-25: Atlas II loop T0046-self (red team) — correct with fixes; hypothesis weakened, constant 1/54 (Claude Code)

- Independent-context AI check (same model), `research/atlas2/T0046-product-heads/red-team/` (phase 1 written before the
  README was read). Verdict: correct with fixes, no major finding. Lean build, axioms, faithfulness and a by-hand
  reconstruction of every lemma: no gap. Second independent implementation of the identity check (`rt_cubic.py`, 15 636
  instances), inequality grid for n ≤ 40, q1 ≤ 15, and a non-exhaustive search for cheap peelings: no failure.
- Adopted improvements: `s(x) ≡ x (mod 2)` gives `s(2m) ≥ 2`, so `3q1+1 ≤ q2` weakens to `2q1+1 ≤ q2` in `cubic_lower` /
  `cubic_family` (`s_mod2`, `two_le_s_two_mul`); new `cubic_t2` (K ≥ 4t³+2t², δ_st ≤ 6t+2, i.e. K ≥ (δ_st−2)³/54) and
  `not_quadratic_large` (also D ≥ Y). Asymptotic constant 4/225 → 1/54 (analysis, optimal for K = q1q2n vs 2q1+q2+n).
  Sharper `PROVEN` lower bound δ_st(N) ≥ 2q1+q2−o(1) (C_*(a) = C_*(a1)+C_*(a2) via `trajectory` + `F_gen_lower`, not
  formalized).
- Corrected wording: "(ii) of R-0374 is essential" → (i) and (ii) cannot both be dropped, (ii) provably fails, (i) unproven
  here; the R-0374 conjecture does not apply (its premise, a gap ≥ s(b), fails for product heads) — the earlier reason was
  invalid. Minor text fixes (non-explicit thresholds, (δ2b) bounds, reproduction block, axioms for all 24 declarations).
- Updated R-0376, R-0377, RQ-15, H-0014 (addendum), paper, `lean/README.md`, `CheckAxioms.lean`. `lake build` and
  `pytest` (222) pass.

## 2026-12-25: Atlas II loop T0047 (relative additivity for sparse heads) — all bridges are product bridges; route abandoned (Claude Code)

- Task `loop/tasks/T0047.md` (high). Pre-registration `research/atlas2/T0047-sparse-RA/PREREG.md` committed (0375fc8)
  before the test script existed.
- **Věta 1 (`PROVEN`; steps `FORMALLY VERIFIED`):** path theorem for blocks of twos Y = H·3^K − c with W_c ≥ 2δ(Y) + 6:
  sums keep the block (c ↦ c + x), products by divisors of the head inherit it, the path ends at H_m = 1 or at a product
  bridge (P⁻); no bottom and no sum bridge. **Lemma 2⁻ (`FORMALLY VERIFIED`, new `lean/IntegerComplexity/Atlas2/TwoBlock.lean`):**
  over a block of twos the cofactor's block satisfies e + u·Y = 3^W·(H mod u), as for zero blocks. (R-0378)
- **Důsledek 2, Věta 6′, Tvrzení 3 (`PROVEN`, conditional):** (RA) follows from (RP⁻); Věta 6 needs only (Q) — product
  bridges at block length ≥ T cost > δ_st(H) + Δ(a) + 2 (constant margin); for prime a an integer statement about
  factorizations of a·3^β ± E. Bounded r: nothing beyond the known exp(c(log log X)²). (R-0379)
- **T47 (pre-registered, 2582 new family heads):** F1 passes at the edge, F2 fails (sharing at small W; an exploratory check
  shows it is not an estimation artefact), F2′ passes (thin), F3 fails by ≈ 10⁻⁹. (R-0380)
- **Outcome C.** Third hit of the same obstacle (T0037 §4, T0041, T0047) without a new method: route to H-0013's power count
  via relative additivity recommended abandoned; recorded in `research/failed-approaches.md`; RQ-17 updated.
- `lake build` (43 jobs) and `pytest` (222) pass. Red team pending.

## 2026-12-25: Atlas II loop T0047-self (red team) — correct with fixes; wording and sanity-check scope corrected (Claude Code)

- Independent-context AI red team (same model), `research/atlas2/T0047-sparse-RA/red-team/` (phase 1 before reading the
  note). Verdict **correct with fixes**, no MAJOR findings. It reconstructed Věta 1, Lemma 2⁻, Důsledek 2, Věta 6′ and
  Tvrzení 3 on its own, all hold. Lean faithful (43 jobs, standard axioms, `Nonvacuous.lean`), T47 matches the
  pre-registration and every output reproduces.
- Fixes (table in the README, "Oprava po oponentuře"):
  - The prime-head integer statement needs the regime of (Q): it fails often at small W (`prime_scan.py`). Fixed in the README, the paper and RQ-17.
  - The F2 drop is "an estimation artefact is unlikely", not "not an artefact". This corrects the T0047 entry above, which stays as written.
  - F1 and F3 sit on the same edge (integer part −3).
  - "(RA) follows from (RP⁻)" needs its narrower regime and κ' = max(κ+1, 5).
  - Besides (Q), the linear threshold still needs (ii) and the share of good family members.
  - The Věta 1 sanity check was 234 distinct triples, not 950, and did not check (d), (e). The red team's exhaustive `vt1_dfs.py` (219 roots, all tight paths, (a)–(c), (e)) found 0 violations.
  - Důsledek 2's θ step now has a justification. Three numerical slips in Věta 1 are fixed.
- No conclusion changed. Outcome C and the recommendation to abandon the route stand.

## 2026-12-25: Atlas II loop T0048 (upper bound for K vs δ_st) — already 2^(D+O(log)); K large ⇔ negative sharing (Claude Code)

- Task premise corrected: the bound K(n) ≤ 2^(δ_st+O(log)) has held since T0031 Důsledek 3 (R-0358); K ≤ n^0.35 is its
  corollary, not the best known form. STATE.md's "only n^0.35 known" is a misreading.
- New (R-0381, R-0382, `research/atlas2/T0048-K-upper/`):
  - Lemma 1: terminal factors 3^v u of the leader 3^K n are minimizers for their 3-free parts; none is a power of 3; they
    carry the whole defect; K ≤ Σv. Steps (a), (c) in Lean (`Atlas2/Leader.lean`: `leader_no_three`, `min_split`).
  - Věta 1: K ≤ P(D)(2^D+10.1D)+15.7D, a self-contained proof with a constant ≈ 9.3D times smaller than T0031.
  - Věta 2: v ≥ 2.34d+8 forces, inside the large summand, a node H3^K' − c (H | u, H > 1) with a long block of twos that is
    cheaper than its head and is a (P⁻) product bridge. Důsledek 3: K_max and W_neg agree up to polynomial factors.
    Důsledek 4: unconditionally W_neg ≳ D²/504, so relative additivity without a head-length condition fails.
- Not achieved: a polynomial upper bound, or a better base than 2. The obstacle is the same object as in T0047 (Q⁻), seen
  from the other side.
- Lean: `Leader.lean` registered in the build (44 jobs, axioms ⊆ propext, Classical.choice, Quot.sound). Red team pending.

## 2026-12-25: Atlas II loop T0048 (red team) — correct with fixes; the K_max–W_neg relation is one-directional (Claude Code)

- Independent-context AI red team (same model), `research/atlas2/T0048-K-upper/red-team/`; phase 1 was written before
  reading the note and found both main problems independently. Verdict **correct with fixes**.
- Two MAJOR findings, both fixed:
  1. The claimed polynomial equivalence of K_max and W_neg is proven only in one direction. The correct statement is
     K_max(d) ≤ (d/e)·max(W_neg(d) + 1.06d + 2.64, 2.34d + 8). Whether long negative sharing forces large K is open.
     This corrects the T0048 entry above, which stays as written, and R-0382, RQ-15, the paper paragraph and the PR line.
  2. The proof of Důsledek 3 (b) had a false step. (b) now needs K_max(d) ≥ (d/e)(2.34d+8). The explicit cubic form of
     Důsledek 4 holds for t ≥ 198; the asymptotic d²/504 is unchanged.
- Smaller fixes: labels (Důsledek 4 is relative to AZ2012 only; Věta 2 relative to T0047 Věta 1), H-0014 claims hold only
  along a sequence, and the constant 0.525 in the upper bound. New Lemma 1 (e): K(u_i) = v_i, so each terminal factor is
  the leader of its 3-free part.
- The red team's check of 243 222 table leaders found no genuine exception to Lemma 1 (`OBSERVATION`).

## 2026-12-25: Atlas II loop T0050 ((Q) for long blocks) — exponential T is free and useless, linear T would give X^c, data cannot decide (Claude Code)

- Task T0050 (high): does (Q) hold asymptotically for W ≥ T(δ)? Outcome B, `research/atlas2/T0050-Q-long/`.
- Proven (R-0383):
  - Tvrzení 1: for prime a, an exponential threshold holds. This is T0041 Důsledek 5 restated in (Q) language; the red
    team gave a shorter and stronger proof for (Q⁻).
  - Tvrzení 2: the growth of T decides the count, via Věta 6′ and `l1star_count_sub`. Linear gives X^c, polynomial gives
    exp(c(log X)^(1/e)), exponential gives nothing. The task's item 3 (exp(c(log X)^(1/d)) from T = 2^O(δ)) is corrected.
  - Lemma 3: C(x)+C(y) ≥ 3K + C_*(H) − C(c) for every factorization of H3^K − c.
- Data (R-0384):
  - The red-team heads of T0047 are censored by the table edge, so they measure nothing.
  - On all prime heads < 2187, the (Q⁻) side regime has 101 violations, so the side regime is not enough.
  - A pre-registered test (PREREG 5425aea; T1 520 heads exact, T2 24 heads beyond the table with certified expressions)
    did not falsify T = 4δ + O(1).
- Implementation deviation: the first T2 run ran out of memory (ub.py memo) and was restarted with a memory and node cap.
  The parameters are unchanged.

## 2026-12-25: Atlas II loop T0050 (red team) — correct with fixes; the data do not distinguish linear from exponential T (Claude Code)

- Independent-context AI red team (same model), `research/atlas2/T0050-Q-long/red-team/`. Phase 1 independently found
  Tvrzení 1, Tvrzení 2 and Lemma 3. All reruns reproduce exactly: side.txt, explore_small.txt, T1, and two T2 heads with
  certificates. An independent implementation found the same 101 points. Verdict **correct with fixes**.
- MAJOR fixes, all about interpretation:
  1. The pre-registered test had almost no power. P2 and P3 had no testable point in T1, and in the two T2 heads that
     were rerun no P2-window point was evaluated. "Passed" is replaced by "did not fail; shows nothing".
  2. The data fit 2^δ + O(1) as tightly as 4δ + O(1), so they cannot distinguish linear from exponential growth. This
     corrects the T0050 entry above ("did not falsify T = 4δ + O(1)" is true but uninformative) and the first versions of
     README, PREHLED and main.md.
  3. "0 violations of (Q⁺) in the side regime" covers only 21 heads a ≤ 79. Plus-side violations are longer, not
     shorter.
- MINOR fixes:
  - Tvrzení 1 (b) is now c-independent;
  - Verdikt 1 now says that exponential T gives nothing, not exp(c(log log X)²);
  - the threshold of Tvrzení 2 (a) is uniform in (ℓ, r);
  - added the caveat for long c in Lemma 3;
  - 196 censored heads, not 220;
  - new `excess.py` replaces an unscripted beyond-table remark;
  - 74 side-regime violations up to shifts, plus 25 more in T1.
- Recommendation recorded: restrict len₃c in (Q⁻) to O(δ), since Věta 6′ uses no more.

## 2026-12-25: Atlas II loop T0052 (K_max: polynomial or exponential?) — barrier for a polynomial bound, pre-registered data, red team (Claude Code)

- Task correction: K_max and W_neg are not "polynomially equivalent"; only K_max(d) ≤ (d/e)·max(W_neg(d)+O(d), 2.34d+8) is proven
  (T0048 after its red team). Item 2 under H-0014 is already done (R-0366, T0048 Důsledek 4).
- Tvrzení 1 (R-0385): composing T0040 Věta 1 with T0048 Důsledek 3 (b′), every prime a ≡ −1 (mod 3^h) with
  s((a+1)/3^h) ≥ ⌊δ(a)⌋+3 has h ≤ K_max(δ(a)+2) ≤ F(δ(a)+2). Consequences: a bound W_neg (or K_max) ≤ 2^(βd)·poly with β < 1/2,
  in particular a polynomial one, makes a_m composite for all large m (contrapositive of R-0366 / T0048); with β < 1, large prime a_m
  need popcount(m−1) ≥ (1/β−1)·log₂m − O(log log m) (added after the red team); only finitely many prime a_(2^j+1).
- Heuristic with local factors (heur.py; κ ≈ 2.62): 3.4 expected vs 5 found for m ≤ 1400, ≈ 0.60·ln M overall. So a polynomial
  bound, and any bound with base below 2^(2/3), contradicts the standard heuristic. The a_m barrier says nothing for bases in
  [2^(2/3), 2).
- Pre-registration (PREREG 97ffc2b, addendum 1218020 before the test: the original P3 already failed on training data), test
  67b7001 (R-0386):
  - P1 holds: no side-regime node, which is a computationally verified finite statement;
  - P2 fails: W up to 7 at δ(Z) = 4.23;
  - P3′ holds (the original P3 would also have held).
  The data do not separate polynomial from exponential growth.
- Red team (independent context, same model; red-team/phase1.md, phase2.md; it was interrupted by an API limit 03:25–07:45 UTC and
  then resumed). Verdict: correct with fixes, no blocker. All outputs reproduce byte for byte, and an independent rescan gives an
  identical candidate set. Fixes integrated:
  - the heuristic reach is 2^(2/3), not √2;
  - novelty is toned down to "new in the repository";
  - "(Q⁻) holds in the window" is replaced by the weak form with t = −0.93;
  - covering congruences are discussed: no covering by primes below a_155;
  - dependencies are spelled out;
  - the 3 ∤ c restriction is now explained;
  - the heur.txt reproduction command is fixed.
- Side work during T0052 (T0049-self, commit 29a4cee): Lemma R (every positive multiple of a base-3^L repunit R(q;L) has ternary
  digit sum ≥ q, ≥ 2q for 2R) re-proves Věta T. Every top-down peel order satisfies the digit condition for all q_k ≥ 1. Inner
  multi-group runs remain open.

## 2026-12-25: Atlas II loop T0053 (condition (ii) without bounded Δ) — dichotomy, prime heads, pre-registered data, red team (Claude Code)

- Task correction: the task asked for a polynomial share of block-family members with bounded Δ(a). That is not needed. A member
  with Δ(a) ≥ 1 is itself unstable (Lemma D, literally the Lean definition `Unstable`). Only members with Δ(a) = 0 need the
  T0047 Věta 6′ route, and for them t₀ = 2 and the threshold is the constant T₀ = 2^(3+2ψ(2)) ≈ 2^21.6. Bounding Δ itself is an
  (L1*)-type problem and stays out of reach.
- Věta 1 (R-0387): for any finite set of heads a ≡ 2 (mod 3), unstable heads plus the numbers a3^(k_a)+b of stable heads (with
  s(b) ≥ 3, μ+γ ≥ 2, (Q)(a;2,T_a), k_a as in Věta 6′ (iii)) give ≥ half as many distinct unstable numbers. After the red team,
  distinctness is proved for all levels and any k_a.
- Důsledek 2: prime heads a ≡ 2 (mod 3) have F(a,b) = C_*(a)+s(b) (R-0338), so (ii) is exactly s(b) ≥ 3. If a polynomial share of
  each level is unstable or satisfies (Q) with a linear threshold A₁ℓ+B₁, then #U(X) ≥ X^c for every c < 1/(22/3+A₁). Counting uses
  the explicit PNT for progressions (Bennett–Martin–O'Bryant–Rechnitzer 2018, abstract read; added to BIBLIOGRAPHY as BMOR2018).
  Důsledek 3 drops the Δ-condition for the block family as well, but its share condition (μ ≥ 2) stays unproven.
- Verdict: borderline Outcome A. The hole (ii) is bypassed, not proved. The route to X^c still rests on (Q), now for a polynomial
  share of dense prime heads. That is the obstacle T0047 recommended abandoning, and it is not obviously weaker than (Q) for sparse
  heads. Nothing unconditional is new.
- Pre-registration (PREREG 573f31e, script and results 77968d1; R-0388):
  - P1, P3, P4 hold;
  - P2 fails: six new members have a certified Δ(a) ≥ 3, all with C(3a) = C(a);
  - P5 fails for ℓ = 19 because the table cannot cover 62.5 % of the members, which the pre-registration misjudged.
  Exploration: 18.47 % of 504,914 primes ≡ 2 (mod 3) near 3^18 are certified unstable. Post hoc: 61 of the 101 T0050 side-regime
  violations lie at unstable prime heads.
- Red team (independent context, same model; red-team/phase1.md, phase2.md). Verdict: correct with fixes, no blocker or major. It
  re-ran the scan independently (all numbers agree) and certified the six drop-3 members without the EXP-0011 table. Fixes
  integrated:
  - the verdict is now a borderline A with caveats;
  - dense heads are discussed;
  - Corollary 3 is narrowed and labelled;
  - the PNT citation is exact;
  - the (ii) dependency is R-0338;
  - distinctness is proved for all levels;
  - Lemma D/E are cited as not new;
  - the gloss of (Q) is corrected;
  - population mix-ups are fixed (44.7 % among odd members);
  - Δ_obs = 0 is no longer called stable, and the observation is split by a mod 3;
  - reproduction details are added.
- Side work during T0053 (T0049-self, scratch only): the strong digit inequality Σs(T) ≥ n+1+Σσ(R_t) − [|R₁|=1]σ_{R₁} held in all
  sampled chains (four (n, q) settings, 150 trials each, no violation). This is an OBSERVATION, not recorded as a result.

## 2026-12-25: Atlas II loop T0053 addendum (Lean) — dichotomy count for the block family (Claude Code)

- New file `lean/IntegerComplexity/Atlas2/Dichotomy.lean` with `length_filter_split`, `fama_inj` and `dichotomy_count_sub`.
- `dichotomy_count_sub` replaces the hypothesis "(L1*) for every selected member" of `l1star_count_sub` with "the head is unstable,
  or (L1*) holds". It gives at least half as many distinct unstable numbers ≤ X as there are selected members.
- This is the counting part of T0053 Důsledek 3, now `FORMALLY VERIFIED` (R-0389). The (Q) → (L1*) step stays on paper.
- `lake build` passes; `#print axioms` lists `[propext, Classical.choice, Quot.sound]`.
- T0053 README updated in three places: the Důsledek 3 label, the Lean paragraph, and "Co ověřeno".

## 2026-12-25: Atlas II loop T0049-self (interim, red team integrated) — r-seed digit inequality for clean chains (Claude Code)

- Own task T0049-self: the digit inequality (N) for heads that are products of r seeds, any peel order
  (`research/atlas2/T0049-r-seeds/README.md`). Outcome B (interim). Recorded as R-0390.
- Proven:
  - Lemma R and Věta T (top-down orders); the proof is now in the README, not only in NOTES.md.
  - Lemma O (windowed subtraction, a corollary of Kummer's carry identity).
  - Věta C (any order, every D_t level-clean with nodes in the unpeeled seeds S_t).
  - The combination: each D_t clean or short.
- Red team (independent context, same model; `red-team/phase1.md`, `phase2.md`). Verdict: correct with fixes; 4 major findings,
  all integrated:
  - (1) Věta C as first stated (nodes in all subsets of [r]) had a wrong non-overlap step; counterexample s(a_1 D) = 30 < 32.
    Restricted to nodes in S_t, the proof is correct and the bound sharp. The broad version holds numerically (slack ≥ 36 when a
    collision occurs) but is unproven.
  - (3) The per-step condition (P) is false: valid chains violate it by −32 (r = 4) and −33 (t = 1 analogue, r = 3), while (N)
    holds with large slack. Next step changed to an argument amortized over several steps.
  - (4) The claim that only borrow blocks remain open was an overclaim; the uncovered class is every D_t that is neither clean nor
    short.
  - Minor findings: strict +1 bound at t = 1 in the combination remark; Lemma O not "new"; drec.txt covers r ≤ 3 only (the r = 4 run
    timed out); scratch strong-form claim dropped; adv.py has no power on the open case (2262 of 2321 accepted D_t are already
    covered by Věta C).
- New data from the red team: exact digit DP for r = 2 over all D_1 (10 instances, q_1 = 1, q_2 ≤ 4, n ≤ 2, g ≤ 2). (N) holds with
  slack down to 0, and the T0046 conditions fail in every instance (`OBSERVATION` for the reading).
- Records: RESULTS R-0390, RQ-15, main.md §8.2 update and Appendix A (R-0389, R-0390), PREHLED.

## 2026-12-25: Atlas II loop T0055 (Lean) — T0052 Tvrzení 1 and T0053 Věta 1 in counting form (Claude Code)

- New file `lean/IntegerComplexity/Atlas2/Barrier.lean` (`research/atlas2/T0055-lean/README.md`). Recorded as R-0391.
  - `barrier_family`: T0052 Tvrzení 1, first inequality, integer form (shift_family + gap_prime + new `cube_star`, a³ ≤ 3^(C_*(a))).
  - `unstable_of_margin`: T0053 Lemma E (= R-0350) for every a ≡ 2 (mod 3), generalizing `l1star_unstable`.
  - `nval_inj`: distinctness of N_a = a3^(k_a) + (a+1)/3 when 3 ∤ a < 3^(k_a) (the T0053 choice of k_a satisfies this).
  - `dichotomy_count`, `dichotomy_count_Q`: T0053 Věta 1 in counting form for any finite list of heads; in the second, (Q) is an
    abstract hypothesis and T0047 Věta 6′ ((Q) ⇒ (L1*)) an assumption.
- `lake build` passes (46 jobs); no `sorry`, no `native_decide`; `#print axioms`: `[propext, Classical.choice, Quot.sound]` for all five.
- Not formalized: Věta 6′, the second inequality of T0052 Tvrzení 1 (rests on LITERATURE), T0053 Důsledek 2.
- Done while the T0054 red team runs; T0054 records follow after its integration.

## 2026-12-25: Atlas II loop T0054 ((Q_lin) for prime heads) — not decided, route via (Q) paused (Claude Code)

- Task: decide (Q_lin), by an infinite family of primes with linearly growing violations or a proof (Q) at threshold c·δ(a).
  Outcome B (`research/atlas2/T0054-Qlin/README.md`, R-0392).
- Remark 1: the negation of (Q_lin) needs the unstable share of a level to fall below every 1/poly(ℓ) infinitely often, so a
  construction cannot bury it; certified unstable primes a ≡ 2 (mod 3) are 16.2–20.3 % at ℓ = 8..15 (red team) and ≥ 18.47 % at 3^18.
- Věta 2 / Tvrzení 3 (`PROVEN`): periodic Horner certificates add at most (Δ(a)+C(c)+1)/C(d) periods (minus), t·C(3^p−1) ≤ Δ(a)+2 (plus
  class). Bounds the number of periods, not W; long periods give only sparse families. Pozorování 4: minus → plus shift, W⁺ = W⁻ + p.
- Pre-registered reverse search ℓ = 8..15 (`PREREG.md`, 52 s): side-regime (Q⁻) violations at every level (176, all parser-checked by
  `certify_sr.py`), relevant heads 13, 13, 20, 9, 3, 0, 0, 1, none on the plus side; P2–P4 untestable (no candidate in their windows).
- Literature (fetch, abstracts and introductions): Altman–Arias de Reyna arXiv:2111.00671v6 Thm 1.18(1) gives a computable K per stable
  head for a3^k + 1; nothing uniform in a found. Recorded in BIBLIOGRAPHY.md.
- Red team (new context, `red-team/`): correct with fixes; 3 MAJOR (data relevance, prediction power, Věta 2 bounds periods not W),
  all integrated. Third hit of the same obstacle: (Q) paused; next: T0049-self.

## 2026-12-25: Atlas II loop T0057 (Lean) — lower bounds for δ_st in the quadratic and cubic families (Claude Code)

- New file `lean/IntegerComplexity/Atlas2/StableLower.lean` (`research/atlas2/T0057-lean/README.md`), recorded as R-0393.
  - `star_lower_of_F`, `K_of_columns_two`, `cube_two`: a uniform column lower bound gives 3^D N³ ≤ m·3^(C_*(N)) for the witnesses.
  - `quad_family_two`: δ_st(N) ∈ [2q+1 − log₃2, 2q+n+2] (T0044 family).
  - `cubic_head_lower`: C_*(a₁a₂) ≥ C_*(a₁) + C_*(a₂) for the T0046 head (the T0046 red-team argument, now machine-checked).
  - `cubic_family_two`, `cubic_t2_two`: δ_st(N) ∈ [2q₁+q₂ − log₃2, 2q₁+q₂+n+1]; K ≥ 4t³+2t² with δ_st ∈ [4t+1 − log₃2, 6t+2].
- `lake build` passes (47 jobs); no `sorry`, no `native_decide`; axioms `[propext, Classical.choice, Quot.sound]` (`cube_two`:
  `[propext, Quot.sound]`). The original `quad_family`/`cubic_family` are unchanged.
- T0056 is claimed by another worker; T0057 taken instead.

## 2026-12-25: Atlas II loop T0056 — (L1*) for r = 2, stability of the heads 3^ℓ + 3^ℓ₁ + 11, H-0013 refuted (Claude Code, worker-2)

- Lemma P (R-0394): every F-path costs ≥ C_*(a) + its addition cost. For b ≥ 1 an addition cost ≤ 2 gives only offsets in
  E(a), so F(a, b) ≥ C_*(a) + 3 for every family member (any r; ℓ ≥ 3 when r = 1). Lean: `Atlas2/PlusCost.lean`
  (`Path.plus_cost`, `Path.plus_three`, `plus_three_r1`, `plus_three_r2`); no `sorry`; axioms [propext, Classical.choice,
  Quot.sound].
- Věta S (R-0395): all heads 3^ℓ + 3^ℓ₁ + 11 are stable; C(a) = 3ℓ + 3 on {g = 2} ∪ {(4,3), (7,3)}, otherwise 3ℓ + 4. New
  exact solver `expsolve.py` (peel the lowest power of 3) over both S₃₄ coverings, plus Algorithm 7 for ℓ ≤ 50 (EXP-0019).
  Conditional on INV₃₄ and on the computer step.
- Věta 1 (R-0396): with T0041 Důsledek 5, (L1*) holds for all r = 2 members from k ≥ 3ℓ + 5.12·10⁸, uniformly in the gap.
- Red team in fresh contexts (6 agents: proof, solver, reimplementation; each with a verifier). No fatal error. Major finding:
  **H-0013 fails at its own threshold** for ℓ ≤ 6 (5 cases in the exact table; EXP-0017 had started at k = ℓ + 6). Minor
  findings: Důsledek P indexing (ℓ ≥ 3 for r = 1: a = 20); b ≥ 1 in Lemma P(ii); the label of Věta S now names the computer
  step; Lean section added. Solver notes: docstring, skipped pairs now brute-forced, no-point families reported. The
  reviewer's independent solver (cluster lemma) gives the same solution set and is kept in `red-team/reimpl/`.
- H-0013 marked `REFUTED` with 5 certificates `ATLAS2-T0056-H0013-*` (R-0397; R-0347 and R-0354 annotated). Repaired as
  H-0015 (ℓ ≥ 7). Its test T1 was registered before the run (ad5be47; amendment ba3f423 for heads a > 4·10⁸ after the first
  start crashed) and passed (EXP-0020): no violation in the never-scanned window or at ℓ ∈ {20, 21}, and the power check
  found hits below the threshold.
- Failed or abandoned: nothing new. Proving the threshold ℓ + ℓ₁ directly was not attempted, because it is false for small ℓ.
- Next: H-0015 for r = 2 needs the window [ℓ + ℓ₁, 3ℓ + c₀). Stability for r = 3 over S₄₃ looks feasible with the same solver.

## 2026-12-25: Atlas II loop T0049-self (continuation) — (N) for every peel order, exponential lower bound for K_max (Claude Code)

- Věta Z (R-0398, `research/atlas2/T0049-r-seeds/ZAROVNANI.md`): with spread levels ℓ_1 ≥ Γ, ℓ_k ≥ 2Σ_(j<k)ℓ_j + Γ, Γ ≥ Γ_0(C)
  (explicit, independent of the ℓ_k), every relaxed chain of cost ≤ C has level-clean D_t with pieces only at windows
  ℓ(K) − δ_1, K ⊆ S_t. The proof sums the chain into the identity Σ_t A_(P_(t−1))X_t = AU + 1. A digit in a gap then forces a
  long run of twos in X_1 (Lemma A, 2 per digit); clusters and alignment (Lemmas B, C) and a top-down induction finish it.
  Věta C′ (Věta C with these windows) and Důsledek N\* give (N) for every order and every chain, borrows included.
- Věta R and Důsledek E (R-0399, `HLAVY.md`): Lemma P (relative gap of seed products, generalizing `prod_head`) and Lemma F
  (paths over r levels, generalizing `two_aux`) reduce K(N) ≥ nΠq_k to (N). With n = 3, q_1 = 1, q_k = 3: K ≥ 3^r and
  δ_st ≤ 3r + 3, so K_max(D) ≥ 3^(⌊D/3⌋−1) for D ≥ 9. This is the first unconditional superpolynomial (exponential) lower bound
  in the repository; H-0014 (a) is no longer needed for it. R-0373, R-0377, R-0385 annotated; T0052 goal 1 (W_neg ≤ poly) is
  false via T0048 Důsledek 3.
- Red teams, fresh contexts, same model:
  - Věta Z: blind enumeration with brute-force check, then a line-by-line review. Correct with fixes. Main finding: condition
    (Q2) q_k ≥ 2 is unnecessary, since comparing pieces in the window P_(t−1) gives the needed inequality directly. Step 8 was
    rewritten and (Q2) dropped.
  - Věta R: blind reconstruction first, which matched up to notation, then a review with N\* as a black box. Correct with
    fixes: missing labels, the README contradicted the new files, the D-recurrence derivation was only cited, and the note
    that a seed can divide another seed (relative gap covers it) was missing.
- Exact data (`exact/`, about 25 CPU-min in total): r = 3, 6 instances × 25 orders; r = 4, 2 instances × 149 orders; minimum
  over all low-cost chains ≥ need. Brute-force cross-check 110/110. Clean-chain check for r = 2 at G = 12: 0 unclean.
- Failed or abandoned:
  - Cyclic relaxation modulo 3^m − 1 is too weak even for top-down orders (`exact/cyc.txt`).
  - The r = 4 instance q = (1,1,1,2) ran out of memory after 12 orders; not needed after (Q2) was dropped.
  - The r = 3 clean check at G = 6 was stopped after 16 CPU-min.
- Not done: Lean for r ≥ 3. Γ_0 is large (1001 for n = 1, q = (1,2)); this is harmless for K, since levels are free.
- Next: Lean for Lemma P and Lemma F with the chain condition as a hypothesis; the base of the exponential (between 3^(1/3)
  and 2).

## 2026-12-25: Atlas II loop T0060 (Lean) — Horner certificates of T0054 (Claude Code)

- New file `lean/IntegerComplexity/Atlas2/Horner.lean` (`research/atlas2/T0060-lean/README.md`), recorded as R-0400.
  - Minus side (T0054 Věta 2): `horner_eq` (cofactor recursion), `horner_bound`, `horner_cert`, `horner_minus`
    (t·C(d) ≤ Δ_K(a) + C(c) + 1, subtraction-free), `horner_minus_delta` (with Δ(a)).
  - Plus side, alternating class (Tvrzení 3): `alt_eq`, `altG_bound`, `alt_cert`, `alt_plus` (t·C(3^p − 1) ≤ Δ_j(a) + 2),
    `alt_plus_delta`.
- `lake build` passes (49 jobs); no `sorry`, no `native_decide`. Axioms are [propext, Classical.choice, Quot.sound]
  (`horner_eq`, `alt_eq`: [propext, Quot.sound]). Core Lean only: identities by `simp only` with AC lemmas and `omega`.
- Differences from the text: Lean needs only M > 0, and the inequality itself does not use M d = c(3^e − 1). Statement
  match checked by hand; no independent review of the Lean file.
- Per the reviewer's wind-down decision (STATE.md, 15:18 UTC), T0058 and T0060 are worker-1's last tasks.

## 2026-12-25: Atlas II loop T0058 (upper side of the density of U) — obstacle for named methods, EXP-0021, H-0016 (Claude Code)

- Task: a nontrivial upper bound for #U(X), ideally o(X). Not obtained; Outcome C (`research/atlas2/T0058-U-upper/README.md`).
- R-0401:
  - Tvrzení 1 (`PROVEN`): n ∈ U iff 3^k n ∈ F1 for some k, and x T_x ⊆ U for unstable x, so o(X) would force d(F1) = 0
    and d(T_x) = 0 for every unstable x.
  - Tvrzení 2 (`PROVEN` relative to KO 2026 Thm 2): the counting bound cannot certify instability in boundedly many steps
    outside a density-0 set.
  - With R-0306/R-0307 the known methods decide only a density-0 set. An aggregate level-count argument is not excluded.
- EXP-0021 (R-0402), exact table to 4·10⁹, 21 s CPU.
  - Predictions P1–P5 were registered at d894ec6, the held-out check Q1 at 91881a1.
  - P1, P2, P4 passed. P3 failed: at fixed ⌊δ⌋ the hazard falls with size. P5 failed narrowly: sum witnesses explain 49.5 %,
    always with j = 1.
  - Q1 passed 10/10. It is an interpolation test, sharp in the drift rate.
- H-0016 (R-0403, `CONJECTURE`): positive lower density, with predictions for b = 30..33.
- Red team (two phases, independent context): **correct with fixes**.
  - It reproduced every output byte for byte, with an independent numpy check on five blocks.
  - Fixes applied:
    - heuristics no longer stated as facts;
    - the collapse restricted to z ∈ [0.4, 2.2] (for z ≤ 0 the hazard rises with size);
    - the upper half of the heuristic and the model's 9–10 % withdrawn (the per-step hazards at steps 2–3 are overestimated
      1.8–2.1×);
    - the obstacle narrowed to the named methods, and the aggregate route recorded;
    - the bin-30 cell, the "eight points" and the N for block 33 corrected.
- Per the reviewer's wind-down decision, this is worker-1's last task besides T0060 (R-0400).

## 2026-12-25: Atlas II loop T0059 (H-0010 for bounded defect from Altman's covering) — exact constant for δ < 3.96 (Claude Code)

- Task: prove H-0010 for as large a defect bound D₀ as possible using only the literature, without the pruning rules of
  T0015/T0020 that R-0341 depends on (condition (A2)). Outcome A for D₀ = 3.96 (`research/atlas2/T0059-H0010-bounded-defect/`).
- Altman 2015 (arXiv:1310.2894v2, same SHA-256 as in BIBLIOGRAPHY) re-read verbatim: Def. 2.8, Thm 2.9, Def. 4.6–4.8,
  Prop. 4.2, 4.5, 4.9 and the construction in the proof of Thm 4.10.
- `build_cover.py` builds S_(k,0.99) literally: k = 2, 3, 4 give 628 / 31,561 / 1,346,459 pairs, about 100 s for k = 4.
  B has 20 elements, T has 71, solid b are {1}, {1}, {1,6}.
  The pruning at every level is an elementary lemma. `--no-prune` gives byte-identical sets; for k = 4 that run has
  7,879,029 pairs at level 4 and takes 207 s.
- `bound.py` computes a per-pair region bound. For each k the largest upper bound equals the largest attained value:
  c₂ at 2¹⁵, c₃ at N₃, c₄ at N₄ = 2¹⁵(3¹⁰+1)(3²⁰+1). The top pairs were rechecked in 60-digit Decimal.
  R-0404 (Věta 1, Corollary 2: H-0010 for n < 3⁶² without (A2)), R-0405 (‖N₄‖ = 122: upper bound certified, exact value
  `CONJECTURE` per B-6), R-0406 (the best constant overall is ≥ c_∞ = 2.39188515605085899).
- Checks:
  - Coverage against the exact table: k = 2, 3, 4 give 970 / 22,855 / 290,338 leaders ≤ 10⁷, 0 missing.
  - The T0022 evaluator (uncapped) confirms < 2.3919.
  - Unit tests for B, T and the solid b against an independent DP (`tests/test_t0059_cover_sets.py`).
  - Lean `DefectMono.lean`: `lin_pow_mono`, `s_two_terms`, no sorry.
- Failed attempt: a k = 5 build for α = 0.99 passed 4 GB at the intermediate level 4 and was stopped. For α = 0.93
  (δ < 4.65) the count is 2,430,171 other pairs and 201,466,589 candidate products before deduplication, out of reach in
  Python. Next step: C with product screening.
- Red team: three reviews (independent reimplementation, proof against the source, code audit), each with an adversarial
  verifier. No substantive error.
  - The reimplementation, written from the paper before reading our code, gives the same pair sets and C values for
    k = 2, 3, 4 and the same suprema. It uses a different evaluator: branch and bound on boxes. It is committed in
    `red-team/reimpl/` and was rerun from the repository for k = 3, 4.
  - Major finding fixed: the first commit (a292b07) claimed a second independent build "supplied by the red team" before
    the red team had run. The sentence was written in advance and was false when written. It now points to the real
    second implementation.
  - Also fixed:
    - labels (Corollary 1 per B-6; the conditional label of Věta 1 and Corollary 2);
    - the dedup lemma and δ_min ≥ 0, with Prop. 4.2 and 4.5 added to the cited statements;
    - `--no-prune`;
    - n = 1 in `cover_check.py`;
    - blind spots of the coverage check (T, B element 244, b = 6), now covered by unit tests;
    - the strict attained-value test in `bound.py` (outputs unchanged);
    - δ(13) = 0.9958;
    - a broken `\rfloor`;
    - the Lean docstring reference.
  - Reports are in `red-team/reports/`.
- Process slips in the loop records: two progress timestamps were written a few minutes off the `date -u` output and were
  corrected in the coordinator.

## 2026-12-26 — Atlas II response to PR #33 (Codex)

- Applied the [review](https://github.com/Polik9000/integer-complexity-lab/pull/33) at
  `63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35` to PR #32 on `research/loop`. The audited
  `ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4` stays in the ancestry. The [response](REVIEW-RESPONSE.md)
  maps the 23 correction items, all 107 result verdicts and the separate hypothesis verdicts to pinned sources.
- R-0359, R-0364 and R-0389 now require ℓ ≥ 3. The old premise fails for every point at ℓ = 0.
  Lean checks the corrected implications and the negative control. The one-point margin remains open.
  R-0361 needs the longer interval k ≥ ℓ + 2σ for the intermediate exponent assertion.
- R-0390 and R-0398 include the final term for an empty remainder. R-0399 remains a hand proof for arbitrary
  seed counts. Its lower bound uses the floor for real D. The constrained Lean specialization (3,1,3)
  suffices for 9 ≤ D < 12. No claim is made about a limiting base.
- The stability inference in R-0386 and the universal finite part of H-0006 are REFUTED.
  The original data, experimental windows, logs and pre-registrations remain available. Five failures of
  H-0013 were already documented in T0056. H-0015 was formulated after those failures and remains open.
  R-0405 follows from R-0404 and the expression. Its standalone exact-value status still awaits a lower
  certificate under B-6. See RESULTS.md for the precise evidence levels and dependencies.
- Rebuilt the four-billion table and checked its digest, extended the prefix search to 4.05 billion and
  repeated the targeted computations listed in the response. The extra exploratory r = 4 sampler did
  not finish before environment renewal. The completed archived cases match. The separate exact enumerations
  reproduced 150 and 298 orders for r = 3 and r = 4. A resource-limited local Lean replay was repeated
  successfully after freeing the temporary table. All 241 Python tests, certificate checks, Lean core
  replay, the 243-theorem axiom inventory and [CI for the corrected tree](https://github.com/Polik9000/integer-complexity-lab/actions/runs/51966489181)
  passed. The reviewer's [extensions](research/atlas2/REVIEW-EXTENSIONS.md) are UNVERIFIED pending separate review.

## 2026-12-27 · Atlas III B (Codex, research/atlas3-density)

* Started from PR #32 at `55a658676d225ed96fc865cfdc28e9222249f496`.
  [Rechecked](research/atlas3-density/BASELINE.md) the counting extension
  of PR #33 at `63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35` including the
  uniformity in the first-drop variant. R-III-B1 is PROVEN relative to the
  stated Atlas II inputs. Historical review decisions are unchanged.
* Planned [EXP-0022](experiments/EXP-0022-atlas3-density/) before regeneration.
  Two table builders reproduced R-0303 through four billion. The scan repeats
  the archived 30 blocks and measures what is forced without pairs.
  Finite counts R-III-B5 are COMPUTATIONALLY VERIFIED. Continued translation
  of the relative-defect curve to larger scales remains an OBSERVATION
  on the tested range only.
* [New counting proofs](research/atlas3-density/). First counted exceptions
  to tight multiplication by 107 using a forest of optimal sums, then
  recovered the active terms via antichains and ordered the multipliers.
  Charging nonexact leading products by a long run of twos reaches the
  square-root scale for first drops. A separate signed grouping argument
  at the cube-root scale gives exact stable tails simultaneously over
  unbounded shifts. R-III-B2 and B3 are PROVEN by hand, self-checked and
  submitted for independent review. There is no Lean claim.
* R-III-B4 is PROVEN by descending ordered matching. Intermediate histograms
  can improve the lower endpoint. Bounded spread and control of the
  long-horizon marginal discrepancy remain unproved. See the [failure
  record](research/failed-approaches.md). No power lower bound, strict
  density bound or resolution of H-0016.
* Local validation includes the Python suite, existing certificate verifier,
  direct dynamic programming checks of both scanners, exhaustive small
  couplings, and exact rational tests of the signed merging rule. The
  temporary four-billion-byte files are outside the repository.
* Follow-up on the same branch. [R-III-B6](research/atlas3-density/PATTERNS.md)
  transfers a fixed seed by separating unit contributions in the exact
  product and excluding intermediate factor splits. The general pattern
  application uses PR #30 at `32764320a3d6c7f7e135da40c3287abe8b28c435`
  with an extra fixed reserve in the last induction. For the exploratory
  finite prefixes at steps 1–5, exact transfer often fails in crowded small
  examples. The five-CSV replay passed. The two new finite tests distinguish
  the first observed drop from equality of all observed columns.
* R-III-B7 · [logarithmic upper bound](research/atlas3-density/LOG-BOUND.md).
  The elementary ternary average alone gives no strict bound at slope 3.
  The alternative multiplication at 6n+2 and the binary savings budget give
  a strict bound for F₁, also at that slope. The literature input (Konyagin
  and Oganesyan, Theorem 2) improves it to less than 0.888. The analytic
  implication is PROVEN. Tested the pointwise inequality and the weighted
  inequality through cutoff 500 with exact fractions. No bound on the
  full upper natural density of U follows. Choices of weights and cutoffs
  are part of the proof.
* Closing checks for III B. All 254 local tests and 24 existing certificate
  checks passed. The five stored CSVs matched the final analysis run.
  The subsequent editorial pass separates auxiliary equation labels (29a–c)
  from (30)–(33) and pins the profile scan to its exact source revision.
