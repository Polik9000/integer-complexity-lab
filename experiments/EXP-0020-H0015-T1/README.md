# EXP-0020 — Test T1 of H-0015 (H-0013 for ℓ ≥ 7)

- **Question / method.** As registered in `hypotheses/H-0015-family-margin-gap-l7.md` before the run (commit ad5be47; the
  amendment ba3f423 on how C(a) is obtained for a > 4·10⁸ was registered before R2 and P ran):
  `research/atlas2/T0056-H0013-r2/scan_h0013_repair.py OUT.jsonl`. Regions:
  - R1: ℓ ∈ [7, 16], every member with ℓ_(r−1) ≤ 5, k ∈ [ℓ + ℓ_(r−1), ℓ + 5]. The heuristic scans EXP-0017 and EXP-0018 never
    reached this window. But 6 of its 150 pairs (N ≤ 4·10⁸) were already seen in the table scan of T0056 before H-0015 was
    formulated, and 23 (N ≤ 4·10⁹) lie in the range of T0025's `lstar.py`. So 144 pairs, respectively 127, are fresh.
  - R2: ℓ ∈ {20, 21}, every member with r ≤ 2, k ∈ [ℓ + ℓ_(r−1), ℓ + ℓ_(r−1) + 4].
  - Power check P: r = 2, ℓ ∈ {20, 21}, ℓ_1 ∈ {ℓ − 3, ℓ − 2}, k ∈ [ℓ + ℓ_1 − 4, ℓ + ℓ_1 − 1].
  For each pair the exact table is used if N ≤ 4·10⁸, otherwise `ubsearch.py` (T0021) with budget 3k + C(a) + 2. C(a) for
  a > 4·10⁸ is the ones count of an explicit expression, certified exact by Algorithm 7 over S₃₄ (T0015 certificate
  principle, conditional on INV₃₄).
- **Why this run is allowed** (STATE.md, Strategie): it tests a pre-registered prediction about a general statement
  (H-0015, which would give #U(X) ≥ X^c through T0025 Věta 2).
- **Code version.** research/loop ba3f423 (scan script). Table cost.bin of EXP-0011 (SHA-256 939a78d3…bc6f).
- **Cost class.** Tiny: 3 s wall, 13.8 worker-seconds, 4 workers. Environment: 4 vCPU container, Python 3.13.

## Results (2026-12-25)

The first start (11:28 UTC) stopped with an error for ℓ ∈ {20, 21}: C(a) was outside the table. By then 77 of 80 R1
members had run, with no violation. After the amendment the whole test was rerun (11:29 UTC):

| region | members | pairs | violations |
|---|---:|---:|---:|
| R1 | 80 | 150 | **0** |
| R2 | 37 | 185 | **0** |
| P | 4 | 16 | 4 |

The four hits in P are (ℓ, ℓ_1, k) = (20, 18, 35), (20, 17, 36), (21, 19, 37), (21, 18, 38), i.e. k = ℓ + ℓ_1 − 3 for
ℓ_1 = ℓ − 2 and k = ℓ + ℓ_1 − 1 for ℓ_1 = ℓ − 3. This is the pattern seen in EXP-0018. Each was converted by
`T0025-gapped-members/ub2expr.py` and checked with `algorithms/expression.evaluate`: the value is correct and the ones count is
exactly 3k + C(a) + 2.

Output `h0015_T1.jsonl` (committed, 13 713 bytes, SHA-256 03e918454207f89c5d2dacb2ad762dcbbcef96048c8257d7d129249fe42e9a5e).

## Conclusions and statuses

- The prediction held: no violation in R1 ∪ R2, and the power check found hits. H-0015 stays `CONJECTURE`, with weak
  support (heuristic search, a pre-registered test passed).
- Violations below the threshold at ℓ ∈ {20, 21} (P): rigorous upper bounds (strict parser). They agree with the known
  crossing mechanism (`OBSERVATION`).

## What this does not show

- That no violation exists in R1 ∪ R2: `ubsearch.py` is heuristic, so absence is not a proof.
- Anything for ℓ > 21 or k beyond the scanned windows.
- The C(a) values for ℓ ∈ {20, 21} depend on INV₃₄ (as in T0015).
