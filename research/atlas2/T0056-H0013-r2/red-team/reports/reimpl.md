# T0056 red team, Reviewer "reimpl": an independent second solver

Raw structured reports from the workflow run of 2026-12-25 (fresh-context AI agents). They are unedited except that local paths are shortened to `<scratch>` and `<repo>`. The scripts the reports cite under `<scratch>/redteam/` were not kept; the main checks can be reproduced with committed tools (see `../README.md`).

## Reviewer

**Overall.** I built a second solver from scratch, without opening expsolve.py, stab_r2.py or check_alg7.py, and it agrees with the README on the finite step of Věta S over T0015 covering_S34.txt. For J = 0 with cost ≤ 3ℓ+3, every solution lies on 𝓔 (g = 2, or (ℓ,ℓ1) = (4,3) or (7,3)) and costs exactly 3ℓ+3. Some pair reaches cost 3ℓ+3 for every g = 2 with ℓ1 ≥ 3. For J ≥ 1 with cost ≤ 3ℓ+3J+3 there are no solutions at all. If the cost bound is dropped, the J ≥ 1 equation has exactly 15 solutions, all isolated with ℓ ≤ 5 and all costing exactly 3ℓ+3J+4. That count of 15 matches the README stress-test figure. I found nothing that refutes the finite step. The only mismatch is the number of 'families': the README says 10, but the same solution set is naturally 3 one-parameter families plus 5 isolated points (8), and my raw output has 14 pieces. The count depends on how the solver parametrizes, so it is not a mathematical error. Method, briefly: (1) split e ∈ N^d into ordering cases with orthant parameters; (2) call each parameter small (< H, enumerated) or big (≥ H, symbolic), where 3^H > f(1); (3) a cluster lemma shows each block of left-side terms separated by gaps ≥ H equals a consecutive run of the ternary atoms 2·3^J, 3^{J+2}, 3^{J+p}, 3^{J+p+q}; (4) matching blocks to runs yields affine families in the big parameters, and an exact check decides whether each family is empty. Results match brute force, synthetic multi-parameter tests and the exact table. Total CPU was about 12 minutes. Code is in <scratch>/redteam/reimpl/ (clusolve.py, run.py, verify.py, report.py, synth.py, tabcheck.py).

**Findings.**

- **F1 (note)**, README line 111 (table row 'S34 T0015, J=0'): '10 (vše na E, cena = 3ℓ+3)' families
  - Problem: The family count is not a property of the solution set. Written as maximal families, the same solution set is 3 one-parameter families plus 5 isolated points, which is 8. My solver splits it into 14 pieces because it separates small and big parameter values. A reviewer cannot use the count of 10 to check the result.
  - Evidence: Independent solver run with `run.py a 0`, de-duplicated by `report.py`. Two families for (((3)3^_+1)((3)3^_+1))3^_+1 : 9, one family for (2((3)3^_+1)((4)3^_+1))3^_+1 : 12, and 5 isolated points (pairs listed in checks_passed). All have g = 2 or (ℓ,ℓ1) ∈ {(4,3),(7,3)}, and all have excess C+3Σe−(3ℓ+3) = 0. The substantive claim (all on 𝓔, cost exactly 3ℓ+3) is confirmed.
  - Fix: In the README, list the J=0 solution set explicitly (pair, e as a function of ℓ1, (ℓ,ℓ1)) instead of only giving a count.

**Checks passed.**

