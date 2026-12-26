# T0047 red team — phase 1 (written BEFORE reading `../README.md`)

Red team: independent-context AI check (same model family as the author). Repository state: branch `research/loop`,
commit 4b6b5ac. Before writing this file I had read only: `CLAUDE.md`, `../../T0041-bridges/README.md`,
`lean/IntegerComplexity/Atlas2/Bridge.lean`, `lean/IntegerComplexity/Atlas2/TwoBlock.lean`, `../PREREG.md`, the T0047
scripts (`t47.py`, `t47_confound.py`, `explore.py`, `check_path.py`) and their `.txt` outputs, the commit message of
4b6b5ac and its file list, a few Lean helper definitions (`borrow`, `fama`, `Asc`, `blk`), and RESULTS rows R-0351,
R-0356 and R-0358. I did NOT open the T0047 README, RESULTS rows R-0378..R-0380, the T0047 RESEARCH_LOG entry,
`papers/atlas2/main.md` or `research/failed-approaches.md`. (I did not need `T0037-A-and-B/README.md` and did not
open it.)

## Verdict of phase 1

**All mathematical claims in the list hold as stated, by my own reconstruction of the proofs. The Lean file is
faithful, builds and uses only standard axioms. T47 is implemented exactly as pre-registered and its committed output
reproduces bit-for-bit.** Findings below are about precision of wording, the strength of the numerical evidence, and two
boundary effects in T47; none of them breaks a theorem.

## Numbered findings

### Lean (task (a))

1. **Build and axioms OK.** `lake build` succeeds (43 jobs; only pre-existing linter warnings). `lake env lean
   scripts/CheckAxioms.lean`: 0 `sorryAx`; the five new theorems depend on `[propext]` (`prod_inherit_neg`),
   `[propext, Quot.sound]` (`sum_neg`, `pow_inherit_neg`) and `[propext, Classical.choice, Quot.sound]`
   (`prod_block_neg`, `prod_bridge_neg`). Re-elaborating `TwoBlock.lean` from source with `lake env lean` also passes.
   Grep for `sorry`, `native_decide`, `axiom`, `admit`, `unsafe`, `implemented_by`, `extern` in `TwoBlock.lean` and
   `Bridge.lean`: no hits (in the whole `lean/IntegerComplexity/` tree the only hit is a comment in `ShiftPrime.lean`
   saying "no `native_decide`").
2. **Faithfulness.** The Lean statements say exactly what Lemma 2⁻ says:
   - `prod_block_neg`: `0<c ≤ 3^α`, `0<u`, `3∤u`, `u*y + c = H*3^(α+W)`, `u∤H` ⇒ ∃e, `0<e<u`,
     `e + u*((y mod 3^(α+W)) / 3^α) = 3^W*(H mod u)`;
   - `prod_bridge_neg`: same plus `u ≤ 3^k` ⇒ `2W ≤ s u * s Y + 2k`;
   - `prod_inherit_neg`: `u∣H` ⇒ `u∣c` and `y + c/u = (H/u)*B` (B arbitrary, so it covers every `3^(α+W)`);
   - `pow_inherit_neg`: `0<c<3^K`, `3^r*y + c = H*3^K` ⇒ `r<K`, `3^r∣c`, `y + c/3^r = H*3^(K−r)`.
   No hypothesis `u ≤ 3^W` is needed (correct: the proof only uses `H mod u < u`). `c ≤ 3^α` (not `<`) is the right
   condition for the digits on `[α, α+W)` to be all 2; the docstring's "up to the borrow at position α" is unnecessary
   hedging (with `1 ≤ c ≤ 3^α` those digits are exactly 2).
3. **Non-vacuous.** `Nonvacuous.lean` (this folder) instantiates all five theorems on concrete numbers
   (`26 = 3^3 − 1 = 2·13` with `u = 2 ∤ H = 1`; `282 = 32·9 − 6 = 2·141`; `27 − 3 = 3·8`; a sum) using only `decide`;
   it checks with no errors.
