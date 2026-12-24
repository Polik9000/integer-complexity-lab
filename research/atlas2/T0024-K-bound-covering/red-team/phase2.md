# Phase 2 — code review + runs (T0024 cover_K.py, commit 957ed95)

Correction to phase1 (d)(i): delta_f is NONDECREASING in each e_i (f = A x_i + B, A,B >= 0 => f(3x) <= 3 f(x)),
so the region minimum is the corner e_large = E+1, as the code uses. (Phase 1 had the direction reversed.)

Per test:
1 m=3: OK (only n=1 maps to m=3).
2 m<=NT single point: exact; leader test uses floor(m/3) but caller guarantees nu>=1 => 3|m. Latent: no guard inside.
3 m>NT single point: cost_ub (3-split+table) / ubsearch expressions are genuine upper bounds; <, <= used correctly.
  All 12 (S43_t0015) / 44 (S43_t0020) T3 discards come from 3-split+table "cheaper m"; ubsearch never needed. Re-verified.
4 one large var: m = 3^nu g (c0/g + (Px/g) 3^(e_x-nu)); bound C(m/3)+3 <= C'(g)+C(c0/g)+C(Px/g)+3e_x; uniform in e_x.
  Needs e_x >= nu: guaranteed since caller skips nu > E. Latent: not asserted inside. Identity checked e_x=E+1..E+8,
  1343+158+3 regions, all OK.
5 factor: blocks match t_poly/t_eval DFS order (verified by product == t_eval at random points, own re-implementation).
  t_cost additive over root factors. C'(1)=0 only unsafe if no other factor (m=3). Only needed alone in 15 regions
  (S43_t0020); own re-check OK.
Refinement loop: unresolved/negative results at final E are counted in summary (not silent); crash if d>=12 (loud).
No pair reached E=12; max degree 4. Script exits 0 even with violations (summary line must be read).
Floats: every region re-checked with exact integer test 3^(2C'-2-nu) vs fx^6: 0 sign mismatches in S34, S43_t0015,
S43_t0020; all |slack|<1e-6 cases are exact zeros (fx power of 3), allowed by <=.

Runs:
- cover_K on covering_S34 (sha ea030a66..d2cd): reproduced K34_t0015 (8280 pairs, 0 viol, 0 unres).
- S34_t0020_alt regenerated via conv_t0020: reproduced K34_t0020.
- S43_t0015 (sha 8f56247c.., matches T0022 README) and S43_t0020_alt (sha 9d866d96.., regenerated identically from
  T0020 S43.txt sha 26e7896b..): instrumented re-run reproduces 0 viol / 0 unres; spot-check of 290 / 3409 / 30746 points
  <= 4e9 in discarded regions: no efficient leader.
- brute point check S34 up to 4e9: 5643 efficient leaders nu>=1, 0 violations.
- direct table scan (no covering): all 174,826 leaders m<=4e9, 3|m, m!=3, delta<43 delta(2): nu3 <= 2delta-2,
  min slack 0.2132 (nu=5).
- fuzz: ~83k random valid pairs, ~50k discarded regions spot-checked vs table: 0 unsound discards.
