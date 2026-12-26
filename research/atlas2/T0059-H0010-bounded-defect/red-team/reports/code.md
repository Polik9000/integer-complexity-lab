# T0059 oponentura: Audit kódu (code)

Strojově převzato z deníku workflow (pole `overall`, `findings`, `checks_passed`; ověřovatel: `verdicts`).
Text je anglicky, jak ho agenti vrátili. Cesty jsou zkrácené na `<scratch>` a `<repo>`. Jak se nálezy
zapracovaly, je v `../README.md`.

## Celkový posudek

I found no bug that would make the reported maxima too small or leave the covering incomplete. I read every piece the task listed and found it correct: the exact tests, the B_alpha/T_alpha ranges, the solid lists per level, the product indices, the dedup key, both prunings, the expansion, the region bound, the attained-value and decimal logic, and cover_check. The targeted tests agree. I rebuilt S2/S3/S4 and the SHA-256 hashes match the README. bound.py reproduced out/bound_S{2,3,4}.out byte for byte, and the decimal maxima equal c2, c3 and c4 to all 40 printed digits. Brute force over large boxes found no point that beats pair_bound. An independent C coverage check up to 4e8 found no missing leader for k=2,3,4. A k=3 build with pruning turned off gave a byte-identical S3. I recomputed B_alpha, T_alpha and the solid lists separately and they match. The remaining findings concern how much the tests can detect and how claims are documented. The worst is that cover_check (even with X=4e8) cannot see losses in T_alpha, in B element 244, or in the level-4 solid b=6. So those parts of the construction are checked only by reading the code; reading confirms they are right. The README also claims checks that cannot be reproduced from committed code: the k=4 pruned-vs-unpruned identity and a k=4 cover_check result that is referenced but never given.

## Nálezy

### F1 (minor): research/atlas2/T0059-H0010-bounded-defect/cover_check.py lines 28-29 (range(2, X + 1))

- **Problém:** cover_check skips n = 1. But 1 is a leader with delta(1) = 1 < k*alpha for every k >= 2, so it is in B_{k alpha} and must be covered (by (1,1) from T_alpha). If the pair (1,1) disappears, for example through an error in T_alpha, cover_check cannot notice.
- **Doklad:** cd <scratch>/redteam/code; DROPT=1 python3 bc_mut.py 3 99 100 mut/S3_noT1.txt; python3 <repo>/research/atlas2/T0059-H0010-bounded-defect/cover_check.py mut/S3_noT1.txt 3 99 100 <scratch>/tab/cost.bin 1000000 reports 'not efficiently represented: 0'. The C checker (ccheck.c, which starts at n = 1) reports 'MISS 1 cost 1 delta 1.000000'. No effect on the sup: log2 s(1) - delta(1) = -1.
- **Návrh:** Use range(1, X + 1) in both list comprehensions, or assert separately that 1 is represented.
- **Ověřovatel:** reálné = True, závažnost = note. Confirmed. In the committed cover_check.py (lines 32-33 at a292b07, not 28-29), the loops use range(2, X+1). n=1 is a leader (Def. 2.3, 3 does not divide 1) and delta(1)=1 < k*alpha, so it belongs to B_{k alpha} (Def. 2.5). I removed the line '1 : 1' from S2, and the committed cover_check still reported 0 misses at X=1e5. The C checker reports MISS 1 on S3 without (1,1), and that is the only miss up to 4e8. The bug has no effect on any claim: log2 s(1) - delta(1) = -1, and (1,1) and its descendants represent nothing else that matters. The only visible consequence is that the README leader counts (969 and 22854) leave out n=1, which the stated definition includes. I grade it note, not minor.

### F2 (minor): README 'Kontroly' (coverage check as evidence for the construction); build_cover.py T_alpha and solids_for

