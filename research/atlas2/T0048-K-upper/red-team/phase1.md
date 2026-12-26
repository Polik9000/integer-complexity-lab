# T0048 red team — phase 1 (before reading the T0048 README)

Reviewer: independent-context AI red team (same model family as the author; fresh context).
Date: 2026-12-25. Worktree `research/loop`, commit `265c8b1`. Environment: x86_64, 4 cores, 15 GB RAM,
Lean 4.35.0 (local toolchain), Python 3.13 + numpy 2.5.

Disclosure: when this file was written I had not opened `research/atlas2/T0048-K-upper/README.md`
(the only file in that folder besides this `red-team/`). I read: `CLAUDE.md`, the READMEs of T0003, T0013,
T0031, T0041, T0047, `Atlas/Stable.lean`, `Atlas/Spec.lean` (definitions only), `Atlas2/Leader.lean`,
`Atlas2/Cubic.lean` (family theorems), and RESULTS rows R-0314, R-0342, R-0344, R-0358, R-0365, R-0366,
R-0369, R-0372..R-0374, R-0376, R-0377 (a grep printed a few neighbours of the requested rows). Claims
were checked against the formulation in the task brief.

Notation as in the brief. `len3`, `s` = number of ternary digits and ternary digit sum, `e = δ(2) ≈ 0.107211`,
`1/e ≈ 9.3274`, `2^e ≈ 1.07714`.

## (a) Lean: `Atlas2/Leader.lean`

| Check | Result |
|---|---|
| `lake env lean IntegerComplexity/Atlas2/Leader.lean` | no output (no error, no warning), exit 0, 2.7 s |
| copy with `#print axioms` (`red-team/LeaderAxioms.lean`) | `min_split`: `[propext, Classical.choice, Quot.sound]`; `leader_no_three`: `[propext, Classical.choice, Quot.sound]` |
| grep for `sorry, native_decide, axiom, admit, unsafe, implemented_by, extern, opaque, ofReduceBool, skipKernelTC` in `Leader.lean` and its whole import chain (`Basic`, `PoC/Selfridge`, `Atlas/Spec`, `Atlas/Stable`) | no hit |
| imported by the root file `IntegerComplexity.lean` | **no** (as stated in the brief); `lake build` does not cover it. `Stable.olean` is newer than `Stable.lean`, so `lake env lean` used a current dependency |
| SHA-256 of `Leader.lean` | `73a68bfa…68d58ce` |

**Faithfulness.**
* `L n j = C(3^j n) − 3j` (truncated subtraction, but `price` shows it is exact), `star n = min_j L n j`,
  `K n` = least minimizer (`least`). So `L n j = star n` says "`3^j n` is a minimizer of `n`", and
  `L u v = star u` says `δ(3^v u) = δ_st(u)`.
* `min_split`: hypotheses `n = 3^e·u1·u2`, `v1+v2 = j+e`, `L n j = star n`, `C(3^j n) = C(3^v1 u1)+C(3^v2 u2)`;
  conclusion `L u1 v1 = star u1 ∧ L u2 v2 = star u2`. I re-derived it by hand: `star n − 3e = L u1 v1 + L u2 v2
  ≥ star u1 + star u2 ≥ star(u1u2) = star n − 3e`, so equality throughout. Faithful to the two-factor core of
  Lemma 1 (c). It does not need `3 ∤ u_i` and does not need `j = K n` (any minimizer). It is *more* general than
  needed, which is fine.
* `leader_no_three`: `0 < n`, `0 < K n` ⇒ `C(3^K n) < 3 + C(3^(K−1) n)`. Faithful to "the leader is not the
  tight product `3·(m/3)`".
* **What is not in Lean** (must not be labelled as formalized): the terminal decomposition itself, the step
  "a terminal factor 3 gives `C(m) ≥ 3 + C(m/3)`" (needs `t ≥ 2`, i.e. `n ≠ 1`, see F2), δ ≥ e for non-powers of
  3 (AZ2012), (b), (d), Věta 1, Věta 2, Důsledky 3–4. The docstring "applied repeatedly" is slightly off: one
  application per factor (factor `w_i` against the product of the others) suffices.

