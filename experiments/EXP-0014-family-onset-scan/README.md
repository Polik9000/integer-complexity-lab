# EXP-0014 — Dips in the T0007 family beyond the table (test T1 of H-0011)

- **Question.** Do members of the T0007 family $a=3^\ell+c_r$, $b=(a+1)/3$ have dips $C(a3^k+b)<3k+C_*(a)+r+2$ at
  $k\ge2\ell+2r+2$ (H-0011, registered in `c618660` before the run)?
- **Method.** `research/atlas2/T0021-family-L1/scan_h0011.py`: members with $r\le4$, $\ell\le14$ ($r=1$: $\ell\le18$), $k\le40$.
  For $N\le4\cdot10^9$ the exact table is used; beyond it `ubsearch.py` tries to prove $C(N)\le3k+C_*(a)+r+1$ by
  decompositions down to the table, with Selfridge pruning. Found dips are rigorous upper bounds (expressions); a missing
  dip is not a proof.
- **Cost class.** 4 worker processes. This plan was written while the run was already going (started without a plan, a
  process lapse noted here). The run is capped at 60 min wall (≈ 4 CPU-h, the reviewer's limit); members not reached by
  then are reported as not tested.
- **Environment.** 4 vCPU, 15 GB RAM, Python 3, exact table of EXP-0011.

## Results (2026-12-24)

Completed within the cap: 797 members, 45 min wall, 10 974 worker-seconds (≈ 3.05 CPU-h), output `h0011_T1.jsonl`.
- 31 members are "persistent" (dips at every k from 2ℓ+2r+2 to 40, i.e. F(a,b) < C_*(a) + r + 2; H-0011 does not apply).
- 766 non-persistent members: **no dip at k ≥ 2ℓ + 2r + 2**, so test T1 passed in its range. The largest last dip relative to
  the threshold is −3. Largest last dip per (r, ℓ): r = 1: ℓ − 1 for ℓ ≥ 8; r = 2, 3: about 2ℓ − 3 … 2ℓ + 1; r = 4: up to 2ℓ + 7
  (ℓ = 9: k = 25).
- Interpretation (`OBSERVATION`): for r ≤ 4 the onset is about 2ℓ + O(r) in this range. This does not save H-0011, which is
  refuted by the construction of T0021 (R-0339, r = 72). The construction needs large r (s(b) = r + 2 must exceed the cost of
  the cheap factors), which the scan does not reach.