4. **Scope of the formalization.** `sum_neg` is the identity `x+y+c = HB ⇒ y+(c+x) = HB` (one `omega`). The
   quantitative content of Věta 1 — the bound `x ≤ 2·3^(D/3)` on tight sums, (a)–(e), existence and termination of the
   path, the end classification — is **not** in Lean (there is no analogue of `path_or_bridge` for blocks of twos).
   Any label must say "the algebraic steps (shape preservation, Lemma 2⁻) are FORMALLY VERIFIED", not "Věta 1 is".
   (The commit message says "Věta 1 (PROVEN, steps FORMALLY VERIFIED …)", which is accurate; to be re-checked in the
   README and RESULTS in phase 2.)

### Mathematics (task (b))

5. **Věta 1 holds; constants hold with room.** My proof sketch (same skeleton as T0041 Věta 4):
   - *Shape.* Sum step: `y = H3^K − (c+x)`, always the same shape while `c+x < 3^K`. Product step with `u | H`:
     `prod_inherit_neg` gives `u | c`, then `pow_inherit_neg` (with `c/u < 3^K`) gives `3^r | c/u`, so `x | c`,
     `r < K`, and `c/x ≥ 1` because `c ≥ 1`. So `c_i ≥ 1` throughout (a block of twos never turns into a zero block).
     Every node has `Z_i > 3^(K_i) ≥ 3` while `W_i ≥ 1`, so it is not a leaf; its top operation is a sum (step), a
     product with an inheriting factor (step) or neither (P⁻); `Z` decreases, so the path ends at F or P⁻.
   - *Potential.* Let `Φ_i = K_i − log₃ c_i`. Product: `Φ' = Φ + log₃ u ≥ Φ`. Sum: `Φ' = Φ − log₃(1+x/c) ≥ Φ − log₃(1+x)`.
     Since `log₃ c < len₃ c ≤ log₃ c + 1`: `W_i ≥ Φ_i − 1 > W_c − 1 − Σ_sums log₃(1+x_j)` and similarly
     `len₃ c_i < len₃ c + 1 + Σ_sums log₃(1+x_j)`.
   - *Defect drop per sum step.* `δ(Z_i) − δ(Z_(i+1)) = C(x) − 3log₃(1+x/y)`; with `x ≤ 2·3^(D/3)` and `y ≥ 3^(W_(i+1)) − 1`,
     `W_(i+1) ≥ 1.28D + 5` (induction), `x/y ≤ 0.0084`, so the drop is `≥ C(x) − 0.023 ≥ 0.977` — (c) with 0.93 holds.
   - *(a), (b).* `log₃(1+x) ≤ log₃2 · C(x)` for all `x ≥ 1` (max ratio at `x = 1`), so
     `Σ log₃(1+x_j) ≤ 0.631 Σ C(x_j) ≤ (0.631/0.977) D = 0.646 D < 0.72 D`. Both (a) and (b) follow.
   - *(d)* is T0041 Lemma 3 applied to `H_i = u_i H_(i+1)`.
   - *(e).* At P⁻ apply Lemma 2⁻ with `α = len₃ c_m`, `W = W_m`, factor `u`, cofactor `3^r y`; `s(Y) ≤ s(3^r y) = s(y)`;
     `u ≤ √Z_m < 3^((len₃H_m + K_m)/2)`, so `k = ⌈(len₃H_m + K_m)/2⌉`, `2k ≤ len₃H_m + K_m + 1`. This gives
     `s(u)s(y) ≥ W_m − len₃H_m − len₃c_m − 1`, one better than the stated `−2`.
   - *x ≤ y.* Steps do not need it. At P⁻ "both 3-free parts do not divide" is the correct general condition: if the
     larger factor's part divided `H_m` then `y | c_m`, which is impossible when `W_m ≥ len₃ c_m` but possible if `c` is
     very long (Věta 1 puts no bound on `len₃ c`), so the theorem must (and does) allow a step into the larger factor.
