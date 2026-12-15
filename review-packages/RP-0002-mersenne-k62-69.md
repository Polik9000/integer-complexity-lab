# RP-0002: Exact integer complexity of 2^k − 1 for k = 62..69, with lower-bound certificates

> Review package for an independent reviewer. Self-contained: you shouldn't need any
> other conversation. Repository: integer-complexity-lab (path references are relative to its root).
> Prepared 2026-12-14 from branch state `ef56438` + this package's commit. **Sent 2026-12-14** to two researchers from the integer-complexity community (§8); no review received yet (status 2026-12-15).
> The same certificate method also underlies our claim ‖2^61 − 1‖ = 127 (RESULTS R-0007), so a review of §4 covers that too.

## 1. Exact claims under review

‖n‖ is the least number of 1s in an expression for n using only `1`, `+`, `*` and parentheses (OEIS A005245).
A(k) = ‖2^k − 1‖ − 2k.

| ID | Claim | Our status |
|----|-------|-----------|
| C1 | ‖2^k − 1‖ = 128, 130, 132, 135, 137, 140 for k = 62, 63, 64, 65, 66, 67 | `COMPUTATIONALLY VERIFIED` (R-0203) |
| C2 | ‖2^68 − 1‖ = 141 and ‖2^69 − 1‖ = 144 | `CONJECTURE` (R-0204); the upper bounds ≤ 141, ≤ 144 are `COMPUTATIONALLY VERIFIED` (R-0205) |
| C3 | ‖2^64 − 1‖ = 132 is the case k = 6 of Iraids et al. 2012, Observation 2 (‖2^(2^k) − 1‖ = 2·2^k + k − 2, stated there for k ≤ 5); Iraids' Cor. 2 bound A(k) ≤ ⌊log₂ k⌋ + H(k) − 3 is attained at k = 64..67 and at no k in 40..63 | `COMPUTATIONALLY VERIFIED` + `LITERATURE` (R-0207) |

None of these is `PROVEN`: "proven" would need a reviewed proof of the method (§4) and a reviewed checker, which is what we ask you for.

## 2. What we ask you to do

1. **Check the mathematics of the certificate (§4, steps 1–5).** Is Theorem C sound? Is the decomposition lemma (step 2) correct as stated? Is anything missing for m that are prime, prime powers or have few divisors?
2. **Read one checker** (`research/EXP-0004-independent-proof-audit/tools/check_lower_strict.py`, ≈ 200 lines, standard library only) against the spec (`research/2026-11-25-certificate-architecture.md` §5). Could it accept a certificate for a false claim? We are particularly interested in the order/induction argument (a claim may only use claims for smaller values) and the divisor enumeration from the claimed factorization.
3. **Check the upper bounds yourself** (appendix A): each expression should evaluate to 2^k − 1 and contain exactly v ones. This needs only a big-integer calculator.
4. **Literature:** do you know any published value of ‖2^k − 1‖ for k ≥ 40, or a statement of Iraids' Observation 2 for k ≥ 6, or a proof that Cor. 2 is tight at k = 2^j? We found none (searches in EXP-0004, RQ-6), which is not proof of absence.
5. **Labels:** do you agree that C2 must stay `CONJECTURE` until it has a certificate, while C1 may be called `COMPUTATIONALLY VERIFIED`? Point out anything we overstate.

## 3. Definitions and context

- **Selfridge's bound (Lemma 1).** An expression with j ones has value ≤ 3^(j/3). So ‖m‖ ≥ λ(m) := min{ j : m³ ≤ 3^j }. Source: Selfridge, reported in Guy 1986; Iraids et al. 2012, Thm 1. Our proof: `research/proof-exact-search.md`.
- **Iraids et al. 2012** (*Sci. Papers Univ. Latvia* 787, 153–179; arXiv:1203.6462), read from the source 2026-12-14 (`research/lit-Iraids2012.md`):
  - Table 3 gives A(n) for n ≤ 39 (from their exhaustive computation of ‖n‖ for n ≤ 10¹²). Our programs reproduce all 38 values (R-0200).
  - Cor. 2 (Balodis): for n > 1, ‖2^n − 1‖ ≤ 2n + ⌊log₂ n⌋ + H(n) − 3, H(n) = binary Hamming weight (definition verbatim).
  - Observation 2: "For all 0 ≤ k ≤ 5, ‖2^(2^k) − 1‖ = 2·2^k + k − 2", preceded by "it seems, the upper bound … is exact for all n = 2^k, k > 0". As printed it fails at k = 0 (‖1‖ = 1, formula gives 0); for n = 2^k the Cor. 2 bound is exactly 2·2^k + k − 2, so Observation 2 says Cor. 2 is tight at n = 2^k.
- **He 2024** (SOSA 2024; arXiv:2308.10301) gives a single-target algorithm; his public C++ code (GitHub `hqztrue/integer_complexity`, commit `742e8c5`, GPL) is our second solver.

## 4. Mathematical reasoning

A value v = ‖n‖ needs (U) an expression with v ones and (L) a proof that no expression has ≤ v − 1 ones.

**(U)** Appendix A lists one expression per k; `certificates/verify.py` parses it with our strict parser (no `eval`) and checks the value and the count. We also re-checked all eight with an independent 20-line script based on Python's `ast` (only `1`, `+`, `*` allowed), 2026-12-14: all correct.

**(L) Lower-bound certificate.** A claim G(m, j) means ‖m‖ > j. Full specification: `research/2026-11-25-certificate-architecture.md` (inlined in the flattened package).

1. *Lemma 1 (Selfridge)* as above; also ‖m‖ ≥ 1.
2. *Lemma 2 (decomposition).* For m ≥ 2, an expression for m **with the fewest ones** is a sum x + y (1 ≤ x ≤ m/2) or a product d·e (2 ≤ d ≤ e, de = m) of two expressions, because a factor equal to 1 could be dropped. Hence ‖m‖ = min over these splits of the sum of the two complexities. (An earlier wording claimed this for every expression; that is false, e.g. (1+1)·1, and was corrected after review EXP-0005.)
3. *Fact S (sum cut-off).* If ‖x‖ + ‖y‖ ≤ j then (xy)³ ≤ 3^j by Lemma 1; x(m − x) increases on 1 ≤ x ≤ m/2, so only x before the first failure of (x(m − x))³ ≤ 3^j need checking.
4. *Theorem C.* Let LB satisfy LB(v) ≤ ‖v‖ for all v. If, for m ≥ 2, (a) LB(x) + LB(m − x) > j for all x with 1 ≤ x ≤ m/2 and (x(m − x))³ ≤ 3^j, and (b) LB(d) + LB(m/d) > j for all divisors 2 ≤ d ≤ m/d, then ‖m‖ > j. *Proof:* every optimal split is covered by Fact S, (a) or (b).
5. *Checker induction.* The checker reads records in order. LB(v) = max(1, λ(v), j + 1 for the largest accepted claim G(v, j)) (plus the base-table value for v ≤ T; in the certificates of this package T = 1, i.e. the only table entry trusted is ‖1‖ = 1: "table-free"). Every child value is smaller than its parent, so by strong induction on m every accepted claim is true. The divisors in (b) come from a claimed prime factorization of m whose product is checked and whose primes carry Pratt certificates (Lucas test, exact integers); so the divisor list is complete.
6. *Top claim.* The last claim must be G(2^k − 1, v − 1), pinned on the command line (target, claim, SHA-256 of the table).

**Evidence per k (from `experiments/EXP-0008-mersenne-k62plus/results.jsonl`):**

| k | v | He's solver | our solver | certificate accepted by `check_lower.py` v2 and `check_lower_strict.py` | tampered copy (root raised to > v) rejected by both | expression checked |
|---|---|---|---|---|---|---|
| 62..67 | 128, 130, 132, 135, 137, 140 | yes | yes | yes | yes | yes |
| 68, 69 | 141, 144 | yes | yes | **not generated** (budget) | — | yes |

The two solvers share the mathematical method (Selfridge-pruned exhaustive split search), so their agreement is weaker evidence than two different methods. The certificate is what removes trust in the solvers: a bug in a solver can only produce a certificate that fails to check.

**C3** is arithmetic on these values: for k = 64, 2·2^6 + 6 − 2 = 132; the bound ⌊log₂ k⌋ + popcount(k) − 3 equals A(k) for k = 64, 65, 66, 67 (4, 5, 5, 6) and exceeds it for every k = 40..63. The values for k = 40..61 are certified in the same way (R-0201; k = 40..54 added 2026-12-14, rows in `experiments/EXP-0008-mersenne-k62plus/results_k40-54.jsonl`).

## 5. Relevant files

| Path | Role |
|------|------|
| `research/2026-11-25-certificate-architecture.md` | Specification of the certificate and the checker (normative), incl. Lemma 2 correction and v2 rules |
| `research/proof-exact-search.md` | Proofs of Lemma 1 and the correctness argument of the search |
| `research/EXP-0004-independent-proof-audit/tools/check_lower_strict.py` | Second checker, written from the spec, standard library only |
| `certificates/lower/check_lower.py` | First checker (v2, hardened in EXP-0005) |
| `research/EXP-0004-independent-proof-audit/tools/gen_table_free_cert.py` | Generator of the table-free certificate (not trusted) |
| `certificates/verify.py`, `algorithms/expression.py` | Upper-bound check and strict parser |
| `experiments/EXP-0008-mersenne-k62plus/README.md`, `results.jsonl`, `run_k.py` | Experiment record, raw results, per-k driver |
| `research/lit-Iraids2012.md` | Verbatim quotes from Iraids et al. 2012, PDF hashes |
| `appendix-data.md` (this directory) | Table k = 55..69 with body hashes, and the eight upper-bound expressions |

The flattened file `review-packages/RP-0002-mersenne-k62-69.md` inlines the README, the appendix, the spec, the proof note, both checkers, `verify.py` and `expression.py`.

## 6. Reproducibility

