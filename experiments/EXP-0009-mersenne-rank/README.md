# EXP-0009 · Mersenne constructions and rank bounds

| Field | Plan |
|---|---|
| Date | 2026-12-18 |
| Questions | RQ-2, RQ-8, RQ-9, H-0003 and H-0004 |
| Cost | cheap, single host, sequential phases, <30 CPU-min, <2 GiB working data / RAM. No run beyond k=69 for exact Mersenne values. |
| Base | 3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8 |
| Experiment | Recompute both prime costs with v2 and strict. Test top-K bounds against full tables and the old generator, then try shorter certificates on M61, M67, M68 and M69. Check pinned roots, negative controls and upper expressions. Explore root alternatives on M67 within budget. Compare direct and transformed Fibonacci expressions and mixed radix exponent constructions. |
| Limits | Only a verified certificate pair can change an exact status. Retain every failure. No large files, external correspondence or third-party PDF. |

## Addendum to the plan, 2026-12-18

Test H-0003 on subproducts of Fermat numbers. A single strict saving in a subset would disprove that hypothesis. Consider the first six subproducts containing the factor 2^64+1 (masks 64 through 69). Budget for this additional non-Mersenne test is up to 5 CPU-min, with a 25 s exploratory probe first. The exact Mersenne search remains capped at exponent 69.