6. **Důsledek 2 holds (my reconstruction), with a generous regime.** Case `δ(Y) > (W_c−6)/2`: then
   `δ(Y) ≥ 2.5 len₃H + log₂W_c + 2 > δ_st(H) + log₂W_c` because `δ_st(H) ≤ δ(H) ≤ s(H) ≤ 2 len₃ H` (Horner).
   Otherwise Věta 1 applies. F end: `s(Z_m) ≥ 2W_m`, Věta W and `log₂(14.5+2.53t) ≤ t+3.1` give
   `δ(Z_m) ≥ log₂W_m − θ(W_c) − 1.1`, and `W_m ≥ 0.64 W_c + 1.16` costs at most 0.65 more, i.e. constant ≈ 1.75 ≤ 5.
   P⁻ end (`H_m > 1`): the (RP⁻) regime `W_m ≥ len₃H_m + len₃c_m + 2` follows from `0.28 W_c ≥ len₃H + len₃c`, and
   `log₂W − θ(W)` changes by at most 1 between `W_m` and `W_c` (it is increasing for `W ≥ 37`, and its dip on
   `[30, 37]` is 0.01). So `max(κ+1, 5)` is valid. **Wording caution:** this yields (RA) only in the narrower regime
   `W_c ≥ 5(len₃H + len₃c) + 2log₂W_c + 10` and with `κ' = max(κ+1,5)`, not T0041's (RA_κ) in its own regime.
   Consistency check: the T0040 dense heads `A_m` (where (RA) fails) have `W_c = 3m−2 < 5m`, outside this regime, so
   Důsledek 2 is not contradicted by T0041.
7. **Věta 6′ holds.** Dno, (P) with `H_m > 1` ((Q⁺) regime: `W = k−ℓ ≥ 4ℓ+6 ≥ 2(α_m + len₃H_m + 2)`), and the `H_m = 1`
   cases go exactly as in T0041 Věta 6. In (S) with `H_m > 1` Věta 1 is applied to `y = H_m3^(β_m) − c`: its hypothesis
   `W_c ≥ 2δ(y)+6` needs `4ℓ + T ≥ (5/3)(δ(a)+2) + 1`, true because `δ(a) ≤ s(a) ≤ 2ℓ+2` and `T ≥ 2^21`; at its P⁻
   end, `W' ≥ 4ℓ + 4 + T − 0.387(δ(a)+2) ≥ T` and `W' ≥ len₃H' + len₃c' + 2` (since `len₃ c ≤ D/3 + 2`); at its F end,
   `W' ≥ T > 2^(t₀+ψ(t₀)−1)` and Věta W give `δ(Z') > t₀`. Defects add along both paths, so `δ(N) > δ(a) + 2`.
   **To check in phase 2:** the README must actually invoke an upper bound on `δ(a)` (or on `δ_st(a)`) in terms of `ℓ`
   (or absorb it into `T`) when verifying `W_c ≥ 2δ(y)+6`; `δ(a)` can be much larger than `Δ(a)`, so `T` alone (which
   depends on `Δ(a)`) does not do it without the `4ℓ` term.
8. **Tvrzení 3 holds.** (a): (Q⁺) is (RP_κ) restricted to `W ≥ T` (and `L ≥ 1` forces `α ≥ 1`, `u_x ∤ H` forces
   `x ≥ 2`); (Q⁻) already follows from (RA_κ) alone, because `δ(x)+δ(y) ≥ δ(xy)`. With `W ≥ W*(t₀+κ)`,
   `log₂W − θ(W) − κ > t₀`. (Q) is monotone in `T`, so `T = W*` can be raised to Věta 6′'s `2^(t₀+2ψ(t₀)+1)`.
   (c): for prime `a`, `δ_st(a) + t₀ = δ(a) + 2` (C_* cancels), so (Q⁺) reads
   `C(x)+C(y) > 3β + C(a) + 2 + 3log₃(1 + L/(a3^β))` with the log term in `(0,1)`, and (Q⁻) reads
   `C(x)+C(y) > 3K + C(a) + 2 + 3log₃(1 − c/(a3^K))` with the log term in `(−1,0)`; integrality gives exactly
   `≥ 3β + C(a) + 3` and `≥ 3K + C(a) + 2`. Correct.
9. **Bounded-r remark is right but heuristic.** T0041 already gives the sharper `δ(a) ≤ r+2`. With Důsledek 5 the
   threshold is `3ℓ + 2^(r+O(log r))`; letting `r ≈ log₂ log X` and counting heads with `r−1` free exponents gives
   `≈ (ℓ/r)^r = exp(c (log log X)²)`, the R-0351 form. This is an order-of-magnitude analysis, not a proven count; it
   should carry no stronger status than "analysis/OBSERVATION".