Code version: the commit of this package (branch stacked on `claude/exp-0008-mersenne-k62plus-fcs7gl`); per-k run commits are in the `commit` field of `results.jsonl`. Environment of the runs: 4-core cloud container, 15 GB RAM, Linux 6.18, Python 3.13.18, gcc 13.3.0.

```bash
# upper bounds only (seconds, no setup):
python3 - <<'PY'
import json, subprocess, sys, tempfile, os
for l in open("experiments/EXP-0008-mersenne-k62plus/results.jsonl"):
    r = json.loads(l)
    if r["k"] < 62: continue
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
    json.dump({"id": f"M{r['k']}", "n": r["n"], "ones": r["v_exact"], "expression": r["ub_expression"]}, f); f.close()
    print(subprocess.run([sys.executable, "certificates/verify.py", f.name], capture_output=True, text=True).stdout.strip()); os.unlink(f.name)
PY
# full pipeline for one k (k = 62: ≈ 19 CPU-min; k = 67: ≈ 66 CPU-min):
W=/path/to/work; mkdir -p $W
gcc -O2 -o $W/complexity_table algorithms/c/complexity_table.c
$W/complexity_table 100000000 $W/table_1e8.bin   # sha256 34dbc4da4f105ff7cc01942a6d7b491efba5bceee44bbad87fb0540e461b38f6
$W/complexity_table 400000000 $W/table_4e8.bin
bash experiments/EXP-0003-independent-verification/run_he.sh $W/he 2 2   # clones and builds He's solver at 742e8c5
python3 experiments/EXP-0008-mersenne-k62plus/run_k.py $W 62
```

Expected: for each k the line `ACCEPTED: ||2^k-1|| > v-1` from both checkers, `REJECTED` for the tampered copy, and a certificate body SHA-256 equal to the one in appendix A (the gzip file hash varies with time and header commit; the body hash does not). A cheaper sanity run: k = 55 takes ≈ 2 CPU-min end to end.

The certificates themselves (31–77 MB gzip for k = 62..67) are **not** in the repository and not published; they are regenerated deterministically by the commands above. We can provide them on request.

## 7. Known uncertainties and weak points

- **No external review yet.** All earlier audits (EXP-0004, EXP-0005, EXP-0007) were done by agents of the same model family as the author. This package is the first request to an independent reviewer.
- **Same method in both solvers.** Agreement of He's solver and ours does not test the pruning idea itself; only the certificate does. For k = 68, 69 there is no certificate, hence `CONJECTURE`. He's solver ran in its upstream form in EXP-0008, which also prunes with a hard-coded list of the numbers of defect < 1 (Altman–Zelinsky 2012, Thm 1.6); the run with that pruning switched off (Selfridge only) covers k ≤ 61 (EXP-0003). Our solver and the certificates use only Selfridge's bound.
- **The certificate is emitted by the search.** `gen_table_free_cert.py` runs `ExactSearch` with an output hook, so the generator is not separate from the solver. It is not trusted: the checkers share no code with it.
- **Python checkers.** Both checkers are Python, written by the same team from the same spec; a shared misreading of the spec would affect both. Lean checkers with kernel-checked soundness proofs exist (R-0009, R-0011, R-0012). The kernel alone has checked certificates for k = 20, 24, 30 and 40; k = 61 is checked only via `native_decide` (R-0010); nothing for k > 61 is in Lean.
- **Pratt certificates and factorizations** are checked with exact integers; there is no Miller–Rabin in the trust base. Still, the 2^20-divisor resource guard rejects (never accepts) claims; it can only cause false rejections.
- **Literature novelty** of the values k ≥ 40 is based on our searches (EXP-0004, RQ-6), not on contact with the authors.
- **Label rule.** Since 2026-12-14 an exact value from a pruned search is `COMPUTATIONALLY VERIFIED` only with an accepted lower-bound certificate (CLAUDE.md §4); k = 40..67 all meet it, k = 68, 69 do not. Rationale: `research/2026-12-14-b6-label-policy-proposal.md`. Tell us if you think the rule is too weak or too strict.
- **Typos in the source.** Iraids' Observation 2 is false as printed at k = 0 and refers to "Theorem 2" where Cor. 2 is meant (`research/lit-Iraids2012.md`); our reading of the intended statement could be challenged.

## 8. Suitable reviewers (note for the project lead)

*Update 2026-12-15:* the package was sent on 2026-12-14 to two researchers from the first group below; who they are is kept out of the repository until they agree to be named.

The package asks two different things, so it fits best with one of these profiles, or two people splitting the work:

- **Someone from the integer-complexity community**, for §2 items 1, 4 and 5: authors or readers of the papers we build on
  (the Riga group behind Iraids et al. 2012, Q. He for the single-target algorithm, H. Altman / J. Zelinsky for defect theory),
  or an OEIS editor familiar with A005245. They can judge novelty and whether the method is the standard one fast.
- **A computational or experimental number theorist** used to certificate-style verification (Pratt certificates, exhaustive search
  with pruning), for items 1–2: checking Theorem C, the induction and one checker against the spec.
- **A software reviewer with proof-checking experience** (e.g. someone who has audited proof checkers or written Lean/Coq
  verifiers), for item 2 only, if no mathematician wants to read Python.

ChatGPT, as in the project's standing workflow, can do a first pass, but it is not an independent human review and does not change
any label on its own. Contacting any person needs the lead's approval (CLAUDE.md rule 10).

## 9. Reviewer response (filled in after review)

Saved verbatim in `review-<date>.md`. Our point-by-point response is in `response.md`.


---
### `review-packages/RP-0002-mersenne-k62-69/appendix-data.md`

```
# RP-0002 appendix A: data table and upper-bound expressions (k = 55..69)

Generated from `experiments/EXP-0008-mersenne-k62plus/results.jsonl`. A(k) = ‖2^k − 1‖ − 2k; bound = ⌊log₂ k⌋ + H(k) − 3 (Iraids et al. 2012, Cor. 2).
Body SHA-256 = SHA-256 of the certificate without its header line (`zcat cert | tail -n +2 | sha256sum`).

| k | 2^k − 1 | v | A(k) | bound | lower-bound certificate | records | body SHA-256 |
|---|---|---|---|---|---|---|---|
| 55 | 36028797018963967 | 114 | 4 | 7 | accepted by both checkers; tampered copy rejected | 422231 | `4a2fe37e6dc8927b9967fe0fad9a908c5e7850314e500259e6ae247a55117b28` |
| 56 | 72057594037927935 | 116 | 4 | 5 | accepted by both checkers; tampered copy rejected | 704324 | `69f9134e57ee448c610674007b97a0bd201995d56b1d46f3c23b0abd395f2976` |
| 57 | 144115188075855871 | 118 | 4 | 6 | accepted by both checkers; tampered copy rejected | 749413 | `8acd100d588c54eeb281d2350f06442350a7613b632ce0efb5a9372a8b62abcc` |
| 58 | 288230376151711743 | 121 | 5 | 6 | accepted by both checkers; tampered copy rejected | 921560 | `a55482b18a2cc59645c79f014dbc925fee8e817af2a72afe51370346e6f65df0` |
| 59 | 576460752303423487 | 124 | 6 | 7 | accepted by both checkers; tampered copy rejected | 1181880 | `bfc9d617a1a1156000587d0b389129d5b2cf8a0bd66a20595478abca630ad573` |
| 60 | 1152921504606846975 | 124 | 4 | 6 | accepted by both checkers; tampered copy rejected | 2352344 | `2e2897d1c109a1ffa626e18ee8aa5ceb1a6e3666aa67508e3ef9d3cf93f45b57` |
| 61 | 2305843009213693951 | 127 | 5 | 7 | accepted by both checkers; tampered copy rejected | 3068111 | `ba70b22d2272b1e469fb255cba154d8fe054819d68d2f311b302d970e82b9f59` |
| 62 | 4611686018427387903 | 128 | 4 | 7 | accepted by both checkers; tampered copy rejected | 2980182 | `e997db2da95202f8232eff8c3b192a820d0c19b6e60922152064115e39cc9354` |
| 63 | 9223372036854775807 | 130 | 4 | 8 | accepted by both checkers; tampered copy rejected | 3091302 | `2a1cfc67965497413072127d244bcf5c8a539477de82da73a1c0b6444b204af7` |
| 64 | 18446744073709551615 | 132 | 4 | 4 | accepted by both checkers; tampered copy rejected | 3701099 | `1adbe3616f6bba11e1f49893ceba30b3395215e461cc2a0a8101faee69f2aeb7` |
| 65 | 36893488147419103231 | 135 | 5 | 5 | accepted by both checkers; tampered copy rejected | 4348449 | `9271e45234f5cabca851cf1e72bc6b7a7aa4e5230526a09864e6495bc795be6b` |
| 66 | 73786976294838206463 | 137 | 5 | 5 | accepted by both checkers; tampered copy rejected | 5762757 | `5c640ebc71e761eb4866d47b5e47364e833a59a9af9337006fbd4bea228b0507` |
| 67 | 147573952589676412927 | 140 | 6 | 6 | accepted by both checkers; tampered copy rejected | 6957631 | `589a283289526afdd3a2eb1bbcb657f9febdfd0d4e7b41ccaf85dff92931060d` |
| 68 | 295147905179352825855 | 141 | 5 | 5 | none | — | `—` |
| 69 | 590295810358705651711 | 144 | 6 | 6 | none | — | `—` |

Rows k = 55..61 are re-runs of earlier data (EXP-0002/0003) with the certificate pipeline; k = 61 reproduces the EXP-0004 body hash.

## Upper-bound expressions (k = 62..69)

Each uses only `1`, `+`, `*`, parentheses; the number of `1` characters is v. Any big-integer tool can evaluate them.

### k = 62 (v = 128)

```
(1+1+1)*(1+(1+1+1)*((1+(1+1)*((1+1)*((1+1)*((1+1+1)*((1+1+1)*(1+1+1))))))*((1+(1+1+1)*((1+1+1)*((1+1+1)*((1+1+1)*(1+1+1)))))*((1+(1+1)*((1+1)*((1+1+1)*((1+1+1)*((1+1+1)*(1+1+1))))))*(1+(1+1)*((1+1+1)*((1+1+1)*((1+1+1+1+1)*((1+(1+1)*(1+1+1))*((1+(1+1)*((1+1)*((1+1)*((1+1+1)*((1+1+1)*((1+1+1)*((1+1+1)*(1+1+1))))))))*(1+(1+1)*((1+1)*((1+1+1)*((1+1+1)*((1+1+1)*((1+1+1)*((1+1+1)*((1+1+1+1+1)*(1+1+1+1+1)))))))))))))))))))
```

### k = 63 (v = 130)

```
(1+(1+1)*(1+1+1))*((1+(1+1)*((1+1)*((1+1)*((1+1+1)*(1+1+1)))))*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1+1)*((1+1+1)*((1+1+1)*((1+(1+1)*((1+1+1)*(1+1+1)))*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+1+1+1)))))))))))))))))))))))))))))))))))))))))))))))))
```

### k = 64 (v = 132)

```
(1+1+1)*((1+1+1+1+1)*((1+(1+1)*((1+1)*(1+1+1+1)))*((1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+1+1+1)))))))*((1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+1+1+1)))))))))))))))*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+1+1+1)))))))))))))))))))))))))))))))))))
```

### k = 65 (v = 135)

```
(1+(1+1)*((1+1+1)*(1+1+1+1+1)))*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1+1)*((1+1+1+1+1)*((1+(1+1)*((1+1+1)*((1+1+1)*(1+1+1))))*((1+(1+1+1)*((1+1+1)*((1+1+1)*(1+1+1))))*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+1+1+1)))))))))))))))))))))))))))))))))))))))))))))))
```

### k = 66 (v = 137)

```
(1+1+1)*((1+1+1)*((1+(1+1)*(1+1+1))*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1+1+1+1)*((1+(1+1)*((1+1)*(1+1+1)))*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+1+1+1)))))))))))*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+1+1+1))))))))))))))))))))))))))))))))))))))))))))))
```

### k = 67 (v = 140)

```
1+(1+1)*((1+1+1)*((1+1+1)*((1+(1+1)*(1+1+1))*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1+1+1+1)*((1+(1+1)*((1+1)*(1+1+1)))*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+1+1+1)))))))))))*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+1+1+1)))))))))))))))))))))))))))))))))))))))))))))))
```

### k = 68 (v = 141)

```
(1+1+1)*((1+1+1+1+1)*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+(1+1)*((1+1)*(1+1+1+1)))*((1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+1+1+1)))))))*((1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+1+1+1)))))))))))))))*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+1+1+1)))))))))))))))))))))))))))))))))))))))
```

### k = 69 (v = 144)

```
(1+(1+1)*(1+1+1))*(1+(1+1)*((1+1)*((1+1)*((1+1+1)*((1+1+1)*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1+1+1+1)*((1+(1+1)*((1+1)*(1+1+1)))*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+1+1+1)))))))))))*(1+(1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*((1+1)*(1+1+1+1)))))))))))))))))))))))))))))))))))))))))))))))))
```
```


