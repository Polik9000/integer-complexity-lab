# T0047 red team — phase 2 (after reading `../README.md` and the records)

Red team: independent-context AI check (same model family as the author). Phase 1 (`phase1.md`) was written before I opened
the README. Read in phase 2: `../README.md`, RESULTS rows R-0378, R-0379, R-0380, the RQ-17 row of
`RESEARCH_QUESTIONS.md`, the T0047 entry of `RESEARCH_LOG.md`, the T0047 entry of `research/failed-approaches.md` and the
paragraph "Update 25 Dec (T0047, …)" in `papers/atlas2/main.md` (§8.1).

## Verdict: **correct with fixes**

The mathematics is right. Every theorem in the README (Věta 1, Lemma 2⁻, Důsledek 2, Věta 6′, Tvrzení 3) matches what I
reconstructed on my own in phase 1. The README proofs follow the same lines as mine, apart from one unjustified step and
three small numerical slips; none of them changes a conclusion (findings 6, 7). The Lean part is faithful and clean. T47
was run as pre-registered and every committed output reproduces exactly. Evidence labels on the theorems are appropriate.
The novelty wording is hedged. "Outcome C" and the recommendation to abandon the route are honest.

The fixes concern overstated wording: one sentence in the paper is false as written (finding 1), two data interpretations
claim too much (findings 2 and 5), one claim about what is "the only missing piece" repeats an overstatement that the
T0041 red team had already flagged (finding 3), and the sanity check of Věta 1 is described as much larger than it is
(finding 4). No MAJOR findings.

## Findings

### Medium

