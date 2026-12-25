# EXP-0019 — Stability of the r = 2 heads 3^ℓ + 3^ℓ₁ + 11 over the covering S₃₄ (T0056)

- **Question.** Does any representation f(3^e) = 3^J a (a = 3^ℓ + 3^ℓ₁ + 11, 3 ≤ ℓ₁ < ℓ) by a pair of the covering S₃₄
  have cost C + 3Σe ≤ 3ℓ + 3J + 3? For J = 0 this decides C(a) ≤ 3ℓ + 3; for J ≥ 1 (no prefactor 3^i) it is what an
  instability of a would need (argument: `research/atlas2/T0056-H0013-r2/README.md`, Věta S).
- **Hypothesis link.** H-0013 (r = 2), T0028 Věta 3 / T0032 Tvrzení 3 (stability of a was known only for ℓ ≳ 5ℓ₁).
- **Method.** Exact symbolic solver `research/atlas2/T0056-H0013-r2/expsolve.py` (peel the lowest power of 3,
  Fourier–Motzkin pruning, branch only on equalities), driven by `stab_r2.py` over both S₃₄ implementations; brute-force
  completeness check on small exponents; independent per-member check with Algorithm 7 (`check_alg7.py`, T0015 `alg7.py`).
- **Code version.** research/loop, commit recorded in `…/loop/results/T0056.md` (code first committed in 56314a0).
- **Cost class.** Small: every run below 1 CPU-minute; total below 5 CPU-minutes. No plan needed (CLAUDE.md §3.11).
- **Environment.** 4 vCPU container, Python 3.13.18, standard library only. Table cost.bin of EXP-0011 (SHA-256
  939a78d3ddf819c042cbbb386b7f46f1dd4177639947d5708e9f41e42ef7bc6f) only for `check_lemmaP.py` (Lemma P) and as the
  `ICL_COST_BIN` that `ldp.py` opens.

## Commands and results (2026-12-25)

Run in `research/atlas2/T0056-H0013-r2/`.

| command | result | time |
|---|---|---:|
| `stab_r2.py ../T0015-alg8-certificate/covering_S34.txt --mode a --brute 7` | 8 280 pairs, 5 720 skipped (corner defect ≥ 3), 10 families, all on E = {g = 2} ∪ {(4,3),(7,3)} with cost 3ℓ+3; 0 families without points; bad 0, missed 0 (skipped pairs brute-forced too, since the red-team fix) | 14 s |
| `… --mode lead --brute 7` | 0 families; bad 0, missed 0 | 9 s |
| `stab_r2.py S34_t0020_alt.txt --mode a --brute 7` | 42 653 pairs, 25 412 skipped, 42 families, all on E with cost 3ℓ+3; bad 0, missed 0 | 35 s |
| `… --mode lead --brute 7` | 7 families, all a = 119, J = 1, cost 3ℓ+3J+3 = C(a)+3 (harmless); bad 0, missed 0 | 30 s |
| `… --mode lead --budget-extra 2` (both coverings) | 0 families | < 10 s |
| `… --budget-extra 5` and `7`, both modes (T0015) | 19 / 15 families, missed 0 (brute force up to exponent 8) | 13–19 s |
| `check_alg7.py 50` | 1 128 members (4 ≤ ℓ ≤ 50), 0 failures | 57 s |
| second implementation `red-team/reimpl/run.py a 0` / `lead 0` (cluster lemma, written without reading `expsolve.py`; T0015 covering, no skipping) | J = 0: 29 raw families (14 after merging), the same solution set, all on E with excess 0; J ≥ 1: 0 families | 39 s + 37 s |
| `red-team/reimpl/verify.py a 0 pkl 80 40 14` | brute force with exponents ≤ 80/40/14 (d = 1/2/3): 44 solutions = 44 family points; 0 soundness failures | 14 s |

Inputs: `covering_S34.txt` (committed, T0015). T0020's S₃₄: `python3 ../T0020-second-implementation/build.py 34`
(23 s; `S34.txt` SHA-256 a95eee43fb563d84b8d5949dcff097d52562becab48928f8fb4a359862c0b168, equal to the T0020 record), then
`python3 ../T0022-weight-bound/conv_t0020.py S34.txt > S34_t0020_alt.txt` (SHA-256
49a566eca4a52e2df85137ded4cb241a4f00aae7e5ba71153a1dc538586955a8, 42 653 lines). Output of `check_alg7.py 50` without its
last line (that line contains the wall time): 1 128 lines, SHA-256 d185ce3d9402ea67fc93a5b6c6e854622c237e29f22daecb675b329915c2acb1
(not committed; regenerate with `python3 check_alg7.py 50 | head -n -1 | sha256sum`). The hash 2bea4ecc…aa0e recorded
earlier covered the whole output, including the line with "57 s", and cannot be reproduced exactly (record check, 2026-12-25).

## Conclusions and statuses

- No representation of 3^J a (J ≥ 1) without a prefactor has cost ≤ C(a) + 3J − 1 over S₃₄ (both coverings): the
  computer step of Věta S. It is a statement about all ℓ, so it is not labelled `COMPUTATIONALLY VERIFIED`. It rests on the
  correctness of the solver, supported by two independent implementations with different algorithms, brute force and the
  red team. Věta S is `PROVEN` conditional on INV₃₄ and on that step (red-team finding F4, 2026-12-25).
- C(a) = 3ℓ + 3 exactly on E and C(a) = 3ℓ + 4 otherwise: the same status.
- Algorithm 7 over S₃₄ gives min ≥ v for all 1,128 members with ℓ ≤ 50. That is `COMPUTATIONALLY VERIFIED` as a computation
  over the covering. The values C(a) = v and stability for ℓ ≤ 50 that follow from it are conditional on INV₃₄; there are no
  B-6 lower-bound certificates.

## What this does not show

- Nothing about the covering's correctness itself (it is the stated condition).
- Nothing about the threshold k ≥ ℓ + ℓ₁ (H-0013 is refuted for ℓ ≤ 6; H-0015, for ℓ ≥ 7, is open; EXP-0020); Věta 1 of
  T0056 has the threshold 3ℓ + 5.12·10⁸.
- The brute-force completeness tests cover only exponents ≤ 7 or 8 (here) and ≤ 80/40/14 (second implementation).
  Completeness beyond that rests on the two solvers' proofs and the red team (`research/atlas2/T0056-H0013-r2/red-team/`).
