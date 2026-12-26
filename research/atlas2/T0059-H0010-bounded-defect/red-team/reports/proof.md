# T0059 oponentura: Kontrola důkazu proti zdroji (proof)

Strojově převzato z deníku workflow (pole `overall`, `findings`, `checks_passed`; ověřovatel: `verdicts`).
Text je anglicky, jak ho agenti vrátili. Cesty jsou zkrácené na `<scratch>` a `<repo>`. Jak se nálezy
zapracovaly, je v `../README.md`.

## Celkový posudek

The mathematics holds up and the construction follows the source, but two evidence claims in the README are not honest as written. First, the README says a red team supplied a second independent construction; none exists. Second, the k=4 headline (that the supremum is attained at N_4) is the exact value ||N_4|| = 122 in disguise. It comes from a computation that is not a complete table, so CLAUDE.md's B-6 rule allows at most CONJECTURE for it.

I checked each proof step against the verbatim source (<scratch>/src/altman2015.txt). The steps are:
- reduction to leaders (Prop. 2.6 and s(3a) = s(a));
- efficient 3-representation (Def. 4.6 has no trailing 3^n, and the README uses it that way);
- the T_alpha definition, coded in exact integers;
- the five items of the construction, with indices i+j = k+2, 2 <= i,j <= k, and products of two or three elements at level 2;
- the bound on ||b||;
- the Krok 3 pruning lemma;
- the Krok 4 region bound;
- the Krok 6 exactness argument.

All are correct, apart from small gaps in the write-up (F4, F5).

Everything I re-ran matches. I rebuilt S2, S3 and S4 and the SHA-256 values match the README. The bound.py outputs reproduce byte for byte, and so do the uncapped T0022 cross-check values. With a one-line patch, the pruned and unpruned sets are identical for k = 2, 3, 4. My own coverage evaluator found every leader N <= 4e8 with delta < 3.96 (815,238 of them) efficiently represented by S_4, with none missing. I recomputed c_2, c_3, c_4 and s(N_k) independently. A scan of cost.bin finds no n <= 4e8 with log2 s - delta above c_2. The Lean file builds in a scratch copy, its statements and axioms are as the README says, and it has no sorry.

My own derivation is in <scratch>/redteam/proof/phase1.md. I read the README once before writing it. My scripts are in <scratch>/redteam/proof/: mycover2.py (coverage check), tabscan/scan.c (table scan), nums.py, indepT.py, and cert_N4.json.

## Nálezy

### F1 (major): README.md, Podmínky (C), line 36: 'Druhou nezávislou stavbu dodala oponentura (viz níže).'

- **Problém:** The README claims evidence that does not exist: a second, independent construction of the covering supplied by the red team. Nothing later in the README describes one. The commit a292b07 contains no such file, and its commit message says 'Red team pending'. The headline label 'one finite computational step COMPUTATIONALLY VERIFIED' leans on this sentence.
- **Doklad:** `grep -n -i oponent README.md` finds only line 36. The 'Kontroly' and 'Co ověřeno a co ne' sections mention only the T0022 evaluator, which is uncapped and confirms only < 2.3919. They say 'jedním výpočtem pokrytí a jedním vyhodnocovačem'. `git show --stat HEAD` lists no second builder.
- **Návrh:** Remove the sentence, or replace it with a reference to the second construction once it exists, giving its code path, commit and SHA comparison of the outputs. Until then, say plainly that there is one builder and one capped evaluator.
- **Ověřovatel:** reálné = True, závažnost = major. Confirmed. Line 36 is in the committed README (git show HEAD), and nothing 'below' describes a second construction. The commit message says 'Red team pending', and the README's own 'Co ověřeno' section says 'jedním výpočtem pokrytí', which contradicts it. Red-team rebuild files now exist in scratch (redteam/reimpl, created after the 16:21 commit), but none is in the repository, so the sentence was false when it was written. It misstates the evidence for the one computational step the theorem's label rests on. The mathematics is unaffected and the fix is trivial.

