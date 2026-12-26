# T0050 red team — Phase 2 (after reading README.md, PREREG.md, the scripts and their outputs)

Reviewer: independent AI context (same model family). I wrote Phase 1 (`phase1.md`) before opening the author's
files. Everything here was rerun locally. Nothing was committed, pushed or posted. Paths are relative to
`research/atlas2/T0050-Q-long/`, and the table is `<cost.bin>` (EXP-0011). My own CPU use was about 3 min.

## Verdict: **correct with fixes**

- **Mathematics: correct.** Tvrzení 1, Tvrzení 2, Lemma 3 and its corollary, and the a′ = (3^m+1)/4 estimate all hold.
  Tvrzení 1 (b) is weaker than stated in the Verdikt, and there is a one-line fix that makes it stronger (finding 5).
  The correction of the task's item 3 is right. One sentence in Verdikt 1 contradicts it (finding 6).
- **Pre-registration: respected in its parameters.** PREREG 5425aea predates test.py, and the final test.py matches it.
- **Reproduction: exact.** side.txt and explore_small.txt reproduce byte for byte. T1 and the 101 side-regime
  violations reproduce with an independent implementation. Two T2 heads reproduce exactly, certificates included.
- **The data interpretation is overstated (three MAJOR findings).**
  - The pre-registered test had essentially no power for P2 and P3, and little for P1.
  - "Linear, not exponential" is not something these data can tell apart.
  - "(Q⁺) has 0 violations in the side regime" is vacuous for every head ≥ 81. By block length the plus side is the
    *less* favourable side.
- None of this changes a theorem. The fixes are to wording, scope and labels, plus one stronger proof of Tvrzení 1 (b).
- **Outcome B is defensible** if it rests on Tvrzení 2 (threshold → count, correcting the task), Lemma 3, and the
  falsification "the (Q⁻) side regime is not enough". It should not rest on "data show linear growth".
- **No novelty claim** relative to the literature. Good.

## Comparison with Phase 1

| Phase 1 (independent) | Author | Agreement |
|---|---|---|
| Claim A: exponential T free for prime a. (Q⁺) via Lemma 2 + Věta W; (Q⁻) via s(Z) ≥ 2W_c and s(xy) ≤ s(x)s(y), no shift, no 3-free condition | Tvrzení 1. (Q⁻) via Lemma 2⁻, with a c-dependent shift | same idea; mine is stronger on (Q⁻) (finding 5) |
| Exponential T: `l1star_count_sub` not applicable, polylog by hand, nothing new | Tvrzení 2 (c) and "Oprava" agree; Verdikt 1 says exp(c(log log X)²) | agree except Verdikt 1 (finding 6) |
| Linear T in ℓ, r or δ gives d = 1 and X^c; degree e gives exp(c(log X)^{1/e}) | Tvrzení 2 (a), (b) | agree |
| Claim C: C(x)+C(y) ≥ 3K + C_*(H) − C(c), window of width Δ + C(c) + 2 | Lemma 3 + corollary | identical |
| Censoring dominates; a linear-T test on table data would pass whatever the asymptotics; side regimes nearly empty in the table | partly acknowledged | confirmed by reruns (findings 1–3) |

## Findings

### MAJOR

**1. The pre-registered test P1–P3 had (almost) no power. "Ani jedna předpověď neselhala" is close to vacuous.**
*Where:* Verdikt 4, Data "Předregistrovaný test", "Co test neukazuje", "Co ověřeno" (OBSERVATION).

*Evidence:*
- **T1** (exact, `rt_indep.txt` part C). Table edges are W ≤ 12 on both sides and δ ∈ [1.21, 6.16].
  - P2's window (W > 4δ + 8 ≥ 12.84) has **0 testable points**.
  - P3's window (W ≥ 22) has **0 testable points**.
  - P1's window has 276 exact points in 10 low-δ heads (0 violations). This is the only exact support for any
    prediction.
- **T2**, by design: K ≤ 34, so W ≤ 33. P2's window W ∈ (4δ + 8, 33] is empty for 15287 and 11807, and has 1–3
  W-values for the others (49 W-values in total). P1's window has 5–9 W-values per head.
