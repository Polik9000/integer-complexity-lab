# T0056 record check (c05ebbd), 2026-12-25

Two fresh-context AI agents: a consistency auditor and a reproducer. Raw reports, local paths shortened. The fixes are in the commit that adds this file; the stray files the reproducer mentions were outside the repository.

## Consistency auditor

**Overall.** I audited commit c05ebbd on an exported copy at <scratch>/recheck-auditor/repo. The core numbers are consistent across the T0056 README, the red-team README, H-0013, H-0015, EXP-0019, EXP-0020, R-0394..R-0397, RQ-10, RESEARCH_LOG and certificates/README. That covers counts, (l, l1, k) triples, C(a) and C(N) values, the SHA-256 values I could recompute, the commit ids and the run times. The five certificates verify, match the exact table and the claimed n_form, and the H-0013 refutation is sound with a correct label. The git timestamps support the pre-registration story. The fixes below are wording and label fixes: no headline number is wrong.

Six problems remain:
- One wrong mathematical claim (major): RQ-10 says a threshold "sub-exponential in r" is enough for X^c. It is not.
- The R1 window of H-0015's test T1 is called "never scanned", but 6 of its 150 pairs come from the table scan that led to H-0015. 23 lie inside the 4e9 table that T0025 scanned earlier.
- Conditional results are stated without their conditions in RQ-10 and H-0015.
- One older COMPUTATIONALLY VERIFIED label in EXP-0019 is not in line with the B-6 rule.
- The red-team's raw reports and scripts were not committed.
- The account of how H-0013's refutation was missed leaves out T0025's own README.

There are also three cosmetic notes.

Someone else is editing the working tree right now (EXP-0019, H-0013, the T0056 README and h0013_refute.py are modified and uncommitted). None of those edits fixes the findings below.

**Findings.**

- **A1 (major)**, RESEARCH_QUESTIONS.md, RQ-10, last sentence of the T0056 update
  - Problem: The sentence 'Route to X^c: H-0015 for all r, or stability of heads for r ≥ 3 (S₄₃ suffices for r = 3) together with a threshold sub-exponential in r' is mathematically wrong. A threshold that is sub-exponential but not linear in r does not give #U(X) ≥ X^c.
  - Evidence: R-0354(a) says a threshold with l + P(l, r) ≤ A(l+r)^d gives only #U(X) ≥ exp(c (log X)^(1/d)), so X^c needs d = 1. The arithmetic: with r = θm and l_i = 3 + G t_i, log_3 N ≈ 4Gm + T(r), and the number of members is about e^{H(θ)m}. X^c therefore needs T(r) = O(m), i.e. linear in r. T(r) = r² gives only about exp(c·sqrt(log X)·log log X). The T0056 README's own remark only says a threshold 3l + 4 + 2^{r+4+2ψ(r+4)} follows for stable heads.
  - Fix: Replace 'a threshold sub-exponential in r' with 'a threshold linear in l + r (R-0354(a) with d = 1)'. Optionally add that a polynomial threshold of degree d gives only exp(c (log X)^{1/d}).
- **A2 (minor)**, hypotheses/H-0015-family-margin-gap-l7.md (Test T1 R1: 'This window was never scanned'); experiments/EXP-0020-H0015-T1/README.md ('never scanned before'); RESULTS.md R-0397 ('the never-scanned window … (150 pairs)'); research/atlas2/T0056-H0013-r2/README.md, R1 row ('dosud neskenované okno')
  - Problem: Part of the R1 window was scanned before H-0015 was formulated. Those pairs are counted in T1's pass, and H-0015 itself lists the table data as 'seen before formulation, not counted'.
  - Evidence: From h0015_T1.jsonl, 6 of the 150 R1 pairs have N ≤ 4e8: (l=7, r=1, k=9,10,11), (7,3, k=10,11) and (l=8, r=1, k=10). These are exactly the 6 at-threshold pairs with l ≥ 7 that h0013_refute.py scanned. Its output h0013_refute.out is dated 11:27:31, and H-0015 was registered later, in ad5be47 at 11:28:29. The same README says 'Z dvojic s ℓ≥7 leží v tabulce na prahu nebo za ním jen 6'. A further 23 of the 150 R1 pairs have N ≤ 4e9, inside the table that T0025 §2 (lstar.py, 'tabulka do 4·10^9', all k, r ≤ 5) scanned on 2026-12-24. The verdict is unaffected (0 violations, H-0015 stays CONJECTURE).
  - Fix: State that R1 has 150 pairs, of which 6 were already seen in the 4e8 table scan, so 144 are fresh. Mention that the N ≤ 4e9 part was covered by T0025's lstar.py. The 17 R1 pairs with 4e8 < N ≤ 4e9 could be decided exactly with the 4e9 table instead of ubsearch.