- **Problém:** The coverage test barely depends on T_alpha, on B element 244, or on the level-4 solid b=6. Up to X = 4e8, removing any single T_alpha element other than 1 changes nothing. Shrinking T_alpha to {1} loses only n=118 (k=2) and n=86140 (k=3). Removing 244 from B_alpha changes nothing. Removing b=6 at level 4 changes nothing. That last case is exactly what an off-by-one (level k instead of k+1) in solids_for would produce for k=4. Errors in these parts would therefore pass cover_check. Their correctness rests only on code review. I reviewed them and recomputed them independently, and they are correct.
- **Doklad:** Mutation copy: <scratch>/redteam/code/bc_mut.py (env DROPB, DROPT, KEEPT, DROPS). Log: mut/dropT_k3.log. All 71 single deletions: only DROPT=1 is detected, and only via n=1. KEEPT=1 gives 1 miss at k=2 (118) and at k=3 (86140). DROPB=244 gives 0 misses up to 4e8. DROPS=6 python3 bc_mut.py 4 99 100 mut/S4_noS6.txt gives 1346203 pairs, and ./ccheck cost.bin mut/p 400000000 3.96 gives 'leaders 815238 missing 0'. Every other B deletion is detected (36 to 5932 misses at X=1e7). cover_check.py itself reports 13 misses for DROPB=512 at X=1e6.
- **Návrh:** Say in the README that cover_check validates T_alpha and the level-dependent solid list only weakly. Add direct unit checks: B_alpha against an exhaustive scan, T_alpha against a second implementation, and solids_for(level) against a brute-force list for level = k+1.
- **Ověřovatel:** reálné = True, závažnost = minor. I reproduced every quantitative claim with my own copy of ccheck.c and my own dump script, using the committed bound.expand. (1) S4 without b=6 (1346203 pairs): 815238 leaders up to 4e8, 0 missing. The 256 dropped b=6 pairs efficiently represent only 20 leaders up to 4e8, all at most 3584 and all covered by other pairs. (2) S3 without B element 244: 41794 leaders, 0 missing up to 4e8. (3) T_alpha={1}: exactly one miss, n=118 at k=2 and n=86140 at k=3. (4) S3 without (1,1): only n=1 is missed. (5) Control: S3 without B element 512 gives 36 misses at 1e7. So cover_check cannot detect these omissions, even though dropping T down to {1} halves S3 (14918 vs 31561 pairs). I also recomputed the three ingredients independently in Decimal arithmetic. B_0.99 (leader scan up to 3e6) has the same 20 elements. T_0.99 (all factorizations, all solid splits, n<2000; largest size-admissible n is 273) has the same 71 elements, max 271. The solid lists at levels 2..5 are [1], [1], [1,6], [1,6,8,9]. So the construction is correct and the finding is about test power and documentation. Minor is right.

### F3 (minor): README.md Step 3 (line 75): 'Prořezané a neprořezané výsledné množiny vyšly pro k=2,3,4 bajt po bajtu stejné'

- **Problém:** build_cover.py has no option to turn pruning off, and no log of an unpruned run is committed, so the claim cannot be reproduced from the repository. For k=4 an unpruned build would need |S2| x |S3| = 2251 x 632613, about 1.4e9 level-4 products, each with a permutation key. That is far beyond the stated Python budget and memory, so the k=4 part of the claim looks unlikely to have been checked as stated. The claim matters little because the README proves the pruning valid.
- **Doklad:** I patched both prunings off (bc_noprune.py, env NOPRUNE=1) and ran k=3. Unpruned level 2 has 2251 pairs and level 3 has 632613, and the final S3_np.txt is byte-identical to S3.txt (cmp passes). So k=3 is confirmed. For k=4 I have no evidence.
- **Návrh:** Commit a --noprune flag and the log for the k values actually checked. Restrict the claim to k=2,3 unless a k=4 unpruned run, or a partial version such as unpruned items (2)-(5) plus a product count, is recorded.
- **Ověřovatel:** reálné = True, závažnost = minor. Confirmed for a292b07. build_cover.py has no option to turn pruning off and no unpruned log is committed, so the Step 3 claim of byte-identical output for k=2,3,4 cannot be reproduced. The k=3 identity holds: S3_np.txt has the same SHA-256 as S3.txt. One caveat on the reviewer's argument: the estimate of about 1.4e9 level-4 products assumes the product-loop break is also off. If 'unpruned' means add-pruning off with the break kept, the level-4 product count is about the same as in the pruned run, so k=4 is not implausible on cost grounds, only undocumented. That is how the author's uncommitted --no-prune flag works; it appeared in the working tree at 17:07, after the review. In that reading the comparison would not test the product cut. That cut is valid anyway: delta_min is additive, and products with f(1)g(1) < 3 have delta_min <= 2 < target.

### F4 (minor): README.md 'Kontroly' line ~115: 'Pro k=4 viz `results` v Reprodukci.'

- **Problém:** This reference points nowhere. The Reprodukce section and out/ contain no k=4 cover_check result. Coverage of S4 is therefore undocumented in the repository.
- **Doklad:** grep finds no k=4 cover_check output in the README or out/. My independent C check (dump.py plus ccheck.c, same logic as cover_check.py but also covering n=1) gives S4: 'pairs 1320432 X 400000000 D0 3.9600 leaders 815238 missing 0'. The other levels give S2 to 4e8: 1277 leaders, 0 missing, and S3 to 4e8: 41794 leaders, 0 missing. At 1e7 the counts are 970 and 22855, which match the README's 969 and 22854 once n=1 is added.
- **Návrh:** Add the k=4 coverage result, or remove the reference.
- **Ověřovatel:** reálné = True, závažnost = minor. Confirmed. The committed README (lines 108-109) says 'Pro k=4 viz `results` v Reprodukci', but Reprodukce and out/ at a292b07 contain no k=4 coverage result. The author has since added out/cover_check_S4.out (290337 leaders, 0 missing at 1e7) and edited the README, but both changes are uncommitted; the file was created at 16:31, after the 16:21 commit. My run on S4 without b=6, which is a subset of S4, found 0 missing among 815238 leaders up to 4e8, so S4 coverage up to 4e8 holds. This is a documentation gap, not a coverage gap.