- **T2 in practice.** All windows sit at the largest K of each head. In my reruns of heads 10859 and 7727
  (`t2_probe_*.txt`):
  - P2 window: **0 of 6 points evaluated** in each head. The largest evaluated plus-side W was 29 and 30, while the
    window starts at 31.
  - P1 window: 7 and 8 points evaluated, all `unk` (no certificate either way).
  - P3 window: 9 and 10 points evaluated, all `unk`.
  - Points from W ≈ 27 upward were mostly **node-cap aborts** (19 of 22 and 20 of 20 "skipped" points).
  - test.py does not log which points were evaluated, so I could not check the other 22 heads. Their windows are
    likewise their largest numbers.

*Fix:* for each prediction, state the number of evaluable and evaluated points:
- P2: untestable in T1, and (in the re-run heads) not evaluated in T2;
- P3: untestable in T1; in T2 only `unk` results from upper bounds;
- P1: exact on 276 points in 10 heads with δ < 2.5; in T2 a few `unk` points.

Replace "předregistrovaný test prošel" with "neselhal, ale měl téměř nulovou sílu (P2 netestovatelná, P3 v T1
netestovatelná)". Log per-point status in test.py in future.

**2. "Délka porušujících úseků roste lineárně s δ, ne exponenciálně" is not supported. The data cannot separate
linear from exponential growth.**
*Where:*
- Verdikt 4 heading and last bullet ("Exponenciální růst … data nepodporují");
- "Co z toho plyne" ("Ve všech datech je nejdelší porušující úsek O(δ)");
- "Proč by úspěch…" ("Tady ukazujeme, že v datech protipříklady končí u délky úměrné složitosti hlavy");
- Návrh 1.

*Evidence* (`envelope.txt`, uncensored training heads, exact δ, a ≥ 5):

| side | linear envelope | exponential envelope | constant envelope |
|---|---|---|---|
| minus | 4δ + 0.16 (5 heads within 1) | 2^δ + 2.94 (11 heads within 1) | 12 |
| plus | 4δ + 5.58 (1 head within 1) | 2^δ + 6.48 (8 heads within 1) | 13 |

- The exponential envelope is at least as tight as the linear one. Even a constant envelope fits the uncensored
  training data, because the band maxima are flat at 12–13 for δ ≥ 3 (censoring).
- T2 rules out the constant (certified W*_+ ≥ 23 for 10859).
- At δ ≈ 5.6 the linear and exponential envelopes separate only above W ≈ 23–28 (linear) and 51–55 (exponential).
  T2 has essentially no evaluated points there, and an `unk` there carries little weight (finding 4).

*Fix:* "In the range δ ≤ 6.7, W ≲ 29 the data are consistent with T(δ) = 4δ + O(1), but equally with T = 2^δ + O(1).
They cannot distinguish linear from exponential growth (OBSERVATION)." Make the matching changes in the "Proč by
úspěch" paragraph and in Návrh 1. "Counterexamples at small W do not by themselves close the path" is fine. "They are
short" is an asymptotic statement the data do not support.

**3. "(Q⁺) ve vedlejším režimu: 0 porušení" — scope is misleading, and the interpretation is reversed.**
*Where:* Verdikt 4; Lemma 3 paragraph ("Data jsou ale na straně (Q⁺) příznivější"); "Co ověřeno", second
COMPUTATIONALLY VERIFIED bullet.

*Evidence:*
- **Scope** (`rt_indep.txt` part B). Inside the table, the plus side regime W ≥ 2(len₃L + len₃a + 2) has points
  **only for a ≤ 79** (len₃a ≤ 4): 21 prime heads, 378 points with 3 ∤ L (488 with all L ≤ 26), 0 violations.
  - For every prime head 81 ≤ a < 6561 the statement is vacuous.
  - T1 (2187 ≤ a < 6561) contains no such point at all.
- **Interpretation.** The plus side has *longer* violations than the minus side:
  - T1: max(W − 4δ) is +4.15 (plus) vs −1.01 (minus);
  - training: uncensored envelope 4δ + 5.58 vs 4δ + 0.16;
  - T2: W*_+ ≥ 23 vs W*_- ≥ 18;
  - for 10859 the certified plus-side violation at W = 23 is **one** short of the side regime (24).
  - The zero comes from the doubled side condition. It is not evidence that (Q⁺) is easier.

*Fix:* state the scope explicitly ("21 prime heads a ≤ 79, 378 points; vacuous for a ≥ 81"). Drop "příznivější".
Add that plus-side violations reach about 5 further in W than minus-side ones.

### MINOR

**4. What a T2 `unk` means is not quantified.** `ub_power.txt` takes 24 distinct known exact violations (side.txt),
pretends the table ends s trits below the cofactor, and reruns ub.py with the test's node cap:

