# Stable costs certified by a digit sum

**Status** · `PROVEN` from the [main theorem](PROOF.md). This argument does not use a bounded-defect search. It explains how the inequality can certify an infinite family even when its weight is well below the supremum.

## One unit of slack

Let $n$ have an expression with $l$ ones, and let $T=2^{c_\infty}$. If
$$
s(n)2^{-(l-3\log_3 n)}\ge T/2 ,
$$
then $C(3^j n)=l+3j$ for every $j\ge0$. Indeed a saving of even one unit at any shift would at least double that assigned weight, contradicting the strict universal inequality. The same applies to any nonempty subproduct of an expression written as a product, with its portion of the cost. Regroup the factors to make this subproduct a subtree. A saving on a shift of the subtree would save the same number of ones on that shift of the whole product.

For an integer-only sufficient test, when $s(n)=2^m$, it suffices to check
$$
n^3\ge 3^{l+2-m}. \tag{12}
$$
This means that the assigned weight is at least 4. We only need $T<8$ here. Equivalently a cost of at most $l-1$ would give weight at least 8. The power-of-three shift is already included by the first argument.

## The R-0406 records and many more products

Take any list of positive shifts whose $2^r$ subset sums (including multiplicity) are separated by at least 10. The assigned expression
$$
n=2^{15}\prod_i(1+3^{t_i}),\qquad l=30+\sum_i(3t_i+1)
$$
has weight at least $2^{c_2}>5.2$. All its shifts and all nonempty subproducts have exact indicated costs. No asymptotic threshold or upper bound on the number of shifts is needed. This also follows from (12) since $s(n)=2^{4+r}$.

The numbers $N_4$ and $N_5$ have the following direct checks.

| Input | Value | $m$ | $l$ | $l+2-m$ |
|---|---:|---:|---:|---:|
| $N_4$ | 6746754873363660800 | 6 | 122 | 118 |
| $N_5$ | 82024788684617382726280562119678361600 | 7 | 243 | 238 |

Each cube exceeds the stated power of three. Upper expressions are in [the original certificate](../../certificates/atlas2/ATLAS2-T0059-N4-122.json) and [the new one](../../certificates/atlas3/ATLAS3-N5-243.json). [The pinned arithmetic checks](../../experiments/EXP-0023-atlas3-digit-bound/records.py) verify the two expressions, sums and cube inequalities. They rely on the analytic proof of H-0010 for the lower direction. They do not replay a formal proof of it. The historical qualification of the original pruned search in R-0405 remains part of its provenance.

Separation is sufficient but can fail for stable expressions. For instance $Y=2^{15}(3^8+1)$ has digit sum 28 instead of 32. Its assigned weight is $2^{c_2}(28/32)(1+3^{-8})^p>4$. Appending any number of further shifts, each at least the ternary length of the product so far, at least preserves that weight. These are exact stable costs with an initial overlap and arbitrarily many subsequent factors.

## Dense blocks in R-0324

For $r\ge1$ put $B=2^r$. Then
$$
C\big(3^j(3^B-1)\big)=3j+3B+r-1,\qquad
C\left(3^j\frac{3^B-1}{2}\right)=3j+3B+r-3
\qquad(j\ge0).
$$
Indeed $3^B-1=2\prod_{i=0}^{r-1}(3^{2^i}+1)$ has the indicated upper cost and $s(3^B-1)=2B$. Its assigned weight is $4(1-3^{-B})^p\ge4(8/9)^2>T/2$ by $p<2$ and $T<21/4$. The second identity follows by removing the factor 2 using the subproduct argument.

In particular for **any finite nonempty** set $I$ of nonnegative integers,
$$
C\left(3^j\prod_{i\in I}(3^{2^i}+1)\right)
=3j+\sum_{i\in I}(3\cdot2^i+1).
$$
Choose $r>\max I$ and take a subproduct. This strengthens the upper expressions in [T0011](../atlas2/T0011-beyond-separation/README.md) and [T0031](../atlas2/T0031-effective-defect/README.md). It makes no claim for arbitrary ternary repunit lengths.
