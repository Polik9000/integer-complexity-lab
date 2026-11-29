# EXP-0007 agent report: mathematical auditor (round 1)

Scope: the mathematical soundness of Architecture D (`ICLCert.K`, EXP-0006), from the definitions
(`IntegerComplexity/Basic.lean`) through Selfridge, Theorem C, the sum cut-off, the product rule over a
factorisation, Pratt/Lucas, the two strong inductions, to `finalOK`. Work files: `/tmp/claude-0/agents/math-auditor/`.

## 1. Summary

- I found **no soundness defect**. Every rule used by `claimChk`, `primeChk`, `lbK` and `finalOK` re-derives
  correctly on paper. The Lean proofs match the paper argument step for step (SOURCE-READ). I also re-implemented the checker in Python and tested it (MEASURED, §3).
- `LowerBound n k` is exactly `k ≤ ‖n‖` for A005245. There is no off-by-one. `TargetM61` is literally `‖2^61−1‖ ≥ 127`.
- The guards `v < m` (claims) and `q < p` (primes) are what the induction proofs use. In the checker as written they are **never the binding
  constraint on the arguments that matter**: every `lb` argument the claim rules need is already `< m`, and every prime that matters for Lucas divides `p−1`, so it is `< p`.
  They are proof conveniences, not extra restrictions. They are also harmless.
- The checks that carry the soundness argument are `inP` on the factor primes, `inP` on the Lucas `qs`, and `fprod f = m`. Mutation tests show that dropping either `inP` check makes the checker accept false statements (933 false claims for m ≤ 1500; a Fermat pseudoprime accepted as a prime). Sortedness is **not** needed for soundness. Exponent 0, repeated primes and trailing zero digits are harmless.
- Duplicate BST keys cannot cause unsoundness. `find?` returns only an entry whose key equals the query (`find?_mem`), and `allB` checks *every* entry (`toL` enumerates all nodes). So any entry that `find?` can return has been checked.
- The remaining risk is outside the mathematics: the kernel's GMP-accelerated `Nat` operations, the meta-level loader, and the fact that CI only *prints* `#print axioms`. These are listed for the other specialists.

## 2. Findings table

| ID | Severity | Claim | Evidence | Location | Suggested fix |
|----|----------|-------|----------|----------|---------------|
| MA-1 | cosmetic | The `v < m` guard in `baseK`/`lbK` never filters a query the claim rules depend on. `sumsFrom` calls `lb` only for `1 ≤ x`, `2x ≤ m`, so `x, m−x ≤ m−1`. `prodsK` needs `lb` only for `2 ≤ d`, `d² ≤ m`, so `d, m/d < m`. The guard matters only for the large divisors `d > √m`, whose `lb` value is discarded. | SOURCE-READ Core.lean:113-122, Checker.lean:110-115. MEASURED T5 (0 of 398 claims queried a key ≥ m) | Core.lean:86-89 | Leave the guard; it makes `claims_valid` a plain strong induction. Say in the docs that it costs nothing on honest data. |
| MA-2 | cosmetic | `q < p` in `primeChk` is likewise implied for every `q` that affects soundness: `stripAll_sound` only needs primality of entries that divide the current remainder, and these divide `p−1 < p`. Non-dividing `qs` entries are inert. | SOURCE-READ Core.lean:129, Sound.lean(ICLCert):181-208 | Core.lean:129 | None. |
| MA-3 | audit-integrity (low) | Soundness depends essentially on `inP P` for (a) every factor prime and (b) every Lucas `q`. Removing (a) accepts 933 false claims `‖m‖ > ‖m‖` for m ≤ 1500 (first: `‖6‖ > 5` with `fac = [(6,1)]`). Removing (b) accepts the Fermat pseudoprime 68101 = 11·41·151 with `a = 2, qs = [68100]`. The Lean proof requires both checks, so this is not a bug. It identifies the lines a code reviewer must never weaken. | MEASURED T4, T6 | Core.lean:120, 129 | Add a comment at those two lines, and if possible a negative Lean test (e.g. `claimChk … 6 5 (6 + 2^64) = false`). |
| MA-4 | cosmetic | `unpack` stops when the remaining number is 0. A trailing `(p, 0)` pair is therefore dropped silently: it becomes `[p]` and `pairs` drops the odd element. Interior zero digits are kept. This is harmless for soundness, because the decoded list is the one checked, and `fprod`/divisor completeness do not need exponents ≥ 1, distinct primes or sorted order. | MEASURED (`pack[2,1,3,0] → [(2,1)]`), SOURCE-READ Sound.lean(ICLCert):123-133 | Core.lean:73-78 | Generator: reject exponent 0. |
| MA-5 | audit-integrity (outside math) | The trust base also includes the Lean kernel's GMP acceleration of `Nat.pow/mul/div/mod/land/shiftRight/blt/beq` on literals. Every `decide +kernel` here relies on it, and `#print axioms` does not show it. | ENGINEERING ASSUMPTION | all `decide +kernel` | Keep the multi-checker replay (leanchecker / nanoda / con-leche, as done for k=20) for the k=61 run. Note the dependency in the trust statement. |
| MA-6 | audit-integrity (outside math) | CI runs `#print axioms` but does not fail if an unexpected axiom appears. | SOURCE-READ ICLCert/CI.lean, .github/workflows/ci.yml:46-48 | CI | Add a script that greps the axiom list and fails on anything outside {propext, Classical.choice, Quot.sound}. (The other specialists will likely cover this.) |

