# T0046 red team — phase 2 (README, labels, proof text, scripts)

Reviewer: independent-context AI red team (same model family as the author). Date 2026-12-25.
Reviewed: `research/atlas2/T0046-product-heads/README.md` at commit `5eb61bb` (also the new rows R-0376/R-0377,
the RQ-15 and H-0014 updates and the paper paragraph from the same commit), `check_cubic.py/.txt`,
`lean/IntegerComplexity/Atlas2/Cubic.lean`. Phase 1 (`phase1.md`) was written before reading the README.

## Verdict

**Correct with fixes.** The theorem (Věta 1, `cubic_family`, `cubic_t`) and Důsledek 2 (`not_quadratic`) are
machine-checked, faithfully stated and consistent with all `PROVEN` results in RESULTS.md. The human-readable
proof (A)–(D), (α)–(δ2b) matches the Lean lemmas step by step; every numerical inequality in it is correct.
No MAJOR finding. The findings below are wording/justification fixes in the analysis parts (rozbor), a
strengthening of the stated lower bound for δ_st, and an improvement of the hypothesis `3q1+1 ≤ q2` to
`2q1+1 ≤ q2` (constant 9/512 → 1/54), which I checked in Lean in a scratch file.

## What I ran

| Run | Result |
|---|---|
| `python3 research/atlas2/T0046-product-heads/check_cubic.py` | 0.18 s; output byte-identical to `check_cubic.txt` (1475 zfull instances, 21 triples, OK) |
| `red-team/rt_cubic.py` (own, independent implementation; output `rt_cubic.txt`) | 62 s CPU, exit 0, 0 failures — details below |
| `red-team/rt_axioms.lean` (`lake env lean`) | axioms of the six new lemmas not in CheckAxioms ⊆ {propext, Classical.choice, Quot.sound}; a 15-line `example` proving the "arbitrarily large D" form of `not_quadratic` compiles |
| `red-team/rt_weak.lean` (`lake env lean`, 3.7 s) | `rt_cubic_family` with `2*q1 + 1 ≤ q2` and `rt_cubic_t` (K ≥ 4t³+2t², δ_st ≤ 6t+2) compile; axioms propext, Classical.choice, Quot.sound; no sorry |

`rt_cubic.py` (standard library only; numbers built from explicit base-3 digit positions, not from the
`rep`/`qTail` recurrences):
* **A.** Identities `c1c2 = c0`, `Uc0+1 = 3^h`, valuation of `Ua+1` exactly `h`, `s(b) = 1+n+2q1n+q2n`,
  `s(a) = 1+2q1+q2+2q1q2`; and for every `(m, i)` with `3^i | am+1`, `1 ≤ m ≤ U`, `1 ≤ i ≤ h`, the base-3 digit
  string of `Z` sliced at positions `ℓ1−i` and `ℓ2−i` gives exactly `W`, `c2m`, `3^ℓ1 m + c1 m` with the digit sums
  of `zfull`. n ≤ 4, q1 ≤ 2: 21 triples, **1475** instances (same count as the author); extended to n ≤ 5,
  q1 ≤ 3: 84 triples, 15 636 instances. All OK. → the `COMPUTATIONALLY VERIFIED` sanity check now has a second
  independent implementation.
* **B.** Worst-case enumeration of the free digit sums in (α), (β), (δ1a), (δ1b), (δ2a) for n ≤ 40, q1 ≤ 15, all
  admissible q2: 0 failures under the Lean hypotheses. Violating `q2+1 ≤ 2q1n` by one breaks (δ2a) (value n+1 < n+2);
  violating `3q1+1 ≤ q2` breaks (δ1b) only if `s(2m) = 1` were possible — it is not (parity, see finding 3).
* **C.** Adversarial, **not exhaustive** search for cheap peelings `3^j b = T + 3^v A y` (A ∈ {a1, a2, a}; near-quotients,
  digit truncations, random y) and two-level peelings, at the minimal ℓ1, ℓ2 allowed by the arithmetic hypotheses
  (the digit-sum part of `cubic_lower` does not need the seed thresholds), for (n,q1,q2) ∈ {(3,1,4), (3,1,5), (2,2,7),
  (4,1,4)} and the weakened-condition cases (2,1,3), (3,1,3); ≈1.6·10⁶ evaluations, 0 violations; smallest values found
  are well above the bounds (e.g. (3,1,4): β 16 ≥ 9, δ1a 16 ≥ 5, δ2a 10 ≥ 5, δ1b 8 ≥ 5, δ2b 58 ≥ 5).
