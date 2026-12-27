# Failed and abandoned approaches

Kept so nobody repeats them blindly. Newest at the bottom. Each entry gives the date, the approach,
what happened, why we think it failed, and what might still be worth trying.

## 2026-11-25: narrow peel searches stall at 127–129 (EXP-0001)

- **Approach:** n = d·m + r with small d (≤ 12…400) and small r (≤ 1…8), with an exact table to 4·10⁸.
- **Outcome:** best 127 (d ≤ 100, r ≤ 1). Wider r with small d was *worse* (129 with r ≤ 6, d ≤ 12),
  because the memo budget goes into useless branches.
- **Why:** this family only explores "multiply by small factor, add small r" chains, and the
  board's 127 lives in the same family.
- **Still worth trying (bounded):** use all divisors of n − r (factorize), allow two-term sums
  a·b + c·d with medium-size parts, and raise T to 4·10⁹.

## 2026-11-25: environment notes (not mathematical)

- `release.lean-lang.org` and `oeis.org` are blocked by the cloud sandbox's network policy.
  Lean was installed from the GitHub release zip instead, and the OEIS b-files are unavailable there.

## 2026-11-25: EXP-0004 audit (Claude Code and subagents)

- **Cheap upper-bound heuristic for 2^61 − 1 (adversarial reviewer):** a memoized peel search n = d·m + r with its own
  parameters (C = 2, D = 50 and C = 6, D = 300) found 129 ones at best, nothing ≤ 127. Weak evidence only.
- **Lean, data as list literals:** lists of more than about 1,000 items need `set_option maxRecDepth`. Without it, the `def`
  silently becomes noncomputable, and `native_decide` then fails. Plain `Nat.pow` for a^(p−1) mod p is far too slow in the
  kernel; use a binary `powMod` by structural recursion on fuel.
- **Lean, small table computed in the kernel:** not worth it. A table up to 10⁴ saves only ≈ 1% of the claims of a
  table-free certificate (2.87M vs 2.908M).
- **Float-factor exploit, first tries:** semiprimes within ±1…±3 of 2·3^33 did not exist in a small prime range. The working
  construction needed m = 2^a·3^k with a larger float spacing (see `tools/float_factor_attack.py`).
- **Novelty search for formalizations (EXP-0004 literature review):** it searched Mathlib, Sequencelib, formal-conjectures
  and the web, but **missed** a public GitHub Lean repository (BrettKnox/open-problems-lab, 2026-08-20) that formalizes
  integer complexity. An external audit found it. Rule from now on: a formalization novelty search includes a GitHub code
  search for the notion's name and its Lean identifiers, and a check of the "formal conjectures" style monorepos.
- **Novelty search, second miss (EXP-0004 follow-up):** the corrected §6 named Knox's 2026 repository as "the" prior
  formalization. An independent re-search found google-deepmind/formal-conjectures (`Mathoverflow/75792.lean`, 2025-06-30),
  which the first specialist had claimed to check, and facebookresearch/atlas-lean (2026). Rule tightened: search large Lean
  corpora by **file content** (GitHub code search `"integer complexity" language:Lean`, and the defining identifiers), record
  queries and hit counts, and have a second, independent agent repeat the search before any "not found" is written.
- **Checker v2 tests, first version (EXP-0005):** 72 tests and 14 mutants looked complete, but an independent reviewer found
  three unsound one-line mutants that survived (unverified claim factors, LB + 2, small q without trial division) and two
  short DoS inputs. Lesson: mutation lists written by the author of the code miss the author's blind spots; get an
  independent reviewer to propose mutants.
- **Lean, kernel-only full certificate as one declaration:** k = 30 (6,542 records) already used 11.8 GB and was killed.
  A kernel-only proof needs the run split into checkpointed declarations.

## 2026-12-23: density of unstable numbers via known lower-bound methods (loop T0002)

- **Fixed-level defect certificates** (low-defect classification, the affine recurrence of Theorem E, Altman A45 Thm 9) decide
  stability or instability only for n with δ_st(n) < s, i.e. for O_s((log X)^{⌊s⌋+1}) numbers up to X (proof:
  `research/atlas2/T0002-lower-density/README.md`, Lemma A–B). No positive lower density and no upper density < 1 can come
  from them. Do not retry without a lower-bound method for numbers of unbounded defect.
