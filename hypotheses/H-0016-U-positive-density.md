# H-0016: positive lower density of unstable numbers and a model for the first drop

- **Status:** CONJECTURE (registered 2026-12-25, loop task T0058). Part (b) is the hypothesis behind (a), supported by a
  held-out test; (a) is a heuristic consequence, not implied by (b) alone.
- **Related:** RQ-10, H-0005, R-0305, R-0300, R-0306, T0058 (`research/atlas2/T0058-U-upper/README.md`), EXP-0021.
- **Statement.**
  (a) liminf as X → ∞ of #U(X)/X is strictly positive. This implies that #U(X) = o(X) is false. The converse need not hold.
  (b) For 3 ∤ n with relative defect z = δ(n) − mean δ (at the size of n) in the middle range z ∈ [0.4, 2.2], the probability
  that C(3n) ≤ C(n) + 2 is approximately a fixed increasing function φ(z), independent of the size of n (b ≳ 23). For z ≤ 0
  this is false in the data (see Evidence).
- **Scope clarification (2026-12-26, after PR #33).** Part (b) is a heuristic model. For the finite Q1 check take uniform counting
  measure on the integers in each dyadic block with 3 ∤ n and ⌊δ(n)⌋ = d, using only complete cells with C(3n) available.
  The empirical hazard h is the fraction with a first-step drop. The frozen [Q1 code](../experiments/EXP-0021-T0058-tightness-hazard/q1.py)
  uses z = d + 0.5 − mean δ of the block, log-linear interpolation on the eight training points, at least 100,000 inputs per
  test cell within the interpolation range, and 0.8 ≤ h/φ(z) ≤ 1.25. This operational tolerance applies to the registered bin
  test. It does not specify a convergence law for individual z. The middle band would also need positive limiting lower mass
  and a positive uniform lower hazard to support (a). The predictions below remain untested on future complete blocks.
- **Evidence.**
  - Exact table to 4·10⁹ (EXP-0021): at fixed ⌊δ⌋ the first-step hazard falls sharply with size. In z the blocks
    20, 24, 28 give one increasing sequence (3.8 % at z = 0.34, 22 % at z = 1.34, 78 % at z = 2.72); these eight points share
    no z, so by themselves they show only monotonicity.
  - The support for (b) is the test Q1, registered before looking at the odd blocks 21..29: 10/10 cells with
    h/φ ∈ [0.92, 1.14]. Q1 is an interpolation test (the odd blocks lie between blocks already seen), sharp in the drift rate
    (it passes only for a shift of 0.18–0.20 per block). The z range was chosen after looking at blocks 20, 24, 28.
  - Fine grid (red team, z per number): within about ±7 % for b = 28–30 on z ∈ [0.4, 2.2]. **Counter-evidence:** for z ≤ 0,
    where about half of the numbers lie, the hazard at fixed z rises with size by 1.3–2× (z ∈ [−0.4, −0.2): 0.87 / 1.18 /
    1.28 / 1.33 % at b = 25 / 28 / 29 / 30).
  - The mean defect grows by about 0.2 per doubling while its spread stays near 0.78. Without a drop, δ(3^j n) = δ(n), so the
    relative defect falls by about 0.32 per step and later hazards decay.
  - A model "Markov in z" built on φ is refuted by the data: it overestimates the per-step hazards at steps 2 and 3 by
    1.8–2.1× and underestimates step 1 by 6–10 % (T0001 comparison). Its 9–10 % is not supported; the observed lower bound is
    7.87 % unstable among 3 ∤ n (b = 26, H = 3, T0001).
  - Heuristic for (a): if the first-step hazard as a function of z and the distribution of z stabilise, F1 alone has positive
    density, hence so does U. Nothing in the data supports an upper bound below 1 (the hazard at negative z and the later-step
    hazards grow with size).
- **Predictions registered now** (for a future table; b is the dyadic block, 3 ∤ n):
  - p_1(b) strictly increasing for b = 30..33;
  - p_1(31) ∈ [6.33, 6.50] %, p_1(32) ∈ [6.38, 6.62] %, p_1(33) ∈ [6.43, 6.75] %;
  - increments of mean δ in [0.17, 0.21] per block;
  - sd(δ) ∈ [0.77, 0.84];
  - the Q1 collapse (same φ, tolerance [0.8, 1.25]) holds for b = 31..33.
  Testing the full block b = 33 needs a table to N ≥ 3(2³⁴ − 1) ≈ 5.15·10¹⁰ (over the operating budget; plan and approval needed).
- **What would refute it.**
  - No finite computation refutes (a).
  - (b) is weakened if h/φ leaves the tolerance in new blocks, or if the drift seen at b = 29 (ratios 1.04–1.14) continues.
  - The predictions were written before the red team. They test (b) only on the bin-centre range z ∈ [0.3, 2.8].
  - (a) would be refuted by a proof that almost all n are stable. Per T0058 that needs a lower-bound method of a new kind.
- **History:** 2026-12-25 created (Claude Code, loop worker-1), after EXP-0021 (predictions P1–P5 registered at d894ec6, Q1 at
  91881a1). Same day, before the first commit: (b) restricted to the middle range, the model and the upper half of the
  heuristic withdrawn, after the T0058 red team (`research/atlas2/T0058-U-upper/red-team/phase2.md`).