* **D.** `not_quadratic` arithmetic for c ≤ 10⁵; `9t³+3t² ≥ (9/512)(8t)³`; integer optimisation of `q1q2n` under
  `2q1+q2+n+1 ≤ D`: ratio 0.01774 at D = 1600 → 4/225 = 0.01778 ✔ (n ≈ 5q1/2, q2 ≈ 3q1 ✔); with `2q1+1 ≤ q2`:
  0.01848 → 1/54 = 0.01852. README example (4,2,15): K ≥ 120, δ_st ≤ 24, T0044 best at 24 is 60 ✔.

## Claim-by-claim check of the README

| README item | Status claimed | Check |
|---|---|---|
| Věta 1: `K ≥ q1q2n`, `δ_st ≤ 2q1+q2+n+1`, arbitrarily large N | `FORMALLY VERIFIED` | ✔ exactly `cubic_family` |
| `cubic_t`: 9t³+3t², 8t+2; `K ≥ (9/512)(δ_st−2)³` | `FORMALLY VERIFIED` | ✔ (the 9/512 form is a one-line consequence, not a Lean statement — fine, see 11) |
| "Žádné prvočíslo ani certifikát" | — | ✔ |
| Důsledek 2 `not_quadratic` | `FORMALLY VERIFIED` | ✔ statement; "libovolně velká … D" see 7 |
| `K_max(8t+2) ≥ 9t³+3t²` | (formal) | ✔ restatement of `cubic_t` |
| `K_max(D) ≳ (4/225)D³` | rozbor | ✔ numerically (D); improvable to 1/54 (3) |
| bod 3 (why it escapes R-0374) | rozbor | ✔ mechanism; "(ii) je podstatný" slightly overstated (2) |
| bod 5 (r factors, quasi-polynomial) | rozbor, neověřeno | ✔ properly labelled; heuristic (q_k ~ 4^k ⇒ ∏q_k ≈ δ^{(log₄δ)/2}) plausible |
| novelty ("v přečtených zdrojích jsme … nenašli") | — | ✔ correctly hedged; "první v repozitáři nad kvadratickou" ✔ (R-0365/R-0366 are single instances or conditional) |
| Construction (ℓ1 ≥ 2h+n, ℓ2 ≥ ℓ1+2h+2n+2, b, s(b)) | — | ✔ matches `cubic_family`; non-explicitness of the ℓ2 threshold not stated (6) |
| (A)(i), (A)(ii), `C(a) ≤ S` | — | ✔ `prod_head` with G = n+2, H1 = n+2+q2, `hs2` |
| (B) wrap | — | ✔ `wrap_upper` |
| (C) table, `zfull`, `peel_m` | — | ✔ = `hal`, `hbe`, `hd1`, `hd2`; `zfull` needs ℓ1 ≥ 2h+n, ℓ2 ≥ ℓ1+h+n (implied) |
| (α) s(x) = 1+n+2q1n+q2n, W = 3^(h−i) | — | ✔ |
| (β) ≥ n+q1+q2+1 | — | ✔ |
| (δ1a) value n+q2n+1−2q1 | — | ✔ (needs only q2n ≥ 2q1+1) |
| (δ1b) value 2s(m)+1+q1s(m)−q1 | — | ✔ |
| (δ2a) value n+2q1n+1−q2 | — | ✔ uses exactly q2+1 ≤ 2q1n |
| (δ2b) D=0 / no borrow / borrow ≥ 2(e−P) ≥ 2n+4 | — | ✔ (two bounds left implicit, 8) |
| (D) assembly | — | ✔ `K_of_columns`, `3^(3ℓ1+3ℓ2) ≤ a³` |
| "Podmínky a kde se používají" | — | ✔ for this proof (but see 3) |
| "Okraj a1 musí být ≥ n+2+q2, protože …" | — | reason misstated (5) |
| Důsledek 2 proof `cD² ≤ 100ct² < (108c+108)t² ≤ 9t³` | — | ✔ |
| Srovnání table | — | ✔ |
| "R-0374 conjecture … je slučitelná (s(a)−δ_st(a) ≥ 2q1q2−q2 je velké)" | — | conclusion true, justification wrong (1) |
| Lean section (42 jobs, axioms, no sorry/native_decide) | `FORMALLY VERIFIED` | ✔ (phase 1); "všech nových vět" see 10 |
| "Jak reprodukovat" | — | path bug (9) |
| `COMPUTATIONALLY VERIFIED` sanity check | — | ✔ reproduced; see 12 |
| `PROVEN`: δ_st(N) ≥ 2q1 − o(1), → ∞ | `PROVEN` | ✔ correct, but see 4 (stronger bound, scope of "→ ∞") |
| "Neověřujeme těsnost (K může být > h)" | — | ✔ honest |

