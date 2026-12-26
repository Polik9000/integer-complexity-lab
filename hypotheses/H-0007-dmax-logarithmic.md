# H-0007: the maximal total saving grows like log N

- **Status:** OBSERVATION (working hypothesis, not a CONJECTURE).
- **Related:** loop task T0006; R-0312, R-0314, R-0315.
- **Statement:** D_max(N) = max_{n ≤ N} Δ(n) satisfies c log N ≤ D_max(N) ≤ c' log N for constants c, c' > 0.
- **Known:** (e/2 − o(1)) log₂ log₃ N ≤ D_max(N) ≤ (0.5552 + o(1)) log₃ N (R-0314, R-0315); separation methods cannot prove
  more than e·log₂ log₃ N (R-0315). Data: the least n with d_1(n) ≥ G (G ≤ 5; first drop, not Δ — corrected 2026-12-24) has log₃ n ≈ 4.1G − 2, so D_max(N) ≳ 0.24 log₃ N
  for N ≤ 4·10⁹.
- **What would count against it:** the least n with d_1 ≥ 6 above 3^28 once a larger table exists.
- **History:** 2026-12-23 created (Claude Code, loop worker).
