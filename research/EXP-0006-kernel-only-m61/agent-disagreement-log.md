# EXP-0006 — Agent disagreement log

## Process

- Six specialist agents (Lean formalization, proof audit, mathematics, compiler/performance, adversarial,
  reproducibility/security) received the same neutral brief ([`agent-reports/COMMON_BRIEF.md`](agent-reports/COMMON_BRIEF.md))
  plus a role-specific assignment. The brief named families A, B, C and asked for other proposals; it did **not** reveal
  the primary agent's preference. Round 1 ran in parallel without contact between agents.
- The primary agent built its own pilot during round 1, before reading any round-1 report.
- Round 2 ([`agent-reports/ROUND2_BRIEF.md`](agent-reports/ROUND2_BRIEF.md)): every agent read the others' reports and the
  primary's pilot and was asked to attack them.
- All agents are instances of the same model family as the primary agent. Their agreement is correlated and is **not**
  evidence of correctness; the evidence is the kernel-checked proofs and the measurements. No human or external expert
  has reviewed any of this.

## 1. Convergence (recorded, not relied on)

| Point | Who arrived at it independently in round 1 |
|---|---|
| Record order is not essential; strong induction on the value works because `theoremC` needs `lb` only below `m` | math auditor ("variant G"), proof auditor (`Global.lean`, kernel-checked), perf specialist (prototype), Lean specialist ("D"), primary (pilot) |
| Checkpointed state (A) is the wrong shape (state must be literal; ≥ 0.39 M live claims per boundary) | Lean specialist, perf specialist, math auditor (measurement), primary |
| `Nat.log2` is not kernel-accelerated; `land`, `>>>`, `%`, `/`, `^` are | perf specialist, Lean specialist, primary |
| Nothing is reused across declarations; memory grows with kernel time per declaration | perf specialist, Lean specialist |
| `#print axioms` is insufficient; a kernel replay is needed | adversarial, repro-security, proof auditor |

## 2. Disagreements and their resolution

| # | Topic | Positions | Resolution | Status |
|---|---|---|---|---|
| D1 | Which variant of D | Lean specialist (r1): position-indexed tables + per-claim index hints. Primary/perf/proof auditor: key BST/trie with lookups recomputed. | Lean specialist (r2) withdrew hints: a lazy per-pair test (Selfridge first, then look up one side) gives ≈ 0.82–0.89 lookups per check vs 0.76 with hints and 2.00 now (Python replay on k=30/40), without hint data or generator coupling. Proof auditor (r2): the BST proof is 196 lines and done; hints would add loop/index lemmas that exist only with `sorry`. | **resolved**: key BST + lazy test (to be implemented and re-proved; only `baseK`/`lbK` proofs change) |
| D2 | Can a piece be skipped in the assembly? | Primary (and proof auditor r1): a missing piece does not type-check. | Proof auditor r2 (MEASURED, toy file): false — the kernel evaluates the missing subtree inside the join; still sound. | **resolved**: claim corrected in all docs; linter + time cap added to the plan |
| D3 | Is pinning the headline text enough? | Proof auditor r1 and repro-security r1: check the literal statement line. | Adversarial r2 (MEASURED): an `OfNat Nat 127` instance in a generated module keeps the exact text and proves ‖N‖ ≥ 1; every checker accepts. | **resolved**: pinned `Target` module importing only `Basic` (implemented; swap control rejected); repro-security's ban on `instance`/`notation` in generated files kept as an additional, not a replacement, measure |
| D4 | How many heavy re-checks at k=61 | Adversarial: leanchecker + nanoda + con-leche + `leanchecker --from-export`. Repro-security: exactly one heavy replay (each catches A1/A2/A7; the cheap axiom walk catches A3/A4/A6); four would cost ≈ 70–90 CPU-h. | Primary: one independent-kernel replay (nanoda or con-leche) if its k=40 cost is ≤ 2–3× the build, else `leanchecker`; both if the lead wants defence against a Lean-kernel bug. | **open**: decided after a k=40 rehearsal of the audit pipeline (plan step) |
| D5 | k=61 CPU estimate | Primary: ≈ 18 CPU-h (range 15–30). Perf r2: 21–24 h as written, 8–12 h optimised. Lean r2: ≈ 25 h as written, 13–15 h with the lazy test. Math r2: the exact counts are right; coefficients rest on a sample that misses the tail. | All three estimates are independent derivations from overlapping data; the main common uncertainty is lookup depth (sample at depth ≈ 11, real ≈ 21). | **open**: best current range **18–30 CPU-h as piloted, ≈ 8–15 CPU-h with the two cheapest optimisations**; to be replaced by a measurement at full table depth (plan step 4–5) |
| D6 | Cost of `import Lean` per process | Primary: ≈ 2.3 GB per process; 8 parallel processes reached 9 GB PSS at start-up. Perf r2: only ≈ 11 MB of `import Lean` is private memory; the rest are shared mmapped pages; "not a priority". Lean r2 (MEASURED): with 4.35 module-system `meta import` a consumer peaks at 295 MB vs 1,543 MB. | Measurements disagree (PSS at start-up vs. steady-state private memory); not reconciled. | **open**: measure 4 concurrent chunk processes at k=40 with both layouts |
| D7 | Sampling for the cost model | Primary: 8 claims per 4-bit band. Math r2: band means from 8 claims have 42–164 % relative error; the top 1 % of claims carry 17.5 % of product splits; one claim (m = 2^61 − 2) has 4,607 product splits. | Accepted: the estimate uses exact counts, so it does not inherit the sampling error directly; coefficients and per-declaration memory do. | **resolved in plan**: next measurement includes the ≈ 50 heaviest claims, at full depth; chunking by estimated cost; single claims with thousands of splits need their own declaration (≈ 16 kernel-s) or claim-internal splitting (not designed yet) |
| D8 | Slicing implementation | Primary: `all_of_take_drop` chains in the chunk modules. Lean r2: nested `.drop` is quadratic; heavy modules then import Mathlib only for that lemma; better cut smaller `kdata_tree` leaves balanced by splits. | Accepted. | **resolved in plan**: cost-balanced leaves; slicing only as a fallback, lemma moved to a core-only module |
| D9 | The `q < p` guard | Math auditor: mathematically redundant (q ≥ p fails `a^0 ≠ 1`). Proof auditor: needed by the induction proof. | Both right; keep the guard (one comparison). | resolved |
| D10 | `Load.lean` docstring said `#print axioms` would show any axioms | Repro-security, adversarial: false in general (A1, A2, A6, A7). | Docstring corrected. | resolved |

## 3. Remaining uncertainties (explicit)

1. Real k=61 per-piece cost at full table depth, and the memory of the heaviest single claims (D5, D7).
2. Size and time of an external-checker export at k=61 (multi-GB, unmeasured) (D4).
3. Whether the module-system layout keeps the data `forceExpose`d and kernel-reducible at k=61 scale (Lean r2 measured
   the mechanism on small data only) (D6).
4. Trust in the Mathlib binary cache and in Lean's GMP-accelerated kernel arithmetic (no source shipped; mitigated only
   by an independent kernel).
5. Nobody outside the Claude model family has reviewed the soundness argument, the code or the audit procedure.