Verdict (a): **passes**; standard axioms only; the formal part is a small arithmetic core.

## (b) The claims, re-derived

### Lemma 1

* *Terminal decomposition.* Splitting recursively along any tight factorization `w = ab`, `a,b ≥ 2`,
  `C(w) = C(a)+C(b)` terminates and corresponds to an optimal expression (product of optimal expressions of the
  parts). "Terminal" has to mean *no* tight factorization at all, not "the chosen expression's root is not a
  product"; with the strong meaning every recursive splitting works. (Wording only.)
* *Can a terminal factor be 1?* No (all factors are ≥ 2; an optimal expression has no factor 1).
  *3?* No, for `n ≠ 1`: if `w_i = 3` then `t ≥ 2` (else `m = 3`, `n = 1`), so `C(m/3) ≤ Σ_{j≠i} C(w_j) = C(m) − 3`,
  contradicting `leader_no_three`. For `n = 1` the argument really fails (`m = 3` is its own terminal factor;
  `C(1) = 1 ≠` empty sum), so the hypothesis `n ≠ 1` is used exactly here. *Other powers of 3?* `3^v`, `v ≥ 2`,
  has the tight factorization `3·3^(v−1)`. *2?* Yes, allowed: `δ(2) = δ_st(2) = e`; in the table the observed
  leader of `n = 76 498` splits as `2 · 3^6·38 249`.
* (a) `δ(w) ≥ e` for `w ≥ 1` not a power of 3: correct from the list of AZ2012 Thm 1.6 (δ < 1 only for `3^k`
  (δ = 0), `2^a3^k` (δ = a·e), `5·2^a3^k`, `7·2^a3^k`, `13·3^k`, `19·3^k`, `(3^j+1)3^k`, all with δ ≥ e; δ(1) = 1).
  Hence `t·e ≤ Σδ(w_i) = D`. Status: relative to LITERATURE (AZ2012 Thm 1.6), as in T0031 Lemma W1.
* (b) `δ` is additive on tight products: correct.
* (c) For `t ≥ 2`, `m = w_i·(m/w_i)` is tight (`C(m) = ΣC(w_j) ≥ C(w_i)+C(m/w_i) ≥ C(m)`), and `min_split` with
  `u1 = u_i`, `u2 = Π_{j≠i} u_j`, `v2 = Σ_{j≠i} v_j`, `e = ν3(n)` gives `δ(w_i) = δ_st(u_i)`. For `t = 1` it is
  `δ_st(3^a u) = δ_st(u)`. **Correct.**
* (d) `ν3(m) = K + ν3(n) = Σ v_i`: correct (equality iff `3 ∤ n`).
* *Red-team corollary (not in the brief; worth stating if absent):* with T0013 Tvrzení 1 (a terminal `3^v u`,
  `v ≥ 1`, `≠ 3`, has `L_v(u) < L_{v−1}(u)`), (c) gives `K(u_i) = v_i` exactly, and `K(u_i) = 0` for `v_i = 0`.
  So **every terminal factor of a leader is the leader of its own 3-free part**, and
  `K(n) ≤ Σ_i K(u_i)` with `Σ_i δ_st(u_i) = δ_st(n)`.

### Věta 1

* Root of a terminal `w_i` with `v_i ≥ 1` is a sum `x + y`, `x ≤ y` (a product root would be a tight
  factorization). If `x < 3^v`: `y ≡ −x (mod 3^v)`, `y mod 3^v = (3^v−1) − (x−1)` has digit 2 on
  `[len3(x−1), v)`, so `s(y) ≥ 2(v − len3 x)`; if `x ≥ 3^v`, `v < len3 x`. So `v_i ≤ len3(x) + s(y)/2`. **Correct.**
* `x ≤ 2·3^(d_i/3)` (T0041 Lemma 3) ⇒ `len3 x ≤ d_i/3 + 1 + log3 2 = d_i/3 + 1.6309` (≤ 1.64 OK).
  `δ(y) < δ(w_i)` (w ≥ 6, Pozorování P) and Věta W ⇒ `s(y)/2 ≤ 2^(d_i) P(d_i) ≤ 2^(d_i) P(D)`.
