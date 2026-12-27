# H-0010 · Starting point and first reduction (2026-12-27)

Branch `research/atlas3-digit-bound` starts at [#32, 55a6586](https://github.com/Polik9000/integer-complexity-lab/tree/55a658676d225ed96fc865cfdc28e9222249f496).
This is a research snapshot, with the working targets marked `CONJECTURE` here.
The final status will be recorded separately.

## Baselines

- [H-0010](../../hypotheses/H-0010-weight-exponent-one.md), [T0026](../atlas2/T0026-weight-general/README.md) and [W](../atlas2/T0031-effective-defect/README.md). The coefficient loss in W is polynomial times logarithmic. Bounding the digit sums of the two factors separately charges the universal constant twice.
- [T0059, R-0404 through R-0406](../atlas2/T0059-H0010-bounded-defect/README.md). The limiting family gives a lower bound using expression costs alone.
- [#33, proof check](https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/PROOF-CHECK.md#L125-L137) and [computations](https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/COMPUTATION.md#L27-L39). The proposed improvement in coefficient length still has a growing factor. The proposed fifth maximum is a test of a more general statement. See the [scope note](../atlas2/REVIEW-EXTENSIONS.md).
- [#34, direct estimate](https://github.com/Polik9000/integer-complexity-lab/blob/afaa260b3f3eb2186c1112396678a887c81560f2/research/atlas2-exponential-lean/UPPER.md) separates digit width and leaf count. No formal verification is assumed here.

## First reduction

`PROVEN` (elementary identity and inequality). Assign to a positive integer $u$ at expression cost $l$ the defect $d=l-3\log_3 u$ and weight $s_3(u)2^{-d}$. Allow the empty product at cost zero only as an auxiliary context. Write $p=3\log_3 2$.
For a factor $a+1$ at cost $A+1$, inside an arbitrary product $M$ at cost $L$, the weight of $M(a+1)$ is at most

$$
\frac{(1+1/a)^p}{2}\bigl(W(Ma,L+A)+2^{-(A-3\log_3a)}W(M,L)\bigr).
$$

Indeed $s_3(M(a+1))\le s_3(Ma)+s_3(M)$, and division by the common defect cost gives the displayed coefficients. Omitting the one in the second product is essential.

## Working targets

1. Reduce high weights to a short list of small factors and $1+3^t$. Verify all small exceptional sums by an independent complete recurrence.
2. Bound the total gain from the shifted copies. Test repeated exponents and the first carry in the copies of $2^{15}$. Compare the loss to the gain of the *whole remaining tail*.
3. `CONJECTURE` at this checkpoint. The limit in R-0406 is the sharp universal exponent offset, and the same family supplies consecutive maxima under defect caps from its first member onward.
4. Seek exact-cost consequences, bounds on stabilization and powers of two, and counterexamples by separate code. Keep the finite searches independent of the analytic conclusion.

This work is internal to the project. No merge or external submission.