No finding of severity *soundness*.

## 3. Counterexample attempts and commands

**Python re-implementation** (`/tmp/claude-0/agents/math-auditor/kpilot_py.py`). It mirrors `Core.lean` and `ICLCertCore.lean`, including fuel,
`guessK`/`startK`, `unpack`, `pairs`, `divisorsOf` and short-circuit evaluation. Ground truth is a plain O(n²) DP for ‖n‖.
Command: `cd /tmp/claude-0/agents/math-auditor && python3 -I tests.py 1500` (0.37 s). MEASURED output:

```
T1 greedy-max: soundness violations [] count 0 | not-tight 0 []
T2 false claims (m, ||m||) accepted with correct factorization: 0
T3 false claims accepted via factorization variants (incl. with sortedLt removed): [] 0
T4 MUTANT(no inP): false claims accepted: 933 [(6, 5), (8, 6), (9, 6), (12, 7), ...]
T5 claims where a lookup key >= m was evaluated: [] 0
```

- T1 is the strongest attack available with honest primes. For each m = 2..1500, in increasing order, it takes the *largest* j
  the checker accepts, given the strongest table built so far. The result: j_max = ‖m‖ − 1 exactly, for every m. The checker
  never over-claims, and it is tight.
- T3 tries extra `(97,0)`, `(2,0)`, exponents split into repeated primes, reversed order, and `(1,e)` pairs, both with and without
  `sortedLt`. No false claim is accepted. `(1,e)` fails because 1 can never be in `P` (`tdPrime 1 = false`).
- `python3 -I t6.py`, MEASURED:
  `primeChk` on 68101 (a = 2, qs = [68100]): real → False; mutant without `inP q` → True.
  p = 65536 with qs = [3,5,17,257] fails for every a < 200 (expected: the units mod 2^16 have exponent 2^14, so a^65535 ≡ 1 forces a = 1).
  65537: a = 3, qs = [2] → True; a = 0 → False; qs = [] → False.
  `tdPrime` equals naive trial division on all n < 65536.
  `startK`+`selfFrom` equals the exact least r with v³ ≤ 3^r on 20,000 random v < 2^62.

**Lean experiment** `/tmp/claude-0/agents/math-auditor/X.lean`: `#print axioms kcert_sound`, the pinned-target restatement
of `kp20_lb`, and small negative/positive `decide +kernel` tests: false claim `‖6‖>5` rejected, duplicate-key tree rejected,
6 as a "prime" factor rejected, 65536 not certifiable, 65537 certifiable. Command:
`cd lean-cert; flock /tmp/claude-0/agents/heavy.lock python3 /tmp/claude-0/agents/runlimited.py 600 6000 -- lake env lean /tmp/claude-0/agents/math-auditor/X.lean`.
Result: see §6 (it was queued behind the K40 baseline build holding the lock).

## 4. What I checked and found no problem with (re-derivations)

1. **Definitions** (SOURCE-READ Basic.lean:18-74). Every parenthesised {1,+,×} expression is a binary tree with leaves 1,
   which is `Expr`. `ones` counts the leaves. So `LowerBound n k ⇔ ∀ e, eval e = n → k ≤ ones e ⇔ k ≤ ‖n‖`: the minimum exists
   because `upperBound_self` gives a nonempty set for n ≥ 1. ℕ has no overflow, and no other operations are allowed. `LowerBound 0 k` is vacuous, but the targets are ≠ 0.
   `TargetM61` uses the literal 2305843009213693951 = 2^61 − 1 (MEASURED in Python) and 127, so it states ‖N‖ ≥ 127 exactly.
   Target.lean imports only Basic, and the audit theorem is checked against it by kernel defeq.
2. **Selfridge** (Selfridge.lean). The claim is: for every e, eval(e)³ ≤ 3^ones(e), via E(k) = max value with k ones.
   E(1..4) = 1,2,3,4 and E(k+3) = 3E(k) for k ≥ 2. E(k)³ ≤ 3^k: 1 ≤ 3, 8 ≤ 9, 27 = 27, 64 ≤ 81, and the recursion multiplies both sides by 27.
   E is superadditive and supermultiplicative, which gives eval ≤ E(ones) by induction.
   `lowerBound_of_cube`: if ‖m‖ ≤ j then m³ ≤ 3^‖m‖ ≤ 3^j. So 3^j < m³ ⇒ ‖m‖ ≥ j + 1. The direction is correct.
   `selfFrom`/`startK` only raise r after checking 3^r < v³ (r+1 is then a valid bound). The `guessK` result is used only after the same check.
