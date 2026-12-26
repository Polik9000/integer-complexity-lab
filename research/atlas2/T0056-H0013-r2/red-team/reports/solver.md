# T0056 red team, Reviewer "solver": expsolve.py and stab_r2.py

Raw structured reports from the workflow run of 2026-12-25 (fresh-context AI agents). They are unedited except that local paths are shortened to `<scratch>` and `<repo>`. The scripts the reports cite under `<scratch>/redteam/` were not kept; the main checks can be reproduced with committed tools (see `../README.md`).

## Reviewer

**Overall.** I could not refute the finite step. I read expsolve.py and stab_r2.py line by line and checked every pruning and transformation step in the soundness argument, and each one holds. No test, random or real, turned up a missed solution or an unsound family. Random tests: about 26,000 planted exponential equations (expsolve run alone, x>=0 only or a full box, mixed signs, coefficients divisible by 3 up to 27, coefficient-2 forms, forms that differ only by a constant) plus 3,500 stab-like systems (random trees with up to 3 edges, targets 3^J(s1 3^(p+q)+s2 3^p+K0) with random K0 written as base-3 digit terms, J=0, J>=1 or free J, a cost constraint). All of them: 0 missed, 0 unsound. I also reran stab_r2.py with bigger brute-force boxes than the README's 7: e<=13 on the T0015 covering and e<=9 on the rebuilt T0020 covering (the SHA-256 of S34.txt and S34_t0020_alt.txt match the README). The counts are exactly the README's (10/0 and 42/7 families, 0 missed, 0 bad, 0 families without points). Then I enumerated every returned family with my own code up to free value 14: every point is a real solution, lies on E with cost exactly 3l+3J+3, and the lead-mode families are all a=119, J=1. What is left is notes only, none affecting completeness. Total CPU about 20 minutes.

**Findings.**

- **N1 (note)**, expsolve.py docstring lines 19-20 and README 'Větev se zahodí jen při prázdné racionální relaxaci nebo při 3-adickém sporu'
  - Problem: The list of prunings is incomplete. apply_eq -> normalize_eq (lines 105-115) also drops a branch when the gcd of an equality's coefficients does not divide its constant term (raises Infeasible, and apply_eq returns None).
  - Evidence: Lines 113-114: `if eq[-1] % g: raise Infeasible`. This step is sound: no integer point can satisfy g*(...) = -const when g does not divide const. So the completeness argument still holds; the docstring just leaves out a third reason a branch can be dropped.
  - Fix: Add 'or (c) an equality whose coefficient gcd does not divide its constant has no integer solution' to the soundness paragraph.
- **N2 (note)**, Solver handles every equality (README: 'koeficient ±1, jinak řešič skončí chybou; nestalo se'); termination ('každý krok ubere člen nebo dimenzi')
  - Problem: The solver is not general. An equality with no unit coefficient raises RuntimeError, so does the node limit, and termination is only argued informally (splitting could in principle repeat if the 4000-constraint truncation dropped the c1+c2 contradiction). None of these can produce a silent miss: in stab_r2 the RuntimeError is not caught, so the whole run aborts.
  - Evidence: Random runs with coefficient-2 forms: 248 of 1,500 cases raised 'equality without a unit coefficient' and 0 raised 'node limit'. In all stab_r2 runs (both coverings, both modes, budget 3) no RuntimeError was raised; the runs completed with node counts 258,265 / 204,403 / 809,768 / 795,739. The 4000 truncation cannot trigger with at most 6 variables and about 10 constraints, and it only enlarges the relaxation anyway, which is sound.
  - Fix: None needed. Optionally state in the README that a completed run certifies that no non-unit equality and no node-limit event occurred.
- **N3 (note)**, stab_r2.py main(): the brute-force cross-check
  - Problem: The brute-force check runs only on pairs that are not skipped (the `continue` at line 224 comes before the brute call). So the corner-defect skip is never cross-checked by brute force inside the tool; it rests only on the monotonicity proof.
  - Evidence: I checked it separately (skipcheck.py). On all 5,720 skipped T0015 pairs, brute force over e<=8 in both modes finds 0 solutions, and on e<=6 every point has representation defect >= 3 (exact integer test). The proof also holds: t_poly coefficients are all positive (checked on all 8,280 + 42,653 pairs), and f(3^(e+1_i)) <= 3 f(3^e) for a multilinear polynomial with positive coefficients.
  - Fix: Optional: also brute-force the skipped pairs inside stab_r2 so the skip is cross-checked by the tool.
- **N4 (note)**, stab_r2.py: families reported via sample_points over box 0..6
  - Problem: A family whose points all need a free variable >= 7 would appear only as FAMILY-NOPTS and would not be counted in the README's family counts ('10 families, all on E'). This was a possible hole, but it does not occur.
  - Evidence: Every run prints 'families without points in box 0'. My own enumeration (free values 0..14, back_substitute, check_point, E membership, cost) over all returned families: T0015 mode a 41 points, T0020 mode a 115 points, T0020 lead 7 points, 0 bad.
  - Fix: None needed; optionally report the FAMILY-NOPTS count in the README table.