| s (trits beyond the table) | 0 | 3 | 6 | 9 | 12 |
|---|---|---|---|---|---|
| violations still certified | 24/24 | 20/24 | 15/24 | 15/24 | 15/24 |

UB − C ≤ 2 throughout. In T2 the prediction windows sit about 14–19 trits beyond the table. So roughly a third or more
of real violations of margin 1–2 would show up as `unk`. Most evaluated T2 points are `unk`: 48 of 70 for 10859 and
59 of 72 for 7727.
*Fix:* add this kind of calibration, and say "no certificate found", not "no violation".

**5. Tvrzení 1 (b) does not give (Q⁻)(a; t₀, T) for a c-independent T.**
- The threshold 2^{τ+2ψ(τ)} + len₃a + len₃c + 2 grows with len₃c, and (Q⁻) does not bound len₃c.
- So "Exponenciální T platí" (Verdikt 1) is not literally proven for (Q⁻). The shift is harmless in Věta 6′, where
  len₃c′ = O(δ).
- *Fix (stronger and shorter):*
  - Z = a·3^K − c has a block of W_c twos, so s(Z) ≥ 2W_c, and s(xy) ≤ s(x)s(y).
  - Věta W then gives (Q⁻) for every W_c > 2^{τ+2ψ(τ)−1}, for every c, and for every factorisation: no 3-free-part
    condition, no side condition, and Lemma 2⁻ is not needed.
- (a) is correct. The constant −2 can be −1.

**6. Verdikt 1 contradicts Tvrzení 2 (c) and the "Oprava".**
- Verdikt 1 says exponential T gives "jen tvar exp(c(log log X)²)". Correctly:
  - via `l1star_count_sub` it gives nothing, since hP2 fails for every d;
  - by hand in the block family it gives at most (log X)^{1+o(1)}. With r = n + 1 and δ(a) ≤ r + 2, k = 2^{n+O(log n)}.
    Because δ(a) ≥ log₂(r+3) − ψ, no bounded-δ subfamily exists;
  - exp(c(log log X)²) arises only from the bounded-r route (T0047 "Omezené r", R-0351), which needs neither (Q) nor
    primality.
- The "Oprava" sentence "na tvar exp(c(log log X)²) nestačí ani v blokové rodině" is ambiguous too.
- *Fix:* say it as above in both places.

**7. Tvrzení 2 (a): P(ℓ, r) is written with max(T(a), T₀(c₀)), which depends on a.**
- `L1StarOn` and `l1star_count_sub` need P as a function of (ℓ, r) only.
- *Fix:* use the uniform bound max(A₁ℓ + B₁, A₁(r+2) + B₁, T₀(c₀)). This is legitimate because (Q) is monotone in T.
- Also state the size: A ≥ T₀(c₀) ≥ 2^{21.6}, so c ≲ 10^{-8} (cf. T0041 Důsledek 7). The conclusion d = 1 is correct.

**8. Lemma 3 corollary: "(Q⁻) s prahem T nezávislým na δ_st by plynulo z … g(W)" holds only for bounded c.**
- The threshold would be T = g^{-1}(Δ(a) + C(c) + 2).
- In Věta 6′ the tail at the (P⁻) end satisfies only len₃c′ ≤ 1.06D + 3 with D < δ(a) + 2. So C(c′) can be Θ(δ(a)),
  and T then depends on δ(a) through C(c′). That is harmless for linear g and gives exponential T for logarithmic g.
- *Fix:* add this qualification.

**9. "U 220 z 224 hlav sahá porušení až k hraně" (README Data, PREREG) does not reproduce from train.txt.**
- By the script's own censoring criterion (W* ≥ edge − 1): 162 heads censored on the minus side, 195 on the plus
  side, 196 on at least one side.
- With edge − 2: 211. 221 heads have some violation at all.
- *Fix:* quote the real number and the criterion. The conclusion ("cenzura") stands.

**10. Reproducibility gaps.**
- The exploration "za hranou tabulky (ub.py, hlavy 107, 59, 347, c = 1) … roste o 1/4 na cifru … porušení končí u
  W_c ≈ 12" is in README and PREREG but has no script or output.
- "Jak reprodukovat" gives no commit SHA (PREREG 5425aea, scripts and outputs b36b6e6), as CLAUDE.md §3.4 requires.
- *Fix:* add the script and output, or drop the quantitative statement; add the SHAs.

**11. Count of side-regime violations.**
- 27 of the 101 have 3 | c. Each is a shifted copy (Z = 3Z′, same W_c) of a point that is itself in the list: I
  checked that (a, K − 1, c/3) is listed for all 27. So they are not independent.
