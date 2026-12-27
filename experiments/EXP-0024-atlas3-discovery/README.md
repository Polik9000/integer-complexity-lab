# EXP-0024 · Atlas III D

| Field | Plan frozen before discovery scan |
|---|---|
| Date and branch | 2026-12-27, research/atlas3-discovery from 55a658676d225ed96fc865cfdc28e9222249f496 (#32) |
| Question | How far can multiplication **lower** the actual complexity, including on successive steps? What structure is lost by looking only at costs individually? |
| Inputs | EXP-0011 exact table, Atlas A (#21) and B (#22), see below |
| Cost | Reuse the requested 4 GB read-only table. Stream or map read-only, one CPU per pass, no committed binary, small output. Target under 30 CPU minutes, no paid resources. |
| Evidence | Exploratory. Finite comparisons do not license extrapolation. Separate all analytic claims from the table. |

## Protocol

1. Require both SHA-256 values below, byte zero reserved. Check sparse data by joining
   both pinned CSVs, use only price matches with nonempty independent_exact.
   Use the audited million-key root census as a control on factor-based counts.
2. Explore on targets up to 400,000,000. For each fixed multiplier q measure
   C(n)+C(q)−C(qn), allowing actual decreases. Track successive doublings,
   complexity fibres and iteration, prime factorization, Zeckendorf and positional
   digits, and the shortcut Collatz step. Select coding and finite tests here.
3. Before opening the larger targets for analysis, commit falsifiable predictions
   and conventions for ties and truncation. Hold out targets in (400,000,000,4,000,000,000].
   This is a disjoint window of one table, not a second generator. Cross-check
   independently generated small costs, and exhaustively check the high window
   for the primary statistics. Clearly mark analyses added afterwards.
4. Pursue the most useful mechanism. First analytic candidate is the separated
   family 3^k+b. Multiplying by q changes both its leading coefficient and
   the cost of the low ternary digits. Account for all optimal product splits.

## Input checks before measurement

* EXP-0011, bytes 0 through 4,000,000,000,
  `3e0f0db5b2445b1fcbb583f04d367bf02a378c47ab745464f1b711fa78c37284`.
* Atlas A [manifest](https://github.com/Polik9000/integer-complexity-lab/blob/be62968b4f8f72be71a4f5ee2d9fd34628e4d4ab/research/structure-atlas/A-data/MANIFEST.json),
  bytes 0 through 400,000,000,
  `939a78d3ddf819c042cbbb386b7f46f1dd4177639947d5708e9f41e42ef7bc6f`.
* Both matched the supplied data already available locally. See
  [audit scope](https://github.com/Polik9000/integer-complexity-lab/blob/c847aec7416d14e6d1ba49b5699003cedb3f62a4/research/structure-atlas/B-audit/AUDITED-RANGES.md).
  The full recurrence check is inherited from EXP-0011.
