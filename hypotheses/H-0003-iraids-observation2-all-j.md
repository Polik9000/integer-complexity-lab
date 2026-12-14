# H-0003: ‖2^(2^j) − 1‖ = 2^(j+1) + j − 2 for all j ≥ 1 (Iraids' Observation 2, extended)

- **Status:** CONJECTURE.
- **Related:** RQ-2, RQ-9; R-0200, R-0203, R-0207; [`research/lit-Iraids2012.md`](../research/lit-Iraids2012.md)
- **Statement:** For every j ≥ 1, ‖2^(2^j) − 1‖ = 2^(j+1) + j − 2. Equivalently: Iraids et al.'s Cor. 2 bound
  A(n) ≤ ⌊log₂ n⌋ + H(n) − 3 is attained at every n = 2^j.
- **Source:** Iraids et al. 2012, Observation 2 states it for 0 ≤ k ≤ 5 (false at k = 0 as printed, since ‖1‖ = 1; see the
  literature note) and says "it seems" it holds for all n = 2^k, k > 0. It is not stated as a hypothesis there.
- **Evidence so far:** j = 1..5 `LITERATURE + COMPUTATIONALLY VERIFIED` (Iraids Table 3, R-0200). j = 6: ‖2^64 − 1‖ = 132,
  `COMPUTATIONALLY VERIFIED` (EXP-0008, R-0203: two implementations and a table-free lower-bound certificate accepted by two
  checkers). The upper bound ≤ 2^(j+1) + j − 2 holds for every j (Cor. 2, `LITERATURE`); only the lower bound is open.
- **What would settle it:** a proof of the matching lower bound for all j (refutation: one j with a shorter expression).
  The next case, j = 7 (2^128 − 1, predicted 261), is far beyond our exact search (EXP-0008 extrapolates the practical limit
  at k ≈ 72–80), so computation alone will not go further soon.
- **History:** 2026-12-14 created after reading the source (Claude Code).
