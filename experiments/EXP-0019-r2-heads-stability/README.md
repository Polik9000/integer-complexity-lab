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
| `stab_r2.py ../T0015-alg8-certificate/covering_S34.txt --mode a --brute 7` | 8 280 pairs, 5 720 skipped (corner defect ≥ 3), 10 families, all on E = {g = 2} ∪ {(4,3),(7,3)} with cost 3ℓ+3; bad 0, missed 0 | 13 s |
| `… --mode lead --brute 7` | 0 families; bad 0, missed 0 | 8 s |
| `stab_r2.py S34_t0020_alt.txt --mode a --brute 7` | 42 653 pairs, 25 412 skipped, 42 families, all on E with cost 3ℓ+3 | 36 s |
| `… --mode lead --brute 7` | 7 families, all a = 119, J = 1, cost 3ℓ+3J+3 = C(a)+3 (harmless) | 28 s |
| `… --mode lead --budget-extra 2` (both coverings) | 0 families | < 10 s |
| `… --budget-extra 5` and `7`, both modes (T0015) | 19 / 15 families, missed 0 (brute force up to exponent 8) | 13–19 s |
| `check_alg7.py 50` | 1 128 members (4 ≤ ℓ ≤ 50), 0 failures | 57 s |

Inputs: `covering_S34.txt` (committed, T0015). T0020's S₃₄: `python3 ../T0020-second-implementation/build.py 34`
(23 s; `S34.txt` SHA-256 a95eee43fb563d84b8d5949dcff097d52562becab48928f8fb4a359862c0b168, equal to the T0020 record), then
`python3 ../T0022-weight-bound/conv_t0020.py S34.txt > S34_t0020_alt.txt` (SHA-256
49a566eca4a52e2df85137ded4cb241a4f00aae7e5ba71153a1dc538586955a8, 42 653 lines). Output of `check_alg7.py 50`:
SHA-256 2bea4eccec7bc388c0e0d5f73159630d8ae357ea507a620b5ad176f8e377aa0e (not committed; regenerate with the command).

## Conclusions and statuses

- No representation of 3^J a (J ≥ 1) without a prefactor has cost ≤ C(a) + 3J − 1 over S₃₄ (both implementations):
  `COMPUTATIONALLY VERIFIED` (finite step of Věta S, which is `PROVEN` conditional on the covering).
- C(a) = 3ℓ + 3 exactly on E and C(a) = 3ℓ + 4 otherwise: the same status.
- Per-member confirmation for ℓ ≤ 50 by an independent solver (Algorithm 7): `COMPUTATIONALLY VERIFIED`.

## What this does not show

- Nothing about the covering's correctness itself (it is the stated condition).
- Nothing about H-0013's threshold k ≥ ℓ + ℓ₁; Věta 1 of T0056 has the threshold 3ℓ + 5.12·10⁸.
- The brute-force completeness test only covers exponents ≤ 7 or 8; completeness beyond that rests on the solver's proof
  and the red team.
