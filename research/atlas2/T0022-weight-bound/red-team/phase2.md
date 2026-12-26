# Red team J — phase 2 (after reading T0022 README and *.py)

## Comparison
- cover_weight2.py implements exactly the region bound of claim (1) (P_S evaluated at 3^{e_small}; delta at small, large=E+1).
  Main loop: for E in [1,2,4,6], break as soon as bound <= target (default 3.0) => every pair stops at E=1. So the
  published 2.5905 / 2.6898 are E=1 numbers. Matches my phase-1 finding.
- Own reproduction (own parsers, no repo import): S_34 E=1 2.590458; T0020 S43.txt (SHA 26e7896b…37a50 = T0020 README) parsed
  in native T0020 format: E=1 2.689768 (argmax 32768(3x+1)(3y+1)(3z+1):42, (L,L,L)). Both reproduced.
- Tightened (per-pair min of crude bound log2 W - delta_fC(0) and region bounds E<=10; each is valid, region bounds <= crude):
  S_34 <= 2.39267 (E=6), 2.39189 (E=10); T0020 S_43 <= 2.3930 (code/myweight43.py, TARGET=2.393, ~10 s).
  Table to 4e9: max 2.391885 at 2^15(3^10+1). So beta = 2.393 is available for delta < 43 delta(2) (given S_43 correct).
- All 8 280 (S_34) and 1 135 638 (S_43) pairs: coefficients > 0, constant term > 0 => monotonicity argument applies.
- README Thm 2: V_H(D) = floor(D/e)(B(D)+2^{D+2}); kappa_H uses V_H(Lambda+1) => 2^{Lambda+3}; explicit estimate uses
  2^{Lambda+3}. README correct. The 2^{Lambda+2} in the task prompt's expansion is a transcription error (not found in any
  .md in the loop worktree).
- Three places of the digit bound: README list = my list (Lemma S(i), S(ii), Lemma 2.2'). Aux conditions argued via
  B(Lambda) <= Lambda/3+2 <= 2^{Lambda+6}: OK.
- Cor 3 numbers at Lambda=3.6: own calc 1010 + 42*(3+78.25) ~ 4.42e3; kappa: 2*2^{33.6} + 42*2^{41.9} ~ 1.7e14. OK.

## Evidence gaps
- Thm 1 second bullet rests only on T0020's S_43 (pruning P1–P6, justified only in code comments, not red-teamed; R-0332's
  (A2) concerns T0015's rules R1–R5, D1, D2, T). T0015 S_43 row empty; EXP-0015 results "(pending)". "podmíněno jako
  R-0332" understates this.
- Label COMPUTATIONALLY VERIFIED is for finite statements (CLAUDE.md §4); Thm 1 is infinite, conditional on LITERATURE
  (Thm 4.10, Prop 2.14) + covering correctness. Should be stated as conditional proof with computational step.
- "Mez je téměř těsná" (2.5905 vs 2.392): not tight; tight only with E>=10 (2.39189).
- No exact command/runtime/commit for the S_43 run in T0022 README; EXP-0015 pending.
- Důsledek "base exactly 2" depends on R-0329 (not checked).