---
### `research/2026-11-25-certificate-architecture.md`

```
# Certificate architecture for lower bounds ‖n‖ > j (EXP-0003 step 2)

**Status of this document:** design specification, written 2026-11-25. It has not been reviewed yet. **Implemented the same day** (EXP-0003 step 2). Two small additions were made during implementation and are part of the spec: the primes in `f` must be strictly increasing, and the header `table.format` field is informational.
**Goal:** turn "two programs say ‖2^61 − 1‖ = 127" into a claim that anyone can check without trusting either
search program. The trust base should be small, explicit and readable.
**Gate:** the lead asked us not to extend the ‖2^k − 1‖ table to larger k until this architecture is
sufficiently specified. This document is that specification.

## 1. What is certified

The upper bound ‖N‖ ≤ 127 already has certificates: explicit expressions, checked by
`certificates/verify.py` and kernel-checked in Lean. The certificate specified here proves the
**lower bound** ‖N‖ > 126. Together they give ‖N‖ = 127.

A *claim* is a pair (m, j) meaning **G(m, j): ‖m‖ > j**, i.e. no expression for m uses ≤ j ones.

## 2. Mathematical basis

We use the following, all stated and proved in [`proof-exact-search.md`](proof-exact-search.md):
- **Lemma 1 (Selfridge).** ‖m‖ ≥ λ(m) := min{ j : m³ ≤ 3^j }, and ‖m‖ ≥ 1.
- **Lemma 2 (decomposition).** ~~For m ≥ 2, every expression for m is a sum x + y (1 ≤ x ≤ m/2) or a product
  d·e (2 ≤ d ≤ e, de = m) of two expressions.~~ *(Corrected 2026-11-25 after the EXP-0005 math review: as written this is
  false, e.g. (1+1)·1. The correct statement:)* For m ≥ 2, an expression for m with the fewest ones is a sum x + y
  (1 ≤ x ≤ m/2) or a product d·e (2 ≤ d ≤ e, de = m) of two expressions, since a factor 1 could be dropped. So
  ‖m‖ = min over these splits of ‖·‖ + ‖·‖, which is all Theorem C uses.
- **Fact S (sum cut-off).** If ‖x‖ + ‖y‖ ≤ j then (xy)³ ≤ 3^j, by Lemma 1. On 1 ≤ x ≤ m/2 the product
  x(m − x) is increasing. So only the x before the first failure of (x(m − x))³ ≤ 3^j can matter.

**Theorem C (soundness of the checker rules).** Let LB be any function with LB(v) ≤ ‖v‖ for all v. Suppose
that for m ≥ 2:
(a) for every x with 1 ≤ x ≤ m/2 and (x(m − x))³ ≤ 3^j: LB(x) + LB(m − x) > j; and
(b) for every divisor d of m with 2 ≤ d ≤ m/d: LB(d) + LB(m/d) > j.
Then ‖m‖ > j.

*Proof.* Take any split in Lemma 2. A sum split with (x(m − x))³ > 3^j has ‖x‖ + ‖m − x‖ > j by Fact S.
Every other sum split, and every product split, has ‖p‖ + ‖q‖ ≥ LB(p) + LB(q) > j by (a) or (b).
So every expression for m has more than j ones. ∎

The checker builds LB incrementally. Each accepted claim G(m, j) raises LB(m) to j + 1. Children
always have **smaller values** than their parent: x, m − x < m, and d, m/d < m. So we can argue by strong
induction on m: if every claim the checker used for smaller values is true, then the new claim is true.
Cycles are impossible. Only the *order of the records* matters for streaming, and the format requires
it (§4).

## 3. Trust base

| Component | Role | How it is made trustworthy |
|-----------|------|----------------------------|
| Lemmas 1, 2, Theorem C | the mathematics | written proofs (self-checked; review in RP-0002); later Lean (§7) |
| The checker program | applies Theorem C to each record | ~150 lines of Python, standard library only, **no imports from `algorithms/`**. Written from this spec, not from the search code. Negative tests (§6). |
| Base table c[v], v ≤ T | LB(v) for small v | **Only used as a lower bound**, so it only needs c[v] ≤ ‖v‖. T = 10⁸ for the certificate: every entry is then cross-checked against **He's independent table** (Fuller's algorithm, run with the lead's approval) for all v ≤ 10⁸, not just a sample. The file is identified by its SHA-256. |
| Primality of the factors | completeness of the divisor list in (b) | **Pratt certificates** inside the certificate, checked by modular exponentiation. No Miller–Rabin and no cited bases in the trust base. |
| Python big integers | arithmetic | exact; no floating point anywhere in the checker |

**Not in the trust base:** the search program, its factorizer, its memo logic and its pruning heuristics.
A bug there can only make the certificate *fail to check*. It cannot make a false claim check.

## 4. Format (`.jsonl`, one JSON object per line, gzip-compressed)

```
{"type":"header","version":1,"target":"2305843009213693951","claim_gt":126,
 "table":{"T":100000000,"sha256":"…","format":"uint8, index v = ||v||, v=0 unused"},
 "generator":{"code":"algorithms/exact_single.py","commit":"…"}}
{"type":"prime","p":P,"a":A,"q":[Q1,Q2,…]}          # Pratt: P prime, A a witness, Qi = distinct primes of P-1
{"type":"claim","m":M,"j":J,"f":[[P1,E1],[P2,E2],…]} # G(M,J); f = full prime factorization of M
…
{"type":"end","records":R}
```

- Numbers are JSON integers (Python reads them exactly). The `m` field is a decimal string only if a JSON
  tool needs it. Version 1 uses plain integers.
- **Order:** every prime record comes before any record that uses it. Every claim that a later record
  relies on comes before it. The search emits claims in post-order (a node is finished after its
  children), which gives this order for free.
- Several claims for the same m are allowed. The checker keeps the largest accepted j.
- The last claim must be G(target, claim_gt). The `end` record guards against truncation.

## 5. Checker algorithm (normative)

**Version 2 rules (added 2026-11-25 after the EXP-0004 audit, findings F1, F2, M1, F5–F7, and the EXP-0005 review).** These apply on top of the rules below.
- **Integers only.** Every numeric field must be a JSON integer token. Floats (`1.0`, `1e0`), `NaN`, `Infinity` and booleans are
  rejected. The cause was F1: a float factor prime equals the verified int prime in Python, and the float product can round a wrong
  factorization to m, so true divisors were never enumerated and a false claim was accepted.
- **Strict JSON.** Duplicate keys are rejected. Every line must be an object. Records must have exactly the fields of §4; the header
  may also carry `generator`, and `table` may also carry `format`.
- **Header.** `version` is the integer 1. `target` is a canonical decimal string (no sign, no leading zero). `claim_gt` is an integer
  ≥ 0. `table.T` is an integer equal to the table length − 1. T must be ≥ 1. (LB is already ≥ 1 for every v > T, so this
  rule is not needed for soundness; together with the table sanity rule below it means the table-free certificate trusts exactly
  the byte c[1] = 1, pinned by the SHA-256.)
- **Table sanity (necessary conditions only).** c[1] = 1, and c[v] ≤ 3·bitlen(v) − 2 for every v ≤ T (writing v in binary by
  Horner's rule with 2 = 1+1 uses at most that many ones). This catches some corrupt tables. It does **not** show c[v] ≤ ‖v‖:
  the table stays a trusted input, and the expected SHA-256 must come from an independently verified source, never from the
  certificate header.
- **Claims.** m ≥ 2, which Lemma 2 and Theorem C require (M1). Claims with j > 3·bitlen(m) are rejected early: such claims are false,
  since ‖m‖ ≤ 3·bitlen(m) − 2, and rejecting them only avoids a long loop. Exponents satisfy 1 ≤ e ≤ bitlen(m).
- **Resource guards (reject only, never accept).** A factor with (bitlen(p) − 1)·e ≥ bitlen(m) (so p^e > m) or a partial product
  above m is rejected before more work is done. A claim whose factorization gives more than 2^20 divisors is rejected (no
  genuine claim for m < 2^64 comes near this). Added after the EXP-0005 review found two short lines that made v2 run for
  minutes or exhaust memory.
- **Prime records.** For p ≥ 2^16 the q list is strictly increasing.
- **End.** The last claim must be the target claim, with j ≥ claim_gt.
- **Binding (F2).** The checker takes the *expected* target, claim_gt and table SHA-256 as inputs. It rejects the certificate unless the
  header matches them, and it prints the SHA-256 in the verdict. Every error, including I/O and gzip errors, gives `REJECTED` and exit 1.

State: `table` (bytes, length T + 1), `primes` (a set of verified primes), `proven` (a dict m → largest
accepted j).

`LB(v) = c[v]` if v ≤ T, otherwise `max(1, λ(v), proven.get(v, -1) + 1)`, where λ(v) = min{j : v³ ≤ 3^j}
is computed in integers.

- **header:** check the version, and check that the table file's SHA-256 equals the header's.
- **prime (p, a, q):** require 2 ≤ p. If p < 2^16, check primality by trial division (and q may be empty).
  Otherwise require:
  - every Qi to be in `primes` or < 2^16 and trial-division prime;
  - p − 1 to be divisible by the Qi only (divide them all out repeatedly and reach 1);
  - a^(p−1) ≡ 1 (mod p) and a^((p−1)/Qi) ≢ 1 (mod p) for every i.

  Then add p to `primes`. (This is Lucas's theorem: a has order p − 1, so p is prime.)
- **claim (m, j, f):** require m > T, j ≥ 0, ∏ Pi^Ei = m, and every Pi ∈ `primes` (or < 2^16 and checked).
  If j < λ(m) the claim holds by Lemma 1. Accept it and stop here. Otherwise:
  - **Sums:** for x = 1, 2, …, while 2x ≤ m and (x(m − x))³ ≤ 3^j, require LB(x) + LB(m − x) > j.
  - **Products:** for every divisor d of m (generated from f) with 2 ≤ d ≤ m/d, require
    LB(d) + LB(m/d) > j.

  If both pass, set proven[m] = max(proven.get(m, −1), j).
- **end:** require the record count to match, and require proven[target] ≥ claim_gt.

If any check fails, the checker reports the line number and exits non-zero. The verdict is **"‖target‖ > claim_gt"**.

The checker needs no hints. It recomputes every split, and it only needs the claims to *exist*. So a
certificate cannot leave out a split by mistake.

## 6. Validation of the checker

1. **Positive:** small targets with a brute-force check against the full table. For example, generate certificates
   for random n ≤ 10⁸ with a small artificial T (say 10³), and check that G(n, ‖n‖ − 1) is accepted.
   Also check the Iraids Table 3 values k ≤ 26.
2. **Negative (mutation tests):** each must be rejected.
   - j raised by one at the root;
   - one claim deleted;
   - a claim moved after its first use;
   - a wrong factor or a missing prime factor;
   - a composite presented as prime;
   - a Pratt witness of the wrong order;
   - a table entry *increased* by one (so the SHA-256 differs);
   - a truncated file.
3. **Claim G(n, ‖n‖) must fail** for every small test n (the checker must not accept true-but-unproved claims).
4. Review: the checker goes into RP-0002 together with this spec.

## 7. Path to `FORMALLY VERIFIED` (later, RQ-5)

The checker rules are simple enough to write in Lean as a `Bool` function, `check : Cert → Bool`, with a
proof `check c = true → ‖target‖ > j` (from Theorem C and Lemma 1). The obstacle is the base table: 10⁸
entries cannot go through the kernel. Two options:
1. Make certificates with a small T, say 10⁴, and a table computed inside Lean. This means many more claims, and
   we would need to measure it on a pilot (k ≈ 30–40).
2. Use `native_decide` on the full certificate. This is a weaker standard: it trusts the compiler. If we did this,
   we would label it as such.

## 8. Cost estimate for N = 2^61 − 1 (cheap class)

| Item | Estimate | Basis |
|------|----------|-------|
| Generation (Python search + emitter, T = 10⁸) | 3–10 min CPU, ≤ 4 GB RAM | EXP-0002: 117 s and 866k nodes at T = 4·10⁸. A smaller T means more nodes; we will measure this. |
| Certificate size | ~1–3·10⁶ claims, ~100–300 MB raw, ~30–100 MB gzip | ~80–100 bytes per claim, plus Pratt records |
| Checking (Python) | 5–15 min CPU, ~1–2 GB RAM | ≤ ~100 sum splits and a few divisor pairs per claim; the table is 100 MB |
| Table cross-check against He's dump (v ≤ 10⁸) | < 1 min | byte comparison; needs one more run of He's code (driver change only) |

If generation or checking exceeds 30 min CPU, we stop and report back before going on (CLAUDE.md rule 11).
The certificate itself is **not committed**. We record its SHA-256 and size, keep a copy in project files, and
document how to regenerate it.

## 9. Implementation plan

1. `certificates/lower/check_lower.py`: the checker, written from §5 only.
2. `algorithms/exact_single.py`: an optional emitter hook. When a memo entry is stored, it writes the claim
   (exact e → G(m, e − 1); gt → G(m, k)), plus Pratt records for any new primes.
3. Tests: §6 (1)–(3), plus a test that the search's results are unchanged when the emitter is on.
4. EXP-0003 step 2: generate and check for 2^61 − 1, and record runtimes, sizes and hashes.
5. Table cross-check against He's table for v ≤ 10⁸.
6. Update RESULTS: R-0007 would become "`COMPUTATIONALLY VERIFIED`, with an independently checked certificate". It
   stays **not `PROVEN`** until the checker and the mathematics have been reviewed. A Lean checker (§7) would
   be the route to `FORMALLY VERIFIED`.
```