1. **The paper's prime-head sentence leaves out the block-length regime, and as written it is false.**
   `papers/atlas2/main.md`, §8.1, "Update 25 Dec (T0047…)": "For prime $a$ this says that no factorization $xy$ of
   $a3^\beta+L$ (resp. $a3^K-c$) with 3-free parts outside $\{1,a\}$ has $C(x)+C(y)<3\beta+C(a)+3$ (resp. $<3K+C(a)+2$)."
   Tvrzení 3 (c) states this only for block lengths $\ge T$ ($T\ge2^{21}$) and the side conditions of (Q). It also needs
   $x\le y$ (for "+") and "both" 3-free parts (for "−"). Without the regime the sentence fails often. `prime_scan.py`
   (224 prime T47 heads, small $W$) finds 3 164 minus-side and 2 633 plus-side counterexamples, for example
   $281\cdot9-1=2528=2\cdot1264$ with $C(2)+C(1264)=24<3\cdot2+C(281)+2=26$ ($W_c=1$). Inside the side regimes (without
   $W\ge T$) there are 0 violations, but only 70 numbers qualify. The two bullets under Verdict item 4 of the README have
   the same omission (the Tvrzení 3 section says "Obojí v uvedených režimech délky úseku"). R-0379 (c) is correct ("in the
   stated block regimes").
   *Fix:* in the paper and in README Verdict 4, add "for every block length $W\ge T$ ($T\ge2^{21}$) and the side conditions
   of (Q) ($x\le y$; for $a3^K-c$ both 3-free parts)".

2. **"Not an estimation artefact" / "vyloučili" claims too much.** Locations: README Verdict 5 ("Že by šlo o artefakt
   odhadu $\delta_{st}$, jsme dodatečnou kontrolou vyloučili"); README Data ("Pokles tedy **není artefakt** odhadu. Je to
   skutečné sdílení …"); R-0380 ("so it is real sharing at W ≤ 18, not an estimation artefact"); RESEARCH_LOG ("an
   exploratory check shows it is not an estimation artefact"). `t47_confound.py` shows only that the drop persists for
   heads whose $\delta_{st}^{obs}$ does not change over the last three admissible shifts. That does not prove
   $\delta_{st}^{obs}=\delta_{st}$, because the optimal shift is bounded only by $2^{\delta_{st}+O(\log)}$ (R-0358). The
   heads in that subset are also smaller. This is the mirror image of T0041 red-team item 1, where the opposite
   explanation was asserted without support. The `OBSERVATION` label is right; the wording is not.
   *Fix:* "the drop persists for heads whose $\delta_{st}^{obs}$ is stable over the last three admissible shifts (top band
   −2.807), so a crude $\delta_{st}^{obs}$ is an unlikely explanation (`OBSERVATION`)".

3. **"Depends only on (Q)" overstates what is missing for the power count.** README, "Překážka a doporučení": "Podmíněný
   lineární práh pro (L1\*), a s ním mocninný počet nestabilních čísel (H-0013), závisí jen na (Q)". The threshold also
   needs (ii) $F(a,b)\ge C_*(a)+\Delta(a)+3$. The count $X^c$ also needs a polynomial share of family members with bounded
   $\Delta(a)\le\mu(a)+\gamma(a)-2$, which T0041 Verdict 5 lists as open. T0041 red-team item 10 flagged exactly this
   ("chybí jen (RA) a (RP)"), and it was fixed there. The same applies, more mildly, to the sentence after Tvrzení 3: "Pro
   prvočíselné hlavy z rodiny je to celý zbývající obsah podmíněného lineárního prahu". It is true only given (ii).
   *Fix:* "… závisí, vedle (ii) a (pro počet) polynomiálního podílu členů s omezeným $\Delta$, už jen na (Q)"; and "given
   (ii)" in the Tvrzení 3 sentence.

4. **The sanity check of Věta 1 is described as much larger than it is.** README Data ("Na 950 náhodných číslech … a
   2850 náhodných cestách"), README "Co ověřeno" ("Věta 1 na 2850 cestách"), R-0378 status ("sanity check on 2850
   random tight paths"). `check_path.py` samples with replacement, and it stops at its $10^6$-tries cap. The 950 draws are
   **234 distinct $(H,K,c)$, 147 distinct numbers, and 54 of the triples have $H=1$**, which are trivial F ends
   (`check_path_distinct.txt`, an instrumented copy). The 2850 paths are three random walks per draw, so many repeat.
   The script's docstring says it checks (d) with $\delta_{st}^{obs}$; the code does not do that. It never checks (e).
   It ends at P⁻ only when a node has no inheriting option. (That is also why `check_path.py … 3000`, as in the
   reproduction block, gives the same output as the default 4000.)
   *Fix:* report the distinct counts, or cite the red-team exhaustive check instead (`vt1_dfs.py`: every root with
   $2\le H\le1500$, $c\le81$, $W_c\ge2\delta+6$ (219 roots), **all** tight paths, (a)–(c) and (e), 0 violations; stress
   run outside the hypothesis with 83 146 roots, 0 violations). Correct the docstring of `check_path.py`. In R-0378 replace
   "2850 random tight paths".

5. **F1 and F3 are the same boundary event, but they are reported asymmetrically.** README Data: "F1 svědčí pro (RA) s
   $\kappa=3$ … F3 ho pro (RP) *nepotvrzuje*, je to hrana". Exact values (`t47_exact.txt`): F1 minimum
   $D=-3+7.0\cdot10^{-10}$, F3 minimum $E=-3-4.9\cdot10^{-9}$. In both cases the integer part is exactly −3
   ($C(Y)-3K-L_{\min}(H)-2=-3$ and $C(u)+C(Z/u)-3\beta-L_{\min}(H)-2=-3$). The verdicts differ only by the sign of
   $-3\log_3(1\mp\cdot)$, i.e. by whether the tail is subtracted or added. Under the registered rule the verdicts are
   formally correct, but they carry the same information.
   *Fix:* in README Data, R-0380 and RQ-17 say "F1 and F3 both sit exactly on the threshold (integer part −3; F1 passes by
   $7\cdot10^{-10}$, F3 fails by $5\cdot10^{-9}$)". RQ-17 currently says "F1 passes, F2/F3 fail at small W" and omits F2′.

### Minor

6. **Důsledek 2, proof: "Dále $\theta(W_m)\le\theta(W_c)$" is unjustified.** $W$ can grow in product steps (README's own
   $\rho_{i+1}=u\rho_i$; e.g. $c=4\mapsto c/4=1$ shortens $c$ by a digit). The conclusion survives. $f(W)=\log_2W-\theta(W)$
   is increasing for $W\ge37.1$, and the regime forces $W_c\ge30$ (with $\mathrm{len}_3H=\mathrm{len}_3c=1$). On
   $[30,37.1]$ the dip of $f$ is 0.007. So $f(W_m)\ge f(W_c)-0.65$ in all cases.
   *Fix:* replace the sentence with this argument.

7. **Věta 1, proof: three small slips; conclusions unaffected.**
   - (a) "$\log_3\rho_i-1<W_i\le\log_3\rho_i$" has the strictness reversed. Correct: $\log_3\rho_i-1\le W_i<\log_3\rho_i$
     (equality on the left when $c_i$ is a power of 3).
   - (b) "$x/y<0{,}025$, proto $3\log_3(1+x/y)<0{,}067$" is false as written ($3\log_3 1.025=0.0674$). It is true with
     the bound actually derived, $x/y\le6/243$ ($0.0666$).
   - (c) "$Z_i\ge\frac23 3^{W_i}>2$" needs $W_i\ge2$ (available from the induction, $W_i\ge D/3+5$).
   - Also, (e) holds with $-1$ instead of $-2$ (phase 1, finding 5).

8. **"(RA) follows from (RP⁻)" is unqualified in four places.** README Verdict 3, RQ-17, RESEARCH_LOG and the paper
   ("Hence (RA) follows from its product version"). Důsledek 2 gives it only in the narrower regime
   $W_c\ge5(\mathrm{len}_3H+\mathrm{len}_3c)+2\log_2W_c+10$ and with $\kappa'=\max(\kappa+1,5)$. The README text after
   Důsledek 2 and R-0379 (a) say so correctly.
   *Fix:* add "(in a narrower regime, $\kappa\to\max(\kappa+1,5)$)" in those four places.

9. **F2′: the excluded band should be mentioned.** The `[3,4)` band has 28 regime triples, min −1.585 $<m_0-1=-1.459$. The
   registered ≥ 50 rule excludes it, and `[4,∞)` is empty. "Platí (jen dvě obsazená pásma)" is accurate but should say
   that the next band, too small to count, would fail.

10. **Bounded-r section, two imprecisions** (it is analysis, correctly labelled as such).
    - (a) "Důsledek 5 z T0041 dává (L1\*) pro $k\ge…$": Důsledek 5 gives $C(N)\ge3k+F(a,b)$. (L1\*) needs (ii) in
      addition.
    - (b) "(Q) platí z Věty W automaticky s $T=2^{\delta(a)+O(\log\delta(a))}$" holds for prime $a$. For composite $a$,
      (Q) involves $\delta_{st}(H)$ of divisors $H\mid a$, which can far exceed $\delta(a)$. Example:
      $3^{3m}+1=(3^m+1)(3^{2m}-3^m+1)$ has $\delta\le1$, but the second factor has digit sum $2m+1$. So $T$ must be
      $2^{\max_{H\mid a}\delta_{st}(H)+t_0+O(\log)}$.

11. **`explore.txt`, "To odpovídá Větě 1":** all five cases are outside Věta 1's hypothesis ($W_c=4$–$12$ against
    $2D+6\approx13$–$18$). Say "the paths have the shape Věta 1 describes, although its hypothesis is not met". Context
    (phase 1, finding 10): all these bridges are of the type $Y=2Y'$ with an all-ones block ($u=2,4,8,\dots$).

