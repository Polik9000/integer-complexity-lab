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