---
### `research/proof-exact-search.md`

```
# Correctness of the budgeted exact search (`algorithms/exact_single.py`)

## Status of this note (revised 2026-11-25 after the lead's review of PR #2)

| Part | What it is | Status |
|------|------------|--------|
| Lemma 1 (Selfridge bound) | Classical result. Full proof written below in this revision (it was a TODO before). | `LITERATURE`. Our write-up has been **self-checked only**. Its arithmetic facts are tested for k ≤ 300 (`tests/test_exact_table.py::test_lemma1_inequalities`). |
| Lemma 2, Theorem | Correctness of the *algorithm*, given its inputs | A complete written proof, **self-checked only**. It is a *conditional* theorem: it assumes a correct base table, complete divisor enumeration and a correct implementation. |
| Corollary (‖2^61 − 1‖ = 127) | Applies the theorem to one run | `COMPUTATIONALLY VERIFIED` (EXP-0002, replicated in EXP-0003). **Not** `PROVEN`. |

Under CLAUDE.md §4, `PROVEN` needs a proof that "has been checked". We do not count our own reading as that
check. So **no part of this note is labeled `PROVEN` until the independent review (RP-0002) is done.**
The proof covers the *algorithm*. The *implementation* is a separate question, handled by tests,
cross-checks, replication (EXP-0003) and, eventually, a certificate plus an independent checker.

## Setting

An *expression* is `1`, `(E + F)` or `(E · F)`. Its value v and its number of ones ℓ are defined
recursively, and ‖n‖ = min{ℓ(E) : v(E) = n}. Let T ≥ 1, and let c[m] = ‖m‖ for all m ≤ T. This is given
by an exact table, and we treat its correctness as a separate, tested fact (R-0100).

**Lemma 1 (Selfridge).** If v(E) = m then m³ ≤ 3^{ℓ(E)}. Hence ‖m‖ ≥ λ(m) := min{j : m³ ≤ 3^j}.

*Source.* `LITERATURE` (Selfridge, reported in Guy 1986; Iraids et al. 2012, Thm 1 and Thm 3).

*Proof (written by us 2026-11-25, self-checked, not yet reviewed).* Define E(1) = 1 and, for k ≥ 2,
E(3j) = 3^j, E(3j+1) = 4·3^{j−1}, E(3j+2) = 2·3^j. We show that **v(E) ≤ E(ℓ(E))** for every
expression E. We then show **E(k)³ ≤ 3^k**. Together they give the lemma. We only need the upper bound,
not that E(k) is attained.

(a) *E(k)³ ≤ 3^k.* E(1)³ = 1 ≤ 3. E(3j)³ = 3^{3j}. E(3j+1)³ = 64·3^{3j−3} ≤ 81·3^{3j−3} = 3^{3j+1}.
E(3j+2)³ = 8·3^{3j} ≤ 9·3^{3j} = 3^{3j+2}.

(b) *E is strictly increasing, so E(k+1) ≥ E(k) + 1.* The successive ratios are E(2)/E(1) = 2,
E(3j+1)/E(3j) = 4/3, E(3j+2)/E(3j+1) = 3/2 and E(3j+3)/E(3j+2) = 3/2. All are > 1, and the values are integers.

(c) *Products: E(i)·E(j) ≤ E(i+j) for i, j ≥ 1.* If i = 1 or j = 1, this is (b). Otherwise write
i = 3a + r and j = 3b + s with i, j ≥ 2. The cases are symmetric in (r, s):
- (0,0): 3^{a+b} = E(i+j).
- (0,1): 3^a·4·3^{b−1} = E(i+j).
- (0,2): 3^a·2·3^b = E(i+j).
- (1,1): 16·3^{a+b−2} ≤ 18·3^{a+b−2} = E(3(a+b)+2).
- (1,2): 8·3^{a+b−1} ≤ 9·3^{a+b−1} = E(3(a+b+1)).
- (2,2): 4·3^{a+b} = E(3(a+b+1)+1).

(d) *Sums: E(i) + E(j) ≤ E(i+j) for i, j ≥ 1.* If i = 1 or j = 1, this is (b). Otherwise
E(i), E(j) ≥ 2, so E(i) + E(j) ≤ E(i)·E(j) ≤ E(i+j) by (c), using x + y ≤ xy for x, y ≥ 2.

(e) *Induction on ℓ(E).* If E = `1`, then v = 1 = E(1). If E = F ∘ G with ∘ ∈ {+, ·}, then
ℓ(F), ℓ(G) ≥ 1 and ℓ(E) = ℓ(F) + ℓ(G). By induction v(F) ≤ E(ℓ(F)) and v(G) ≤ E(ℓ(G)), and + and · are
monotone on positive integers. So (c) or (d) gives v(E) ≤ E(ℓ(E)). ∎

A note on why E(k) is needed: induction on 3^{ℓ/3} alone does *not* close for sums, because
3^{1/3} + 3^{1/3} > 3^{2/3}. The same facts are checked by computer for k ≤ 300
(`test_lemma1_inequalities`), and E(k) is checked to be the exact maximum for k ≤ 25 against the table
(`test_selfridge_maxima`). **Still to do:** formalize this in Lean (RQ-5).

**Lemma 2 (top-level decomposition).** For n ≥ 2,
‖n‖ = min( min_{1 ≤ x ≤ n/2} ‖x‖ + ‖n − x‖ , min_{d·e = n, 2 ≤ d ≤ e} ‖d‖ + ‖e‖ ).

*Proof.* An optimal expression for n ≥ 2 is not `1`, so it is a sum or a product of two
sub-expressions. The sub-expressions are themselves optimal for their values, or we could replace them.
Order the operands so the smaller value comes first. Factors of 1 never help, because ‖1·e‖ = 1 + ‖e‖ > ‖e‖. ∎

## The procedure

`at_most(m, k)` is supposed to return R(m, k) := min(‖m‖, k + 1).

1. If k < 1, return k + 1. (Every m needs at least one 1.)
2. If m ≤ T, return min(c[m], k + 1).
3. If m³ > 3^k, return k + 1. (Lemma 1.)
4. Memo: if ‖m‖ = e is stored, return min(e, k + 1). If "‖m‖ > j" is stored with j ≥ k, return k + 1.
5. Set best := k + 1. Invariant: *best − 1 is the largest value still worth finding*.
   - **Sums.** For x = 1, 2, … while 2x ≤ m: let y = m − x. If (xy)³ > 3^{best−1}, stop the loop.
     If c[x] < best − 1, set best := min(best, c[x] + at_most(y, best − 1 − c[x])).
   - **Products.** For each divisor d of m with 2 ≤ d ≤ e := m/d: skip if λ(d) + λ(e) > best − 1.
     Otherwise compute r := at_most(d, best − 1 − λ(e)). Skip if r > best − 1 − λ(e).
     Otherwise set best := min(best, r + at_most(e, best − 1 − r)).
6. If best ≤ k, store "‖m‖ = best". Otherwise store "‖m‖ > k". Return best.

**Theorem (conditional).** If the base table is correct, divisors are enumerated completely, and every
recursive call returns R(·,·) (induction on m, then on k), then `at_most(m, k)` returns R(m, k).

*Proof.* Steps 1–4 are immediate from Lemma 1 and the meaning of the memo entries (induction
hypothesis for earlier calls). For step 5, let V be the set of values ‖x‖ + ‖y‖ (sums) and
‖d‖ + ‖e‖ (products) over all splits of Lemma 2. Then ‖m‖ = min V. We show that the final best equals
min(min V, k + 1).

(i) *best only takes honest values.* Whenever best is updated, the new value is either k + 1 or a
sum r₁ + r₂ where r₁ ≥ the true complexity of one part and r₂ ≥ the true complexity of the other.
When r₂ ≤ its budget it is exact; otherwise it exceeds the budget and the sum exceeds the old
best − 1, so best doesn't decrease. In every update that lowers best, both parts are exact (within
budget), so best ∈ V ∪ {k + 1}.

(ii) *No split with value < best is skipped.* Take any split with value v ≤ best − 1, where best is its
value at the moment the split is considered.
- A sum split x + y has v ≥ 3 log₃ x + 3 log₃ y by Lemma 1, so (xy)³ ≤ 3^{v} ≤ 3^{best−1}. The
  loop stop condition fails at this x. Since xy = x(m − x) is increasing on [1, m/2], every x before
  the stopping point is visited and no later x can qualify. Also ‖y‖ ≥ 1, so ‖x‖ = c[x] ≤ v − 1 < best − 1,
  and the split isn't skipped. Then at_most(y, best − 1 − c[x]) returns ‖y‖, because
  ‖y‖ = v − c[x] ≤ best − 1 − c[x], and best becomes ≤ v.
- A product split d·e has ‖d‖ ≥ λ(d) and ‖e‖ ≥ λ(e), so λ(d) + λ(e) ≤ v ≤ best − 1. It isn't skipped.
  Also ‖d‖ = v − ‖e‖ ≤ best − 1 − λ(e), so r = ‖d‖ (exact) and the second skip doesn't apply. Then
  at_most(e, best − 1 − r) returns ‖e‖ = v − r, and best becomes ≤ v.

best only decreases, so these arguments hold at every moment. Hence the final best is
≤ min V whenever min V ≤ k, and by (i) it is never below min V. If min V > k, then by (i) best stays
k + 1. ∎

**Corollary.** If U is a verified upper bound (an expression with U ones), then
`at_most(n, U)` = ‖n‖. The run on n = 2^61 − 1 with U = 127 returned 127, so ‖2^61 − 1‖ = 127,
*conditional on a correct implementation and a correct base table*.

## Trust base of the computational claim

| Component | How it is checked |
|-----------|-------------------|
| Base table c[m], m ≤ 4·10⁸ (C) | Agrees with an independent Python implementation for m ≤ 20000. Agrees with literature values (‖3^k‖, ‖2^k‖, ‖1439‖, Selfridge maxima, Iraids Table 3 for k ≤ 28, Wang's counterexample). The pruning is rigorous (see algorithms/README.md). |
| Factorization | Miller–Rabin with the first 13 prime bases is deterministic below 3.3·10²⁴ (Sorenson–Webster 2015; `UNVERIFIED` until we check the source). Pollard rho only needs to *find* factors, and every result is checked by multiplication. Tested on 2^60 − 1. |
| Search | Proof above. It agrees with the exact table on 400+ random n (with a 300-entry base table) and with Iraids et al. Table 3 for k = 2…39. |
| Python big integers | Exact arithmetic. No floating point is used in any decision. |

**Done:** independent replication by another author's program (EXP-0003, 60/60 agree, also with He's
defect pruning switched off). **Not yet done:** an independent review of this note (RP-0002), and a certificate
that can be checked without trusting either search program (EXP-0003 step 2).
```


