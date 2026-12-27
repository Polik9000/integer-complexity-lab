# EXP-0022 · Atlas III B · Complexity distributions and observed drops

| Field | Plan |
|---|---|
| Date | 2026-12-27 |
| Target | [RQ-10](../../RESEARCH_QUESTIONS.md) and [H-0016](../../hypotheses/H-0016-U-positive-density.md) |
| Inputs | [EXP-0011](../EXP-0011-unstable-density-4e9/) at `55a658676d225ed96fc865cfdc28e9222249f496` |
| Budget | Medium. Reuse the requested 4 billion table via the documented builder. Approximately 4 GB file, under 9 GiB total memory including file, one machine. No larger table. |

## Analysis plan

The table itself is regenerated outside Git. Before using it require 4,000,000,001 bytes and SHA-256
`3e0f0db5b2445b1fcbb583f04d367bf02a378c47ab745464f1b711fa78c37284` (R-0303).
The full recurrence check and independent reconstruction belong to EXP-0011 and PR #33.
A small unpruned implementation will cross-check the new analysis.

1. On complete windows compare the histograms of C(n) and C(3^h n) − 3h. Determine how much
   of the actual drop count is *forced* by the two marginal distributions, without pairing.
   Split by divisibility by 3. Check bounds against actual pairs and vary the horizon.
2. Quantify how much of the observed relative-defect dependence follows from these histograms.
   Compare exact aggregate constraints with conditional frequencies. Look for failure of
   extrapolation across sizes or across steps.
3. Investigate a separate construction. Test any new structural conditions and small counterexamples
   independently of the distributional measurements.

This is exploratory work. The historical block fractions and H-0016 are already known.
The incomplete block 30 cannot test the pending predictions for full blocks 30–33.
A zero cumulative drop at horizon h is right-censored. All asymptotic statements require proofs.
