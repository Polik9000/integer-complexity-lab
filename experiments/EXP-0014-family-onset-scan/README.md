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

## Results

(pending)