12. **Reproduction block.** It has no commit hash for the scripts (CLAUDE.md §6): add 4b6b5ac. The argument `3000` for
    `check_path.py` differs from the default but gives identical output (see finding 4). All four commands reproduce the
    committed outputs exactly, and the table matches the SHA-256 recorded in EXP-0011.

13. **"Lean" attached to the absorption claims.** Paper: "absorbing under tight sums, and products by divisors of the head
    inherit it (Lean `TwoBlock.lean`)". Lean checks only the algebraic step identities (`sum_neg` is one `omega`). The
    absorption (the block length survives, the bound on $x$, (a)–(e)) is the paper proof. The README "Co ověřeno" section
    is precise about this; the paper sentence and README Verdict 1 ("součtem nikdy neztratí", without the hypothesis
    $W_c\ge2D+6$) should be too.

14. **`research/failed-approaches.md` states two heuristics as facts:** "Path theorems work only for blocks of zeros and
    twos" and "the naive comparison gives a threshold polynomial in a". The README labels both "nic z tohoto oddílu není
    tvrzení". Add "(analysis, not proven)".

15. **Small items.**
    - Věta 6′: "$0{,}1\ell+T-7{,}8$" should be "$0{,}09\ell+T-7{,}9$" (immaterial, $T\ge2^{21}$).
    - R-0378: the P⁻ description lacks "$2\le x\le y$".
    - PREREG calls the test heads "the heads of the block family of `l1star_count_sub`". That family (`blk 2 3 n` scaled
      by $G$) contains gap-1 configurations for $G=1$, e.g. `es = [4,5]`; for $G\ge2$ it is a subset of the test set.
    - The Lean docstring's "up to the borrow at position α" is unnecessary: with $1\le c\le3^\alpha$ the digits on
      $[\alpha,\alpha+W)$ are exactly 2.
    - Abandoning the route is a strategic decision for the human lead (CLAUDE.md §2). The README and log correctly phrase
      it as a recommendation.

### Checked and found in order

- **Lean.** `lake build` passes (43 jobs). `CheckAxioms`: 0 `sorryAx`; the new theorems use ⊆ {propext, Classical.choice,
  Quot.sound}. No `sorry`, `native_decide`, `axiom`, `admit`, `unsafe`, `implemented_by` or `extern`. The statements are
  faithful to Lemma 2⁻ and the step claims, and the hypotheses are satisfiable (`Nonvacuous.lean`). The README's Lean
  claims are accurate.