---
### `research/EXP-0004-independent-proof-audit/tools/check_lower_strict.py`

```python
#!/usr/bin/env python3
"""EXP-0004: a second, stricter checker for lower-bound certificates ||target|| > claim_gt.

Written for the EXP-0004 audit from the mathematics (Lemma 1, Lemma 2, Theorem C in
research/2026-11-25-certificate-architecture.md), NOT by editing certificates/lower/check_lower.py.
Differences from the first checker (each closes a gap found in the audit):
  * every numeric field must have Python type exactly int (no bool, no float);
  * claims need m >= 2 (Lemma 2 / Theorem C only hold for m >= 2);
  * the expected target, claim_gt and table SHA-256 are given on the command line and must match;
  * the table must satisfy table[1] == 1 and 1 <= table[v] for v >= 1 (sanity only);
  * optional --demand OUT.json: records which table entries were *needed* above the trivial
    bound max(1, lambda(v)), to size a table-free (Lean-friendly) certificate.
Standard library only; imports nothing from the repository.

Usage: python3 -I check_lower_strict.py CERT.jsonl[.gz] TABLE.bin TARGET CLAIM_GT TABLE_SHA256 [--demand OUT.json]
"""
import gzip, hashlib, json, sys

SMALL = 1 << 16


class Bad(Exception):
    pass


def is_int(v):
    return type(v) is int


def lam(v):
    # least j >= 0 with v**3 <= 3**j  (exact integers)
    j, p, c = 0, 1, v ** 3
    while p < c:
        p, j = p * 3, j + 1
    return j


def trial_prime(p):
    if p < 2:
        return False
    d = 2
    while d * d <= p:
        if p % d == 0:
            return False
        d += 1
    return True


def no_float(s):
    raise Bad("non-integer number token %r" % s)


def main(argv):
    cert, tpath, target, gt, sha = argv[1], argv[2], int(argv[3]), int(argv[4]), argv[5]
    demand_out = argv[7] if len(argv) > 7 and argv[6] == "--demand" else None
    data = open(tpath, "rb").read()
    if hashlib.sha256(data).hexdigest() != sha:
        raise Bad("table SHA-256 differs from the pinned value")
    T = len(data) - 1
    if T < 1 or data[1] != 1 or min(data[1:]) < 1:
        raise Bad("table fails sanity checks")
    primes, proven = set(), {}
    need = {}  # table index -> largest value the checker needed from it (only when > trivial)
    stats = {"claims": 0, "primes": 0, "lambda_shortcut": 0, "sum_checks": 0, "prod_checks": 0,
             "max_sum_loop": 0, "max_slack": 0}

    def known_prime(p):
        return p in primes or (p < SMALL and trial_prime(p))

    def LB(v):
        if v <= T:
            return data[v]
        return max(1, lam(v), proven.get(v, -1) + 1)

    def refute(a, b, j):
        la, lb = LB(a), LB(b)
        if la + lb <= j:
            return False
        if demand_out is not None:
            for v, lv, lo in ((a, la, lb), (b, lb, la)):
                if v <= T:
                    req = j + 1 - lo
                    if req > max(1, lam(v)):
                        if req > need.get(v, 0):
                            need[v] = req
        return True

    opener = gzip.open if cert.endswith(".gz") else open
    n_rec, done = 0, False
    with opener(cert, "rt") as fh:
        for no, line in enumerate(fh, 1):
            try:
                r = json.loads(line, parse_float=no_float, parse_constant=no_float)
                if type(r) is not dict:
                    raise Bad("record is not an object")
                t = r.get("type")
                if done:
                    raise Bad("record after end")
                if no == 1:
                    tb = r.get("table", {})
                    if (t != "header" or r.get("version") != 1 or r.get("target") != str(target)
                            or r.get("claim_gt") != gt or tb.get("T") != T or tb.get("sha256") != sha):
                        raise Bad("header does not match the pinned target / claim / table")
                    continue
                if t == "prime":
                    p, a, qs = r["p"], r["a"], r["q"]
                    if not (is_int(p) and is_int(a) and type(qs) is list and all(is_int(q) for q in qs)):
                        raise Bad("prime record fields must be ints")
                    if p < SMALL:
                        if not trial_prime(p):
                            raise Bad("small p not prime")
                    else:
                        rest = p - 1
                        for q in qs:
                            if not known_prime(q) or rest % q:
                                raise Bad("bad factor of p-1")
                            while rest % q == 0:
                                rest //= q
                        if rest != 1 or not qs:
                            raise Bad("p-1 not completely factored")
                        if pow(a, p - 1, p) != 1 or any(pow(a, (p - 1) // q, p) == 1 for q in qs):
                            raise Bad("Lucas condition fails")
                    primes.add(p)
                    stats["primes"] += 1
                elif t == "claim":
                    m, j, f = r["m"], r["j"], r["f"]
                    if not (is_int(m) and is_int(j) and type(f) is list):
                        raise Bad("claim fields must be ints / list")
                    if m < 2 or m <= T or j < 0:
                        raise Bad("claim needs m >= 2, m > T, j >= 0")
                    prod, last = 1, 1
                    for pe in f:
                        if not (type(pe) is list and len(pe) == 2 and is_int(pe[0]) and is_int(pe[1])):
                            raise Bad("factor entry must be [int, int]")
                        p, e = pe
                        if p <= last or e < 1 or not known_prime(p):
                            raise Bad("factorization entry invalid")
                        last = p
                        prod *= p ** e
                    if prod != m:
                        raise Bad("factorization product != m")
                    stats["claims"] += 1
                    L = lam(m)
                    if j < L:
                        stats["lambda_shortcut"] += 1
                    else:
                        stats["max_slack"] = max(stats["max_slack"], j - L)
                        bound, x = 3 ** j, 1
                        while 2 * x <= m and (x * (m - x)) ** 3 <= bound:
                            if not refute(x, m - x, j):
                                raise Bad("sum split %d + %d not refuted" % (x, m - x))
                            x += 1
                        stats["sum_checks"] += x - 1
                        stats["max_sum_loop"] = max(stats["max_sum_loop"], x - 1)
                        divs = [1]
                        for p, e in f:
                            divs = [d * p ** i for d in divs for i in range(e + 1)]
                        for d in divs:
                            if 2 <= d and d * d <= m:
                                stats["prod_checks"] += 1
                                if not refute(d, m // d, j):
                                    raise Bad("product split %d * %d not refuted" % (d, m // d))
                    if j > proven.get(m, -1):
                        proven[m] = j
                elif t == "end":
                    if r.get("records") != n_rec or not is_int(r.get("records")):
                        raise Bad("record count mismatch")
                    if proven.get(target, -1) < gt:
                        raise Bad("target claim not established")
                    done = True
                    continue
                else:
                    raise Bad("unknown record type")
                n_rec += 1
            except Bad as e:
                print("REJECTED line %d: %s" % (no, e))
                return 1
            except (KeyError, TypeError, ValueError, AttributeError) as e:
                print("REJECTED line %d: malformed (%s)" % (no, e))
                return 1
    if not done:
        print("REJECTED: no end record")
        return 1
    print("ACCEPTED: ||%d|| > %d   stats=%s" % (target, gt, json.dumps(stats)))
    if demand_out is not None:
        vals = sorted(need.items())
        with open(demand_out, "w") as fo:
            json.dump({"count": len(vals), "max_index": vals[-1][0] if vals else 0,
                       "max_required": max((v for _, v in vals), default=0),
                       "need": vals}, fo)
        print("demand: %d table entries needed above max(1, lambda); written to %s" % (len(vals), demand_out))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except Bad as e:
        print("REJECTED: %s" % e)
        sys.exit(1)
```