- T1 contains 25 *further* (Q⁻) side-regime violations (2187 ≤ a < 6561, `rt_indep.txt` C) that are not reported.
  They strengthen "the side regime is not enough".
- *Fix:* report "101 (74 up to the shift c → 3c)" and add the T1 count.

**12. Rozbor: "Pro řídké hlavy … žádný mechanismus sdílení neznáme".** T0047 (F2) found sharing for sparse heads at
small W. *Fix:* "for long W".

### NIT

13. The band table uses δ rounded to two decimals and includes a = 2 (326 rows). Head 13 (δ = 0.996) lands in [1,2).
    With exact δ and a ≥ 5 the first bands are [0,1): 4 and [1,2): 32. The text says 325 heads.
14. "37 hlav, 91 z nich má a ≡ 2 (mod 3)" → "91 ze 101 porušení (30 ze 37 hlav)".
15. T2 "Vynechány jsou hlavně nejvyšší K (časový strop)". In the reruns, skipped points are mostly node-cap aborts
    (19 of 22 and 20 of 20). Time skips were 3 and 0.
16. Rozbor: "tam je len₃c ≤ 1,06δ + 3". In T0047 the bound is 1.06D + 3 with D = δ(N) < δ(a) + 2, i.e.
    len₃c′ ≤ 1.06δ(a) + 5.1.
    - The a′ example is checked (`longc.txt`): 69 vs 70 at M = 8 and 118 = 118 at M = 16.
    - δ(a′) = 3.786 = 3 log₃4 for m = 11, 13, 15, since C(a′) = 3m. So this construction gives violations only for
      bounded t, not a growing family. Worth one sentence.
    - Inside the table I found no side-regime (Q⁻) violation with c a multiple of a, and 1 with 27 ≤ c < 243
      (a = 59, c = 27, W_c = 10) among 12 428 long-c points.
17. PREREG says "c, L ≤ 26". test.py (like the training scripts) also excludes 3 | L on the plus side but not 3 | c on
    the minus side. Say so.
18. "všechna s malým x (většinou x = 2)": 83 of 101 witnesses have x = 2, but x goes up to 8755.

## Pre-registration (item 2)

- 5425aea (2026-12-25 02:02:50 UTC) adds PREREG.md, qlib.py, ub.py, the three training scripts and their outputs. It
  has no test.py.
- test.py first appears in b36b6e6 (02:28:28), together with README, test.txt and test.time.
- `git diff 5425aea b36b6e6 -- ub.py` adds only the guard (NODES, CAP, UBAbort). The UB rules are unchanged, and
  PREREG.md and qlib.py are unchanged.
- The final test.py matches PREREG exactly: T1 heads and ranges; T2 head selection (24 largest δ, ties by smaller a),
  K range min(34, ⌈4δ⌉ + 12), c, L ∈ {1, 2}, budget 25 CPU-min; the P1–P3 thresholds.
- The first-run test.py was never committed, so "only a memory fix" cannot be verified from git. Since the final
  parameters equal PREREG, this does not affect the parameters.
- It does affect coverage: the node cap aborts most top-K points (finding 1), and the abandoned points are reported
  only as counts.

## What I reran

