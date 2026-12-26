# T0048 red team — phase 2 (after reading the T0048 README)

Reviewer: independent-context AI red team (same model family as the author; fresh context).
Date: 2026-12-25. Reviewed: `research/atlas2/T0048-K-upper/README.md` at commit `265c8b1` (the file is unchanged
in the working tree; while this review ran, the author committed `81b4faf` (T0047 red-team integration) and made
uncommitted edits to `IntegerComplexity.lean`, `scripts/CheckAxioms.lean`, `TwoBlock.lean`, RESULTS and others).
Phase 1 (`phase1.md`) was written before the README was opened. Line numbers below refer to the README.

## Verdict: **correct with fixes**

The mathematics holds: Lemma 1 (a)–(d), Věta 1, Věta 2 (including the exclusion of case (F) through Lemma 1 (c)),
the "Zpřesnění", Důsledek 3 (a) and (c), and the qualitative Důsledek 4. All agree with my independent derivation in
phase 1, and every constant checks out (table below). Two things must change before integration:
1. The headline "polynomial equivalence" of `K_max` and `W_neg` is not proven. Both (a) and (b) of Důsledek 3 bound
   `K_max` from above by `W_neg`, and nothing bounds `W_neg` by `K_max`.
2. The proof of Důsledek 3 (b) contains a false step, so (b) and the explicit formula in Důsledek 4 are unproven in
   a range of `d`.

The verdict section is honest about the main point: the bound `K ≤ 2^(δ_st+O(log))` and `n^0.35` are R-0358, and
Věta 1 only improves the polynomial factor by ≈ 9.3 D. The novelty hedge (line 222) is in place.

## Findings

### MAJOR

**1. "Polynomial equivalence" is one-directional (lines 25–29, 42, 52–53, 143–146, 222).**
Důsledek 3 (b), rearranged, reads `K_max(d) ≤ (d/e)(W_neg(d) + 1.06d + 2.64)`. That is (a) with a better constant,
not its converse. No statement of the form `W_neg(d) ≤ f(K_max(d), d)` is proven, and I see no easy one: a cheap
`Z = H3^K' − c` does not obviously give an `n` with large `K`. What *is* proven: large `K` forces long blocks with
negative sharing, and an upper bound on `W_neg` gives an upper bound on `K_max`.
Statements to fix:
- line 25 heading "polynomiální ekvivalence";
- line 29 "až na polynomiální faktory táž jako otázka";
- line 42 "je to přesně otázka součinových mostů";
- lines 52–53 "umí odhadnout K, a naopak … jsou tak jedna";
- line 143 "se liší nejvýš polynomiálním faktorem";
- line 144 "je ekvivalentní ukázat" (only "⇐" is proven: `W_neg ≤ 2^(cd)` ⇒ base `≤ 2^c`);
- line 146 "a naopak by k ní byla potřeba" (both halves are the same implication);
- line 128 heading "ekvivalence";
- line 222 "ekvivalenci `K_max ≍_poly W_neg`".

*Fix:* rename Důsledek 3 to "large K forces negative sharing" / "`K_max` is bounded by `W_neg`". State
`K_max(d) ≤ (d/e)(W_neg(d) + O(d))`, and list the converse (does a long negative-sharing block force large `K`?) as
an open question.

**2. Důsledek 3 (b): false step "pravá strana (b) je záporná" (line 139); knock-on effect at line 153.**
If the largest valuation satisfies `v_i < 2.34 d + 8`, then `eK/d ≤ v_i < 2.34d + 8`. So the right side of (b) is
`< 1.28 d + 5.36`, which is positive, not negative. In that case (b) would need `W_neg(d) ≥ 1.28d + 5.36`, and that
is not proven. So (b) is proven only when `K_max(d) ≥ (d/e)(2.34d + 8)`.
Consequence for Důsledek 4 (line 153), the formula `W_neg(6t+2) ≥ e(4t³+2t²)/(6t+2) − 1.06(6t+2) − 2.64`:
- `t ≥ 198` (`d ≥ 1190`): proven, because `4t³+2t² ≥ (d/e)(2.34d+8)`;
- `t ≤ 89`: vacuous (the right side is negative);
- `90 ≤ t ≤ 197`: unproven.

