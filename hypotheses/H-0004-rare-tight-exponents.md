# H-0004 · How often does the binary bound attain equality?

- **Status** — `CONJECTURE` pending independent review of the proposed proof.
- **Related** — RQ-9, R-0211, R-0213, [H-0003](H-0003-iraids-observation2-all-j.md), [EXP-0009](../experiments/EXP-0009-mersenne-rank/).
- **Statement** — Put $A(k)=\lVert 2^k-1\rVert-2k$ and $B(k)=\lfloor\log_2 k\rfloor+H(k)-3$ where $H$ is binary digit weight. For $T(X)=\#\{2\le k\le X:A(k)=B(k)\}$, the proposed bound is $T(X)=O(X^{299/300})$. In particular $T(X)/X\to0$. This would still allow equality at every power of two.
- **Evidence** — See [the full argument in §7.3–7.4](../research/2026-12-18-mersenne-rank-cs.md) and the [exact moment checks](../experiments/EXP-0009-mersenne-rank/density.json). No inference from a fitted distribution or from unverified values of $A$.
- **What would refute it** — An unbounded sequence of ratios $T(X)/X^{299/300}$. A gap in the argument reopens the corresponding proof obligation. More tight indices at finite heights alone do not refute an asymptotic upper bound.
- **Review target** — First check the base 96 digit counts without using the large vector. Then verify the exponential moment inequalities and the summation over complete length layers.
- **History** — Proposed 2026-12-18 in EXP-0009.

## Argument in brief

The three operations on exponents in Iraids et al., Thm 6 (arXiv), give
$A(pq+r)\le A(q)+p-1+r$ for $p\in\{2,3\}, 0\le r<p, q\ge1$.
For a fixed base $D=2^a3^b$ minimize the accumulated increments over orders of these radices separately for each digit. This gives
$A(Dq+r)\le A(q)+w_D(r)$. At $D=96$ the 96 costs sum to 945, hence the mean cost per binary digit is strictly below $3/2$. Counting the two exceptional digit sums separately gives zero density by Chebyshev's inequality.

For the quantitative bound choose $c=293/200$ and $D=2^{16}3^3$. Let $z=6/5$ and $M=D^{-1}\sum_{r=0}^{D-1}z^{w_D(r)}$. The finite checks give $D^{293}>2^{6080}$ and $DM^{300}<z^{9120}$. In $[D^t,D^{t+1})$, $A(k)\ge c\log_2 k$ requires a suffix cost at least $152t/5-O(1)$. Weighting by $z$ to this cost bounds the count by $O((DMz^{-152/5})^t)=O(D^{299t/300})$.

In $[2^t,2^{t+1})$, $B(k)\le c\log_2 k$ requires at most $93t/200+O(1)$ ones in the last $t$ bits. With $u=7/8$, $4((1+u)/2)^{600}<u^{279}$, giving a count $O(((1+u)u^{-93/200})^t)=O(2^{299t/300})$. Sum the two geometric series separately. Every equality lies in their union, with no assumption that the two digit expansions are independent.