- **A3 (minor)**, RESEARCH_QUESTIONS.md RQ-10 ('(L1*) proven for every r = 2 member …', 'S₄₃ suffices for r = 3'); hypotheses/H-0015 'Evidence so far' ('For r = 2 the threshold holds for k ≥ 3ℓ + c₀ by T0056 Věta 1')
  - Problem: Conditional results are stated as unconditional, and an unverified proposal is stated as a fact.
  - Evidence: R-0396 and the T0056 README label Věta 1 'PROVEN under the conditions of R-0395 (INV₃₄ and the computer step) and T0041 Důsledek 5 (R-0356 relative to LITERATURE)'. The README calls the r = 3 / S₄₃ idea 'Návrh, neověřeno: … by mohl jít nad pokrytím S₄₃'. RQ-10 and H-0015 drop these qualifiers.
  - Fix: Add 'conditional on INV₃₄, the computer step and T0041 Důsledek 5' to both places. Change 'S₄₃ suffices' to 'the defect range of S₄₃ covers r = 3 (unverified proposal)'.
- **A4 (minor)**, experiments/EXP-0019-r2-heads-stability/README.md, Conclusions, bullet 'Per-member confirmation for ℓ ≤ 50 by an independent solver (Algorithm 7): COMPUTATIONALLY VERIFIED'
  - Problem: This label confirms exact values C(a) = 3l+3 or 3l+4 and stability for 1,128 members. Those values come from a covering-based search, not a complete table, and depend on INV₃₄. No B-6 lower-bound certificates exist and the label states no condition. The bullet dates from f67a1a6, but c05ebbd rewrote the list around it after the F4 label fix and left it unchanged.
  - Evidence: CLAUDE.md §4 (B-6 rule): an exact value from a pruned search is COMPUTATIONALLY VERIFIED only with a lower-bound certificate accepted by a checker with the statement pinned, plus a rejected tampered copy. check_alg7.py calls alg7.min_value directly and writes no certificate. Compare R-0345: 'COMPUTATIONALLY VERIFIED (B-6 certificates up to covering level 44 …; same conditions as R-0332)'.
  - Fix: Reword the bullet as: 'Algorithm 7 over S₃₄ gives min ≥ v for all 1,128 members: COMPUTATIONALLY VERIFIED as a computation over the covering. C(a) = v and stability for l ≤ 50 are conditional on INV₃₄ (no B-6 lower-bound certificates).'
- **A5 (minor)**, research/atlas2/T0056-H0013-r2/red-team/ (only README.md and reimpl/ committed)
  - Problem: The three reviewer reports, the three verifier reports and their scripts and outputs are not in the repository. Several quantitative red-team claims therefore have no committed record, which goes against CLAUDE.md §3.1 and the convention of other tasks.
  - Evidence: Other tasks commit red-team/phase1.md and phase2.md plus rt_* scripts and outputs (T0046, T0049, T0053, T0054). T0056's claims include about 26,000 random equations, 3,500 (Σ) systems, brute force with exponents up to 13 and 9, all 31,132 skipped pairs brute-forced, gcd pruning 1.3–2.5 thousand times, an independent F and the budget-free J ≥ 1 count of 15. Their artifacts exist only in the session scratchpad: <scratch>/redteam/{proof,solver,verify-proof,verify-solver,verify-reimpl}, e.g. solver/t15_a_b13.txt and verify-reimpl/res_lead_1000000.pkl.
  - Fix: Commit the reviewer and verifier reports (phase1/phase2-style) and the small scripts and outputs under red-team/, or record their SHA-256 values and how to regenerate them.