---
### `certificates/lower/check_lower.py`

```python
#!/usr/bin/env python3
"""Independent checker for lower-bound certificates  ||target|| > claim_gt.

Written from research/2026-11-25-certificate-architecture.md (section 5) only.
Standard library only; deliberately imports nothing from algorithms/.

Version 2 (hardened after the EXP-0004 audit, findings F1, F2, M1, F5-F7, and the EXP-0005 review):
  * every numeric field must have Python type exactly ``int`` (bools, floats, NaN and
    Infinity are rejected; JSON number tokens with a fraction or exponent are rejected while
    parsing), and duplicate JSON keys are rejected;
  * records must have exactly the fields of the spec;
  * claims need m >= 2 (Theorem C) and the table must have T >= 1;
  * the expected target, claim_gt and table SHA-256 are command-line inputs, and the header must
    match them, so the verdict is bound to the intended statement;
  * the last claim must be the target claim (spec section 4);
  * every failure, including I/O and gzip errors, is reported as REJECTED with exit code 1.
  * resource guards (reject only): a factor p^e or a partial product above m, more than 2^20 divisors;
  * table sanity (necessary conditions only): c[1] = 1 and c[v] <= 3*bitlen(v) - 2.

Usage:
  python3 -I check_lower.py CERT.jsonl[.gz] TABLE.bin --target N --claim-gt J --table-sha256 HEX
Exit 0 and print the verdict if every record checks; exit 1 with the failing line otherwise.
"""
import argparse
import gzip
import hashlib
import json
import re
import sys

SMALL = 1 << 16
MAX_DIVISORS = 1 << 20   # resource limit only: a claim over the limit is rejected, never accepted
HEX64 = re.compile(r"[0-9a-f]{64}")
DECIMAL = re.compile(r"[1-9][0-9]*")

HEADER_KEYS = {"type", "version", "target", "claim_gt", "table"}   # "generator" is optional
PRIME_KEYS = {"type", "p", "a", "q"}
CLAIM_KEYS = {"type", "m", "j", "f"}
END_KEYS = {"type", "records"}


class Reject(Exception):
    pass


def is_int(v):
    """Exactly int: excludes bool (a subclass of int) and float."""
    return type(v) is int


def _no_float(token):
    raise Reject(f"non-integer number {token!r}")


def _no_dupes(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise Reject(f"duplicate key {k!r}")
        out[k] = v
    return out


def parse(line):
    """Strict JSON: integers only, no NaN/Infinity, no duplicate keys, top level must be an object."""
    r = json.loads(line, parse_float=_no_float, parse_constant=_no_float, object_pairs_hook=_no_dupes)
    if type(r) is not dict:
        raise Reject("record is not a JSON object")
    return r


def lam(v):
    """Least j with v^3 <= 3^j (integers only)."""
    j, c, p = 0, v ** 3, 1
    while p < c:
        p *= 3
        j += 1
    return j


def small_prime(p):
    if p < 2:
        return False
    i = 2
    while i * i <= p:
        if p % i == 0:
            return False
        i += 1
    return True


class Checker:
    def __init__(self, table):
        self.c = table
        self.T = len(table) - 1
        self.primes = set()
        self.proven = {}
        self.header = None
        self.records = 0
        self.last_claim = None

    def is_known_prime(self, p):
        return is_int(p) and (p in self.primes or (p < SMALL and small_prime(p)))

    def LB(self, v):
        if v <= self.T:
            return self.c[v]
        return max(1, lam(v), self.proven.get(v, -1) + 1)

    def check_table_sanity(self):
        """Cheap necessary conditions on the table (it is still a trusted input, see the spec).

        c[1] must be 1, and c[v] <= 3*bitlen(v) - 2 for every v (writing v in binary by Horner's rule
        with 2 = 1+1 uses at most that many ones), so no entry exceeds a known upper bound on ||v||."""
        if self.c[1] != 1:
            raise Reject("table entry c[1] must be 1")
        b = 1
        while (1 << (b - 1)) <= self.T:
            lo, hi = 1 << (b - 1), min(1 << b, self.T + 1)
            if max(self.c[lo:hi]) > 3 * b - 2:
                raise Reject(f"table entry for a {b}-bit number exceeds the upper bound 3*{b}-2")
            b += 1

    def check_header(self, r, table_sha, target, claim_gt):
        keys = set(r)
        if not (HEADER_KEYS <= keys <= HEADER_KEYS | {"generator"}):
            raise Reject("header fields differ from the spec")
        if r["type"] != "header" or not is_int(r["version"]) or r["version"] != 1:
            raise Reject("first record must be a version-1 header")
        t, g, tb = r["target"], r["claim_gt"], r["table"]
        if type(t) is not str or not DECIMAL.fullmatch(t):
            raise Reject("header target must be a canonical decimal string")
        if not is_int(g) or g < 0:
            raise Reject("header claim_gt must be a non-negative integer")
        if type(tb) is not dict or not is_int(tb.get("T")) or type(tb.get("sha256")) is not str:
            raise Reject("header table must give integer T and string sha256")
        if not (set(tb) <= {"T", "sha256", "format"}):
            raise Reject("header table fields differ from the spec")
        if self.T < 1:
            raise Reject("table must contain at least ||1|| (T >= 1)")
        self.check_table_sanity()
        if tb["T"] != self.T or tb["sha256"] != table_sha:
            raise Reject("table does not match header (T or SHA-256)")
        if target is not None and int(t) != target:
            raise Reject(f"header target {t} is not the expected target {target}")
        if claim_gt is not None and g != claim_gt:
            raise Reject(f"header claim_gt {g} is not the expected {claim_gt}")
        self.header = r

    def prime(self, r):
        if set(r) != PRIME_KEYS:
            raise Reject("prime record fields differ from the spec")
        p, a, qs = r["p"], r["a"], r["q"]
        if not (is_int(p) and p >= 2 and is_int(a) and type(qs) is list and all(is_int(q) for q in qs)):
            raise Reject("prime record needs integer p >= 2, integer a and a list of integers q")
        if p < SMALL:
            if not small_prime(p):
                raise Reject(f"{p} is not prime")
        else:
            if not qs:
                raise Reject("Pratt record without factors of p-1")
            if any(x >= y for x, y in zip(qs, qs[1:])):
                raise Reject("factors of p-1 must be strictly increasing")
            rest = p - 1
            for q in qs:
                if not self.is_known_prime(q):
                    raise Reject(f"factor {q} of p-1 not known prime")
                if rest % q:
                    raise Reject(f"{q} does not divide p-1")
                while rest % q == 0:
                    rest //= q
            if rest != 1:
                raise Reject("p-1 not fully factored")
            if pow(a, p - 1, p) != 1:
                raise Reject("Fermat condition fails")
            for q in qs:
                if pow(a, (p - 1) // q, p) == 1:
                    raise Reject(f"witness order divides (p-1)/{q}")
        self.primes.add(p)

    def claim(self, r):
        if set(r) != CLAIM_KEYS:
            raise Reject("claim record fields differ from the spec")
        m, j, f = r["m"], r["j"], r["f"]
        if not (is_int(m) and is_int(j) and type(f) is list):
            raise Reject("claim needs integer m, integer j and a list f")
        if m < 2 or m <= self.T or j < 0:
            raise Reject("claim must have m >= 2, m > T and j >= 0")
        if j > 3 * m.bit_length():
            # ||m|| <= 3 log2 m < 3 * bitlen(m) for m >= 2, so such a claim is false anyway;
            # rejecting it early only avoids a very long sum loop.
            raise Reject("j exceeds the trivial upper bound 3*bitlen(m)")
        prod, prev, nd = 1, 1, 1
        for pe in f:
            if not (type(pe) is list and len(pe) == 2 and is_int(pe[0]) and is_int(pe[1])):
                raise Reject("factor entry must be a pair of integers [p, e]")
            p, e = pe
            if p <= prev:
                raise Reject("factor primes must be strictly increasing")
            prev = p
            if e < 1 or e > m.bit_length() or not self.is_known_prime(p):
                raise Reject(f"factor {p}^{e} not a verified prime power")
            if (p.bit_length() - 1) * e >= m.bit_length():
                # p^e >= 2^((bitlen(p)-1)*e) >= 2^bitlen(m) > m: cannot divide m (checked before the power)
                raise Reject(f"factor {p}^{e} exceeds m")
            prod *= p ** e
            if prod > m:
                raise Reject("factorization exceeds m")
            nd *= e + 1
            if nd > MAX_DIVISORS:
                raise Reject(f"more than {MAX_DIVISORS} divisors (resource limit)")
        if prod != m:
            raise Reject("factorization does not multiply to m")
        if j >= lam(m):
            # sums m = x + (m - x), Selfridge cut-off (Fact S)
            x, lim = 1, 3 ** j
            while 2 * x <= m and (x * (m - x)) ** 3 <= lim:
                if self.LB(x) + self.LB(m - x) <= j:
                    raise Reject(f"sum split {x} + {m - x} not refuted")
                x += 1
            # products m = d * (m/d), all divisors from the verified factorization
            ds = [1]
            for p, e in f:
                ds = [d * p ** i for d in ds for i in range(e + 1)]
            for d in ds:
                if d >= 2 and d * d <= m and self.LB(d) + self.LB(m // d) <= j:
                    raise Reject(f"product split {d} * {m // d} not refuted")
        if j > self.proven.get(m, -1):
            self.proven[m] = j
        self.last_claim = (m, j)

    def run(self, lines, table_sha, target=None, claim_gt=None):
        """Check all records. ``target`` / ``claim_gt``, if given, must match the header."""
        verdict = None
        no = 0
        try:
            for no, line in enumerate(lines, 1):
                try:
                    r = parse(line)
                    t = r.get("type")
                    if no == 1:
                        self.check_header(r, table_sha, target, claim_gt)
                    elif verdict is not None:
                        raise Reject("records after end")
                    elif t == "prime":
                        self.prime(r)
                    elif t == "claim":
                        self.claim(r)
                    elif t == "end":
                        if set(r) != END_KEYS or not is_int(r["records"]) or r["records"] != self.records:
                            raise Reject("record count mismatch (truncated or padded)")
                        tgt, g = int(self.header["target"]), self.header["claim_gt"]
                        if self.proven.get(tgt, -1) < g:
                            raise Reject(f"target claim ||{tgt}|| > {g} not established")
                        if self.last_claim is None or self.last_claim[0] != tgt or self.last_claim[1] < g:
                            raise Reject("the last claim must be the target claim")
                        verdict = (tgt, g)
                    else:
                        raise Reject(f"unknown record type {t!r}")
                    if no > 1 and t != "end":
                        self.records += 1
                except Reject as e:
                    raise Reject(f"line {no}: {e}") from None
                except (KeyError, TypeError, ValueError, AttributeError, RecursionError, MemoryError) as e:
                    raise Reject(f"line {no}: malformed record ({type(e).__name__}: {e})") from None
        except (OSError, EOFError, UnicodeDecodeError) as e:
            raise Reject(f"after line {no}: cannot read certificate ({type(e).__name__}: {e})") from None
        if verdict is None:
            raise Reject("missing end record (truncated file)")
        return verdict


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check a lower-bound certificate ||target|| > claim_gt.")
    ap.add_argument("cert")
    ap.add_argument("table")
    ap.add_argument("--target", required=True, type=int, help="expected target n (decimal)")
    ap.add_argument("--claim-gt", required=True, type=int, help="expected claim: ||n|| > CLAIM_GT")
    ap.add_argument("--table-sha256", required=True, help="expected SHA-256 of the table file")
    a = ap.parse_args(argv)
    try:
        data = open(a.table, "rb").read()
        sha = hashlib.sha256(data).hexdigest()
        if not HEX64.fullmatch(a.table_sha256) or sha != a.table_sha256:
            raise Reject(f"table SHA-256 {sha} is not the expected {a.table_sha256}")
        opener = gzip.open if a.cert.endswith(".gz") else open
        with opener(a.cert, "rt", encoding="utf-8") as fh:
            tgt, g = Checker(data).run(fh, sha, a.target, a.claim_gt)
    except Reject as e:
        print(f"REJECTED: {e}")
        return 1
    except (OSError, EOFError, UnicodeDecodeError) as e:
        print(f"REJECTED: cannot read input ({type(e).__name__}: {e})")
        return 1
    print(f"ACCEPTED: ||{tgt}|| > {g}  (table sha256 {sha})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```


