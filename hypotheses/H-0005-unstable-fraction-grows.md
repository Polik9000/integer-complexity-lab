# H-0005: the share of unstable numbers keeps growing with the size of the number

- **Status:** OBSERVATION (finite trend through 4·10⁸); the extrapolation below is a working hypothesis, not a `CONJECTURE`
  about density.
- **Related:** loop task T0001 (Atlas II, track A); [EXP-0011](../experiments/EXP-0011-unstable-density-4e9/README.md);
  Altman, Integers 18 (2018) A45, §2.4, Question 2 (density of unstable numbers).
- **Statement (finite, falsifiable):** for each fixed horizon H ∈ {1, 2}, the share p_H(b) of numbers 3 ∤ n in
  [2^b, 2^{b+1}) with a drop d_j(n) > 0 for some j ≤ H is strictly increasing in b for 14 ≤ b ≤ 29, with increments of
  0.09–0.20 (H = 1) and 0.15–0.30 (H = 2) percentage points per doubling; registered numerical bands P1–P6 in EXP-0011.
- **Evidence so far:** exact table to 4·10⁸ (SHA-256 = Atlas A); p_1 rises from 3.81 % (b = 14) to 5.71 % (b = 25),
  p_2 from 4.31 % to 6.85 % (b = 24); the hazard of a first drop at every step j ≤ 5 also rises with b.
- **What it does not say:** nothing about whether the natural density exists, is positive, or equals 1. The empirical
  "around 3 %" (A45 p. 10) is reproduced as 3.75 % of n ≤ 3^14 with a variable horizon; it is not a stable value.
- **What would refute it:** a non-increasing step or a value outside the bands in the 4·10⁹ run (EXP-0011).
- **History:** 2026-12-23 created with the predictions, before the 4·10⁹ run (Claude Code, loop worker).