### F2 (major): README.md, Věta 1 (k=4 clause 'rovnost nastává pro n=N_4'; 'Rovnost platí i pro 3^jN_i'), Důsledek 1 (||N_4|| = 122)

- **Problém:** The k=4 clause of Theorem 1 implies ||N_4|| = 122. The bound sup <= c_4, together with the 122-ones expression, forces it, and 'equality at N_4' is literally that statement. N_4 is about 6.7e18, far beyond any complete table, and the value comes from a computation that neither enumerates all expressions nor fills a table. CLAUDE.md §4, rule B-6: such an exact value can be COMPUTATIONALLY VERIFIED only with a lower-bound certificate checked by a checker, plus a rejected tampered copy; otherwise it is CONJECTURE. Yet Theorem 1 is labelled 'PROVEN vůči LITERATURE' with the computational step COMPUTATIONALLY VERIFIED. Corollary 1 has no status label at all, which breaks rule 2 ('No status = not a claim'), and the README only remarks that there is no B-6 certificate. 'Equality also for 3^j N_4' likewise asserts ||3^j N_4|| = 122 + 3j.
- **Doklad:** I put the upper bound through certificates/verify.py with a scratch certificate (cert_N4.json): it accepts ||6746754873363660800|| <= 122 and rejects the tampered copy claiming 121. No lower-bound certificate exists. By contrast, ||N_3|| = 61 is covered by the complete 4e9 table (R-0303), so the k=3 clause is not affected.
- **Návrh:** State explicitly that the k=4 clause is equivalent to ||N_4|| = 122. Label Corollary 1 and the attainment at N_4 and 3^j N_4 as CONJECTURE under B-6, with the upper bound <= 122 COMPUTATIONALLY VERIFIED through verify.py. Alternatively, produce a B-6 lower-bound certificate for ||N_4|| > 121. Keep 'sup <= c_4' as the conditional claim, and say that the matching lower value c_4 is reached only if that exact value holds.
- **Ověřovatel:** reálné = True, závažnost = minor. Only partly right. Correct: 'equality at N_4' is equivalent to ||N_4|| = 122, and Corollary 1 has no §4 label (rule 2). But the README already says openly that no B-6 lower-bound certificate exists, so this is a labelling-policy question, not dishonesty. The argument also has a logical error. If ||N_4|| <= 121, then delta(N_4) <= 2.6081 < 2.97 and log2 s - delta >= 3.3919 > c_3, and the k=2 clause rules out ||N_4|| <= 120 in the same way (checked in verify-proof/nums.py). So the k=3 clause alone already forces ||N_4|| = 122 (and ||3^j N_4|| = 122 + 3j), contrary to 'the k=3 clause is not affected'. The bare bound sup <= c_4, and even H-0010 on delta < 3.96 (2^5.608 ≈ 48.8 < 64 = s(N_4)), imply it too. The proposed fix, keeping 'sup <= c_4' while downgrading only the attainment, is therefore incoherent. If B-6 applies at all, it applies to Theorem 1 for every k >= 3, as it already did to the accepted R-0341. The lead should decide that; it is not a major integrity defect.

### F3 (minor): README.md, label of Věta 1: 'PROVEN vůči LITERATURE; jeden konečný výpočetní krok, COMPUTATIONALLY VERIFIED'