- **A6 (minor)**, hypotheses/H-0013 'Refutation'; T0056 README §'H-0013 na svém prahu'; red-team/README F1; RESULTS R-0397
  - Problem: The records explain the miss only by EXP-0017 starting at k = l+6, and say (5,4,9) appeared only in T0025's red-team phase1.md. T0025's own README already held data that contradicted H-0013 when it was formulated on 2026-12-24.
  - Evidence: T0025 README §1 states: 'Pro (G,c0,c1)=(1,1,1) (L1*) neplatí: a=335 (ℓ1=4, ℓ=5), k=9, C(N)=48<49'. T0025 §2 (lstar.py, 4e9 table, all k, r ≤ 5) records the largest violating k−l as '2, 5, 1, 4, 2' for r = 1..5. For r = 1 that is k = l+2, exactly H-0013's threshold. For r = 2, k−l = 5 (767, k = 11) is above l + l1 = 9.
  - Fix: Add one sentence to the H-0013 refutation and to R-0397: the at-threshold violations were already visible in T0025 README §1–§2 (max k−l = 2 for r = 1) and were not checked against H-0013.
- **A7 (note)**, RESEARCH_LOG.md, last entry
  - Problem: The log says 'amendment ba3f423 for C(a) > 4·10⁸'. The amendment concerns heads with a > 4·10⁸; C(a) is about 63–67.
  - Evidence: H-0015 amendment: 'for a > 4·10⁸, C(a) := v …'.
  - Fix: Change 'C(a) > 4·10⁸' to 'a > 4·10⁸'.
- **A8 (note)**, RESULTS.md R-0354 (edited)
  - Problem: The row now reads 'H-0013 itself remains open (2026-12-25: refuted as stated …)', which contradicts itself.
  - Evidence: Text of the edited row.
  - Fix: Write 'H-0013 was open then; refuted 2026-12-25 (R-0397), version for l ≥ 7 is H-0015.'
- **A9 (note)**, research/atlas2/T0056-H0013-r2/h0013_refute.py docstring, item 2
  - Problem: The docstring says the plain DP runs 'over [1, 2a]', but the code calls plain_dp(amax) over [1, 767]. The certificates and README correctly say [1, 767]. The uncommitted working-tree edit still has '[1, 2a]'.
  - Evidence: Code: amax = max(x['a'] for x in above); dp = plain_dp(amax).
  - Fix: Change the docstring to 'over [1, max a] (= [1, 767])'.

**Checks passed.**