* Convexity: over `{d ∈ R^S : d_i ≥ e, Σ d_i ≤ D}` (S = factors with `v_i ≥ 1`; the constraint holds for the
  subset because all `d_j ≥ 0`, and `|S| ≤ t ≤ D/e`) the convex `Σ 2^(d_i)` is maximal at a vertex:
  `2^(D−(|S|−1)e) + (|S|−1)2^e ≤ 2^D + (D/e)2^e = 2^D + 10.047 D`. **Correct** (10.1 OK).
* Linear term: `Σ_S (d_i/3 + 1.631) ≤ D/3 + 1.631 D/e = 15.55 D` (with 1.64: 15.63 D); 15.7 OK.
* Result `K ≤ P(D)(2^D + 10.1D) + 15.7D`: **correct**, relative to Věta W (LITERATURE) and AZ2012.
* **Novelty/size.** This is the proof of manuscript Lemma 2.2 / T0003 Lemma 2.2′ with Věta W per factor
  instead of `M_W(δ(m))` for every factor. `V_W(D) = ⌊D/e⌋(B(D) + ⌊2^D P(D)⌋)` (T0031 Důsledek 3, R-0358) versus
  `P(D)(2^D + 10.1 D) + 15.7 D`: the gain is the factor ≈ `D/e ≈ 9.3 D`, nothing in the exponent. Both are
  `2^(D + O(log D))`; the corollary `K_max(N) ≤ N^(0.3503+o(1))` is unchanged. "Polynomially equivalent to
  R-0358" is the honest summary of Věta 1. The brief's discrepancy claim is **right**: `K ≤ 2^(δ_st+O(log))` and
  `n^0.35` are already R-0358 (`PROVEN` relative to LITERATURE).

### Věta 2

Setting: `w = w_i = u 3^v = x + y` root sum, `x ≤ y`, `d = δ(w) = δ_st(u)` (Lemma 1 (c)), `u ≥ 2`.
* *Applicability of T0047 Věta 1 to `Y = y = u 3^v − x`:* `c = x ≥ 1`; `x ≤ 2·3^(d/3) < 3^v`; `W_c = v − len3 x ≥
  v − d/3 − 1.631 ≥ 2.0067 d + 6.369 > 2δ(y) + 6` because `δ(y) < d`. Needed `v ≥ (7/3)d + 7.631`; 2.34 and 8
  are valid roundings. **Applies.**
* *(F) impossible:* (F) gives `H_m = 1`; T0047 (d) gives `d = δ_st(u) ≤ δ_st(1) + Σ_× δ(x_i) = Σ_× δ(x_i)`; T0047 (c)
  gives `δ(y) ≥ δ(Z_m) + Σ_× δ(x_i) ≥ δ(Z_m) + d ≥ d`, against `δ(y) < d`. **Correct**; this is the new idea and
  it uses (c) exactly where the brief says.
* I re-derived T0047 (d) (`δ_st(H_i) ≤ δ(x_i) + δ_st(H_{i+1})` from T0041 Lemma 3, `C(3^(j+r)uc) ≤ C(3^r u) + C(3^j c)`)
  and (c) (tight products add δ; a (+) step loses `C(x) − 3log3(1 + x/y) ≥ 0.93`). Both hold.
* (i) `H = H_m | u`, `H > 1` (the path stops at (F) as soon as `H_i = 1`). **Correct.**
* (ii) T0047 (a): `W_m > W_c − 0.7168 δ(y) − 1 ≥ v − (1/3 + 0.7168)d − 2.631 = v − 1.0501 d − 2.631`; 1.06 and 2.64 are
  valid. **Correct.**
* (iii) from (c), (d): `δ(Z_m) ≤ δ(y) − (d − δ_st(H)) < δ_st(H) − 0.93`, since `δ(w) − δ(y) = C(x) − 3log3(1 + x/y)`
  with `x/y ≤ 2·3^(d/3 − v) ≤ 2·3^(−8)`. Also `δ(Z_m) ≤ δ(y) < d − 0.93`, so `δ(Z) < min(δ_st H, d) − 0.93`.
  **Correct.**
