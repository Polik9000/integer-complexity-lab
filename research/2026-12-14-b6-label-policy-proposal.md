# Proposal: label rule for exact values from pruned searches (BLOCKED.md B-6)

**Status of this document:** **adopted 2026-12-14** (the lead delegated the decision; rule added to CLAUDE.md §4; option (B) run, see the end).
Written 2026-12-14 (Claude Code), stacked on EXP-0008.

## The inconsistency

- R-0201 labels ‖2^k − 1‖ for 40 ≤ k ≤ 61 `COMPUTATIONALLY VERIFIED` on the strength of **two agreeing implementations**
  (our `exact_single.py` and He's solver, EXP-0002/0003), without a lower-bound certificate (except k = 61, R-0007).
- R-0204 labels ‖2^68 − 1‖ and ‖2^69 − 1‖ `CONJECTURE` on **exactly the same kind of evidence**.
- R-0203 (k = 62..67) is `COMPUTATIONALLY VERIFIED` with two implementations **and** an accepted certificate.

The two solvers share the mathematical method (Selfridge-pruned exhaustive split search, EXP-0003). Their agreement rules
out most implementation bugs but not a flaw in the pruning argument itself. The certificate removes that dependence: the
checkers trust only the lemmas of the certificate spec and their own code.

## Proposed rule (to add to CLAUDE.md §4 as a footnote to `COMPUTATIONALLY VERIFIED`)

> For an exact value ‖n‖ = v obtained by a **pruned** search (anything that does not enumerate all expressions or fill a
> complete table up to n), `COMPUTATIONALLY VERIFIED` requires both:
> (a) an expression with v ones accepted by `certificates/verify.py` (upper bound), and
> (b) a lower-bound certificate for ‖n‖ > v − 1 accepted by a checker with the statement pinned
>     (`--target/--claim-gt/--table-sha256`), together with a rejected tampered copy (root raised to > v).
> Two agreeing solvers without (b) give `CONJECTURE`, with the upper bound ≤ v separately `COMPUTATIONALLY VERIFIED`.

Out of scope of the rule: values read from a complete bottom-up table (R-0100, R-0101; the table is the computation, and the
1e8 table is byte-identical between two implementations), and agreement checks with a published table (R-0200), which are
finite comparisons.

## How R-0201 would be reconciled

| Range | Evidence today | Under the rule |
|-------|----------------|----------------|
| k = 61 | two implementations + certificates (EXP-0003/0004, R-0007) | `COMPUTATIONALLY VERIFIED`, unchanged |
| k = 55..60 | two implementations + **table-free certificates accepted by both checkers, tampered copies rejected** (EXP-0008 scaling rows in `results.jsonl`, body SHA-256 recorded). Upper bounds accepted by `verify.py` in the same rows. | `COMPUTATIONALLY VERIFIED`, unchanged; only the evidence column gains the EXP-0008 link |
| k = 40..54 | two implementations only | either **(A)** relabel `CONJECTURE` now, or **(B)** certify them with `run_k.py` and keep `COMPUTATIONALLY VERIFIED` |

Cost of (B), extrapolated from the k = 55 row (131 CPU-s for the whole per-k pipeline) with the measured factor ≈ 1.30 per k:
about **7 CPU-min for k = 40..54 in total**, plus ≈ 1 CPU-min of one-off table builds (`CONJECTURE`, ±30 %). That is far below the
rule-11 threshold (30 CPU-min). Certificates for these k are ≤ ≈ 4 MB each and could be committed (or not; their body SHA-256
is enough).

R-0202 (an `OBSERVATION` on R-0201 data) and R-0207 (ii) inherit the outcome for k = 40..54 and need no separate change.

## Recommendation

Adopt the rule and take **(B)**: it costs minutes, keeps the table k = 40..67 uniformly certified, and makes R-0201, R-0203 and
R-0204 consistent without downgrading anything that will be certified anyway. Until (B) has run, R-0201 should carry a note
that k = 40..54 have no certificate. If the lead prefers not to spend even that, (A) is the honest fallback.

Decision needed from the lead: adopt the rule? (A) or (B)?

## Outcome (2026-12-14)

Option (B) was run with `run_k.py` (commit `fc558be`, same 4-core container as EXP-0008): for every k = 40..54 He's solver and
`exact_single.py` agree with each other and with EXP-0002/0003, both checkers accept the table-free certificate, both reject the
tampered copy, and `verify.py` accepts the expression. Measured CPU: **820 s = 13.7 CPU-min** for the 15 k (the estimate above,
≈ 7 CPU-min, was low by about 2×), plus ≈ 1 CPU-min for the tables. Certificates 0.2–3.2 MB gzip; not committed, body SHA-256 in
`experiments/EXP-0008-mersenne-k62plus/results_k40-54.jsonl`. R-0201 now meets the rule; no label was downgraded.
