# Source map and internal proof checks

This is a self-review by the authoring assistant. The two programs for small caps are algorithmically distinct and were written with access to the same conjecture. This file is not an external referee report. No new Lean theorem is claimed.

## Earlier work and dependencies

| Input | Check and role |
|---|---|
| [#32 at 55a6586](https://github.com/Polik9000/integer-complexity-lab/tree/55a658676d225ed96fc865cfdc28e9222249f496) | Baseline. [T0026](../atlas2/T0026-weight-general/README.md) explains the loss from multiplying bounds. [T0031](../atlas2/T0031-effective-defect/README.md) bounds the digit sum by $2^{D+1}(D+2)^2(14.5+2.53\log_2(D+2))$. [T0048](../atlas2/T0048-K-upper/README.md) motivates the terminal decomposition. The needed parts are reproved. |
| [R-0404 through R-0406](../atlas2/T0059-H0010-bounded-defect/README.md) | The record word and geometric lower family are prior project work. The universal upper bound, cost equality at every level, and the complete equality cases are the new arguments here. |
| [#33 proof check at 63331d2](https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/PROOF-CHECK.md#L125-L137) | The improvement on the coefficient-length bound is consistent with the cited construction, as detailed below. Its digit and valuation conclusions also follow with smaller bounds from this work. |
| [#33 computations](https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/COMPUTATION.md#L27-L39) | The fifth maximum follows without any covering. This confirms the mathematical statement independently of the 3,333,994-node run. We have not audited every node, or promoted the 4.95 pruning threshold to a coverage claim. |
| [#34 at afaa260](https://github.com/Polik9000/integer-complexity-lab/blob/afaa260b3f3eb2186c1112396678a887c81560f2/research/atlas2-exponential-lean/UPPER.md) | Its direct proof separates the number and width of summands and gives $4096(D+2)^2 2^D$. The present bound $(T/4)2^D$ is a hand proof. The Lean status of the former bound does not transfer. |

### Checking the improvement in #33

This paragraph checks the argument relative to the source construction (`LITERATURE`). For $D\ge0$, take $\alpha=1-1/(D+2)$, $t=1+2.731/(1-\alpha)$, $\beta=\max(512,t)$, $c=\log_3(\beta t)$, $k=\lfloor D/\alpha\rfloor+1$. Then $k-1\le D+1$. With the bounds on constants from Lemma W1 of T0031, [Altman's Theorem 4.10](https://arxiv.org/pdf/1310.2894#page=13) gives the following induction for $\mu(f)=\log_3 f(\mathbf1)$.

- Level 1 has $\mu\le\log_3\beta$. At level 2 the exceptional triple is bounded by $\beta^3$, the linear constructions by $2\beta^2$, and the constants by $\beta t$, all at most $(\beta t)^3$.
- Suppose $\mu\le3c(i-1)$ through level $k\ge2$ for levels $i\ge2$. The product forming level $k+1$ uses $i,j\ge2$ and $i+j=k+2$. Thus $(i-1)+(j-1)=k$ exactly. A linear step has $\mu\le\log_3(2\beta)+\max(\mu(f),\log_3 b)$, where $\log_3 b<\log_3 2+(k+1)/3\le3c(k-1)$ and $\log_3(2\beta)\le c$. The two constant cases are immediate. This proves $\mu\le3c(k-1)$ at every level $k\ge2$.
- There are at most $2^{k-1}$ coefficients, each of ternary length at most $1+\mu$. The same final bound holds separately at level 1. Thus their total length is at most $B_0=2^{D+1}(1+3c(D+1))$. Digit sum is at most twice this quantity. At the first stable minimum with $K>0$, any cost-preserving factor of 3 with a nonempty rest would contradict the choice of $K$. For $n=1$ the result holds directly. Otherwise use the leader representation with nonzero constant and [Altman, Lemma 6.1](https://arxiv.org/pdf/1606.03635#page=22) to obtain $K\le B_0-1$. The argument relies on $K>0$ only here. For $K=0$ the bound is immediate.

This is a check of the weight and stabilization part of #33. Its additional counting and Lean work has a different scope and is not an input. [The main proof](PROOF.md) is independent even of the above induction.

### The old bounded-defect constants

| Earlier constraint | Winning value before shifting | Cost | Digit sum | Approximate $d_r$ |
|---|---:|---:|---:|---:|
| $\delta<1.98$ | $N_2$ | 30 | 16 | 1.6081610893 |
| $\delta<2.97$ | $N_3$ | 61 | 32 | 2.6081148447 |
| $\delta<3.96$ | $N_4$ | 122 | 64 | 3.6081148439 |
| $\delta<4.75$ or $\delta<43e$ | $N_5$ | 243 | 128 | 4.6081148439 |

For example $d_3=15e+3-3\log_3G_3<43e$ since $28e>3$ by $p<1.8928$. Conversely $d_4>5.6$ by the bounds in the main proof. The first three comparisons follow just from $15e+r-.001<d_r\le15e+r$. The distinction between $c_5$ and $c_\infty$ is exact because $G_3<(1-3^{-10})^{-1}$. Ordinary double precision cannot establish that distinction.

## Points tested against the argument

| Possible failure | Resolution |
|---|---|
| Paying a unit for $M\cdot1$ | In (3) the second cost is $L$. Paying $L+1$ gives coefficient sum tending to $3/2$ at $a=3^t$. Both the exact identity and a regression at the ten-digit word check this boundary. |
| Assuming an improving product remains optimal | It can be optimized afterwards. Lower cost raises weight and lowers defect, which is the direction required in both comparisons. |
| Circular use of $C(X_r)$ | Only the upper expression and digit word enter before comparison. Equality follows afterward. [A second argument](FAMILIES.md) uses the one-unit gap. |
| Multiplication of small-factor penalties | $\eta$ is multiplicative at assigned costs. The actual digit sum of the **combined** integer is bounded once. All powers of 3 are removed first since $\eta(3,3)>1$. |
| Infinite gain from many copies of one shift | A triple is deleted before using the geometric tail, while the exceptional double at 4 joins the base. Retaining two copies at 4 would require the false inequality $6/81<1/16$ in the loose first-step estimate. |
| Treating all carries as fatal relative to the initial word | The comparison is with the preceding prefix. The fraction lost at the first carry is measured relative to that prefix doubled. Later steps may recover part of it. Equation (7) controls all those steps at once. |
| Overlap without a carry | For an arbitrary word this can happen. The particular word has ten nonzero digits and starts at the units end with 2. Equal subset sums count as overlaps. Triple-shift tests cover 12,341 multisets with exponents from 1 through 41. |
| Dropping the upper contribution in (10) | The upper part has digit sum at least one since $u>1$. This absorbs the gain in (9) at $x=1$. The separate $x\ge v+1$ case never uses (10). |
| Inferring a bound for $K$ from a small digit sum of $3^K n$ | Powers of 3 have digit sum one. The valuation bound uses the preceding summand of each terminal factor and independent lower bounds on positive valuation costs. |
| Confusing expression tests with rigorous lower bounds | [EXP-0023](../../experiments/EXP-0023-atlas3-digit-bound/) lists exact dense prices, assigned prices, arithmetic certificates and assumptions separately. A failure at an upper cost would be decisive. Success alone cannot prove the theorem. |

**Open review tasks.** A referee can concentrate on (2)–(7), particularly the two constants $.929$ and $6.3$, the multiplicity cutoff and the direction of the comparison at a strict cap. The stabilization argument and the fixed-prime asymptotic are separable. No claim is made to have resolved the exponential base of $K_{\max}$, exact complexity of all powers of two, or global publication priority.