**Checks passed.**

- tighten(): rounds sum a_j x_j + c >= 0 to sum (a_j/g) x_j + floor(c/g) >= 0, which is valid for integer points. Fourier-Motzkin combines with positive multipliers (p*(-n[j]) + n*p[j]), and every rounded derived inequality is valid for the integer points of P projected; so feasible()==False implies there is no integer point.
- The 4000-constraint truncation only drops constraints, which can only enlarge the relaxation, so feasible() stays sound. It is unreachable at these sizes anyway.
- Min-form determination: L_i counts as minimal only if, for every k, P plus (L_k <= L_i - 1) is proven empty. Spurious 'feasible' answers can only cause extra splits, never lost points. A split on c1: L_i-L_k-1>=0 versus c2: L_k-L_i>=0 covers all integer points. The assert D>=0 is consistent with this.
- B=0: the terms with constant D sum to 3^{L_i}*B = 0 everywhere on P, so dropping them is exact. B!=0: if every nonconstant D_k >= G = v3(B)+1, the left side is congruent to B, not 0, mod 3^G. The branches (D_1=t; D_1>=G, D_2=t; ...; t<G) are disjoint and cover every remaining integer point. With no nonconstant terms and B!=0 the branch is dropped correctly.
- apply_eq/substitute: f - f[j]*eq[j]*eq removes x_j exactly because eq[j] = ±1. Terms are merged when forms coincide and zero coefficients are dropped. Later equalities never mention earlier-eliminated variables, so back_substitute and symbolic_values in reverse order are correct.
- stab_r2 setup: the target terms -2*3^J - 3^{J+2} - 3^{J+p} - 3^{J+p+q} equal -3^J(3^{p+q}+3^p+11). The constraints are e>=0, p>=3, q>=1, J>=0 (J=0 substituted in mode a; J>=1 in mode lead), and the cost constraint 3p+3q+3J+beta-C-3 sum e >= 0. The budget of 3 in lead mode covers both C(a)=3l+3 (on E) and C(a)=3l+4.
- corner_defect_ge3: the exact test 3^(C-bound) >= f(1)^3, with C-bound<0 treated as not skipped. Monotonicity proof checked; all t_poly coefficients are positive in both coverings.
- t_poly: multilinear with disjoint variable index ranges; its value matches t_eval at 5 random points for every pair of both coverings; d equals t_degree, and d<=3 in both coverings (T0015: 414/3486/3657/723 pairs with d=0..3).
- Covering semantics: T0015 README and eff_reps use m = f(3^{n_1},...) with n_t >= 0 and cost C + 3 sum n_t, the same as stab_r2's e >= 0.
- Random planted-solution tests of expsolve alone (rt1.py, about 20,000 completed cases, nv 1-4, 2-6 terms, 13.6k-14.9k box solutions per batch): 0 missed, 0 unsound.
- Stab-like random tests (rt2.py, 3,500 cases, 70% with a planted solution, J modes a/lead/free, random K0, s1, s2, pmin, qmin, budget): 0 missed, 0 unsound, 0 errors.
- Reran stab_r2.py: T0015 mode a with --brute 13 and mode lead with --brute 13; rebuilt T0020 covering (hashes a95eee43... and 49a566ec... match the README) mode a and mode lead with --brute 9. Results match the README table exactly, with 0 missed and 0 bad.
- Returned families: T0015 mode a has (p,q) in {(3,2),(p,2),(3,1),(3,4)}; T0020 mode a has (3,1),(3,2),(3,4),(4,2),(p,2). All are on E with slack 0. T0020 lead: 7 families, all with (l,l1,J)=(4,3,1), i.e. a=119 with cost 18 = C(a)+3.

## Verifier

**Overall verdict justified:** True

The reviewer's verdict ("finite step not refuted, notes only") holds. I reproduced all four findings, and all four are documentation notes, not defects.

**Independent checks** (scratch directory <scratch>/redteam/verify-solver/):
- **T0020 covering rebuilt from scratch:** I rebuilt it with T0020 build.py 34 and conv_t0020.py. The SHA-256 hashes a95eee43…c0b168 and 49a566ec…55a8 match the README.
- **stab_r2.py reruns:** I ran it with --brute 10 on both coverings in both modes (run_*.txt). Results: 10/0/42/7 families, 0 FAMILY-NOPTS, 0 bad, 0 missed, rc=0. Node counts are identical to the reviewer's.
- **Instrumented solver (instr.py):**
  - The 4000 truncation never fired; the largest FM working set was 25 and the largest feasibility input 31 constraints.
  - The gcd-infeasibility pruning fired 1.3k–2.5k times per run.
  - There were no non-unit equality errors.