- certificates/verify.py accepts all five ATLAS2-T0056-H0013-*.json (rc 0). Copies with ones−1 or n+1 are rejected.
- For every certificate, n_form, a, b = (a+1)/3, N = a·3^k + b, k ≥ threshold and ones = 3k + C(a) + 2 are consistent. ones equals the exact-table C(N) (28, 40, 48, 51, 57). C(a) values 11, 17, 19, 22, 22 match the table.
- h0013_refute.py rerun gives output byte-identical to the committed h0013_refute.out. 66 pairs at or above threshold (33/24/8/1 for r = 1..4, l ≥ 3), 5 violations, all with l ≤ 6; 6 table pairs with l ≥ 7.
- The table rows in the README, H-0013, R-0397 and certificates/README agree: N = 9247, 555583, 6593917, 15097117, 135872005; 3k + C(a) + 3 = 29, 41, 49, 52, 58.
- h0015_T1.jsonl: 121 rows. R1 has 80 members / 150 pairs and matches the registered definition. R2 has 37 / 185, P has 4 / 16. Summed worker time 13.77 s. SHA-256 03e91845…9a5e and size 13,713 bytes match EXP-0020.
- P hits (20,18,35), (20,17,36), (21,19,37), (21,18,38) were reconverted by ub2expr and checked with the strict parser: value correct, ones = 3k + C(a) + 2 (170, 174, 179, 183). C(a) for l ∈ {20, 21} in the jsonl matches Věta S (3l+3 when g = 2, else 3l+4; r = 1: 3l+3).
- Pre-registration: ad5be47 (11:28:29) holds the H-0015 file and scan script, and ba3f423 (11:29:47) the amendment. Author and committer dates are equal. The scan script mtime is 11:29:31 and the output mtime in the scratchpad 11:29:53, consistent with a 3 s run after the amendment. The registration-time script would crash at C[a] for R2/P before any search, consistent with 'before R2 and P were run'.
- SHA-256 values: cost.bin 939a78d3…bc6f, S34_t0020_alt.txt 49a566ec…55a8 (42,653 lines), T0020 S34.txt a95eee43…c0b168. All match the records.
- stab_r2.py reruns match the README and EXP-0019. T0015 a: 8280/5720/10 families, missed 0. T0015 lead: 0 families. T0020 a: 42653/25412/42. T0020 lead: 7 families, all a = 119, J = 1, slack 0. The lead mode with budget +5/+7/+12 gives 15 isolated families, all l ≤ 5, cost 3l+3J+4, so the README's budget-free sentence is plausible.
- check_lemmaP.py 150 300: 44,700 pairs, 9,453 with F ≤ C_*+2, 0 counterexamples, family min F − C_* = 3 at r = 1, l = 4.
- Arithmetic checks: Horner cost 3l + r + 2 and its value; b = 3^{l−1} + Σ 3^{l_i−1} + 4 with no carries and s(b) = r + 2; the gcd and E(a) case analysis of Důsledek P; δ(N) ≤ δ(a) + 2 < 6; L_1(N) ≤ 3k + C(a) + 2; δ(m) ≤ δ(a) − 1 < 4 < 43δ(2) ≈ 4.610 in the r = 3 remark; 34δ(2) ≈ 3.645.
- c₀ = 4 + 2^{6+2ψ(6)} with ψ from T0041 equals 4 + 2^6·4·8^4·(14.5 + 3·2.53)^2 ≈ 511,671,642 < 5.12·10^8.
- The upper-bound expressions for 119, 2225, g = 2 and Horner, and the J = 0 solution-set families, were checked by hand (values and costs 3l+3).
- 1,128 = Σ_{l=4}^{50}(l−3) and 31,132 = 5,720 + 25,412. Lean file PlusCost.lean contains no sorry or native_decide, and its four theorem names match the records and CheckAxioms.lean.
- Relative markdown links in all changed documents resolve. No emails, tokens or absolute local paths in the committed files. The certificates' provenance holds only the repository slug, as in 15 earlier certificates. __pycache__ is ignored.

## Reproducer

**Overall.** I reproduced the T0056 results from a clean `git archive` copy of c05ebbd at <scratch>/recheck-reproducer/fresh, with the table SHA-256 939a78d3…bc6f and the T0020 covering SHA-256 49a566ec…55a8 (both as documented). Every assigned command gave the same mathematical results as the README, EXP-0019 and EXP-0020, and so did my own independent re-derivation from the table.

- **h0013_refute.py --write-certs:** the output is byte-identical to the committed h0013_refute.out, and all five certificates match the committed ones byte for byte.
- **scan_h0013_repair.py:** all 121 records equal h0015_T1.jsonl once `secs` is ignored.
- **stab_r2.py and red-team/reimpl:** all summary lines and the J=0 solution set match.
- **Power-check hits:** all four are real.
- **Independent re-derivation:** 66 pairs (33/24/8/1 for r=1..4), the same five violations, the same 31-row list near the threshold, and 6 pairs with ℓ≥7.

I found no major problems. There are three small documentation issues, listed below. Wall times on this machine were about 1.4 to 2 times the README figures even when run alone; that is the hardware, not a defect.