3. **Sum cut-off** (Checker.lean:110-137, Selfridge.lean:149-156). For e = a + b with values x ≤ m − x:
   ones ≥ ‖x‖ + ‖m−x‖, and by Selfridge (x(m−x))³ ≤ 3^(ones a + ones b). So (x(m−x))³ > 3^j ⇒ ones > j. Only splits with
   (x(m−x))³ ≤ 3^j need table refutation. x(m−x) is nondecreasing on 1 ≤ x ≤ m/2, so the first x outside the cut-off
   (or with 2x > m) ends the loop correctly. This is `mul_sub_mono`. Fuel m suffices: x reaches m/2 + 1 within m steps. Fuel 0 returns false, which is safe.
4. **Theorem C** (Checker.lean:35-92), re-derived by induction on e. `one`: eval 1 ≠ m ≥ 2.
   `add`: as in item 3, with lb(x), lb(m−x) sound because both are < m.
   `mul`: if one factor has value 1, the other has value m, and the induction hypothesis plus ones ≥ 1 gives ones ≥ j + 2.
   Otherwise the values are d ≤ m/d with 2 ≤ d, d² ≤ m, d | m, and the product rule hypothesis applies.
   The hypotheses `hs`/`hp` are exactly what `sumsFrom`/`prodsK` provide.
5. **Product rule over `divisorsOf`** (ICLCert/Sound.lean:114-147). `mem_divisorsOf` needs only that each listed p is prime
   (`Nat.dvd_prime_pow`) and that `fprod f = m`. Distinctness, sortedness and exponents ≥ 1 are not needed. f = [] gives fprod = 1 ≠ m.
   `claimChk` checks `2 ≤ m`, `sortedLt`, `inP` for each prime (prime via `PValid`), and `fprod f == m`. That suffices.
6. **Pratt/Lucas** (Core.lean:125-130, Mathlib `lucas_primality`, LucasPrimality.lean:40). Mathlib's statement needs
   a^(p−1) = 1 and a^((p−1)/q) ≠ 1 for every prime q | p−1. It also rules out p ∈ {0,1} by itself.
   `stripAll (p−1) qs = 1` with all qs prime ⇒ every prime divisor of p−1 is in qs (`stripAll_sound`). The strip fuel of 128 exceeds log₂(p) for p < 2^128. `powMod` equals `b^e % m` for any fuel (`powModAux_eq`).
   p < 65536 goes to `tdPrime` (correct by exhaustive test). p = 2 is in that branch. p = 65536 enters the Lucas branch, which cannot pass for a composite.
   a = 0 fails a^(p−1) ≡ 1. Empty qs needs p − 1 = 1, i.e. p = 2, which is not in this branch.
7. **Inductions** (KPilot/Sound.lean:91-183). `primes_valid` uses the IH exactly for q with `q < p` (from `Nat.blt`) and `find?` hit.
   `claims_valid` uses the IH for w < m via `lbK_sound` with bound m. `find?_mem` returns the *queried* key (`Nat.beq` true ⇒ equal).
   So a lookup never returns another key's entry, and duplicates are irrelevant: `allB` covers every node, `split` nodes carry no entries,
   and the `toL`/`Mem` equivalence is proved.
   `finalOK` with bound N + 1 is sound because `GValid` is already global at that point.
8. **Generator semantics** (SOURCE-READ gen_kpilot.py:38-56). It keeps the maximal j per m together with that record's factorisation.
   Small primes are inserted with (a, qs) = (0, 0) and pass via `tdPrime`. Neither choice affects soundness, because the Lean theorem quantifies over all trees.
   The `Gc*_all`/`allB_split` assembly is checked against the full `G`/`P` constants by the kernel, because the lookup tables are arguments to `claimChk`/`primeChk`.

## 5. Open questions

- I did not read the Mathlib proof of `lucas_primality` beyond its statement. I rely on Mathlib and its cache, which R-0009/R-0011 already state.
- The correctness of the kernel's GMP `Nat` extension (MA-5) is not something I can check here.
- Completeness at k = 61 (fuel 16 in `selfFrom`, 9-step `guessK` capped at 512, `unpack` fuel 64) is fine by analysis for v < 2^62:
  r ≤ 117 < 512, and at most 15 distinct primes means 30 digits ≤ 64. Failures here could only cause rejection, never unsoundness.

## 6. Lean experiment result

MEASURED (command in §3; 3.5 s CPU, peak 2.8 GB, rc = 0; 9 min wall spent waiting for the lock):

```
'ICLCert.K.kcert_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'kp20_lb' depends on axioms: [propext, Classical.choice, Quot.sound]
```

All `example`s were accepted by the kernel with no error:
- `kp20_lb : TargetK20`;
- the honest 5-entry table with `‖6‖ > 4` gives `allB = true`;
- the same table with the false `‖6‖ > 5` gives `allB = false`;
- a tree that holds both a true and a false entry under the duplicate key 6 gives `allB = false`;
- `claimChk … 6 5 (6 + 2^64)` (6 listed as its own prime factor) is `false`;
- `primeChk` on 65536 with qs = [3,5,17,257] is `false` for every a < 50;
- `primeChk` on 65537 with a = 3, qs = [2] is `true`.

So the kernel checker behaves the same way as the Python model on these edge cases.