---
### `certificates/verify.py`

```python
#!/usr/bin/env python3
"""Verify every upper-bound certificate under certificates/.

A certificate is a JSON file with at least: id, n (decimal string), ones, expression.
Verification = the expression is in the strict grammar {1, +, *, (, )}, evaluates
exactly to n, and contains exactly `ones` ones. This proves ||n|| <= ones and
nothing more.

Usage:  python3 certificates/verify.py [FILE ...]     (default: all *.json here)
Exit code 0 iff every certificate verifies.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from algorithms.expression import ExpressionError, evaluate  # noqa: E402

REQUIRED = ("id", "n", "ones", "expression")


def verify(path: Path) -> tuple[bool, str]:
    try:
        c = json.loads(path.read_text())
    except Exception as e:  # noqa: BLE001
        return False, f"unreadable JSON: {e}"
    missing = [k for k in REQUIRED if k not in c]
    if missing:
        return False, f"missing keys {missing}"
    try:
        ev = evaluate(c["expression"])
    except ExpressionError as e:
        return False, f"bad expression: {e}"
    n = int(c["n"])
    if ev.value != n:
        return False, f"evaluates to {ev.value}, not {n}"
    if ev.ones != int(c["ones"]):
        return False, f"has {ev.ones} ones, certificate says {c['ones']}"
    return True, f"||{c.get('n_form', n)}|| <= {ev.ones}"


def main(argv: list[str]) -> int:
    files = [Path(a).resolve() for a in argv] or sorted(Path(__file__).parent.rglob("*.json"))
    ok_all = True
    for f in files:
        ok, msg = verify(f)
        ok_all &= ok
        shown = f.relative_to(ROOT) if f.resolve().is_relative_to(ROOT) else f
        print(f"{'OK  ' if ok else 'FAIL'} {shown}: {msg}")
    return 0 if ok_all else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```


---
### `algorithms/expression.py`