* *Integer form of (iii):* `3log3 Z = 3K' + 3log3 H + 3log3(1 − ε)`, `ε = c/(H3^K') < 3^(−W)/H`. The δ form always
  implies `C(Z) ≤ C_*(H) + 3K' − 1` (the log term is negative). The converse holds when `−3log3(1−ε) < 0.07`, which
  is true for `W ≥ 3`, `H ≥ 2` (ε < 1/54); under Věta 2's hypotheses `W ≥ 1.28d + 5.36`. "i.e." is therefore fine
  inside Věta 2; as a free-standing equivalence it needs `W ≥ 3`.
* (iv) is the definition of (P⁻). **Correct.**
* Minor slips in T0047 that do not affect T0048: (1) "`log3ρ_i − 1 < W_i ≤ log3ρ_i`" should be
  `log3ρ_i − 1 ≤ W_i < log3ρ_i` (equality on the left when `c_i` is a power of 3, e.g. `c = 1`); the derived bound
  (a) is unaffected. (2) "`x/y < 0.025` ⇒ `3log3(1+x/y) < 0.067`" is false at 0.025 (0.0674), but the bound proven is
  `x/y ≤ 6·3^(−5) = 0.02469`, giving 0.0666 < 0.067; the 0.93 survives.

### Důsledek 3

* Convention: for `d ≤ 0.93` the set defining `W_neg(d)` is empty. (a) needs `sup ∅ := 0` (with `−∞` it is false).
  Should be said.
* (a) Each `v_i ≥ 1` is either `< 2.34 d_i + 8 ≤ 2.34 d + 8`, or Věta 2 gives a member of the `W_neg(d)` set with
  `W' ≥ v_i − 1.06 d_i − 2.64`; so `v_i ≤ W_neg(d) + 2.34 d + 8`, and at most `t ≤ d/e` factors. **Correct.**
* (b) Take `n` with `K(n) = K_max(d)`. Some `v_i ≥ eK/d`. If that `v_i ≥ 2.34 d_i + 8`, Věta 2 gives
  `W_neg(d) ≥ eK/d − 1.06d − 2.64`. **If not, the proof gives nothing**: then `eK/d < 2.34 d + 8`, the right side of
  (b) is `< 1.28 d + 5.36`, and (b) would need `W_neg(d) ≥ 1.28 d + 5.36`, which is not proven (for small `d` the
  set may even be empty). **Gap (F5).** Correct version: (b) holds whenever `K_max(d) ≥ (d/e)(2.34 d + 8)`; in
  general `K_max(d) ≤ (d/e)·max(W_neg(d) + 1.06d + 2.64, 2.34d + 8)`, which is (a) with a better constant.
* **(a) and (b) point the same way.** Rearranged, (b) is `K_max(d) ≤ (d/e)(W_neg(d) + 1.06d + 2.64)`, a sharper (a).
  Neither bounds `W_neg` from above by a function of `K_max`. So "K_max and W_neg are (polynomially) equivalent"
  would be an overstatement (F6): proven is one direction, `K_max(d) ≤ (d/e)W_neg(d) + O(d²)`. The reverse (a long
  negative-sharing block forces a large `K`) is not shown.
* (c) `s(H3^K' − c) ≥ 2(K' − len3 c)` and Věta W with `δ < d − 0.93`: `W < 2^(d−0.93) P(d)`. **Correct**
  (relative to LITERATURE). 0.525 = `2^(−0.93)` = 0.52486 OK. Combining (a) and (c) gives
  `K_max(d) ≤ 4.9 d 2^d P(d) + O(d²)`, weaker than Věta 1 by a factor ≈ 4.9 d (fine, if not presented as better).

### Důsledek 4