### F5 (note): bound.py pair_bound lines 91 and 97-98 (att logic)

- **Problém:** The 1e-9 margin is the safe choice for the upper bound U. For the attained lower bound A it goes the wrong way: a point with D0 <= delta_{f,C}(e) < D0 + 1e-9 would be counted as attained even though it lies outside the range delta < D0.
- **Doklad:** No effect here. The attaining points have delta_{f,C} = 1.608161, 2.608115 and 3.608115, far from D0. The decimal recheck applies the exact test dl >= D0, and the table scan found no near-ties within 1e-9.
- **Návrh:** Count a point toward att only if dl < D0 - 1e-9, or use an exact integer test such as delta_lt.
- **Ověřovatel:** reálné = True, závažnost = note. Confirmed in the committed bound.py. Line 91 skips a point only when dl >= D0+1e-9, and line 97 counts any all-small point toward att. So a point with D0 <= dl < D0+1e-9 would count as attained. This has no effect. The decimal stage uses the exact test dl >= D0 and produces the reported equality and the attaining N. The attaining points have delta_{f,C} = 1.6081, 2.6081 and 3.6081, far from the caps, and exact ties are impossible because log3 of an integer is never of the form (integer - D0)/3. The committed bound.py output for S2 and S3 is byte-identical to out/bound_S2.out and out/bound_S3.out (I reran both).

### F6 (note): bound.py docstring ('the polynomial expansion below is independent of T0022'); README 'Druhý vyhodnocovač ... vlastní rozvoj polynomu'

- **Problém:** bound.expand is the same algorithm, line for line, as ldp.t_poly (used by T0022/xcheck) and build_cover._poly. Calling it independent overstates the cross-check. bound.py also does not check that D0 is at most the covering's k*alpha: running it on S3 with 396/100 would silently print an invalid bound.
- **Doklad:** t_expand.py: expand == ldp.t_poly on all 31561 S3 pairs, and both agree with direct tree evaluation ldp.t_eval at random points (0 mismatches). So the expansion is correct, but it is not independent.
- **Návrh:** Describe the check as a re-implementation of the same algorithm, validated against direct tree evaluation. Record k and alpha in the covering file header and have bound.py check D0 against them.
- **Ověřovatel:** reálné = True, závažnost = note. Confirmed. bound.expand, ldp.t_poly and build_cover._poly are the same DFS expansion line for line. Calling it 'independent of T0022' is true only in the sense that the code is separate, not the method. The real check of the expansion is comparison against direct tree evaluation, which the reviewer ran. The README's description of xcheck_t0022 as using its own expansion is accurate in itself. bound.py also does not check D0 against the covering's k*alpha, and the covering file does not record k or alpha. This is a valid robustness note; the committed reproduction commands use matching values.

## Kontroly, které prošly