## Findings

No MAJOR findings.

### Medium

1. **Justification of "the R-0374 conjecture is compatible with Věta 1" is invalid as written**
   (README l. 138–139: "s Větou 1 je slučitelná ($s(a)-\delta_{st}(a)\ge2q_1q_2-q_2$ je velké)"; same claim without reason in
   R-0377 and RESEARCH_LOG). A large `s(a) − δ_st(a)` does not by itself give `K(N) < (δ_st(N)+s(a)−δ_st(a))²/8`: we only know
   `K(N) ≥ q1q2n` and `δ_st(N) ∈ [2q1+q2−o(1), 2q1+q2+n+1]` (finding 4); e.g. q1 = 1, q2 = 4, n ≥ 8 gives `K ≥ 4n ≥ 32`, while
   with δ_st(N) at its proven lower end (≈ 6) the right side is ≈ (6+9)²/8 ≈ 28. The correct reason is that the **premise of
   the conjecture fails**: it is about heads with a gap `≥ s(b)` (T0044 l. 112: "stabilní hlavou s okrajem ≥ s(b)"), but for
   `a = a1a2` the split `a1·a2` costs at most `C_*(a) + q2` (Lean: `prod_head` part 2), so no `Gap a H` with `H ≥ q2` exists,
   while `s(b) = 1+n+2q1n+q2n > q2`. (In fact no `Gap a H` exists at all, since `C_*(a) = C_*(a1)+C_*(a2)`, finding 4.)
   Also the numeric bound is loose: `s(a) = 1+2q1+q2+2q1q2` exactly (checked in `rt_cubic.py` A), so
   `s(a) − δ_st(a) ≥ 1+2q1q2`. **Fix:** replace the parenthesis by "(předpoklad domněnky — okraj hlavy ≥ s(b) — součinová
   hlava nesplňuje: rozklad a1·a2 stojí nejvýš C_*(a)+q2 < s(b))".

2. **"Kubická rodina potvrzuje, že předpoklad (ii) v R-0374 je podstatný"** (README l. 136–137; R-0377 "(ii) is essential";
   paper update "The seed assumption is essential") is slightly overstated. R-0374's consequence needs (i) *and* (ii); the
   cubic family violates its conclusion and violates (ii), but (i) — "the minimum of the columns is attained by a single
   wrap with 3 ∤ T" — is not proven for it (only `K(N) ≥ h` and that column h costs ≤ z are known). What is shown: (i) and
   (ii) cannot both be dropped, and the carry lemma holds with equality at the wrap. **Fix:** "… ukazuje, že předpoklady
   (i), (ii) nelze vypustit; (ii) zde prokazatelně neplatí (je-li minimum nabyto obalem v kroku h, což je pravděpodobné, ale
   nedokázané, je podstatný právě (ii))".

### Minor