10. **An explicit sharing mechanism (not a flaw, for context).** Whenever `H` is odd and `c ≡ H (mod 2)`,
    `Y = H3^K − c = 2·Y'` and `Y'` carries a block of ones (`(3^K−1)/2 = 11…1₃`); `u = 2 ∤ H`. Every P⁻ end seen in
    `explore.txt` is of this kind (`x = 2, 4, 8, …`). So (Q⁻) for odd heads immediately asks for lower bounds on numbers
    with periodic (all-ones) blocks: the obstacle moves from blocks of twos to periodic blocks `⌊3^W h₀/u⌋`, as
    Lemma 2⁻ predicts.

### T47 and the exploratory scripts (task (c))

11. **T47 is implemented exactly as pre-registered; rerun identical.** PREREG committed in 0375fc8 (00:14 UTC) and
    unchanged since; `t47.py` first committed in 4b6b5ac (00:42 UTC). Head set, RA ranges (`K ≥ 2`, `1 ≤ c ≤ 30`,
    `c < 3^(K−1)`, `Y ≤ 4·10⁹`), `W = K − ⌈log₃(c+1)⌉ = K − len₃c`, D, the RP sampler (seed 4747, α ∈ {1,2,3}, `3∤L`,
    `W ≥ 3`, `u ≤ min(√Z, 3^W)`, `H mod u ≠ 0`; all divisors are 3-free because `3 ∤ Z`), E, the bands and the ≥50 rule
    all match. The K-loop bound (`H3^K − 1 ≤ limit`) skips no admissible triple (`t47_exact.py`: 0 skipped). Rerun of
    `t47.py` reproduces `t47.txt` line for line (`t47_rerun.txt`).
12. **F1 and F3 are decided by a ±10⁻⁹ term — both statistics sit exactly on the threshold.** Exact evaluation
    (`t47_exact.py`): F1 minimum `D = −3 + 7.0·10⁻¹⁰` (`H = 16140827, K = 5, c = 1`: `C(Y) = 66`, `L_min(H) = 52`); F3
    minimum `E = −3 − 4.9·10⁻⁹` (`H = 5315177, β = 6, L = 7, u = 4`: `C(4) + C(Z/4) = 4 + 61`, `L_min(H) = 48`). In both
    cases the integer part is exactly −3; the verdicts "F1 holds / F3 fails" come only from the sign of
    `−3log₃(1 ∓ c/(H3^K))`. The verdicts are formally correct under the registered real-valued rule, but any reading that
    treats them as a substantive difference between RA and RP would be wrong. Both should be reported as "at the
    boundary (integer part exactly −3)".
13. **F2′ is evaluated on two bands only.** Bands with ≥ 50 regime triples: `[1,2)` (224, min −0.459) and `[2,3)` (78,
    min −1.170). The `[3,4)` band has 28 triples with min −1.585 `< m₀ − 1 = −1.459`; it is excluded by the registered
    ≥ 50 rule, and `[4,∞)` is empty in the regime. "F2′ holds" is therefore weak evidence and should be reported with
    this caveat. F2 (all triples) fails clearly: −0.585, −1.807, −2.322, −3.000.
14. **Confound check is informative.** `t47_confound.txt`: restricted to heads whose `δ_st^obs` is stable over the last
    three shifts (≥ 9 shifts, max drift 0), the band minima still fall (−0.585, −1.807, −2.322, −2.807), so the F2 drop
    is not explained by a crude `δ_st^obs`. Correctly labelled "NOT pre-registered".
15. **PREREG wording about the family.** The test heads (`e ≥ 3`, gaps ≥ 2 in `es ++ [l]`) are not exactly "the heads of
    the block family of `l1star_count_sub`": that family is `blk 2 3 n` scaled by `G`, which for `G = 1` contains
    gap-1 configurations (e.g. `es = [4,5]`); for `G ≥ 2` it is a subset of the test set. Minor.
16. **`check_path.py` overstates its coverage and checks less than its docstring says.**
    - "Y sampled: 950" counts draws with replacement: they are **234 distinct (H,K,c) triples, 147 distinct numbers,
      of which 54 triples have `H = 1`** (trivial F ends) — `check_path_distinct.py` (instrumented copy).
    - The docstring says the `δ_st` additivity (d) is checked with `δ_st^obs`; the code does not do it. Inequality (e)
      is not checked at all.
    - It only ends at P⁻ when a node has no inheriting option, so P⁻ ends at nodes that also allow a step are never
      examined; for `Z ≥ 10⁵` tight sums are searched only up to `2·3^(δ/3) + 50`.
    No result of it is wrong, but its output must not be described as 950 independent cases.