- Rebuilt S2/S3/S4 (build_cover.py 2|3|4 99 100). SHA-256 fe5c570d...3d27, 8b639ef1...3f36, 746748c9...816b, sizes 7196 / 582108 / 35456774 B, 628 / 31561 / 1346459 pairs: all match the README. The --cross check on [1, 565258] has 0 mismatches.
- bound.py output for S2, S3 and S4 (P/Q = 198/100, 297/100, 396/100, stop 2.0, Emax 24) is byte-identical to out/bound_S{2,3,4}.out. S4 took 107 s.
- xcheck_t0022.py on S3 reproduces 2.391890293590.
- The 60-digit Decimal values of c2, c3, c4 (2.39183891071558466947..., 2.39188515526769680886..., 2.39188515605085899081...) equal the printed decimal maxima in all 40 digits.
- delta_lt and t_size checked algebraically, including the e<0 branch and n=1. B_alpha recomputed by exhaustive exact scan of leaders up to 2e6: identical 20 elements. T_alpha recomputed independently (Decimal threshold, all divisors, all splits, scan to 2000): identical 71 elements, max 271.
- Brute-force solid lists for ||b|| < level*alpha + 3 log_3 2 at level = k+1 are [1], [1], [1,6], [1,6,8,9], identical to solids_for at alpha = 0.99 and 0.93.
- Product indices: lev>=3 uses i+j = lev+1, 2<=i<=j<=lev-1. Level 2 uses multisets of size 2 and 3 from S_1. Items (2)/(3) use S_{lev-1}, items (4)/(5) use exact ||vn||. All match the Thm 4.10 proof text (altman2015.txt lines 590-672).
- Dedup key: on S2 and S3 every output line is a distinct polynomial under both ldp NF and a brute-force permutation-minimal form, so there are no collisions. Keeping the minimal C is safe because a larger C represents nothing efficiently and its descendants are dominated.
- Pruning: with both the add-pruning and the product-loop break disabled, the k=3 build gives a byte-identical S3 (unpruned level sizes 2251 / 632613).
- expand/renumber agree with ldp.t_eval at random exponent points (0 mismatches on S2 and S3), renumber is the identity, and fmt/parse round trip has 0 mismatches.
- pair_bound brute force: every point in [0,40]^d (S2, all pairs), [0,30]^d (S3, 1560 pairs) and [0,34]^d or [0,22]^3 (S4, 425 pairs including the 25 top pairs) with exact delta_{f,C} < D0 stays at or below the bound for every E in the schedule. 0 violations; max(point - bound) = 0.
- Table scan of cost.bin to 4e8: max of log2 s - delta is 2.391838910715585 = c2 at n = 71663616 = 2^15*3^7 for all three caps, with no near-ties within 1e-9 of D0.
- Independent C coverage check (ccheck.c) up to 4e8: S2/1.98 has 1277 leaders, S3/2.97 has 41794, S4/3.96 has 815238. 0 missing in each.
- Mutations detected: dropping any B_alpha element except 244 (36 to 5932 misses at 1e7). cover_check.py itself detects DROPB=512 at X=1e6 (13 misses) and T_alpha={1} at k=2 (n=118).

## Ověřovatel: celkově

Celkový posudek oprávněný: True.

The reviewer's verdict holds. I found nothing that makes the maxima too small or the covering incomplete, and all six findings are real and low severity. I grade F1 as a note, not minor.

What I checked, all against commit a292b07:
- Construction vs. source: I compared the construction with the source text of Thm 2.9, Def 2.8 and the proof of Thm 4.10 in altman2015.txt. It matches: the level-2 multisets of size 2 and 3, the products with i+j=lev+1 and 2<=i<=j<=lev-1, items (2)/(3) over S_{lev-1}, items (4)/(5) with the exact ||vn||, and solids taken at level = Altman's k+1.
- Pruning and dedup: the pruning argument is sound, including delta_min(g) >= 0 from Prop 4.5. So is the dedup that keeps the minimal C.
- Independent recomputation: in Decimal arithmetic I recomputed B_0.99 (20 elements), T_0.99 (71 elements, max 271), and the solid lists [1], [1], [1,6], [1,6,8,9]. All match.
- Region bound: the region bound in bound.py is valid, and the committed bound.py reproduces out/bound_S2.out and out/bound_S3.out byte for byte. c2, c3 and c4 in 60-digit Decimal match the printed maxima, with s = 16, 32, 64 and delta = 1.608, 2.608, 3.608 at N2, N3, N4.
- Coverage: with my own compile of the reviewer's ccheck.c and my own dump script, S2 has 1277 leaders and S3 has 41794 leaders up to 4e8, 0 missing in each. S4 minus b=6, a subset of S4, has 815238 leaders, 0 missing.
- Mutations: I reproduced the reviewer's mutation results (B244, b=6, T={1}, no (1,1), and B512 as a control). The b=6 pairs efficiently represent only 20 small leaders, all covered by other pairs.

Small corrections to the reviewer:
- F1 points at cover_check.py lines 28-29; the committed lines are 32-33.
- F3's infeasibility argument assumes the product-loop break is also turned off.
- F6's "not independent" holds only in the method sense; the code itself was written separately.

Missed by the reviewer (note): the committed README line 55 gives delta(13)=0,9966. The true value is 0.99585 (||13||=8). The conclusion that 13 is not in B_0.99 is still correct.

Concurrent edits: the working tree is being changed right now. There are uncommitted edits to README.md, bound.py, build_cover.py and cover_check.py, an untracked out/cover_check_S4.out, and an untracked certificate. These already address F1, F4, F5 and F6 and add a --no-prune flag for F3. I judged everything against a292b07 only.

Files are in <scratch>/redteam/verify-code/:
- c/ — snapshots of the committed files
- sets.py — independent recomputation of B, T and the solid lists
- noS6.log — coverage of S4 without b=6
- crep.c and removed6.txt — the leaders represented by the b=6 pairs
