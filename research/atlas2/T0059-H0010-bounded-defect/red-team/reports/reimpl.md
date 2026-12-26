# T0059 oponentura: Nezávislá reimplementace (reimpl)

Strojově převzato z deníku workflow (pole `overall`, `findings`, `checks_passed`; ověřovatel: `verdicts`).
Text je anglicky, jak ho agenti vrátili. Cesty jsou zkrácené na `<scratch>` a `<repo>`. Jak se nálezy
zapracovaly, je v `../README.md`.

## Celkový posudek

I rebuilt the whole computation independently and found no substantive error. Phase 1 was written to <scratch>/redteam/reimpl/phase1.md before I opened anything in T0059. In it I built S_{k,alpha} from the source text (lines 280-360 and 540-672), with my own sets B, T and solid b, my own polynomial algebra and canonical forms, and my own branch-and-bound evaluator. The numbers it recorded:
- |B_0.99| = 20 and |T_0.99| = 71 (1 included).
- Solid b: {1} at levels 2 and 3, {1, 6} at level 4.
- Literal construction, deduplicated, filtered at the end on delta_{f,C}(0) < k alpha: 628 / 31561 / 1346459 pairs. Without the filter there are 2251 / 632613 pairs at levels 2 and 3; level 4 was not built in full.
- Pruning at i*alpha at every level gives smaller covers that are still valid: 628 / 28797 / 1149312 pairs, with the same maxima.
- Maxima, where the rigorous upper bound equals the attained value: 2.391838910716 at 2^15; 2.391885155268 at 1934950400; 2.391885156051 at 6746754873363660800.

Phase 2 comparison:
- I reran the repository's build_cover.py, writing only into my scratch directory (bytecode writing disabled). Its output reproduces the README SHA-256 prefixes, so the build is deterministic.
- Parsed with the repo's strict parser, expanded with my own code and compared by canonical form, the repo sets are identical to mine at k = 2, 3, 4: no pair only in one set, no differing C.
- Maxima agree to all printed digits. With 60-digit Decimal: c2 = 2.39183891071558466948, c3 = 2.39188515526769680886, c4 = 2.39188515605085899082.
- The README's leader counts (969 / 22854 / 290337 leaders up to 10^7) also match.
- Empirical cross-check: across all n <= 4e8 in the table, the maximum of log2 s - delta is c2 at 3*2^15 (same value at 2^15). Consistent with every k.

The three extremal numbers, by hand:
- 32768 = (1122221122)_3, s = 16; ||2^15|| = 30 from the table; delta = 30 - 45 log3 2 = 1.608161089284.
- N3 = 2^15(3^10+1): two non-overlapping copies of those digits, s = 32; delta = 2.608114844732.
- N4 = 2^15(3^10+1)(3^20+1): four copies, s = 64; delta = 3.608114843949.
- The values equal c2 + 3log3(1+3^-10) (for N3) and that plus 3log3(1+3^-20) (for N4), matching the README's c3 and c4.
- ||N3|| = 61 and ||N4|| = 122 do not come from the table. They are forced, without circularity, by the bound one level down: a smaller complexity would give a value at least 3.39. The theorem's lower half (sup >= attained value) does not need these exact complexities.

Findings: one minor numeric typo and three notes on labels and documentation. The mathematical claim, the cover sizes and the three suprema are independently confirmed. Note that the repo's README.md and out/cover_check_S4.out changed in the working tree at 16:31, during my phase 1. I did not touch them, and I reviewed the README as it stood afterwards.

## Nálezy

### F1 (minor): research/atlas2/T0059-H0010-bounded-defect/README.md, Krok 2 ("Číslo 13 tam není, protože δ(13)=0,9966")