* From `not_quadratic_large 100 X Y`: `N ≥ X`, `D ≥ Y`, `δ_st(N) ≤ D` (that is what `3^(star N) ≤ 3^D N^3` means),
  `K(N) > 100 D²`. Using only upper bounds: `t ≤ δ_st(N)/e ≤ D/e` and `d_i ≤ δ_st(N) ≤ D`, so
  `max v_i ≥ K/t > 100 e D = 10.72 D ≥ 2.34 D + 8 ≥ 2.34 d_i + 8` (for `D ≥ 0.96`), and Věta 2 gives
  `K' − len3 c ≥ 10.72 D − 1.06 D − 2.64 = 9.66 D − 2.64 ≥ M` for `Y ≥ (M + 2.64)/9.66`, with
  `C(Z) ≤ C_*(H) + 3K' − 1`. `N ≠ 1` because `K(N) > 100 Y² ≥ 1` excludes powers of 3 ≥ 3 and `N = 1` needs `D = 0`.
  **Follows**; that `D` is only an upper bound is harmless because every use is monotone in the right direction.
  Any `c > (2.34 + small)/e ≈ 22` would do; `c = 100` is fine.
* Status: `PROVEN` relative to T0047 Věta 1 (`PROVEN`, paper), AZ2012 Thm 1.6 (LITERATURE, for `t ≤ D/e`) and
  `not_quadratic_large` (FORMALLY VERIFIED). Not FORMALLY VERIFIED as a whole.
* Content: it does not place the block in the (RA) regime `W ≥ len3 H + len3 c + 2` (no control of `len3 H`), so it
  does not by itself refute (RA)/(Q) for any head; it should not be sold as such.
* *Quantitative `W_neg(d) ≳ d²/504`:* `e/54 = 1/503.7`. Via (b) with `K_max(d) ≳ d³/54` (R-0377 "analysis", or
  `cubic_t2` at `d = 6t+2` plus monotonicity of `K_max`, same constant). Needs the large-`v` case of (b), i.e.
  `e d²/54 ≥ 2.34 d + 8`, true only for `d ≥ 1183`. So it is an asymptotic statement; fine with "≳".
* *`W_neg(d) ≥ 2^(d/2 − O(log d))` under H-0014:* R-0366 gives large `K` only **along a sequence** `δ_st → ∞` (one
  value per prime `a_m`, with unknown gaps). The conclusion therefore holds for infinitely many `d` (along a
  sequence), not for all large `d` (F8).

### Constants

| constant | origin | check |
|---|---|---|
| 1.64 | `len3 x ≤ d/3 + 1 + log3 2 = d/3 + 1.6309` | OK |
| 0.93 | `C(x) − 3log3(1 + x/y) ≥ 0.93 C(x)` for `x/y ≤ 0.0247` (0.0666) | OK (see T0047 slip) |
| 0.025 | T0047: `x/y ≤ 6·3^(−5) = 0.02469` | OK as `< 0.025`; but `3log3(1.025) = 0.0674 > 0.067` |
| 1.06 | `1/3 + (2/3)/0.93 = 1.0501` | OK |
| 2.64 | `1.6309 + 1` | OK |
| 2.34, 8 | `W_c ≥ 2δ(y) + 6` needs `v ≥ (7/3)d + 7.631` | OK |
| 10.1 | `2^e/e = 10.047` | OK |
| 15.7 | `1.6309/e + 1/3 = 15.546` (15.63 with 1.64) | OK |
| 0.525 | `2^(−0.93) = 0.52486` | OK |
| 77.1 | not reconstructible without the README (`8/e = 74.6`, `(8+2.64)/e = 99.2`, `2.34/e = 21.8`) | open for phase 2 |
| 1/504 | `e/54 = 1/503.68` | OK |

## (c) Exploratory table check of Lemma 1 (`lemma1_check.py`)

`python3 -I lemma1_check.py <cost.bin> B KMIN`. For 3-free `n ≤ B` the observed `K_obs` (first minimizer among
shifts `3^j n ≤ 4·10^9`) is computed; for `K_obs ≥ KMIN` the observed leader `m` is split recursively along tight
factorizations, and in exact integers: A (no factor a power of 3), B (`t ≤ δ(m)/e`), C (`C(w) − 3v` equals the
observed minimum of `L_j(u)`), D (first observed minimizer of `u` equals `v`, the red-team corollary), E
(`v ≤ len3 x + s(y)/2` for every tight sum `w = x + y`).