The asymptotic `W_neg(d) ≳ d²/504` (= `e/54`) is unaffected.
*Fix:* add the hypothesis `K_max(d) ≥ (d/e)(2.34d+8)` to (b). Alternatively, merge (a) and (b) into
`K_max(d) ≤ (d/e)·max(W_neg(d) + 1.06d + 2.64, 2.34d + 8)`, which supersedes both. Add "pro `t ≥ 198`" at line 153.
(Phase 1, F5, found the same gap before I read the README.)

### medium

**3. The H-0014 statements hold only along a sequence (lines 40, 154).**
R-0366 (and H-0014: infinitely many primes `a_m`, gaps unknown) gives `K > 3·2^((δ_st−5.15)/2)` only along a
sequence `δ_st → ∞`. So `K_max(D) ≥ 2^(D/2−O(1))` and `W_neg(d) ≥ 2^(d/2−O(log d))` hold for infinitely many `D`
(resp. `d`), not for all large ones. Table row 177 states it correctly. "Báze aspoň √2" (line 181) is fine if the
base is defined as a limsup; say so.

**4. Evidence labels and dependencies are inconsistent.**
- Line 215 lists Důsledek 3 (a), (b) as plain `PROVEN` (paper). Their headings (lines 25, 128) say `PROVEN` relative
  to `LITERATURE`. Since they use `t ≤ d/e` (AZ2012 Thm 1.6), the heading is right; fix line 215.
- Line 218 says Důsledek 4 rests on LITERATURE "přes Větu W". It does not use Věta W. Its only literature input is
  AZ2012 Thm 1.6 (through `t ≤ D'/e`); the rest is Věta 2 and `not_quadratic_large`. Věta W enters only Věta 1, the
  Zpřesnění and Důsledek 3 (c).
- Line 31: "`PROVEN` vůči `LITERATURE` a `FORMALLY VERIFIED` R-0377" reads as if Důsledek 4 were formally verified.
  Use the wording of line 150 ("opírá se o `FORMALLY VERIFIED` R-0377").
- Věta 2 is `PROVEN` relative to T0047 Věta 1 (paper proof; only its steps are in Lean). Say so in its label
  (lines 22 and 102). The T0047 red team is now integrated (`81b4faf`); its two numerical slips, which I had
  also found (phase 1, F11), are fixed there and do not affect T0048.

**5. Lean at the reviewed commit is outside the build, and the axioms are not recorded (lines 34–36, 199–205, 212).**
At `265c8b1`, `Leader.lean` was not imported by `IntegerComplexity.lean`, so `lake build` did not check it, and
`CheckAxioms.lean` had no lines for it. The second reproduction command therefore printed nothing. During the
review the working tree gained (uncommitted) the import and two `#print axioms` lines. With them, `CheckAxioms`
prints `[propext, Classical.choice, Quot.sound]` for `min_split` and `leader_no_three`; my own scratch copy gives
the same. *Fix:* commit those changes, and write the axiom output into the README (CLAUDE.md §4 asks for recorded
axioms under `FORMALLY VERIFIED`). The Lean statements themselves are faithful and contain no forbidden constructs
(phase 1 (a)).

### minor

**6. Důsledek 4 proof, line 158:** "N není mocnina 3, protože pak by bylo K=0" is false for `N = 1` (`K(1) = 1`),
and Lemma 1 needs `N ≠ 1`. Justify it with `K(N) > 100D'² ≥ 100 > 1` (`Y ≥ 1`), or with `N ≥ X ≥ 2`.

**7. Lemma 1 (a) proof, line 66:** `Σ_{j≠i} C(w_j) ≥ C(m/3)` needs `t ≥ 2`. For `t = 1` the sum is empty (0) while
`C(1) = 1`. `t ≥ 2` follows from `n ≠ 1`. This is the only place where `n ≠ 1` is used; say so.