- **Problém:** 'PROVEN relative to LITERATURE' is not one of the labels in CLAUDE.md §4. The minimum evidence for PROVEN is a cited source 'checked by us', but (L1) says 'Důkazy jsme nepřepočítávali'. The repository has a precedent in R-0341, 'PROVEN conditional on …'. The exact suprema also rest on a single evaluator (bound.py), and its decimal recheck reuses the same region logic. The second evaluator confirms only < 2.3919. The README admits this in 'Co ověřeno', but the headline label does not show it.
- **Doklad:** CLAUDE.md §4 table and 'Use exactly these labels'. The out/ files and the xcheck output I reproduced give 2.391890293590 and 2.391895431912, both above c_3 and c_4.
- **Návrh:** Use 'PROVEN conditional on LITERATURE (L1, L2: statements read, proofs not re-derived) and on a single-implementation computation (C)'. Add a second, independently coded capped evaluator before calling the exact suprema verified.
- **Ověřovatel:** reálné = False, závažnost = note. 'PROVEN relative to LITERATURE' is the repository's established convention. It appears in RESULTS.md (R-0314, R-0358) and in many atlas2 READMEs (T0036, T0037, T0048), and §4 allows two labels on one claim. 'Relative to LITERATURE' is exactly the signal that the cited proofs were read but not re-derived, so the 'checked by us' objection misreads the label. That the exact suprema rest on one capped evaluator is stated in 'Co ověřeno', and §4 asks for two implementations only 'ideally'. Mentioning the single evaluator in the headline would be cosmetic, not a defect.

### F4 (minor): README.md, Krok 2–3; build_cover.py, add() and its docstring ('Duplicates of the same polynomial keep the smallest C')

- **Problém:** The built set is not literally S_{k,alpha}. Besides the pruning, it is deduplicated by polynomial up to renaming of variables, keeping the smallest C. The README's proof never justifies this step, and the docstring's reason ('represents nothing more') is imprecise.
- **Doklad:** build_cover.py add(): `if old is None or Cc < old[1]: S[level][kk] = (t, Cc)`. key() takes the canonical form over variable permutations.
- **Návrh:** Add a lemma. If (f,C) is a low-defect pair and C' > C, then (f,C') efficiently represents nothing, because ||f(3^e)|| <= C + 3Σe < C' + 3Σe (Prop. 4.5). Every descendant of (f,C') is a descendant of (f,C) with a larger constant, so it also represents nothing.
- **Ověřovatel:** reálné = True, závažnost = minor. Confirmed. add() keeps the smallest C per polynomial up to renaming of variables (key() over permutations, d <= 3), and README Krok 2-3 never mention this. The step is sound: for a pair (f, C') with C' > C, Prop 4.5 applied to (f, C) gives ||f(3^e)|| <= C + 3Σe < C' + 3Σe. All later operations depend only on the polynomial and add to C, so every descendant of (f, C') is dominated in the same way. Coverage is preserved. This is a write-up gap only.

### F5 (minor): README.md Krok 3 (pruning lemma) and the (L1) dependency list