- COMPLETENESS ARGUMENT, step 1 (ordering cases): every e ∈ N^d (d ≤ 3) is covered by a permutation sorting e_a ≤ e_b ≤ e_c, with orthant parameters. d=1: e_a=u. d=2: e_a=u, e_b=u+v. d=3 case I (e_c ≥ e_a+e_b): (u, u+v, 2u+v+z). d=3 case II (e_c < e_a+e_b): (w+1+y, w+1+y+v, 2w+1+y+v). In each case the 2^d subset sums form a fixed chain whose consecutive differences are nonnegative integer combinations of the parameters (asserted in the code).
- COMPLETENESS ARGUMENT, step 2 (scale split): take H minimal with 3^H > f(1). Each parameter is either small (a value in [0, H−1], enumerated) or big (H + t, with t ≥ 0 symbolic). Every gap in the chain restricted to supp f is then either a known constant < H or is ≥ H for all t ≥ 0. So the block structure (maximal runs of left-side terms with gaps < H) is fixed within each case, and the normalized block values are known integers.
- COMPLETENESS ARGUMENT, step 3 (cluster lemma): at a gap ≥ H between w_j and w_{j+1}, the lower part is ≤ f(1)·3^{w_j} < 3^{w_{j+1}}, so it equals n mod 3^{w_{j+1}}. That is the sum of the atoms below w_{j+1}, where n = 2·3^J + 3^{J+2} + 3^{J+p} + 3^{J+p+q}. Hence the k blocks (k ≤ 4) carry consecutive nonempty runs of atoms, block value = run sum. Conversely, if every block equals its run sum, the equation holds. Matching each block to its run fixes J (from block 1, whose base is 0), fixes p or q when they fall inside one block's digits, and gives alignment equations (base + ν_3(value) = position of the run's first atom). The result is p and q affine in t with nonnegative coefficients, at most one equation on t, and a cost slack that is constant per family (the full monomial is always present). Emptiness is decided exactly: every 'empty' verdict rests on a single-constraint certificate, and every 'nonempty' family was checked by exact big-integer evaluation. The method terminates: at most 12·(H+1)^3 cases per pair.
- FINAL SET, J = 0, cost ≤ 3ℓ+3 (ℓ1=p, g=q, variables x,y,z in t_poly order). [1] (((3)3^_+1)((3)3^_+1))3^_+1 : 9, f = 9xyz+3yz+3xz+z+1: e = (1, ℓ1−1, 0) and e = (ℓ1−1, 1, 0) for all ℓ1 ≥ 3, g = 2, cost 3ℓ+3. [2] (2((3)3^_+1)((4)3^_+1))3^_+1 : 12, f = 24xyz+8yz+6xz+2z+1: e = (ℓ1−1, 0, 0) for all ℓ1 ≥ 3, g = 2, cost 3ℓ+3. [3] ((4((3)3^_+1))3^_+1)((6)3^_+1) : 15: e = (0,0,0), (ℓ,ℓ1) = (4,3), a = 119, cost 15. [4] ((4)3^_+1)((4((4)3^_+1))3^_+1) : 15: e = (0,2,1), (7,3), a = 2225, cost 24. [5] (4((3)3^_+1)((6)3^_+1))3^_+1 : 15: e = (1,0,0), (5,3), cost 18. [6] (70((3)3^_+1))3^_+1 : 18: e = (0,0), (5,3), cost 18. [7] (8((4)3^_+1)((6)3^_+1))3^_+1 : 18: e = (0,0,0), (5,3), cost 18. All points lie on 𝓔 and have excess exactly 0. Raw solver output: 29 families, 14 after de-duplication.
- FINAL SET, J ≥ 1, cost ≤ 3ℓ+3J+3: EMPTY (0 families), both with and without the corner-defect skip.
- With the cost constraint removed (extra budget +12, the same set as at +5 and +7), the J ≥ 1 equation has exactly 15 isolated solutions. All have ℓ ≤ 5, (ℓ,ℓ1,J) ∈ {(4,3,1), (4,3,2), (5,3,1), (5,3,2), (5,4,1)}, and every one has cost exactly 3ℓ+3J+4 (excess 1). Example: 7((5((3)3^_+1))3^_+1) : 16 gives 357 = 3·119 at cost 19, while C(357) = 18 in the table, so 357 is not a leader. The count of 15 matches the README stress-test figure.
- With the cost constraint removed, J = 0 adds only excess-1 solutions. These include the Horner families (((4)3^_+1)3^_+1)3^_+1 : 7 with e = (ℓ1−2, 2, 0) and (((12)3^_+1)3^_+1)3^_+1 : 10 with e = (ℓ1−3, 2, 0) for g = 1, consistent with the README's remark at line 118.
- The skip lemma (corner defect ≥ 3 ⟺ 3^C ≥ 27 f(1)^3) is not needed. Running all 8280 pairs without skipping gives identical results (29 raw families for J = 0, 0 for J ≥ 1, no UNHANDLED cases). The exact test skips 5720 pairs, matching the README.
- Brute-force cross-check over all 8280 pairs, with e_i ≤ 80 (d=1), ≤ 40 (d=2), ≤ 14 (d=3): the brute-force solution points equal the family points inside the box exactly. Counts were J=0 budget +0: 44/44; J≥1 budget +0: 0/0; J=0 budget +12: 79/79; J≥1 budget +12: 15/15.
- Synthetic tests with 1-, 2- and 3-parameter families (e.g. xy+x+11, xyz+xy+11, 9xyz+9yz+99) match brute force exactly, so the multi-parameter code paths are exercised.
- Every covering line parses with parse_line/t_poly. d ≤ 3 holds for all pairs. Constant term and full monomial are positive in all 8280 pairs.
- Theorem S checked against the exact table (cost.bin, n < 4e8) for all 117 members with ℓ ≤ 17. C(a) = 3ℓ+3 on 𝓔 and 3ℓ+4 elsewhere, with 0 mismatches. C(3^j a) − 3j ≥ C(a) for every j with 3^j a < 4e8 (up to j = 13), with 0 instability cases.
- The Step 2 logic (README lines 78–83) is consistent with the system solved. The leader property forces i = 0. The budget C(a)+3K−1 ≤ 3ℓ+3K+3 is the 'lead' budget used. The repository is untouched (git status clean). Total CPU was about 12 minutes.