**8. A missing corollary of Lemma 1 (c).** T0013 Tvrzení 1 says that a terminal `3^v u`, `v ≥ 1`, `≠ 3`, has
`L_v(u) < L_{v−1}(u)`. Together with (c) this gives `K(u_i) = v_i`. So every terminal factor of a leader is the
**leader** of its 3-free part (line 62 says only "minimizér"), and `K(n) ≤ Σ_i K(u_i)` with
`Σ_i δ_st(u_i) = δ_st(n)`. The red-team table exploration agrees (`lemma1_check_2e7_K2.txt`): 243 813 factors with
`v ≥ 1`, no exception apart from two cases outside the table, which are proven to be artefacts.

**9. Inconsistent upper bound in the verdict (line 39).** Line 39 has `2^D P(D)(1+o(1))`, while the README proves
`0.525·2^D P(D)(1+o(1))` (Zpřesnění, table row 175). Align them.

**10. Unlabelled assertions.**
- Line 147, "Dolní meze pro W_neg přímo nejdou ukázat bez dolní meze pro δ_st(H)", is an opinion; mark it as such.
- Line 193, "mez v ≤ len3x + s(y)/2 je dosažena pro y = u3^v − x", holds only up to `s(u−1)/2` and the digits of
  `x−1` (`s(y) = s(u−1) + 2(v − len3(x−1)) + …`); say "up to `O(len3 x + s(u))`".

**11. Heuristic labelled `OBSERVATION` (lines 184, 219).** The `m − 1 = 2^j` argument is a heuristic, not a pattern
in data. Drop the `OBSERVATION` label and keep "heuristika, ne tvrzení".
Optional addition: under the same heuristic (`a_m` prime with probability ≍ `1/m`, independent of `popcount(m−1)`),
typical `m` have `E(m−1) ≈ 1.5 log₂ m`, so the family would heuristically give base `2^(2/3) ≈ 1.59`.
`popcount ≤ p·log₂ m` gives a divergent sum `Σ 1/m` exactly for `p ≥ 1/2`. Under H-0014 alone only √2 is guaranteed.

**12. "Nové" (line 21) versus "Novost netvrdíme" (line 222).** Write "Nové v repozitáři" so it matches the hedge.

**13. Relation to T0041/T0047 (lines 166–169).**
- "(Q⁻) z T0047 by selhalo pro každé t ≥ −0,93" applies only to heads `a` divisible by such an `H` (and `T ≤ W`);
  add "pro `a = H` a jeho násobky".
- "Dokázané je to nepodmíněně" means "without H-0014"; it is still relative to AZ2012. Say so.
- Line 33 is correct as written ("bez podmínky na délku hlavy").

**14. Důsledek 3 (a) proof, line 136:** the dichotomy should be at `2.34 d_i + 8`, because Věta 2 uses `d_i`. The
conclusion is unchanged, since `d_i ≤ d`.

### Confirmed (no change needed)

- Lemma 1 (c): the direct `t`-factor proof through `star_mul` subadditivity (line 72) is correct and cleaner than the
  induction mentioned there. Novelty for (c) is hedged (line 77).
- Věta 1: constants verified. `len3 x ≤ d/3 + 1.6309` (≤ 1.64). `2^e = 1.0771` (≤ 1.08), and `1.08·9.328 = 10.07`
  (≤ 10.1). `1.64·9.328 + 1/3 = 15.63` (≤ 15.7). The convexity bound holds on the subset `v_i ≥ 1`. The valuation
  step agrees with Lean `borrow` (`x + y = 3^v u` ⇒ `2v ≤ s(y) + s(x−1)`).
- Věta 2:
  - the hypotheses of T0047 Věta 1 hold (`W_c ≥ 2.0067d + 6.36 > 2δ(y) + 6`, `x < 3^v`, `c = x ≥ 1`);
  - (F) is excluded correctly;
  - (ii) `1/3 + 0.7168 = 1.0501` (≤ 1.06), `1.631 + 1` (≤ 2.64);
  - (iii) holds, and its integer form is a valid one-way implication;
  - (iv) holds.