One side effect outside the repository: a bad shell line wrote six small stray files at the filesystem root (/st15_lead.out, /st15_lead.err, /st20_a.out, /st20_a.err, /st20_lead.out, /st20_lead.err; 0 or 67 bytes each). A safety check blocked my attempt to delete them, so they are still there and need manual removal. The repository was not modified: `git status` is clean, HEAD is c05ebbd, and no worktree was added.

**Findings.**

- **R1 (minor)**, experiments/EXP-0019-r2-heads-stability/README.md (line 'Output of check_alg7.py 50: SHA-256 2bea4ecc…')
  - Problem: The recorded SHA-256 of the check_alg7.py 50 output cannot be reproduced by rerunning the command, as the README suggests. The output's last line contains the wall time ('members 1128, failures 0, 57 s'), so the hash depends on how long the run took.
  - Evidence: My run (rc=0, 1,128 members, 0 failures) printed '93 s' and hashed to 9fb3cde0…0d00. After replacing '93 s' with '57 s', the hash is exactly 2bea4eccec7bc388c0e0d5f73159630d8ae357ea507a620b5ad176f8e377aa0e. Substituting 55, 56, 58 or 59 s gives other hashes. All other lines are identical.
  - Fix: Say that the hash covers the output with its last (timing) line removed, and record that hash. Alternatively, stop printing the time to stdout.
- **R2 (note)**, hypotheses/H-0013-family-margin-gap.md Statement; research/atlas2/T0056-H0013-r2/README.md line 171-172 (count '66 (33/24/8/1)')
  - Problem: The count of 66 pairs depends on an unstated convention that r=1 members have ℓ≥3. The H-0013 statement only says '(3 ≤ ℓ_1 < … < ℓ_{r−1} < ℓ; ℓ_0 := 2 when r = 1)' and still writes the sum as Σ_{i<r}. That is the indexing red-team finding F2 fixed in Corollary P but not here. H-0015, the live hypothesis, is stated cleanly, and REFUTED stays correct under either reading.
  - Evidence: My own scan of cost.bin with ℓ≥3 for r=1 gives 66 pairs (33/24/8/1) and 5 violations, matching the README. Allowing ℓ=2 (a=20, threshold 4) gives 78 pairs (45/24/8/1) and 17 violations at or above the threshold. The 12 extra are a=20 with k=4..15, each with C(N)=3k+11, for example N=1627, C=23. h0013_refute.py uses `range(3, 20)` for ℓ.
  - Fix: Write H-0013's statement with Σ_{i=1}^{r−1} and an explicit 'ℓ ≥ 3 for r = 1', as in Corollary P and H-0015, or mention the convention next to the 66.
- **R3 (note)**, research/atlas2/T0056-H0013-r2/h0013_refute.py docstring ('scans every member and every k >= 0')
  - Problem: The docstring says the script scans every member, but the code is limited to `for r in range(1, 8)`, while members with a ≤ 4e8 go up to r=16. The printed line correctly says 'all r <= 7', so the total of 36,591 and the histogram cover only r ≤ 7. The results at or above the threshold are unaffected.
  - Evidence: My full scan over all r: 62,190 violations at any k, compared with 36,591 for r≤7. The histograms agree for k−thr ≥ −13 and differ below (for example −33: 8,030 against 2,351). The five violations at or above the threshold and the 31-row list with k ≥ thr−3 are identical. Members with r≥8 have threshold ≥ ℓ+9 with ℓ ≥ 10, so their N exceeds 4e8.
  - Fix: Change the docstring to 'every member with r ≤ 7', or remove the limit on r.

**Checks passed.**