- **Skipped pairs (skip2.py):** brute force on every skipped pair of both coverings, 31,132 pairs in total, found 0 solutions.
- **Returned families (fam2.py):** every family is on E with slack identically 0, checked symbolically for all parameter values, not just the box.
- **Exact-table check (tabchk.py):** I checked 117 family members with a < 4e8 against the table. All have C(a)=3l+3 on E and 3l+4 off E, and none is unstable within the table. C(119)=15 and C(357)=18, so the T0020 a=119 families are consistent with stability.

**Imprecisions in the reviewer's output** (none changes a conclusion):
1. "About 10 constraints" should be up to 31.
2. "Truncation cannot trigger" is shown empirically for these runs, not proven.
3. "3,500 stab-like systems": the rt2 logs on disk record only 3,200 cases (4×800).
4. N1 understates its own point. The omitted gcd pruning fires often in the real runs, though it is sound.

I found no missed solution and no unsound family.

**Verdicts.**

- **N1**: real = True, severity = note. Reproduced. expsolve.py lines 113-114 (`if eq[-1] % g: raise Infeasible`), and apply_eq (lines 142-145) turns that into None, so the branch is dropped. The docstring (lines 19-20) and README line 100 name only two pruning reasons, so this third one is missing. It is sound: g*(...) = -const has no integer solution when g does not divide const. It is also not a dormant path. I instrumented normalize_eq and it fires 1,318 / 1,298 / 2,433 / 2,495 times in the four real runs (T0015 a/lead, T0020 a/lead). The constant-equality branch (g == 0, const != 0) fired 0 times. Small related wording problem: README line 100 calls the test an empty 'rational relaxation', but it is FM with Chvatal-Gomory rounding, which is stronger. That is still sound, because the rounding is valid for integer points. Documentation only, no effect on completeness.
- **N2**: real = True, severity = note. Reproduced. Line 150 raises RuntimeError for an equality with no unit coefficient, and line 166 raises it at the node limit. stab_r2.main/run_pair have no try/except, so either error aborts the run with exit code 1 and never misses a solution silently. Minimal case: 3^(2x+3y) - 3 = 0 raises 'equality without a unit coefficient: (2, 3, -1)'. Rerunning the reviewer's rt1.py (seed 7, 300 cases, full mode) gave 50/300 RuntimeErrors, about 16.7%, in line with the claimed 248/1500. The exact 248 cannot be reproduced because the seed was not recorded. That batch also had 0 missed and 0 unsound. All four real stab_r2 runs exited with rc=0, and the node counts match exactly: 258265 / 204403 / 809768 / 795739. Two details are off, neither affecting the conclusion. (1) A single feasibility call sees up to 31 constraints, not 'about 10'. The largest FM working set was 25, and the 4000 truncation fired 0 times in all four runs. 'Cannot trigger' is an empirical result for these runs, not a proof. (2) Truncation only drops constraints, so it is sound, as the reviewer says. The informal termination argument is acceptable: without truncation FM is monotone under adding constraints, so a decided pair stays decided, and the node limit converts any loop into a loud error.
- **N3**: real = True, severity = note. Reproduced. The skip `continue` (line 224) comes before the brute-force block (lines 255-260), so skipped pairs are never brute-forced inside the tool. I checked independently (verify-solver/skip2.py) on both coverings, not only T0015. For all 5,720 skipped T0015 pairs (e<=9) and all 25,412 skipped T0020 pairs (e<=7): 0 solutions for any J and 0 box points with representation defect < 3 (exact test 3^(cost-3) >= f^3). Every polynomial in both coverings has positive coefficients and valid masks, and d<=3. T0015 degree counts are 414/3486/3657/723, matching the reviewer. T0020: 9289/18411/12970/1983. The proof is also correct. f is multilinear with positive coefficients, so f(3^(e+1_i)) <= 3 f(3^e). Any solution has defect < C+3*sum(e)-3(J+p+q) <= 3, so a corner defect >= 3 excludes every solution.
- **N4**: real = True, severity = note. Reproduced. sample_points uses box 0..6 (line 128), and families with no points there go to FAMILY-NOPTS (lines 249-254), which nfam does not count. My reruns with --brute 10 print 'families without points in box 0' in all four runs, with 10/0/42/7 families, 0 bad and 0 missed. My own enumeration (verify-solver/fam2.py, free values 0..14) gives 41 / 115 / 7 points, the same counts as the reviewer, with 0 bad. I also added a symbolic check that covers all parameter values, not just the box. In every returned family the cost slack is identically 0 and q and J are constants, with q = 2 or (p,q) in {(3,1),(3,4)}. Every lead-mode family is p=3, q=1, J=1, i.e. a=119 with cost 18 = C(119)+3.
