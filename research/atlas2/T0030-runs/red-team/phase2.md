# Phase 2 — comparison with T0030-runs/README.md and data check

## Proofs vs. phase 1
README proofs of Lemma 4, Thm 1, Thm 2, Cor 3 coincide with my reconstruction step by step
(γ condition M(r+H_0+1)=M(2H_0); Λ_i<2H_0; κ monotone; κ_B(1,c_r) ≤ 7Φ(r+3)+5ℓ_{r−1}+9; κ(2H_0,a,b+L) ≤ 3Φ(2H_0+1)+4ℓ_r+8;
k_0 ≤ 7Φ(S+1)+5log₃(L+2)+4). No mathematical error found. Thm 2 correctly cites Cor B (not Lemma C(ii), which carries 3∤c).

Remarks:
1. Thm 2 is qualitatively immediate from manuscript Lemma 4.2 (eventual stability of 3^ℓ+c for every fixed c≥1) by
   taking the max of finitely many thresholds; README's "not found in sources read" should say so.
2. 6/e = 55.964…, README says ≈55.97 (rounding slip).
3. Lemma 4: 3∤a superfluous (Lean Path.gap_lower has no such hypothesis either).
4. Lean part not checked by me.

## Data
- Own table to 5.2e8 built from repo complexity_table.c: identical to prefix of ~/data/exp0011/cost.bin.
- runs.c recompiled on cost.bin: runs.txt reproduced byte-for-byte.
- Own rescan (scripts/myruns.c, with end flush): longest = 22 at 169866667 confirmed; no run touches lim
  (runs.c lacks the end flush — harmless here, should be fixed).
- README's "first run of length L" list = first *maximal run of exactly L* (non-monotone: 30235 for L=4 but 18891 for L=5).
  Least start of a run of length ≥ L: 1, 1366, 6297, 18891, 18891, 323632, 323632, 323632, 1557334, 1557334, 1557334,
  12395861, 49554774, 55814827, 55814827, 79653547, 79653547, 169866667 (L=18..22).
- Mechanism claim inaccurate: members i=14,18,20 of the 22-run have C(3n)=C(n)+3 (no step-1 drop); they are certified
  only at step 2: C(9n)=64 < C(n)+6=65. Independent witnesses inside my 5.2e8 table:
  9(s+14) = 1 + 4·382200032, 9(s+18) = 5·305760033, 9(s+20) = 1 + 7·218400026, each of cost 64.
  So all 22 members are certified with my own table, but only 19 via 3n = 509600000+3i+1.
- check_run.py checks the run and its neighbours only; it does not confirm "longest" (my rescan does, same table).
