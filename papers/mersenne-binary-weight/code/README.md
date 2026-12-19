# Reproduction package

Python ≥ 3.10, standard library only, no network, no floating point. Run from any directory.

```bash
python3 -I verify_drift.py   # ~7 s: regenerates v, checks Lemma 4.1 exactly, rejects 4 tampered
                             # copies, checks all constants of §5; prints PASS and the digest
python3 -I trees.py          # <1 s: builds ~2,900 trees of Lemmas 2.1-2.3, evaluates and counts them
python3 -m pytest -q ../../../tests/test_mersenne_weight_paper.py   # both, as tests
```

Expected digest of $v$ (decimal integers, one per line, LF, states 0..20159):
`dd1a01d78493f6a5f631cb5eb42087c87ef26d096b45fc96aa408aa257209be4` — identical to the one published
by the independent audit F (PR #18, `research/sparse-exponents/F-d1-audit/verify.py`), which was
written separately. `verify_drift.py` was written for this manuscript from the mathematical
specification, without importing F's or D1's code.

Reference run (19 Dec 2026): Linux x86-64 container, CPython 3.13.18; `verify_drift.py` 7.3 s wall,
`trees.py` 0.9 s. Output of `verify_drift.py`: 20,160 states pass, oscillation 7459621/10^6,
smallest-prime choice counts {2: 15841, 3: 2659, 5: 1217, 7: 443} (F reports different counts because
it uses a different tie-break rule; any admissible choice works), Chebyshev bound
40108020401/10^20, mean gap bound −299839550150542962357/10^20.

The A-route checker fix (D2 §3.2) lives in `research/sparse-exponents/A-literature/certificate.py`
with the regression test `tests/test_sparse_block_certificate_span.py`.