- Clean copy: `git archive c05ebbd` into <scratch>/recheck-reproducer/fresh. Repository untouched (`git status` clean, HEAD c05ebbd).
- Inputs: cost.bin SHA-256 939a78d3…bc6f; covering_S34.txt (T0015) as committed; S34_t0020_alt.txt SHA-256 49a566eca4a5…55a8, matching README and EXP-0019.
- h0013_refute.py --write-certs (rc=0, about 5 s): stdout byte-identical to the committed h0013_refute.out; the five ATLAS2-T0056-H0013-*.json written into the copy are byte-identical (cmp) to the committed certificates.
- certificates/verify.py accepts all five regenerated certificates. Two tampered copies are rejected: wrong ones count (28 ones vs claimed 27), and n+1 (evaluates to 9247, not 9248).
- scan_h0013_repair.py (rc=0, 6.7 s): 121 records with keys equal to EXP-0020 h0015_T1.jsonl and 0 record mismatches ignoring secs. Per region (members/pairs/violations): R1 80/150/0, R2 37/185/0, P 4/16/4, as in README and EXP-0020. Committed jsonl SHA-256 03e91845…9a5e and 13,713 bytes, as recorded.
- The four power-check hits (ℓ,ℓ1,k) = (20,18,35), (20,17,36), (21,19,37), (21,18,38), converted with T0025 ub2expr.py and evaluated with algorithms/expression.evaluate: all values correct, ones = 170/174/179/183 = 3k+C(a)+2 exactly. k−(ℓ+ℓ1) = −3 for ℓ1=ℓ−2 and −1 for ℓ1=ℓ−3, as stated. C(a) = 63/64/66/67, consistent with Věta S (g=2 gives 3ℓ+3, otherwise 3ℓ+4).
- stab_r2.py with T0015 covering, --mode a --brute 7: 8,280 pairs, 5,720 skipped, 10 families with points, 0 without, bad 0, missed 0. All families are on E with slack 0. The family lines equal the README J=0 solution-set listing.
- stab_r2.py with T0015 covering, --mode lead --brute 7: 8,280 / 5,720 / 0 / 0, bad 0, missed 0.
- stab_r2.py with T0020 covering, --mode a --brute 7: 42,653 / 25,412 / 42 families / 0, bad 0, missed 0. Every family has q=2 or (p,q) in {(3,1),(3,4)}, i.e. on E, with slack 0.
- stab_r2.py with T0020 covering, --mode lead --brute 7: 42,653 / 25,412 / 7 / 0, bad 0, missed 0. All 7 have p=3, q=1 (a=119), J=1, slack 0, i.e. cost C(a)+3.
- red-team/reimpl run.py a 0: 8,280 pairs, 0 skipped, 29 raw families. run.py lead 0: 0 families. report.py a 0: 14 unique families with excess 0, giving exactly the README solution set: f=9xyz+3yz+3xz+z+1 with e=(1,ℓ1−1,0) and (ℓ1−1,1,0), g=2; f=24xyz+8yz+6xz+2z+1 with e=(ℓ1−1,0,0), g=2; isolated points for 119 (4,3), 2225 (7,3) and the three (5,3) points.
- Extra short Reprodukce commands: check_lemmaP.py 150 300 gives 44,700 pairs, 9,453 with F ≤ C_*+2, 0 counterexamples, and min F−C_* = 3 at r=1, ℓ=4. check_alg7.py 50 gives 1,128 members and 0 failures. --mode lead --budget-extra 2 gives 0 families for both coverings.
- Independent re-derivation (own code, stdlib only, reads cost.bin directly; no repository code), with all r and ℓ≥3 for r=1: 36,863 members with a ≤ 4e8. 66 pairs (member, k ≥ thr) with N ≤ 4e8, split 33/24/8/1 for r=1..4, max ℓ=8. 6 pairs with ℓ≥7, none violating. Exactly 5 violations at or above the threshold: (38,k=5,N=9247,C=28), (254,7,555583,40), (335,9,6593917,48), (767,9,15097117,51), (767,11,135872005,57), matching the README table including C(a) and 3k+C(a)+3. The list of violations with k ≥ thr−3 (31 rows) equals the committed h0013_refute.out list.
- Own textbook DP on [1,10000] agrees with cost.bin everywhere (0 mismatches). C(38)=11, C(254)=17, C(335)=19, C(767)=22, C(9247)=28.
- The point (5,4,9) is indeed recorded in T0025-gapped-members/red-team/phase1.md line 40.