3. **Improvement: `3q1+1 ≤ q2` can be weakened to `2q1+1 ≤ q2`** (README l. 117–118 "Podmínky…", Věta 1, `cubic_family`).
   `s(x) ≡ x (mod 2)` (since 3 ≡ 1), so `s(2m)` is even and `≥ 2` for `m ≥ 1`. In (δ1b) this gives
   `s(T)+s(T1) ≥ s(m)+2q1+q2s(m)+1−2q1(s(m)+1) = s(m)(q2−2q1+1)+1 ≥ s(m)+2` as soon as `q2 ≥ 2q1+1`; (δ1a) needs only
   `q2n ≥ 2q1+1`. Checked in Lean: `red-team/rt_weak.lean` is a verbatim copy of `cubic_lower`/`cubic_family` with the
   hypothesis changed and four lines replaced (one in (δ1a), three in (δ1b); checked with `diff` against `Cubic.lean`),
   plus the new lemmas `s_mod2`, `two_le_s_two_mul`; it compiles with the standard axioms. On the line q1 = t, q2 = 2t+1, n = 2t:
   **K ≥ 4t³+2t², δ_st ≤ 6t+2, i.e. K ≥ (δ_st−2)³/54** (`rt_cubic_t`), and the asymptotic constant becomes
   **1/54 ≈ 0.01852** instead of 4/225 ≈ 0.01778 (the AM-GM optimum 2q1 = q2 = n becomes admissible, so 1/54 is optimal for
   `K = q1q2n` against `2q1+q2+n`). Not an error in T0046; recommended to adopt (move into `Cubic.lean`) or record.

4. **Lower bound for δ_st along the family can be stated much more sharply** (README l. 185–186, R-0376 parenthesis).
   ℓ2 ≥ k0 ≥ the `trajectory` threshold of `(a1, c2a1)` (k0 contains the `stable_bound` threshold), so
   `C_*(a) = 3ℓ2 + min_j F(a1, 3^j c2a1)`. `F_gen_lower` with `G = q2`, `H = n+2+q2` applies: `s(c2a1) = q2+2q1q2`, and for
   every peeling `3^j c2a1 = T + 3^v a1 y`, `s(T)+s(y) ≥ s(c2a1) − 2q1 s(y) ≥ q2` (if `s(y) ≤ q2`; trivial otherwise). Hence
   `C_*(a) = C_*(a1)+C_*(a2) = S` exactly and `δ_st(N) ≥ 2q1+q2 − o(1)`, so `δ_st(N) ∈ [2q1+q2−o(1), 2q1+q2+n+1]`.
   Uses: it shows the family is cubic in the true δ_st (≥ 5t+1−o(1) on the t-line), and it is what makes consistency with
   R-0344 (H-0008 for δ_st < 4.61, so K ≤ 7 there) visible for q1 ≤ 2 (members have K ≥ 12, and now δ_st ≥ 6 − o(1)).
   Also "δ_st(N) → ∞ podél rodiny" holds on the t-line (q1 → ∞); for fixed q1, q2 and n → ∞ the stated bound does not grow
   (there `δ_st → ∞` follows only from R-0358 since K → ∞). **Fix:** state the sharper bound (label `PROVEN`, not
   formalized) and say which sub-family "→ ∞" refers to.

5. **Reason for the gap `n+2+q2` of a1 is misstated** (README l. 120–121: "protože … $C_*(a)$ může být až o $q_2$ menší").
   In `prod_head` the cheap cofactor `f = (3^ℓ2+c2)·i` is only guaranteed `C_*(f) ≥ 3ℓ2 + C_*(i)` (`stable_bound`), i.e.
   without the `s(c2) = q2` that `a2` itself costs; the gap of a1 must pay that `q2` on top of `G = n+2` (hypothesis
   `G + s c2 ≤ H1`). (Since `Gap` is strict, `H1 = n+1+q2` would already suffice — irrelevant slack.)

6. **Non-explicit threshold not stated** (README l. 60 and l. 154: "ℓ1, ℓ2 leží nad explicitními prahy seedu"). ℓ2 must
   also exceed the `prod_head` threshold k0, which is **not explicit** (`Ev` from `stable_bound`/`trajectory` and
   `Ev.bound`); k in `K_of_columns` is non-explicit too (as in T0044). R-0376 says this correctly ("explicit/Ev thresholds").
   **Fix:** "… nad explicitním prahem seedu a nad neexplicitním prahem `prod_head`".