- **Problém:** The README states delta(13) = 0.9966. This is wrong: delta(13) = 8 - 3 log3 13 = 0.995847. The conclusion is unaffected because 13 is still excluded at alpha = 0.99.
- **Doklad:** 60-digit Decimal gives 0.99584744158162191986; ||13|| = 8 from cost.bin and from my independent DP, which matches cost.bin on [1,140000] with 0 mismatches. (My own phase-1 record had a similar slip, 0.99604, corrected in an appended erratum.)
- **Návrh:** Replace 0,9966 with 0,9958.
- **Ověřovatel:** reálné = True, závažnost = minor. Confirmed. ||13|| = 8 (cost.bin), and with 70-digit Decimal delta(13) = 8 - 3 log3 13 = 0.995847441582. The README (Krok 2) prints 0,9966, so the third decimal is wrong. Nothing else changes: 13 is still excluded from B_0.99 (0.9958 > 0.99), and the repo build prints the same 20-element B and 71-element T. The fix 0,9966 -> 0,9958 is correct. (The reviewer's own phase-1 slip, 0.99604, is fixed in the erratum in phase1.md.)

### F2 (note): README.md, Věta 1 status line ("PROVEN vůči LITERATURE") together with (L1): "Důkazy jsme nepřepočítávali"

- **Problém:** CLAUDE.md section 4 requires PROVEN to rest on a proof in the repo or a cited peer-reviewed source checked by us. The README says the Altman / Altman-Zelinsky proofs (Thm 2.9 = A-Z Thm 4.4, Thm 4.10 construction, A-Z Thm 1.6) were read but not re-derived. So the result is a conditional statement, not an unconditional PROVEN.
- **Doklad:** README (L1): "Důkazy jsme nepřepočítávali"; 'Co ověřeno a co ne': "Neověřeno: důkazy Altmanových vět (čteny, ne odvozeny)".
- **Návrh:** Phrase the status explicitly as conditional using the allowed labels, e.g. "PROVEN assuming LITERATURE (L1),(L2) [proofs not re-checked]; finite step COMPUTATIONALLY VERIFIED". Make sure RESULTS.md does not drop the conditional part.
- **Ověřovatel:** reálné = False, závažnost = note. The README never claims an unconditional PROVEN. The label is 'PROVEN vuci LITERATURE' (PROVEN relative to LITERATURE). Conditions (L1), (L2) and (C) are listed, and the README says 'Dukazy jsme neprepocitavali'. RESULTS.md uses this convention for exactly the 'read, not re-derived' situation (R-0006, R-0307, R-0349, R-0356, R-0361). The fix the reviewer proposes is already in place. The README has one real wording slip in this area, and the reviewer did not cite it: the new Corollary 2 says 'Nepodminena verze' (unconditional version). That word means 'independent of (A2)', but it conflicts with 'za podminek Vety 1' and should be reworded. T0059 is not in RESULTS.md yet, so the RESULTS concern only looks ahead.

### F3 (note): README.md, 'Co ověřeno a co ne' ("jedním výpočtem pokrytí a jedním vyhodnocovačem s horní i dolní mezí")

- **Problém:** The README says the finite step rests on one cover construction and one tight evaluator (xcheck_t0022 confirms only < 2.3919). This red-team run gives the second independent implementation CLAUDE.md asks for: an independent cover build (identical canonical pair sets and C values at k=2,3,4) and an independent box branch-and-bound evaluator. The evaluator re-ran with a fixed threshold of A-1e-10 and a 60-digit Decimal recheck, and its upper bound and attained value match the repo's.
- **Doklad:** compare.py: k=2/3/4: mine 628/31561/1346459, repo the same, only-mine 0, only-repo 0, C-diff 0. bnb.py + verify.py: max pruned-leaf float bound at k=4 = 2.391885155529 < A - 1e-10. All points above the threshold are 3^j N4 (k=4), 3^j N3 (k=3) or 3^j N2 (k=2).
- **Návrh:** Record the independent reimplementation (scratch path or a copy) as the second implementation of the finite step in the README and RESULTS evidence line.
- **Ověřovatel:** reálné = True, závažnost = minor. The recommendation is right, but the reviewer described the README incompletely. 'Co overeno a co ne' does say one cover construction plus one tight evaluator. However, condition (C) in the committed README (HEAD a292b07, committed 16:21:43, message 'Red team pending') already says 'Druhou nezavislou stavbu dodala oponentura (viz nize)'. That was written before any red-team file existed: the reimpl files date from 16:26 onward. 'viz nize' (see below) also points to nothing. So the README contradicts itself and claimed a result before it existed. The reviewer missed this. I confirmed that the red-team code is independent (own coefficient-vector polynomials, canon, tensor and B&B; it imports the repo's ldp parser only to read the repo file). Its results reproduce: compare.py gives 628/31561/1346459 on both sides with only-mine 0, only-repo 0, C-diff 0. verify.py at tau = A - 1e-10 gives max pruned-leaf bounds 2.370541022150, 2.391854325653 and 2.391885155529, all below A - 1e-10, and every point above tau is 3^j N_k. Recording the second implementation and fixing the (C) and 'Co overeno' text is the right fix.

### F4 (note): README.md Krok 2/Krok 3 vs build_cover.py add()

- **Problém:** Krok 2 says S_{k,alpha} is built 'přesně podle důkazu', but build_cover.py prunes at every level against the final target k alpha (Krok 3). The claim that this equals the literal construction filtered at the end is correct, but the README gives no evidence of how the 'unpruned' k=4 set was obtained. A fully literal S_4 needs about 1.4e9 S_2 x S_3 products, and the README itself reports memory trouble for larger runs.
- **Doklad:** Independent check: literal S_3 (632613 deduplicated pairs, no pruning) filtered at 2.97 gives exactly 31561. The literal S_4 filtered at 3.96, built exactly using additivity of delta_min under tensor and the maximum drop 3log3(2)-1 under f -> f x + b or v(f x + b), gives exactly 1346459, identical to the repo set. Pruning at i*alpha per level gives smaller valid covers (28797 / 1149312) with the same maxima.
- **Návrh:** State how the unpruned k=4 comparison was done (or cite this independent check). Optionally note that the smaller per-level-pruned covers give the same suprema.
- **Ověřovatel:** reálné = True, závažnost = note. The documentation point is valid: build_cover.py has no unpruned mode, and the README gives no command for the claim that the pruned and unpruned k=2,3,4 sets are byte-for-byte identical. The implied doubt about feasibility is overstated, though. The README's >4 GB memory remark is about the level-4 intermediate of an S_5 build, not S_4. And literal-then-filter S_4 can be computed exactly and cheaply: no pruning at levels 2-3, only the final-level filter at 3.96 (exact, since no descendants follow and the min-C dedup is preserved), plus the product break at the final level (exact, by additivity). I ran a patched scratch copy this way (bc_lit4.py). Level 3 had 632613 pairs unpruned, level 4 had 1346459, the run took 2 min 18 s and about 1 GB, and the output is byte-identical to the repo's S_4 (SHA-256 746748c9...816b). The unpruned k=3 build (16 s) is also byte-identical (8b639ef1...3f36), and the k=2 build matches fe5c570d...3d27. So the README claim is true and only its reproduction command is missing. It is not load-bearing either: a pair with delta_min >= i alpha cannot efficiently represent anything in B_{i alpha}, so any of the pruned sets is a valid cover by the structure of Altman's proof.

## Kontroly, které prošly

- B_0.99 = {2,3,4,5,7,8,10,14,16,19,20,28,32,40,64,82,128,244,256,512} (20 leaders): independent scan of all n <= 4e8 agrees with repo and with the A-Z Thm 1.6 / Lemma W1 form
- T_0.99: 71 numbers (including 1, max 271) per Def. 2.8: identical to repo
- Solid b per level: {1}, {1}, {1,6} for levels 2, 3, 4
- cost.bin agrees with my independent O(n^2) DP of ||n|| on [1,140000] (0 mismatches); this covers every table value the cover construction uses (vn <= 138752)
- Cover sizes 628 / 31561 / 1346459 reproduced by an independent construction (literal, filtered at the end)
- Canonical-form comparison of pair sets: identical to the repo at k=2,3,4, including C values
- Repo build_cover.py output reproduced into scratch; SHA-256 prefixes match the README (fe5c570d..3d27, 8b639ef1..3f36, 746748c9..816b)
- Independent branch-and-bound gives a rigorous upper bound equal to the attained maximum: k=2 2.391838910716 (2^15), k=3 2.391885155268 (2^15(3^10+1)), k=4 2.391885156051 (2^15(3^10+1)(3^20+1))
- Fixed-threshold re-run (A-1e-10) with 60-digit Decimal recheck: every point above the threshold is 3^j times the extremal N; max pruned-leaf bound is below A-1e-10
- Repo bound.py rerun on S2 and S3 reproduces U = A = 2.391838910716 and 2.391885155268
- Hand derivation of extremal numbers: ternary expansions, s = 16/32/64, delta = 1.608161089284 / 2.608114844732 / 3.608114843949; closed forms c3 = c2 + 3log3(1+3^-10) and c4 = c3 + 3log3(1+3^-20) match to 50 digits
- Exactness of ||N3|| = 61 and ||N4|| = 122 follows non-circularly from the bound one level down (otherwise the value would be >= 3.39)
- Leader counts up to 10^7 with delta < k alpha: 969 / 22854 / 290337, matching the README cover_check numbers
- Empirical table check n <= 4e8: max log2 s - delta = c2 (at 3*2^15; same value at 2^15) for every cap, consistent with all three suprema
- Corollary 2 arithmetic: 2^6.96 = 124.5 > 124 >= s(n) for n < 3^62; 2^(3.96+c4) = 81.67 > 80 for n < 3^40
- No writes to the repository: build_cover.py and bound.py ran with -B and output only to scratch

## Ověřovatel: celkově

Celkový posudek oprávněný: True.

The overall verdict holds: I found no substantive error in T0059, and my independent checks agree with the reviewer.

What I checked:
- Construction against the source. I read the proof of Thm 4.10 (source lines 540-672) and Defs 2.3-2.8 / Thm 2.9 against build_cover.py: items (1)-(5), S_1 = B_alpha, the solid b per level ({1}, {1}, {1,6}), T_alpha with the exact size test, the leader test, and min-C dedup up to variable renaming (valid by Prop 4.5).
- Pruning argument. The Krok 3 argument is correct. A simpler argument also makes every pruned set a valid cover.
- Repo build. Re-running it into scratch reproduces the README SHA-256 prefixes for k=2 and 3. The reviewer's repo_S4.txt matches 746748c9...816b.
- Literal builds (my own scratch runs). The unpruned k=3 build and the exact literal-then-filter k=4 build are byte-identical to the repo outputs.
- Reviewer's scripts. Re-running compare.py and verify.py reproduces the reviewer's numbers.
- Extremal values. With 70-digit Decimal, N2/N3/N4 have s = 16/32/64, delta = 1.608161089284 / 2.608114844732 / 3.608114843949, and values c2/c3/c4 as stated. 2^6.96 = 124.4998 and 2^(3.96+c4) = 81.679, so Corollary 2's arithmetic holds.
- Leader counts. Over n <= 1e7 I get 970/22855/290338. cover_check.py counts from n = 2, so the README's 969/22854/290337 exclude n = 1. Leaving 1 out is harmless, because (1,1) is in S via T_alpha.

Minor issues the reviewer missed:
(a) Garbled formula. In the new Corollary 2, README lines 47-48, the "\r" of "\rfloor" became a line break, so the formula renders as "...\lfloor\log_3n" followed by a new line starting "floor+1)".
(b) Premature claim. The (C) sentence says the red team supplied a second build ("viz nize"). It was committed before the red team ran, nothing below documents it, and it contradicts 'Co overeno a co ne'.
(c) Wording. "Nepodminena verze" in Corollary 2 conflicts with the conditional status.
(d) Missing labels. Corollaries 1 and 2 carry no explicit evidence label, only "za podminek Vety 1". Corollary 1 is an exact-value claim ||N4|| = 122, and the README itself notes it has no B-6 lower-bound certificate.

None of these affects the theorem, the cover sizes or the three suprema.

Scratch files, all in <scratch>/redteam/verify-reimpl/: bc_noprune.py and bc_lit4.py (patched copies), S2.txt, S3.txt, S2_np.txt, S3_np.txt, S4_lit.txt, lit4.log, nums.py and leaders.py.
