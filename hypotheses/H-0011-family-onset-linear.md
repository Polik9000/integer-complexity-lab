# H-0011 — Linear onset in the T0007 family

- **Status:** `CONJECTURE` (registered 2026-12-24 before the test below; T0021).
- **Statement.** For $a=3^\ell+c_r$, $c_r=\sum_{i<r}3^{\ell_i}+11$ ($3\le\ell_1<\dots<\ell_{r-1}<\ell$), $b=(a+1)/3$ and
  $N_k=a3^k+b$: if the single-drop value $C(N_k)=3k+C_*(a)+r+2$ holds for all large $k$ (that is, $F(a,b)=C_*(a)+s(b)$), then
  it holds for all $k\ge2\ell+2r+2$.
- **Why it matters.** Hypothesis (L1) of T0011 Věta 7 needs a threshold linear in $r$ and $\ell$ only for this family
  (T0021). For fixed $r$, Theorem A (R-0308) already gives a threshold linear in $\ell$ with a constant exponential in $r$,
  so the content of H-0011 is the linear dependence on $r$.
- **Evidence before registration.** Exact table ($N\le4\cdot10^9$): last dips at $k=2\ell+1$ for $(r,\ell)=(2,5),(2,6),(3,5),(3,6)$
  (`famdips.py`, T0021); censored for larger $\ell$.
- **Test T1 (pre-registered).** Members with $r\le4$, $\ell\le14$ (r = 1: ℓ ≤ 18), $k\le40$. Upper bounds for $C(N_k)$ beyond
  the table by `ubsearch.py` (decompositions down to the table, Selfridge pruning). A member counts as "persistent" if dips
  occur at every $k$ from $2\ell+2r+2$ to 40 (then $F(a,b)<C_*(a)+s(b)$ and the statement does not apply). **Prediction:**
  no non-persistent member has a dip at $k\ge2\ell+2r+2$. **Refutation:** one such dip, certified by an expression
  accepted by `certificates/verify.py`. The search is heuristic, so a pass is weak evidence: on known dips it re-finds the
  exact cost in 93–95 % of cases with the table cut to $4\cdot10^3$–$4\cdot10^7$.