```python
"""Safe parsing, evaluation and one-counting for integer-complexity expressions.

Grammar (no `eval`, no other digits, no subtraction or powers):

    expr   := term ('+' term)*
    term   := factor ('*' factor)*
    factor := '1' | '(' expr ')'

Whitespace is ignored. The parser is iterative over '+' / '*' chains and
recursive only over parentheses, so the recursion depth equals the nesting
depth of the input.

An expression that evaluates to n using k ones is a *certificate* that
||n|| <= k. It says nothing about lower bounds.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass

ALLOWED = frozenset("1+*() \t\n\r")


class ExpressionError(ValueError):
    """Raised for any input outside the grammar."""


@dataclass(frozen=True)
class Evaluation:
    value: int
    ones: int
    max_depth: int


class _Parser:
    def __init__(self, s: str) -> None:
        self.s = s
        self.i = 0
        self.depth = 0
        self.max_depth = 0

    def _peek(self) -> str:
        s, i = self.s, self.i
        while i < len(s) and s[i] in " \t\n\r":
            i += 1
        self.i = i
        return s[i] if i < len(s) else ""

    def expr(self) -> int:
        v = self.term()
        while self._peek() == "+":
            self.i += 1
            v += self.term()
        return v

    def term(self) -> int:
        v = self.factor()
        while self._peek() == "*":
            self.i += 1
            v *= self.factor()
        return v

    def factor(self) -> int:
        c = self._peek()
        if c == "1":
            self.i += 1
            return 1
        if c == "(":
            self.i += 1
            self.depth += 1
            self.max_depth = max(self.max_depth, self.depth)
            v = self.expr()
            if self._peek() != ")":
                raise ExpressionError(f"expected ')' at position {self.i}")
            self.i += 1
            self.depth -= 1
            return v
        if c == "":
            raise ExpressionError("expression ended unexpectedly")
        raise ExpressionError(f"unexpected {c!r} at position {self.i}")


def evaluate(s: str) -> Evaluation:
    """Parse ``s`` strictly and return its value, number of ones and nesting depth."""
    if not isinstance(s, str):
        raise ExpressionError("expression must be a string")
    bad = set(s) - ALLOWED
    if bad:
        raise ExpressionError(f"disallowed characters: {sorted(bad)!r}")
    # Each '(' costs a few Python frames; make room for deep but legitimate inputs.
    need = 4 * s.count("(") + 100
    old = sys.getrecursionlimit()
    if need > old:
        sys.setrecursionlimit(need)
    try:
        p = _Parser(s)
        value = p.expr()
        if p._peek():
            raise ExpressionError(f"trailing input at position {p.i}")
    except RecursionError as e:  # pragma: no cover - defensive
        raise ExpressionError("expression nests too deeply") from e
    finally:
        sys.setrecursionlimit(old)
    return Evaluation(value=value, ones=s.count("1"), max_depth=p.max_depth)


# ---------------------------------------------------------------------------
# Building expressions
# ---------------------------------------------------------------------------

def ones_sum(k: int) -> str:
    """'1+1+...+1' with k ones (k >= 1)."""
    if k < 1:
        raise ValueError("k must be >= 1")
    return "+".join("1" * k)


def add(a: str, b: str) -> str:
    return f"{a}+{b}"


def mul(a: str, b: str) -> str:
    return f"({a})*({b})"


# ---------------------------------------------------------------------------
# Export to Lean 4 (used to generate formal certificates in lean/)
# ---------------------------------------------------------------------------

class _LeanBuilder(_Parser):
    """Same grammar as _Parser, but builds a Lean term of type IntegerComplexity.Expr."""

    def expr(self) -> str:  # type: ignore[override]
        v = self.term()
        while self._peek() == "+":
            self.i += 1
            v = f"(.add {v} {self.term()})"
        return v

    def term(self) -> str:  # type: ignore[override]
        v = self.factor()
        while self._peek() == "*":
            self.i += 1
            v = f"(.mul {v} {self.factor()})"
        return v

    def factor(self) -> str:  # type: ignore[override]
        c = self._peek()
        if c == "1":
            self.i += 1
            return ".one"
        if c == "(":
            self.i += 1
            v = self.expr()
            if self._peek() != ")":
                raise ExpressionError(f"expected ')' at position {self.i}")
            self.i += 1
            return v
        raise ExpressionError(f"unexpected {c!r} at position {self.i}")


def to_lean(s: str) -> str:
    """Translate a checked expression string into a Lean `IntegerComplexity.Expr` term."""
    evaluate(s)  # validates characters and grammar first
    old = sys.getrecursionlimit()
    sys.setrecursionlimit(max(old, 4 * s.count("(") + 100))
    try:
        p = _LeanBuilder(s)
        out = p.expr()
    finally:
        sys.setrecursionlimit(old)
    return out
```


---
### `research/lit-Iraids2012.md`

```
# Literature note: Iraids et al. 2012 — Cor. 2, the definition of H, Observation 2

Read from the source on 2026-12-14 (Claude Code, thread "Verify Iraids source"), to settle BLOCKED.md B-5(c)
and the open labels of R-0206 (EXP-0008).

## Sources read

| Version | Where fetched | SHA-256 of the PDF as fetched |
|---------|---------------|-------------------------------|
| arXiv:1203.6462v1 (29 Mar 2012) | `https://arxiv.org/pdf/1203.6462v1` | `038e4d8afa005adf8ed11567019ae653e00ac586236b70f5eb82eebad1d651bf` |
| Journal: *Sci. Papers Univ. Latvia, Computer Science and IT* 787 (2012) 153–179 | `https://www.bjmc.lu.lv/fileadmin/user_upload/lu_portal/projekti/bjmc/Contents/787_9.pdf` | `a07ac7e32eb53aa2b77afe473df62b3d52787740b0d25bab56eed2d4e8a88a1f` |

Text was extracted with `pdftotext -layout`; the floor brackets survive in the arXiv extraction (`blog2 nc`) and are lost in
the journal extraction. The PDFs are not committed (copyright); re-fetch and compare the hash.

## Verbatim (arXiv v1; the journal text is the same apart from numbering)

**Corollary 2** (arXiv: after Theorem 6; journal: p. 163, after Theorem 8):

> Corollary 2. (Kaspars Balodis) If n > 1, then ‖2^n − 1‖ ≤ 2n + ⌊log₂ n⌋ + H(n) − 3,
> where H(n) is the number of 1-s in the binary representation of n, i.e., H(n) is the Hamming weight of n in binary.

Proof sketch in the source: from Thm 6/8 (a) A(2n) ≤ A(n) + B(n), (c) A(n+1) ≤ A(n) + 1, with B(n) = 1 and A(1) = A(2) = −1;
rule (c) H(n) − 1 times, rule (a) ⌊log₂ n⌋ − 1 times, giving A(n) ≤ H(n) − 1 + ⌊log₂ n⌋ − 1 + (−1).
Here A(n) = ‖2^n − 1‖ − 2n, B(n) = ‖2^n + 1‖ − 2n.

**Observation 2** (arXiv §5.3 after Table 3; journal p. 174, §5.3):

> Thus, it seems, the upper bound of Theorem 2 is exact for all n = 2^k, k > 0:
>
> Observation 2. For all 0 ≤ k ≤ 5, ‖2^(2^k) − 1‖ = 2 · 2^k + k − 2.

## What this settles

| Question | Answer | Status |
|----------|--------|--------|
| Is H the binary Hamming weight? | Yes, defined verbatim in Cor. 2. The floor is ⌊log₂ n⌋. | `LITERATURE` (source read) |
| Does our formula match the source's Table 3 bound column? | Yes: ⌊log₂ k⌋ + popcount(k) − 3 reproduces all 38 printed values of the column "⌊log₂ n⌋ + H(n) − 3" for n = 2..39 (script in RESEARCH_LOG 2026-12-14). | `COMPUTATIONALLY VERIFIED` (against the printed table) |
| Is the value 132 for 2^64 − 1 what Observation 2's formula gives at k = 6? | Yes: 2 · 2^6 + 6 − 2 = 132. Our plan note's form 2^(j+1) + j − 2 is the same expression. | `LITERATURE` (formula) |
| What does the source actually claim at k = 6? | Nothing proven: Observation 2 is stated for 0 ≤ k ≤ 5 only; the sentence before it says "it seems" the bound is exact for all n = 2^k. k = 6 (n = 64) is the first case beyond their 10¹² range. | `LITERATURE` |
| Relation between Observation 2 and Cor. 2 | For n = 2^j, ⌊log₂ n⌋ = j and H(n) = 1, so Cor. 2 gives ‖2^(2^j) − 1‖ ≤ 2^(j+1) + j − 2. Observation 2 at j is exactly "Cor. 2 is tight at n = 2^j". | `PROVEN` (one line of arithmetic) |

## Two small slips in the source (do not change any of our results)

1. **k = 0 in Observation 2.** For k = 0 the formula gives 2 · 1 + 0 − 2 = 0, but ‖2^1 − 1‖ = ‖1‖ = 1 (their own Table 3
   lists A(1) = −1, i.e. ‖1‖ = 1). So Observation 2 as printed is false at k = 0 and correct for 1 ≤ k ≤ 5
   (‖3‖ = 3, ‖15‖ = 8, ‖255‖ = 17, ‖65535‖ = 34, ‖2^32 − 1‖ = 67, all in Table 3 and in our tables). Cor. 2 itself requires
   n > 1, consistent with the k ≥ 1 reading. Status of the slip: `PROVEN` (‖1‖ = 1 by definition).
2. **"Theorem 2" cross-reference.** The sentence before Observation 2 and the sentence before Table 3 call the bound
   "the upper bound of Theorem 2"; Theorem 2 in both versions is the equality case of ‖n‖ = 3 log₃ n. The bound meant is Cor. 2
   (the Table 3 column is Cor. 2's expression).

## Consequences for our records

- R-0206 (EXP-0008) said "H = Hamming weight, our reading" and "(i) not checked against the source". Both are now
  source-checked; R-0206 is superseded by R-0207.
- With R-0203 (k = 64 certified), Observation 2 now holds for 1 ≤ k ≤ 6: the k = 6 case is `COMPUTATIONALLY VERIFIED`
  (not `PROVEN`), see R-0207. The general statement for all k ≥ 1 stays a `CONJECTURE` (H-0003).
- Tightness of Cor. 2 over all our data (k = 2..69): k ∈ {2, 3, 4, 5, 8, 10, 11, 16, 17, 32, 33, 34, 64, 65, 66, 67, 68, 69}.
  For k = 68, 69 the tightness rests on the `CONJECTURE` values of R-0204.
```