| # | What | Command / script | Result |
|---|---|---|---|
| 1 | side.py | `python3 side.py <cost.bin> 2 2187` → `red-team/side_rerun.txt` | byte-identical to side.txt (1.2 s) |
| 2 | explore_small.py | `python3 explore_small.py <cost.bin> 2 2187` → `red-team/explore_small_rerun.txt` | byte-identical (5.3 s) |
| 3 | independent re-implementation (own primality, factorisation, 3-free part; min over **all** eligible factorisations) | `red-team/rt_indep.py` → `rt_indep.txt` (8 s) | 101 side-regime (Q⁻) violations, **same point set** as side.txt, 37 heads (59, 89, 107 smallest), 91 with a ≡ 2 (mod 3); all 101 author witnesses pass my check (x·y = Z, both 3-free parts ∉ {1, a}, exact cost, bound, regime) |
| 4 | T1 independently | same script, part C | 520 heads, **78 437** violations, max(W − 4δ) = **−1.01 / 4.15**: identical. P1/P2/P3 windows: 276 / 0 / 0 testable points; 25 side-regime (Q⁻) violations in T1 |
| 5 | plus side regime scope | same script, part B | points only for a ≤ 79 (21 heads), 378 points (3 ∤ L), 0 violations |
| 6 | README numbers from explore_small | same script, part D | 312 / 247 uncensored, 4δ + 0.162 / 4δ + 5.580 confirmed (a ≥ 5); band table off by one head (finding 13); "220 of 224" not reproducible (finding 9) |
| 7 | T2, heads 10859 and 7727 (same points, budget share, cap) | `red-team/t2_probe.py` → `t2_probe_10859.txt`, `t2_probe_7727.txt` (≈ 64 s each) | 17 and 3 certified violations, W*_- ≥ 18, W*_+ ≥ 23 and W*_+ ≥ 14: identical to test.txt; all 20 certificates pass the strict parser and my independent conditions; per-point coverage in finding 1 |
| 8 | ub.py expressions | `red-team/ub_expr_check.py` → `ub_expr_check.txt` | 16 of 16 numbers (random 3^21…3^30 and a·3^K ± c): `evaluate(expr_ub(n))` has value n and #ones = UB(n); no eval used |
| 9 | ub.py power | `red-team/ub_power.py` → `ub_power.txt` (2 s) | 24/24, 20/24, 15/24, 15/24, 15/24 certified at s = 0, 3, 6, 9, 12 |
| 10 | envelope fits | `red-team/envelope.py` → `envelope.txt` | linear, exponential and constant envelopes all fit the training data (finding 2) |
| 11 | a′ example and long tails | `red-team/longc.py` → `longc.txt` (1.5 s) | 69 vs 70 and 118 = 118 confirmed; δ(a′) = 3.786 for m = 11, 13, 15; 1 side-regime violation among 12 428 long-c points, none with a ∣ c |

I did not rerun the full T2 (instructions), nor T1 via the author's test.py: the independent run in row 4 reproduces
it.

## Mathematical checks (item 1)

- **Tvrzení 1 (a): correct.**
  - u ≤ √Z < 3^{(len₃a + α + W)/2} ≤ 3^W.
  - Lemma 2 gives s(u)s(y) ≥ W − len₃a − α − 1 ≥ W/2 + 1 under W ≥ 2(α + len₃a + 2).
  - Věta W on both factors with ψ increasing gives log₂(W/2) < τ + 2ψ(τ).
- **Tvrzení 1 (b): correct as written, but weaker than needed** (finding 5).
- **Composite a:** correct with τ_H, per divisor.
- **Tvrzení 2: correct.**
  - Věta 6′ (iii) holds at k = P(ℓ, r), using δ(a) ≤ r + 2 (Horner with leading digit 1) and (Q) monotone in T.
  - Věta 6′ also needs T ≥ 2^{t₀+2ψ(t₀)+1}, which max(…, T₀(c₀)) covers.
  - P + ℓ + 1 ≤ A(ℓ + r) for r ≥ 1, and hP1 holds. In the block family (ℓ, r) = (G(3+2n)+1, n+1), so linear T in ℓ, in
    δ(a) or in r gives **d = 1**, and degree e gives d = e.
  - (c) is right. One could add that Věta W forces δ(a) ≥ log₂(r+3) − ψ, so the "few δ" subfamily cannot be bounded-δ.
- **Correction of task item 3: right.** exp(c(log X)^{1/d}) needs polynomial T. Exponential T gives nothing through
  the lemma.
- **Lemma 3: correct** (H·3^K = xy + c, and C(H3^K) = L_K(H) + 3K ≥ C_*(H) + 3K).
  - Window [3K + C_*(a) − C(c), 3K + C(a) + 1] with Δ(a) + C(c) + 2 integers; 3 values for c = 1, Δ = 0.
  - The integer forms are equivalent to (Q) for every W ≥ 1, since 3 log₃(Z/a) − 3K ∈ (−0.5, 0) and
    3 log₃(Z/a) − 3β ∈ (0, 0.42) there (∈ (0, 0.18) for a ≥ 5).
  - So the data, which use W ≥ 1, test exactly the integer statements.
- **Rozbor a′: correct paper bound.** a′(9^M − 1) = 2(3^m+1)·R⁽²⁾_M, and C(R⁽²⁾_{2^t}) ≤ 6M − 6 + t, giving cost
  ≤ 3K + C(a′) + 2 + t − δ(a′) − 1.214. A violation occurs iff t < δ(a′) + 1.214; the numbers check (row 11).
- **Recommendation to bound len₃c in (Q⁻): sound.** Věta 6′ needs only len₃c′ ≤ 1.06(δ(a)+2) + 3.