| run | n tested | leaders checked | terminal factors (v ≥ 1) | failures | time |
|---|---:|---:|---:|---|---|
| `B = 10^6, KMIN = 1` (`lemma1_check_1e6_K1.txt`) | 666 666 | 38 221 | 65 909 (38 240) | none | 1.6 s |
| `B = 2·10^7, KMIN = 2` (`lemma1_check_2e7_K2.txt`) | 13 333 333 | 243 222 | 395 296 (243 813) | C, D: 2 each | 15 s |

The two flagged cases (`n = 16 633 714 = 2·8 316 857`, `n = 18 094 198 = 2·9 047 099`) are **observation artefacts**,
not counterexamples: `K_obs(n) = 2` is false because `L_5(n) ≤ C(2) + C(3^5 u) − 15 = 51 < 52 = L_2(n)`, but
`3^5 n > 4·10^9` is outside the table. So the observed `m` is not the leader, and Lemma 1 does not apply. Minimum
slack in E is 3.0. Almost all observed leaders have exactly one factor with `v ≥ 1` (243 813 such factors for
243 222 leaders), and apart from the two artefacts each such factor is the observed leader of its 3-free part
(corollary D). Status: `OBSERVATION` only (δ_st
and K are observed, not certified). Věta 2 cannot be probed in the table: it needs `v ≥ 2.34 d + 8 ≥ 16` for
`d ≥ 3.5`, while observed terminal valuations are ≤ 8.

## Phase-1 verdict: correct, with fixes needed for Důsledek 3 (b) and for the wording around it

Findings:
1. **F1 (OK).** Lean: compiles, standard axioms, no forbidden constructs, faithful. Not in the build graph; it covers
   only the arithmetic core of Lemma 1 (a), (c). Label accordingly.
2. **F2 (minor).** Lemma 1 (a) needs `n ≠ 1` exactly at "w_i = 3 ⇒ t ≥ 2"; should be said. "Terminal" must mean "no
   tight factorization at all".
3. **F3 (OK).** Lemma 1 (b), (c), (d) correct; (c) correctly reduces to `min_split`.
4. **F4 (OK, novelty).** Věta 1 correct; constants OK. It refines R-0358 by a factor ≈ `D/e`; same `2^(D+O(log D))`,
   same `N^0.3503`. The brief's discrepancy claim is right.
5. **F5 (MAJOR or medium, depending on the README wording).** Důsledek 3 (b) has a gap when the largest `v_i` is
   below `2.34 d_i + 8`. Needs the hypothesis `K_max(d) ≥ (d/e)(2.34 d + 8)` or the max-form.
6. **F6 (medium).** (a) and (b) are the same direction; no reverse inequality. Any "equivalence" of `K_max` and
   `W_neg` is an overstatement. "Polynomially equivalent" is honest only for Věta 1 vs R-0358.
7. **F7 (OK).** Věta 2 correct, including the use of T0047 Věta 1 (hypotheses met) and the (F)-exclusion via
   Lemma 1 (c). Integer form fine for `W ≥ 3`.
8. **F8 (medium).** `W_neg ≥ 2^(d/2 − O(log d))` under H-0014 only along a sequence of `d`.
9. **F9 (minor).** `W_neg` needs the convention `sup ∅ = 0` (empty for `d ≤ 0.93`).
10. **F10 (minor).** Quantitative `d²/504` is asymptotic (`d ≥ 1183` for the large-`v` case of (b)) and rests on the
    1/54 analysis or on `cubic_t2` + monotonicity.
11. **F11 (minor, T0047).** Two numerical slips in T0047 Věta 1's proof (ρ inequality direction, 0.025 vs 0.067);
    harmless.
12. **F12 (suggestion).** Red-team corollary: terminal factors of a leader are leaders of their 3-free parts,
    `K(n) ≤ Σ K(u_i)` with `Σ δ_st(u_i) = δ_st(n)`.
13. **F13 (minor).** Důsledek 4 does not reach the (RA) regime; it should not be presented as refuting (RA)/(Q).