- **Counting (log X)^r unstable numbers from multi-parameter families** x∏(3^{k_i}+1): Altman–Arias de Reyna v6 Prop. 4.3
  bounds the exceptional set only by its order type; no counting follows (their stronger version is announced in [9]).
- **Countable unions of affine families** a3^k + b: thresholds polynomial in (ab)^c with c ≈ 18–20 (width condition (9) of the
  PR #30 manuscript), so only pairs with ab ≤ (log X)^{1/c} contribute up to X. Already listed as a dead end in loop STATE.md;
  confirmed quantitatively.


## 2026-12-25: relative additivity for sparse heads, third attempt (loop T0047)

- **Goal:** prove (RA)/(RP) of T0041 for sparse block-family heads, to get the linear threshold for (L1*) and a power count
  #U(X) ≥ X^c (H-0013, R-0370). Third attempt at the same obstacle: T0037 §4 (additivity across blocks; (BA) false),
  T0041 ((RA)/(RP) isolated, Věta 6), T0047.
- **What T0047 achieved:** a path theorem for blocks of twos (R-0378: no bottom, no sum bridge) reduces everything to product
  bridges; Věta 6 needs only (Q) (R-0379): a product bridge over a long block, i.e. the number (sparse head·3^K ± E)/u, must
  cost more than δ_st(H) + Δ(a) + 2. For prime a this is an integer statement about factorizations of a·3^β ± E.
- **Why it stops (analysis, not theorems):** the only lower bound for the bridge we have (Věta W, via digit sums) is
  dominated by the long periodic block of h₀/u, not by the head, so it gives log₂W − O(log log W) with no relation to
  δ_st(H) — the exponential threshold of T0041 Důsledek 5 again. Our path theorems are proven only for blocks of zeros and
  twos; for periodic blocks ("rational-block paths") our naive comparison gave a threshold polynomial in a, i.e. worse (we
  did not prove that every such comparison must lose). For sparse heads not even δ_st(H) is known beyond
  log₂s(H) − ψ ≤ δ_st(H) ≤ s(H). Bounded r reproduces the known exp(c(log log X)²) (R-0351).
- **Data:** pre-registered T47 (R-0380) shows sharing at small W (F2 fails; an estimation artefact is unlikely but not excluded); the regime of
  Věta 6′ (W ≥ 2^21) is beyond the table.
- **Do not retry** without a new lower-bound principle for numbers with a periodic block relative to their head.

## 2026-12-27 · Atlas III B · RQ-10

* Replacing the exponential separation constant by the sharper one from W
  still gives only O(ln ln X) free digits. The check of the PR #33 argument
  is in [BASELINE](atlas3-density/BASELINE.md). It does not supply a power.
* The direct restoration order in [COUNT](atlas3-density/COUNT.md) loses
  a factor depending on r for each vertex and each multiplier location.
  The cancellation in [ENDPOINT](atlas3-density/ENDPOINT.md) improves the
  range to the square-root scale. Its final exception estimate contains
  (2r²/W)^d times an exponential in d. It cannot certify tightness at
  linear r. At that scale the assumed growing gaps also preclude the masks.
  Fixed gaps alone do not repair the counting loss.
* At arbitrary shifts incomparable large sums can lie in distinct branches.
  The one-path formula fails as a general description. Encoding one unrestricted
  exponent per branch in [ALL-SHIFTS](atlas3-density/ALL-SHIFTS.md) loses
  r ln r in the logarithm. [Grouping](atlas3-density/GROUPS.md) removes this
  loss, but the forest and the list of coefficient choices still give r³/W.
* The raw and fine marginals can give different lower bounds, even at h = 1.
  In [EXP-0022](../experiments/EXP-0022-atlas3-density/) neither recovers the
  paired count. Extra observation times can improve the minimum but never the
  maximum under the ordered-matching assumptions of (19). A finite-horizon
  maximum cannot be used for eventual instability. New arithmetic restrictions
  or a uniform tail estimate are needed for that approach.
