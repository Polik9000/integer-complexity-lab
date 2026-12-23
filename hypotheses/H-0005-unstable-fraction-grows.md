# H-0005: the share of unstable numbers keeps growing with the size of the number

- **Status:** OBSERVATION (finite trend through 4·10⁸); the extrapolation below is a working hypothesis, not a `CONJECTURE`
  about density.
- **Related:** loop task T0001 (Atlas II, track A); [EXP-0011](../experiments/EXP-0011-unstable-density-4e9/README.md);
  Altman, Integers 18 (2018) A45, §2.4, Question 2 (density of unstable numbers).
- **Statement (finite, falsifiable; corrected 2026-12-23 after review T0001, O1):** for H = 1 the share p_1(b) of
  numbers 3 ∤ n in [2^b, 2^{b+1}) with a drop d_j(n) > 0 for some j ≤ H is strictly increasing for 12 ≤ b ≤ 29, and for
  H = 2 p_2(b) for 12 ≤ b ≤ 27. The increments p_H(b+1) − p_H(b) lie in [0.09, 0.20] (H = 1) for 19 ≤ b ≤ 28 and in
  [0.15, 0.30] (H = 2) for 19 ≤ b ≤ 26. Registered numerical bands P1–P6 in EXP-0011.
- **Evidence so far:** exact table to 4·10⁸ (SHA-256 = Atlas A); p_1 rises from 3.81 % (b = 14) to 5.71 % (b = 25),
  p_2 from 4.31 % to 6.85 % (b = 24); the hazard of a first drop at every step j ≤ 5 also rises with b.
  **2026-12-23, held-out test (EXP-0011, table to 4·10⁹, independently checked):** all six registered predictions
  P1–P6 passed: p_1(26..29) = 5.837, 5.966, 6.087, 6.202 %; p_2(25..27) = 7.056, 7.256, 7.452 %; h_2(27) = 1.580 %;
  inherited share 52.55 % at b = 29. The increments of p_1 shrink slowly (0.132 → 0.115 pp per doubling), so the
  growth decelerates (increments non-increasing from b = 19, strictly decreasing from b = 24); the data do not
  distinguish a finite limit from unbounded slow growth.
- **What it does not say:** nothing about whether the natural density exists, is positive, or equals 1. The empirical
  "around 3 %" (A45 p. 10) is reproduced as 3.75 % of n ≤ 3^14 with a variable horizon; it is not a stable value.
- **What would refute it:** a non-increasing step or a value outside the bands in the 4·10⁹ run (EXP-0011) — did not
  happen. A further test needs N ≥ 4·10¹⁰ (build × 14.6 per decade as measured, so ≈ 4–6 CPU-h, and 40 GB RAM: over the
  operating budget and this machine).
- **History:** 2026-12-23 created with the predictions, before the 4·10⁹ run (Claude Code, loop worker). 2026-12-23
  P1–P6 passed; status unchanged (`OBSERVATION`).
  2026-12-23 (review T0001, O1): the original statement is **REFUTED** and replaced above. It read: "for each fixed
  horizon H ∈ {1, 2}, the share p_H(b) … is strictly increasing in b for 14 ≤ b ≤ 29, with increments of 0.09–0.20
  (H = 1) and 0.15–0.30 (H = 2) percentage points per doubling". Refutation (data it was built on): increments of p_1
  for b = 14→15, 15→16, 16→17, 17→18 are 0.033, 0.233, 0.361, 0.074; of p_2 0.105, 0.225, 0.479, 0.162. Monotonicity was
  true; the increment bands hold only from b = 19. P1–P6 (new blocks only) are unaffected.

