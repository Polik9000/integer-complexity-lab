# Reproduction package

The two scripts in this folder need **Python ≥ 3.10 and the standard library only**: no network, no
floating point, no third-party packages. `pytest` (for the test wrappers) and TeX Live (for the PDF)
are optional.

## Getting the code at a fixed revision

The manuscript is on an unmerged pull request (#20). The frozen revision is given in
[../README.md](../README.md) ("Revision") and in the PR description.

```bash
git clone https://github.com/Polik9000/integer-complexity-lab
cd integer-complexity-lab
git fetch origin refs/pull/20/head
git checkout --detach FETCH_HEAD
git rev-parse HEAD        # compare with the frozen revision
```

## What to run (from the repository root)

```bash
# standard library only
python3 -I papers/mersenne-binary-weight/code/verify_drift.py    # ~8 s, prints JSON, PASS on stderr
python3 -I papers/mersenne-binary-weight/code/trees.py           # ~1 s, PASS
python3 -I -O papers/mersenne-binary-weight/code/trees.py        # same result: no assert is used
python3 -I research/sparse-exponents/F-d1-audit/verify.py        # second checker (stage F, outside code/)

# optional, needs pytest
python3 -m pytest -q tests/test_mersenne_weight_paper.py tests/test_sparse_block_certificate_span.py
python3 -m pytest -q                                              # whole repository

# optional, needs TeX Live 2023+
cd papers/mersenne-binary-weight/manuscript && latexmk -pdf main.tex
```

## `verify_drift.py` (Lemma 4.1 and the constants of §5)

1. Regenerates the vector $v$ (30 rounds of a rounded value iteration; untrusted heuristic).
2. Checks Lemma 4.1 exactly: oscillation $<8\cdot10^6$, and for each state an admissible prime,
   tested as the integer inequality of the manuscript with right-hand sides
   2656000, 6314490, 15417602, 26097171 for $p=2,3,5,7$.
3. Rejects 4 tampered copies; checks the constants of §5 (flush cost 37, Chebyshev bound
   40108020401/10^20, mean bound −299839550150542962357/10^20 < −2, supply,
   $1/(6(b+1))=1/600066>10^{-6}$, $\tau=c-10^{-6}>0$, the corollary thresholds).
4. Recomputes the worked example of the proof ($s=1590$, $p=2$: drift $-538/10^6$).

Reference run (20 Dec 2026, Linux x86-64 container, CPython 3.13.18, 7.9 s): all 20,160 states
pass; oscillation 7459621/10^6; 15,290 states have exactly one admissible prime, 4,639 exactly two,
231 exactly three, none four; smallest admissible prime {2: 15841, 3: 2659, 5: 1217, 7: 443};
smallest slack 38/10^6 beyond the margin, at $s=1590$; vector digest
`dd1a01d78493f6a5f631cb5eb42087c87ef26d096b45fc96aa408aa257209be4`.

## Why F reports different prime counts

Both programs accept the **same vector $v$** (the same digest). They report a different prime per
state because they use different selection rules, and any admissible prime is enough for the proof:

* `verify_drift.py` (H) reports the **smallest admissible prime**, using the exact inequality.
* F's `verify.py` first computes, for every prime, the rounded score
  $\lceil \text{mean} - 1328\lfloor 1000\log_2 p\rfloor\rceil$, takes the prime with the **smallest
  score** (ties to the smaller prime), and then checks for that prime a condition that is stronger
  than the exact one (it uses the rounded-down logarithm).

The rules pick different primes in 400 states. Example: at $s=10$ the scores are $-661$ for $p=2$
and $-662$ for $p=5$, so F picks 5, while H picks 2 (the smallest admissible). The digest match
shows that the two programs check the same vector; it says nothing about the choices or about the
digit base $D$.

## `trees.py` (Lemmas 2.1–2.3)

Builds explicit trees from leaves 1 with `+` and `*`, evaluates them exactly and counts leaves:
the repunit identities, single steps $q\to pq+r$, the Balodis tree for $2\le k<600$, and fixed
blocks for several factor orderings. It also compares, for all orderings of the factors of
$D\in\{12, 30, 84, 630\}$ and all $u<D$, the division run on $Dq+u$ with the run on $u$
(same remainders, final quotient $q$), which is the remainder transfer of Lemma 2.3. Every check
raises an explicit error, so the script is also valid under `python3 -O`.

## Related fix

The A-route checker fix (D2 §3.2) lives in `research/sparse-exponents/A-literature/certificate.py`
with the regression test `tests/test_sparse_block_certificate_span.py`.