- **Problém:** The pruning lemma says the descendants under ⊗ and v-scaling have delta_min 'at least as large'. That needs delta_min(g) >= 0 for every pair g and delta(v) >= 0, which the README never states. Both are true: C >= ||g(1,..,1)|| >= 3 log_3 g(1) by Prop. 4.5 at e = 0. But (L1) cites neither Prop. 4.5, which this and the deduplication step need, nor Prop. 4.2, which Krok 4 needs (multilinear, nonnegative coefficients). The T0031 red team had already asked for Prop. 4.2 to be listed.
- **Doklad:** The README lemma states only delta_min(f⊗g) = delta_min(f) + delta_min(g) and delta_min(vh) = delta_min(h) + delta(v). The other inequalities check out: 1 - 3 log_3(4/3) = 0.2144 > 0; for b >= 2, b > 1 + b/3; and descendants have value >= 3 at (1,…,1).
- **Návrh:** Add one line: delta_min >= 0 for every low-defect pair by Prop. 4.5, and delta(v) >= 0. Add Prop. 4.2 and Prop. 4.5 to (L1).
- **Ověřovatel:** reálné = True, závažnost = minor. Confirmed. (L1) lists Prop 2.6, Thm 2.7, Def 2.8, Thm 2.9, Def 4.6-4.8, Prop 4.9(1) and Thm 4.10, but neither Prop 4.2 nor Prop 4.5. The lemma 'descendants have delta_min at least as large' silently needs delta_min(g) >= 0 for the other factor and delta(v) >= 0. Both are true (C >= ||g(1..1)|| >= 3 log_3 g(1..1) by Prop 4.5 and Selfridge's bound). For the explicitly built polynomials, nonnegative coefficients are evident from the construction. This is borderline between minor and note.

### F6 (minor): README.md Krok 3: 'Prořezané a neprořezané výsledné množiny vyšly … bajt po bajtu stejné'

- **Problém:** The committed code cannot reproduce this claim. build_cover.py has no switch to turn pruning off, and the Reprodukce section has no command for it. The product loop also always applies a delta_min-sum cut, which for k=4 at level 3 is itself intermediate pruning, so 'unpruned' is not fully defined.
- **Doklad:** I patched add() so that its pruning can be turned off (NOPRUNE=1), keeping the product-loop cut. The final sets are identical for k = 2, 3, 4: S4_np.txt has SHA-256 746748c9…816b, the same as the README. The unpruned level 4 had 7,879,029 pairs and needed about 4 GB and 4m46s.
- **Návrh:** Add a --no-prune flag and a Reprodukce line for it, and say that the product-loop delta_min-sum cut is kept in both runs.
- **Ověřovatel:** reálné = True, závažnost = minor. Confirmed. build_cover.py accepts only --cross and --count, and Reprodukce has no command for an unpruned run, so the 'byte-identical' claim cannot be reproduced from committed code. 'Unpruned' is also ill-defined: the other red teamer's patch (redteam/code/bc_noprune.py) disables the product-loop cut as well, while this reviewer kept it. I checked that the cut is safe anyway. The only pairs with f(1..1) < 3 are (1,1), (2,2) and (x+1,2), and their products have delta_min <= 2 < 3.96, so the Krok 3 lemma covers every cut product.

### F7 (minor): README.md Důsledek 2 (added in the working tree after commit a292b07)

- **Problém:** (a) The LaTeX is broken: '\rfloor' became a line break, so the file reads '\lfloor\log_3n' then a newline then 'floor+1)'. (b) The corollary has no status label. (c) 'Nepodmíněná verze je menší' calls it unconditional, although it is stated 'za podmínek Věty 1'. It is only independent of condition (A2). The mathematics itself is correct.
- **Doklad:** `cat -A` on lines 47–48. The bounds check out: s(n) <= 2·62 = 124 < 2^6.96 ≈ 124.5 for n < 3^62, and s(n) <= 80 < 2^(3.96+c_4) ≈ 81.7 for n < 3^40.
- **Návrh:** Restore \rfloor. Give it the same conditional label as Theorem 1. Reword to 'independent of (A2)' instead of 'unconditional'.
- **Ověřovatel:** reálné = True, závažnost = minor. Confirmed with cat -A: the text reads '\lfloor\log_3n', then a line break, then 'floor+1)'. The '\r' of '\rfloor' became a newline. The corollary has only the inherited 'za podmínek Věty 1' rather than a §4 label, and 'Nepodmíněná' overstates: it is independent of (A2) only. The mathematics checks out: 2^6.96 = 124.50 > 124 >= s(n) for n < 3^62, and 2^(3.96+c_4) = 81.68 > 80 for n < 3^40. This text is uncommitted working-tree content.

### F8 (minor): RESULTS.md, RESEARCH_LOG.md, hypotheses/H-0010-weight-exponent-one.md

- **Problém:** Nothing outside the T0059 directory mentions T0059. This breaks CLAUDE.md rule 1 and §9 (end of session: append to RESEARCH_LOG and update RESULTS). R-0341 still gives the lower end as 'n = 2^15(3^10+1)', but V(N_4) >= c_4 > c_3 holds unconditionally from the expression. The abandoned alpha = 0.99, k = 5 run (over 4 GB) is not logged (rule 5). out/cover_check_S4.out is untracked.
- **Doklad:** `grep -rln T0059 --include=*.md .` returns only the T0059 README. `git status` shows ?? out/cover_check_S4.out.
- **Návrh:** Record T0059 in RESEARCH_LOG and in RESULTS (new R-entry with the corrected labels), update H-0010 and R-0341's lower end, log the failed k=5 run, and commit the S4 coverage-check output.
- **Ověřovatel:** reálné = True, závažnost = note. The facts are true, but the finding is premature. The repository records R-entries and log entries when the red team is integrated (e.g. T0056: write-up commit f67a1a6, then 'integrate red team ... R-0394..' in c05ebbd), and this commit says 'Red team pending'. The aborted alpha=0.99, k=5 run is recorded in the README's 'Co ověřeno a co ne', so 'not logged (rule 5)' is only partly true: it is missing from RESEARCH_LOG.md but present in research/. R-0341's printed lower end, 2.391885, is still correct to the digits shown (c_4 - c_3 ≈ 7.8e-10); only the witness could be updated. The untracked out/cover_check_S4.out matches the uncommitted README edit.

### F9 (note): lean/IntegerComplexity/Atlas2/DefectMono.lean, module docstring

- **Problém:** The docstring cites 'README.md, Lemma R', but the README has no Lemma R; the material is under 'Krok 4'. Otherwise the file states what the README says.
- **Doklad:** I built it in a scratch copy with Lean v4.35.0: lin_pow_mono is A*3^(m+j)+B <= 3^j*(A*3^m+B), with axioms [propext, Classical.choice, Quot.sound]; s_two_terms is s(P1*3^e+P0) <= s P1 + s P0, with axioms [propext, Quot.sound]. Neither uses sorry or native_decide. Both are trivial combinatorial facts, as the README says.
- **Návrh:** Change 'Lemma R' to 'Krok 4'.
- **Ověřovatel:** reálné = True, závažnost = note. Confirmed. DefectMono.lean line 4 cites 'Lemma R', and grep finds no 'Lemma R' in the README; the material is in Krok 4. The theorem statements match the README.

### F10 (note): README.md, section 'Porovnání s tabulkou'

- **Problém:** cost.bin goes only up to n = 4e8, so it cannot check the claim that the 4e9 table's maximum is 2.391885 at N_3 = 1934950400. The claim rests on the R-0303 table. Separately, the remark that the family 2^15∏(3^{10·2^i}+1) 'converges from below to ≈2.39188515605' assumes exact complexities for N_5 and beyond, which lie outside Theorem 1, and it carries no label.
- **Doklad:** My own scan of cost.bin (tabscan/scan.c): the maximum of log2 s - delta over 1 <= n <= 4e8 is 2.391838910716 = c_2, at n = 3·2^15. For delta < 1.98, exactly 9 numbers reach it (2^15·3^j, j <= 8). No n <= 4e8 exceeds c_2 at any defect. This is consistent with Theorem 1.
- **Návrh:** Say that the 4e9 comparison relies on R-0303. Label the family remark as a statement about lower bounds, or as OBSERVATION/CONJECTURE.
- **Ověřovatel:** reálné = True, závažnost = note. Only partly real. The 4e9-table maximum is already attributed to T0017/T0022 in the README, and T0017's README line 16 records max 2.392 at n=1934950400, s=32. That cost.bin cannot check it is a limit of the reviewer's resources, not a README defect. The valid part is that the family remark ('converge from below to ≈2.39188515605') uses upper-bound complexities for N_5 and beyond, outside Theorem 1, and carries no label. Read as lower bounds it is correct.

### F11 (note): README.md 'Co ověřeno a co ne', k = 5 paragraph

- **Problém:** 'S_5 by mělo asi 2,0·10^8 součinů' counts candidate products that pass the delta_min-sum cut before deduplication (201,466,589), plus 2,430,171 other pairs. It is an upper estimate of the product pairs, not the size of S_5. The statement is roughly honest but could be read as the size of the set.
- **Doklad:** out/count_S5_093.out: 'level 5: 2430171 distinct pairs', '201466589 products not materialized (count only)'. The count is taken in the product loop before add() deduplicates.
- **Návrh:** Say 'about 2.0e8 candidate products before deduplication, plus 2.4e6 other pairs'.
- **Ověřovatel:** reálné = True, závažnost = note. Confirmed by out/count_S5_093.out. '201466589 products not materialized (count only)' is counted in the product loop before add() deduplicates, separately from '2430171 distinct pairs' of the other kinds. 'S_5 by mělo asi 2,0·10^8 součinů' is an overestimate of the number of products, not the size of S_5. The README hedges with 'asi' (about).

### F12 (note): bound.py pair_bound (float stage)

- **Problém:** The float 'att' value accepts points with delta_{f,C}(e) < D0 + 1e-9. Such a point is a valid attained value only if delta < D0 strictly. The 60-digit decimal recheck uses the strict test and the maximizing points have delta ≈ 3.608, so the result is unaffected.
- **Doklad:** `if dl >= D0 + 1e-9: continue` in the float stage, against `if dl >= Decimal(D0[0]) / D0[1]: continue` in pair_bound_dec.
- **Návrh:** Use the strict test for att, or say in Krok 6 that attainment is certified by the decimal stage.
- **Ověřovatel:** reálné = True, závažnost = note. Confirmed. Line 91 skips only when dl >= D0 + 1e-9, and att uses the same filter, whereas line 131 of the decimal stage uses the strict dl >= D0. An exact tie is impossible (C - 3 log_3 N is rational only when N is a power of 3), and all three bound outputs show the decimal re-check with 'non-point maxima: 0' and maximizing points at delta ≈ 3.608. The exactness claim rests on the decimal stage, so nothing changes.

## Kontroly, které prošly

- Prop 2.6 reduction to leaders plus s(3a)=s(a): correct; Def 2.3 leader test coded as n%3!=0 or ||n|| < ||n/3||+3, matching the source
- Def 4.6 efficient 3-representation has no trailing 3^n factor and the README uses it correctly (the augmented version is Def 4.11/4.13)
- T_alpha matches Def 2.8 verbatim: 1, plus m-irreducible n with 1/(n-1) > 3^((1-alpha)/3) - 1 (coded exactly as n^(3q) > 3^(q-p)(n-1)^(3q)) and no solid b with 1 < b <= n/2 and ||n|| = ||n-b|| + ||b||
- B_0.99 (20 leaders) and T_0.99 (71 numbers <= 271) recomputed independently from cost.bin: identical; the solid-b condition excludes no m-irreducible n <= 273
- Construction items (1)-(5) match the proof of Thm 4.10: i+j = k+2 with 2 <= i,j <= k; at level 2, products of two or three S_1 elements; S_1 = {(N, ||N||): N in B_alpha}; (vn, ||vn||) uses the exact table
- Solid b with ||b|| < k*alpha + 3 log_3 2 recomputed: {1} at levels 2 and 3, {1,6} at level 4, {1,6,8,9} at level 5
- Pruning lemma inequalities: 1 - 3 log_3(4/3) = 0.2144 > 0; for b >= 2, 3 log_3 b > 3 log_3(1+b/3); descendants keep value >= 3; delta_min >= 0 holds by Prop 4.5
- Krok 4 region bound: subadditivity of s, s(3^m a) = s(a), and A*3^(m+j)+B <= 3^j(A*3^m+B) give monotonicity of delta_{f,C}; the region decomposition covers N^d; P_S is coded correctly in bound.py
- Krok 6: attained point value is a lower bound by Prop 4.9(1); max U = attained value gives the exact supremum; integer difference forces C + 3Σe = ||N||
- Rebuilt S2/S3/S4 in scratch: SHA-256 fe5c570d…3d27, 8b639ef1…3f36, 746748c9…816b and sizes match the README
- bound.py outputs for S2, S3, S4 reproduce out/*.out byte for byte; xcheck_t0022 values 2.391838910716, 2.391890293590, 2.391895431912 reproduce
- Pruned and unpruned final sets (add() pruning off, product cut kept) byte-identical for k = 2, 3, 4
- Independent coverage check with my own value-set evaluator: k=2 (970 incl. n=1), k=3 (22,855), k=4 (290,338) leaders <= 1e7, and k=4 all 815,238 leaders <= 4e8 with delta < 3.96, none missing
- c_2, c_3, c_4 recomputed at 60 digits (c_4 = 2.391885156050858990816916154941); s(2^15)=16, s(N_3)=32, s(N_4)=64; delta(N_4) <= 3.6081 < 3.96; 2^15 < 3^10 and N_3 < 3^20
- The 122-ones expression for N_4 is accepted by certificates/verify.py (scratch certificate) and the tampered 121-ones copy is rejected
- cost.bin scan: no n <= 4e8 has log2 s - delta > c_2, consistent with Theorem 1
- The range delta < 3.96 (not < 4) is described honestly: every alpha < 1 gives 4*alpha < 4
- The k=5 count of 201,466,589 matches out/count_S5_093.out
- Lean DefectMono.lean builds (scratch copy, Lean v4.35.0); the statements and #print axioms match the README; no sorry or native_decide

## Ověřovatel: celkově

Celkový posudek oprávněný: True.

The overall verdict (sound mathematics, README needs fixes) is justified, but one of the two headline evidence issues is mis-argued.

Mathematics: my own reading of the source matches the reviewer's. I compared lines 280-360 and 540-672 of the source with build_cover.py:
- items (1)-(5) of the Thm 4.10 proof;
- i + j = k + 2 with 2 <= i, j <= k;
- products of two or three S_1 elements at level 2;
- the solid-b bound ||b|| < (level)·alpha + 3 log_3 2, which gives {1}, {1}, {1,6};
- the Def 2.8 T_alpha conditions and the Def 2.3 leader test.

The Krok 4 region bound and the Krok 6 argument are also correct. I independently confirmed:
- the S2/S3/S4 SHA-256 prefixes match the README;
- all three bound outputs show 'non-point maxima: 0';
- cover_check_S4.out reports 0 misses among 290,337 leaders;
- verify.py accepts the 122-ones certificate for N_4 and rejects the 121 copy;
- the product-loop cut is safe, because pairs with f(1..1) < 3 are only (1,1), (2,2) and (x+1,2).

F1 is a genuine false evidence claim and should be fixed.

F2's observation is true: the k=4 clause encodes ||N_4|| = 122. But its central claim that the k=3 clause 'is not affected' is wrong. If ||N_4|| <= 121, then delta(N_4) <= 2.6081 < 2.97 and log2 s - delta >= 3.392 > c_3. So the k=3 clause alone, computed from S3 with 31,561 pairs, already forces ||N_4|| = 122, and so do sup <= c_4 and even H-0010 on delta < 3.96. Downgrading only the attainment is therefore incoherent. Whether B-6 covers theorem-derived exact values is a policy decision for the lead, and the README already discloses that no B-6 certificate exists. F2 is minor, not major and not an honesty defect.

F3 is not a real defect, because 'PROVEN relative to LITERATURE' is the repository's established label. F8 is premature under the integrate-after-red-team workflow.

One item the reviewer did not raise: the aborted alpha=0.99, k=5 run used more than 4 GB, apparently without the written plan that CLAUDE.md rule 11 asks for above a few GB. This is borderline.

Scratch computation: <scratch>/redteam/verify-proof/nums.py