## Verifier

**Overall verdict justified:** True

I reproduced every claim I tested, working only on copies in <scratch>/redteam/verify-reimpl/. The repository is untouched: git status is clean and HEAD is research/loop.

(1) README solver (stab_r2.py over T0015 covering_S34.txt):
- mode a: 10 families, all on E with slack 0. Skipped 5720, missed 0, rc 0.
- mode lead: 0 families, missed 0.
- --budget-extra 5 and 7: 19 / 15 families, missed 0, which reproduces table row 116.

(2) Reviewer solver (clusolve.py, rerun):
- J=0: 29 raw families, 14 after de-duplication.
- J>=1: 0 families.
- No UNHANDLED cases in any run.
- At extra +12, +100 and +10^6 the raw counts are identical (51 for J=0, 27 for J>=1). The per-family slack is constant, so "cost bound dropped" really does give 15 isolated J>=1 solutions, all with excess 1. These are exactly the same 15 (pair, e, p, q, J) as README's 15 stress-test families. Reviewer's J=0 set at +12 also equals README's 19 stress-test families pointwise.
- Every raw nonempty family has actual points.

(3) Brute-force cross-check (verify.py with bounds 80/40/14), rerun: 44/44, 0/0, 79/79, 15/15, and 0 family soundness failures. Synthetic tests: all equal.

(4) Shared dependency: both solvers rely on ldp.t_poly. I wrote my own recursive-descent parser for the covering syntax. It matches t_poly up to variable permutation on all 8280 lines. The covering also checks out: d<=3, the constant term and full monomial are positive, and the minimum coefficient is 1. So the agreement is not an artifact of a shared parser.

(5) Reviewer's completeness argument:
- The ordering cases cover all of N^3. Case II, e_c < e_a+e_b, is parametrized by w=e_c-e_b, y=e_a-w-1, v=e_b-e_a; the consecutive chain differences are u,v,u,z and w+1+y,v,w,1+y,w,v,w+1+y.
- The cluster lemma's bound f(1)·3^{w_j} < 3^{w_{j+1}} is correct.
- The ternary atoms 2·3^J, 3^{J+2}, 3^{J+p}, 3^{J+p+q} are carry-free.
- One weakness, which does not affect completeness: analyse() can declare a family nonempty without checking that one free-variable inequality holding at 0 stays compatible with another that needs increase. That could only over-report, never drop solutions, and it never happened here.

(6) README Step 1/Step 2 logic matches the system that was solved: i=0 is forced by the leader property, and the lead budget is C(a)+3K-1 <= 3l+3K+3.

Minor inaccuracies in the reviewer's checks_passed, none of which changes the verdict:
- "All 117 members with l <= 17" is wrong: the 117 members with a < 4e8 include l=18 for l1 <= 14; there are 105 with l <= 17. tabcheck.py confirms 0 C(a) mismatches and 0 instabilities up to j=13.
- The reviewer's "+5/+7" budgets are relative to 3l+3J+3, while README's stress-test "+5/+7" is stab_r2's total budget_extra, i.e. relative to 3l+3J. The 15 counts coincide only because every J>=1 solution has excess exactly 1.

The overall verdict holds: nothing refutes the finite step, the J=0 set lies on E with cost exactly 3l+3, the J>=1 set is empty, and F1 is a documentation note, not a mathematical error.

**Verdicts.**

- **F1**: real = True, severity = note. Reproduced, but it is only a presentation issue. Running `python3 -B stab_r2.py covering_S34.txt --mode a --brute 7` gives exactly 10 families, all with slack 0, bad 0, missed 0, and 5720 skipped, so README line 111 accurately reports the solver output. The 10 break down as 2 infinite families for pair (((3)3^_+1)((3)3^_+1))3^_+1 : 9, with e=(1,p-1,0) and e=(p-1,1,0) at p>=4; their 2 split-off p=3 points; 1 family for (2((3)3^_+1)((4)3^_+1))3^_+1 : 12, with e=(p-1,0,0) at p>=3; and 5 isolated points at (l,l1) = (4,3), (7,3), and (5,3) three times. As maximal families that is 3+5 = 8, matching the reviewer's [1]-[7]. Rerunning the reviewer's solver (run.py a 0 + report.py) gives 29 raw families and 14 after de-duplication, with the same point set. The stress test shows the same parametrization dependence: README budget-extra 5/7 gives 19 J=0 families, while the reviewer gives 30 de-duplicated, and both describe the same solution set. A reader can reproduce the 10 by rerunning stab_r2.py but cannot compare it across solvers. So F1 is correct as a note, and listing the solution set explicitly is a sensible fix. No mathematical content is wrong.