- **Labels.** Věta 1 `PROVEN` with steps `FORMALLY VERIFIED`; Lemma 2⁻ `FORMALLY VERIFIED`; Důsledek 2, Věta 6′ and
  Tvrzení 3 `PROVEN` as conditional implications; bounded r "analysis"; T47 counts `COMPUTATIONALLY VERIFIED` (one
  implementation); sharing `OBSERVATION`. All consistent with CLAUDE.md §4. Nothing is labelled as formalized that is
  not.
- **Proofs.** The README proofs of Věta 1 (potential $\rho_i=3^{K_i}/c_i$, $1+x\le3^{2C(x)/3}$, $(2/3)/0.93<0.717$),
  Lemma 2⁻, Důsledek 2 (case split at $\delta_{st}(H)+\log_2W_c$, Horner bound $\delta\le s$), Věta 6′ (uses
  $\delta(a)\le s(a)\le2\ell+2$, which closes the gap I flagged as "to check" in phase 1, finding 7) and Tvrzení 3 (a),
  (c) are correct apart from findings 6 and 7.
- **T47.** PREREG (0375fc8) precedes the script (4b6b5ac) and is unchanged. The script matches it. The verdicts are read
  correctly from `t47.txt`. The deviation-free handling of the "violation ≠ refutation" rule fixes the T0041 logic error.
- **Novelty.** No novelty claim relative to the literature; "we found no other method" and "we consider the route closed
  until …" are hedged.
- **Outcome C and abandonment.** Honest. The positive results are real but modest reductions: sum bridges are
  eliminated, and the hypothesis drops from $\log_2W$ growth to a constant margin. The obstacle is stated precisely, and
  the condition for reopening is concrete. Calling it the "third hit" (T0037 §4, T0041, T0047) is fair.
- **pytest.** 222 passed (the log's claim confirmed).

## What I ran (both phases)

| What | Command | Result | CPU |
|------|---------|--------|-----|
| Lean build | `lake build` (in `lean/`) | success, 43 jobs | ~1 s |
| Axioms | `lake env lean scripts/CheckAxioms.lean` | 0 sorryAx, standard axioms | 2 s |
| Re-elaborate | `lake env lean IntegerComplexity/Atlas2/TwoBlock.lean` | no errors | 1 s |
| Non-vacuity | `lake env lean ../research/atlas2/T0047-sparse-RA/red-team/Nonvacuous.lean` | no errors | 1 s |
| T47 rerun | `python3 ../t47.py <cost.bin>` → `t47_rerun.txt` | identical | 3 s |
| T47 exact | `python3 t47_exact.py <cost.bin>` → `t47_exact.txt` | F1 −3+7e−10, F3 −3−4.9e−9, 0 triples skipped | 3 s |
| confound rerun | `python3 ../t47_confound.py <cost.bin>` → `t47_confound_rerun.txt` | identical | 2 s |
| explore rerun | `python3 ../explore.py <cost.bin> 16140827 5 1 … 281 10 1` → `explore_rerun.txt` | identical | 3 s |
| check_path rerun | `python3 ../check_path.py <cost.bin> 3000` → `check_path_rerun3000.txt` | identical to committed | 5 s |
| check_path coverage | `python3 check_path_distinct.py <cost.bin>` → `check_path_distinct.txt` | 234 distinct triples, 147 numbers | 5 s |
| Věta 1, all paths | `python3 vt1_dfs.py <cost.bin> 1500 81 2000 2 6` → `vt1_dfs.txt` | 219 roots, 0 violations | 4 s |
| Věta 1, stress | `python3 vt1_dfs.py <cost.bin> 300 60 0 1 2` → `vt1_dfs_stress.txt` | 83 146 roots, 0 violations | 52 s |
| prime sentence | `python3 prime_scan.py <cost.bin>` → `prime_scan.txt` | 3 164 / 2 633 counterexamples without regime; 0 in side regime | 2 s |
| tests | `python3 -m pytest -q -p no:cacheprovider` (repo root) | 222 passed | 20 s |
| table checksum | `sha256sum cost.bin` | matches EXP-0011 (`3e0f0db5…`) | 4 s |

`<cost.bin>` is the EXP-0011 table, read only via `numpy.memmap` (the checksum streamed it once). Machine: 4 threads
Intel Xeon 2.1 GHz, 15 GB RAM, Python 3.13, numpy 2.5, Lean 4.35.0 (local toolchain). Total CPU for both phases is
about 4–5 min, including development runs. Nothing was written outside this folder; no commits, no pushes, nothing posted.
While this review ran, the branch moved on to 265c8b1 (T0048, someone else's work). `git diff 4b6b5ac 265c8b1` shows no
change to the T0047 files, `TwoBlock.lean`, or the RESULTS / RQ / paper / failed-approaches text reviewed here.
