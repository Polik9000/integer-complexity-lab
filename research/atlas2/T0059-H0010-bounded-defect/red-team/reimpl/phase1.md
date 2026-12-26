# T0059 red-team, independent reimplementation: PHASE 1 record (written before reading anything in research/atlas2/T0059-*)

Source used: altman2015.txt (pdftotext of arXiv:1310.2894v2), Def. 2.2-2.8, Thm 2.9, Def. 4.1, Prop. 4.2, 4.5, Def. 4.6-4.8,
Prop. 4.9, Thm 4.10 proof (items (1)-(5) of S_{k+1,alpha}). alpha = 99/100.
Code (all mine, this directory): basics.py (B, T, solid), cover.py (S_k), bnb.py (branch and bound), verify.py (fixed-threshold
re-run + 60-digit Decimal recheck), dpcheck.py (independent DP of ||n|| for n <= 140000: 0 mismatches vs cost.bin).

## Basic sets
- B_alpha (leaders with delta < 0.99; scan of all n <= 4e8 with cost.bin; beyond 4e8 completeness rests on Altman-Zelinsky Thm 1.6):
  |B_alpha| = 20 = {2,3,4,5,7,8,10,14,16,19,20,28,32,40,64,82,128,244,256,512}. (13 excluded: delta(13)=0.99604; 730=3^6+1 excluded.)
- T_alpha: bound 1/(n-1) > 3^(0.01/3)-1 = 0.0036687544 gives n <= 273; m-irreducible (no a*b, a,b>=2, with ||a||+||b||=||n||),
  and no solid b, 1<b<=n/2, with ||n|| = ||n-b||+||b||. |T_alpha| = 71 (including 1):
  1,2,3,5,7,11,13,17,19,23,29,31,37,41,43,46,47,53,55,59,61,67,71,73,79,82,83,89,97,101,103,107,109,113,115,118,121,127,131,137,
  139,145,149,151,157,161,163,167,173,179,181,191,193,197,199,211,217,223,227,229,233,235,239,241,244,251,253,257,263,269,271.
- Solid b used in items (2),(3): level 2: ||b|| < 3.8728 -> {1}; level 3: ||b|| < 4.8628 -> {1}; level 4: ||b|| < 5.8528 -> {1, 6}.

## Pair counts (dedupe = canonical polynomial up to variable renaming, keep smallest C; "filter" = drop d0 := delta_{f,C}(0) >= k alpha)
| level k | raw constructions (no dedupe) | literal deduped, unfiltered | literal deduped, filtered at end | recursive pruning (filter each level before building next) |
|---|---|---|---|---|
| 2 | 10311 | 2251 | **628** | 628 |
| 3 | 106534743 | 632613 | **31561** | 28797 |
| 4 | 2201433930843 | not built (infeasible); exact restricted build had 15215127 | **1346459** (deg 0/1/2/3: 139984/507861/540109/158505) | 1149312 |
Level 3 literal-filtered by degree: 10681/15612/5268; level 2: 462/166.
The level-4 literal-filtered set was built exactly using: d0 additive under tensor (so only S_2 x S_3 combos with d0 sum < 3.96),
and d0 can drop by at most 3log3(2)-1 = 0.8928 through f -> f x + b (b in {1,6}) or v(f x + b), so S_3 kept with d0 < 4.853.
Both pruning variants are valid coverings (a pair with d0 >= i alpha efficiently represents nothing in B_{i alpha}).

## Bound method (b)
Pair value V(e) = log2 s(f(3^e)) - delta_{f,C}(e) over e with delta_{f,C}(e) < k alpha. Branch and bound on boxes prod [lo_i, hi_i]
(hi may be infinite): delta_{f,C} is nondecreasing in each e_i (f has nonnegative coefficients), so delta >= delta(lo) on the box
(box empty if delta(lo) >= k alpha); s(f(3^e)) <= sum_T s(h_T) where f(3^e) = sum_{T subset free} h_T 3^{e_T} and h_T are integers
determined by the fixed coordinates (s subadditive, s(3m)=s(m)). Bound = log2(sum_T s(h_T)) - delta(lo). Split the free
coordinate with smallest lo into {lo_i} and [lo_i+1, hi_i]. Pass 1: running threshold = best attained value. Pass 2 (verify.py):
fixed threshold A - 1e-10, all points above it re-evaluated with 60-digit Decimal. All pruned leaves had float bound <= A - 1e-10
(float error ~1e-13), so sup <= A rigorously, and A is attained. Pair value = true value is guaranteed for the maximiser
(a non-efficient representation would make the true value larger by >= 1, contradicting the bound).

## Results (identical for literal-filtered and recursive-pruned sets)
| k | cap | rigorous upper bound = attained max | attained at (smallest N) | pairs explored beyond root |
|---|---|---|---|---|
| 2 | delta < 1.98 | 2.391838910716 (= 45 log3 2 - 26 = 2.39183891071558467) | N = 2^15 = 32768 (also 3*2^15) | 14 of 628 |
| 3 | delta < 2.97 | 2.391885155268 (2.39188515526769681) | N = 2^15(3^10+1) = 1934950400 | 1881 of 31561 |
| 4 | delta < 3.96 | 2.391885156051 (2.39188515605085899) | N = 2^15(3^10+1)(3^20+1) = 6746754873363660800 | 80980 of 1346459 |
Next-best distinct values: k=4 max pruned leaf bound 2.391885155529 (< A - 1e-10); k=3 2.391854325653; k=2 2.370541022150.
Run times: k=4 cover build 165 s (literal) / 76 s (recursive), B&B 6-10 s.

## Hand check of extremal numbers
- 32768 = (1122221122)_3, 10 digits (< 3^10), s = 16; ||2^15|| = 30 (table) -> delta = 30 - 45 log3 2 = 1.608161089284; value 4 - 1.608161... = 45log3 2 - 26.
- 1934950400 = (11222211221122221122)_3, s = 32 (two disjoint copies); ||.|| <= 30 + ||3^10+1|| = 30+31 = 61; delta = 61 - 3log3 N = 2.608114844732;
  value = 45log3 2 - 26 + 3log3(1+3^-10).
- 6746754873363660800 = (1122221122 x4 interleaved)_3, 40 digits, s = 64; ||.|| <= 30+31+61 = 122; delta = 3.608114843949;
  value = 45log3 2 - 26 + 3log3(1+3^-10) + 3log3(1+3^-20).
- Exactness of ||N3|| = 61 and ||N4|| = 122 is NOT from the table (N > 4e8): it follows from the level-below result (if ||N3|| <= 60 then
  delta(N3) <= 1.608 < 1.98 and log2 32 - delta >= 3.39 > 2.3919, contradicting the k=2 sup; same for N4 with k=3).

## ERRATUM appended after phase 2 (original text above left unchanged)
- delta(13) = 8 - 3 log3 13 = 0.995847441582 (not 0.99604 as written above). 13 is still excluded from B_alpha. delta(730) = 0.996256726378.