7. **"Pro každé c existují libovolně velká N a D"** (README l. 23; R-0377). `not_quadratic` gives, for each c and X, one
   `D = 8(12c+12)+2`. The stronger form (also `D ≥ Y`) is true and follows from `cubic_t` with `t = 12c+12+Y`; I checked it as a
   15-line `example` in `red-team/rt_axioms.lean` (compiles). **Fix:** either "pro každé c a X existuje N ≥ X a D" or add the
   strengthened statement to `Cubic.lean`.

8. **(δ2b) text omits two bounds** (README l. 110–113). Borrow case: the run of `e−P` twos needs `c2T1' − L < 3^P`, which holds
   because `c2T1' ≤ c2·H < 3^h·3^(ℓ1+n) = 3^P` (Lean `hT1R`, `hcR`). No-borrow case: the block split needs
   `L − c2T1' < 3^e` (from `L < 3^P ≤ 3^e`). Add one sentence.

9. **"Ve dvouúrovňovém případě (β) a (δ*) se cena $C_*(a)\ge S-q_2$ doplácí ciferným součtem"** (README l. 89–90). The
   deficit `q2` is paid in (α) and (β) (path stops at, or peels, the whole head); in (δ1*), (δ2*) the cost is
   `C_*(a1)+C_*(a2) = S` directly and digits must supply only `n+2`. **Fix:** "(α) a (β)".

10. **Reproduction block** (README l. 173–177): after `cd lean && …` the next line `python3 research/…` runs in `lean/` and
    fails. Use `(cd lean && lake build && lake env lean scripts/CheckAxioms.lean | tail -14)`.

11. **"`#print axioms` všech nových vět"** (README l. 168): `CheckAxioms.lean` prints 14 of the 20 new declarations. The other
    six I checked (`rt_axioms.lean`): `rep_s` [propext, Quot.sound], `rep_add` [propext, Classical.choice, Quot.sound],
    `rep_lt` [propext, Quot.sound], `rep_mod` [propext], `qTail_rep`, `c0_eq` [propext, Classical.choice, Quot.sound]. Either add
    them or write "hlavních vět (ostatní tranzitivně)". Likewise the `9/512` inequality and the `K_max(8t+2)` line are immediate
    consequences, not Lean statements — fine under `FORMALLY VERIFIED` but could say "(okamžitý důsledek)".

12. **Wording of scope** (README l. 13: "$K$ roste aspoň kubicky v $\delta_{st}$"; l. 46: "T0044 … dokázal, že jednoduchá
    konstrukce víc nedá"). Add "na nekonečné rodině" (it is a statement about K_max(D), not about all n), and "za předpokladů
    (i), (ii) z R-0374" (the T0044 barrier is `PROVEN` only under them).

13. **Evidence record for the sanity check** (README l. 156, 184; R-0376). `COMPUTATIONALLY VERIFIED` per CLAUDE.md §4 asks for
    an experiment record; here it is a < 1 s note-level check (same practice as T0044), acceptable. A second independent
    implementation now exists (`red-team/rt_cubic.py`, reproduces 1475 and extends to 15 636 instances) and can be cited.

## Consistency (repeated from phase 1, confirmed after reading the README)

R-0358 (K ≤ 2^(δ_st+O(log))), R-0372/R-0373 (quadratic, not_linear), R-0374 (lemma: equality at the wrap; consequence not
applicable since (ii) fails), R-0344 (needs finding 4 for q1 ≤ 2), R-0311/R-0314/R-0366: no `PROVEN` statement is contradicted.

## Files

* `red-team/phase1.md` — phase-1 verdict (written before reading the README).
* `red-team/phase2.md` — this file.
* `red-team/rt_cubic.py`, `red-team/rt_cubic.txt` — independent check (A–D) and its output (`python3 -I rt_cubic.py`, 62 s).
* `red-team/rt_axioms.lean` — axioms of the six unlisted lemmas; strengthened `not_quadratic` form as an `example`.
* `red-team/rt_weak.lean` — weakened condition `2q1+1 ≤ q2`, `rt_cubic_family`, `rt_cubic_t` (K ≥ (δ_st−2)³/54).
  Run both from `lean/`: `lake env lean ../research/atlas2/T0046-product-heads/red-team/<file>.lean`.