### Independent check of Věta 1 (task (d))

17. **Exhaustive all-path check: 0 violations.** `vt1_dfs.py` enumerates every root `Y = H3^K − c` with
    `2 ≤ H ≤ 1500`, `1 ≤ c ≤ 81`, every `K`, `Y ≤ 4·10⁹` and `W_c ≥ 2δ(Y)+6` (**219 roots**; random larger heads gave
    none because the hypothesis cannot be met inside the table), and follows **every** tight decomposition of every node
    (depth-first, both orientations of every product, tight sums exhaustively up to `x ≤ min(Z/2, 10⁵)`): 708 nodes,
    32 sum steps, 900 product steps, 117 F ends, 11 687 P⁻ options. Shape, divisibility, sum bound, (a), (b), (c) on
    every path, and (e) at every P⁻ option: **0 violations**. Observed extremes: per-sum-step drop ≥ 1.000 (claim 0.93),
    `x/(2·3^(δ/3)) ≤ 0.116`, slack in (a) and (b) ≥ 2.88, slack in (e) ≥ 21 (≥ 20 for my `−1` version). The larger
    factor never inherited and "u_x ∤ H but u_y | H" never occurred.
18. **The table can only test Věta 1 weakly.** Inside `n ≤ 4·10⁹` the hypothesis `W_c ≥ 2D+6` admits only small
    defects (`D ≤ 5.3`) and very few sum steps (32). A stress run **outside** the hypothesis (`W_c ≥ D + 2`,
    `H ≤ 300`, `c ≤ 60`: 83 146 roots, 326 805 nodes, 68 440 sum steps; `vt1_dfs_stress.txt`) also gives 0 violations,
    worst `(W_c − W_i − 1)/D = 0.146` against the claimed 0.72, min drop 0.9998. This supports the reconstruction in 5:
    the constants are loose, and the hypothesis `2D+6` is stronger than needed in this range. Labels: these are finite
    checks (`COMPUTATIONALLY VERIFIED`, one implementation, on EXP-0011); the theorem itself rests on the proof.

## What I ran (phase 1)

| What | Command (from `lean/` or this folder) | Result | CPU |
|------|---------------------------------------|--------|-----|
| Lean build | `lake build` | success, 43 jobs | ~1 s (cached) |
| Axioms | `lake env lean scripts/CheckAxioms.lean` | 0 `sorryAx`; standard axioms only | 2 s |
| Re-elaborate | `lake env lean IntegerComplexity/Atlas2/TwoBlock.lean` | no errors | 1 s |
| Non-vacuity | `lake env lean ../research/atlas2/T0047-sparse-RA/red-team/Nonvacuous.lean` | no errors | 1 s |
| T47 rerun | `python3 ../t47.py <cost.bin>` → `t47_rerun.txt` | identical to `t47.txt` | 3 s |
| T47 exact | `python3 t47_exact.py <cost.bin>` → `t47_exact.txt` | F1 −3+7e−10, F3 −3−4.9e−9, 0 skipped | 3 s |
| check_path coverage | `python3 check_path_distinct.py <cost.bin>` → `check_path_distinct.txt` | 234 distinct triples, 147 numbers | 5 s |
| Věta 1 all paths | `python3 vt1_dfs.py <cost.bin> 1500 81 2000 2 6` → `vt1_dfs.txt` | 219 roots, 0 violations | 4 s |
| Věta 1 stress | `python3 vt1_dfs.py <cost.bin> 300 60 0 1 2` → `vt1_dfs_stress.txt` | 83 146 roots, 0 violations | 52 s |

`<cost.bin>` is the EXP-0011 table (`n ≤ 4·10⁹`, uint8), read with `numpy.memmap` only. Machine: 4 threads Intel Xeon
2.1 GHz, 15 GB RAM, Python 3.13, numpy 2.5; Lean 4.35.0 (local toolchain). Total phase-1 CPU ≈ 3 min (two development
runs of the DFS script included).