- Zpřesnění: `2^(−0.93) = 0.52486` (≤ 0.525); `77.1 ≥ 2.34 + 8·9.328 = 76.96`. The `max(…)` form gives the sum used.
- Důsledek 3 (a), (c) are correct, and `sup ∅ = 0` is stated, as needed.
- Důsledek 4 (qualitative) is correct. `D'` being only an upper bound for `δ_st(N)` is harmless, because `t ≤ δ_st/e ≤ D'/e`
  and `d_i ≤ D'` are used only monotonically. `10.72D' − 1.06D' − 2.64 ≥ M` for large `Y`.
- Comparison table: honest. Rows and labels match R-0344, R-0358, R-0366, R-0377, except findings 3 and 9.
- Reproduction: the first line (`lake env lean …Leader.lean`) works; "no computations needed" is right, because
  Věta 2's regime is out of the table's reach.

## Constants

| constant | where | value recomputed | status |
|---|---|---|---|
| 1.64 | len3 bound | 1.6309 | OK |
| 0.93, 0.025 | Věta 2 proof | `x/y ≤ 4·3^(−2d−8)`; `1 − 3log3(1.025) = 0.9326` | OK |
| 1.06, 2.64 | Věta 2 (ii) | 1.0501, 2.631 | OK |
| 2.34, 8 | Věta 2 threshold | `7/3`, 7.631 | OK |
| 10.1 | Věta 1 | `1.08/e = 10.07` (`2^e/e = 10.047`) | OK |
| 15.7 | Věta 1 | 15.63 | OK |
| 0.525 | Zpřesnění | 0.52486 | OK |
| 77.1 | Zpřesnění | 76.96 | OK |
| 1/504 | Důsledek 4 | `e/54 = 1/503.68` | OK (asymptotic) |
| 198 | (new) | first `t` with `4t³+2t² ≥ ((6t+2)/e)(2.34(6t+2)+8)` | needed for line 153 |

## What I ran

| # | Command (from the repository root; `lean` commands with the local Lean 4.35.0 toolchain on `PATH`) | Result | Time |
|---|---|---|---|
| 1 | `cd lean && lake env lean IntegerComplexity/Atlas2/Leader.lean` | no output, exit 0 | 2.7 s |
| 2 | `cd lean && lake env lean ../research/atlas2/T0048-K-upper/red-team/LeaderAxioms.lean` (copy of `Leader.lean` + `#print axioms`) | both theorems: `[propext, Classical.choice, Quot.sound]` | 0.4 s |
| 3 | grep for `sorry, native_decide, axiom, admit, unsafe, implemented_by, extern, opaque, ofReduceBool, skipKernelTC` over `Leader.lean` and its import chain | no hit | — |
| 4 | `cd lean && lake env lean scripts/CheckAxioms.lean` (working tree with the author's uncommitted import) | `min_split`, `leader_no_three`: `[propext, Classical.choice, Quot.sound]` | 0.3 s |
| 5 | `python3 -I research/atlas2/T0048-K-upper/red-team/lemma1_check.py <cost.bin> 1000000 1` → `lemma1_check_1e6_K1.txt` | 38 221 leaders, 65 909 terminal factors, 0 failures | 1.6 s |
| 6 | `python3 -I research/atlas2/T0048-K-upper/red-team/lemma1_check.py <cost.bin> 20000000 2` → `lemma1_check_2e7_K2.txt` | 243 222 leaders, 395 296 factors; 2 flagged cases, both proven artefacts (true minimizer outside the table) | 15 s |
| 7 | short `python3 -c` computations of all constants and of the thresholds `t = 198`, `t = 90`, `d = 1183` | see tables | < 1 s |

No `lake build` was run (to avoid interfering with the parallel red team). The table was read only through
`numpy.memmap`. Total CPU well under 1 minute; RAM < 1 GB. Nothing was committed, pushed or posted.

## Files

- `phase1.md`: phase-1 report (written before the README was opened).
- `phase2.md`: this file.
- `LeaderAxioms.lean`: copy of `Leader.lean` with `#print axioms` lines (scratch; not part of the build).
- `lemma1_check.py`: exploratory table check of Lemma 1 (exact integers; status `OBSERVATION`).
- `lemma1_check_1e6_K1.txt`, `lemma1_check_2e7_K2.txt`: its outputs.
