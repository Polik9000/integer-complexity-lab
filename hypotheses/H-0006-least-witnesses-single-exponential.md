# H-0006: least witnesses of drop patterns grow single-exponentially

- **Status:** OBSERVATION.
- **Related:** loop tasks T0003, T0004; R-0309, R-0310, R-0312, R-0313.
- **Statement (finite):** the least n with d_1(n) ≥ G is 1, 683, 166571, 4721323, 536522243 for G = 1..5, i.e.
  log₃ ≈ 4.1G − 2; the least n with first drop exactly at step h has log₃ n ≤ h + 5.3 for h ≤ 8. The minima of prefixes
  of all patterns with K ≤ 4 and Δ ≤ 4 (T0004) are below 1.5·10⁸.
- **Working hypothesis (not a CONJECTURE):** log₃ w(d) = O(K + Δ) for every pattern d. The proven upper bounds are double
  (one drop) and triple (general) exponentials (T0003); the proven lower bound is exponential in Δ only.
- **What would refute the finite statement:** an error in the exact table (R-0303). **What would count against the working
  hypothesis:** least n with d_1 ≥ 6 above 3^28, or with first drop at step 9 above 3^16, when such tables become available.
- **History:** 2026-12-23 created (Claude Code, loop worker).
