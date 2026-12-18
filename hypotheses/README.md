# Hypotheses

One file per hypothesis: `H-NNNN-short-name.md`. Never delete one. Change its status instead.

Template:

```markdown
# H-NNNN: <title>
- **Status:** CONJECTURE | OBSERVATION | UNVERIFIED | COMPUTATIONALLY VERIFIED (finite range) | PROVEN | REFUTED
- **Related:** RQ-…, EXP-…, R-…
- **Statement:** <precise>
- **Motivation / evidence so far:**
- **What would refute it:**
- **Planned test:**
- **History:** <dated status changes>
```

| ID | Statement (short) | Status |
|----|-------------------|--------|
| [H-0001](H-0001-m61-exact-computation-feasible.md) | ‖2^61−1‖ can be computed exactly on a single machine | COMPUTATIONALLY VERIFIED (117 s, EXP-0002) |
| [H-0002](H-0002-m61-below-127.md) | ‖2^61−1‖ < 127 | REFUTED (computationally, EXP-0002 + EXP-0003; not a proof) |
| [H-0003](H-0003-iraids-observation2-all-j.md) | ‖2^(2^j)−1‖ = 2^(j+1) + j − 2 for all j ≥ 1 (Iraids' Observation 2 extended) | CONJECTURE (j ≤ 6 checked; j = 6 by EXP-0008) |
| [H-0004](H-0004-rare-tight-exponents.md) | The count of tight binary-bound exponents up to X is O(X^(299/300)) | CONJECTURE (proof proposed, moment checks completed) |
