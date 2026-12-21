# D2 · Independent constraints before opening the proofs

This is a pre-reading note. Input is the statement of E in the assignment, the usual tree definition of integer complexity and the three supplied revision identifiers. No arguments of Atlas C or other referees have been used. I use $C(1)=1$ and count ones in a binary tree with operations $+$ and $\times$, without shared subexpressions.

## What a forbidden pattern would have to violate

Write $F_n(t)=C(3^t n)-3t$ and $D_h(x)=C(x/3^h)+3h-C(x)$ when $3^h\mid x$. Multiplying by three gives a nonincreasing integer profile $F_n$. The bound $C(m)\ge 3\log_3 m$ follows by bounding a tree with $k$ leaves by $3^{k/3}$ (for an addition with the smaller leaf count 1 or 2 check the small cases separately, using maxima 1, 2, 3 for 1, 2, 3 leaves). So $F_n$ is eventually constant, say $s(n)$. In particular

$$
\sum_{j>t}d_j = C(3^t n)-3t-s(n),\qquad
\sum_{j\ge1}d_j\le C(n)-\lceil 3\log_3 n\rceil.
$$

All defects $C(3^t n)-3\log_3(3^t n)$ have the same fractional part. A unit drop needs an entire unit of defect. This restricts individual seeds. A universal restriction would need some control independent of the seed. Length of a flat interval cannot be bounded just by telescoping. The exceptional $n=1$ has a single unit drop at 1, and $s(1)=0$.

## Attack via every optimal root, including ties

If $x=uv$ is an optimal product then, for **each** allocation $h=i+k$ with $3^i\mid u,3^k\mid v$,

$$D_h(x)\le D_i(u)+D_k(v).$$

Use the quotient product as a candidate for $x/3^h$ and subtract the exact root cost. This includes $D_0=0$. Thus at a strict drop **each** factor divisible by 3 must drop by at least as much. No optimal product may expose a factor 3 (or a power $3^a$ with $a\ge2$) when $x>3$ at a drop. For $x=3^j n,3\nmid n$, a whole suffix of the first $j$ prescribed drops has to fit every corresponding allocation. In the other direction, a future saving of either factor, or both using disjoint future steps, forces at least their sum by that horizon, by multiplying the two improved expressions. In particular every optimal factor at the end of the last drop must already be stable.

At an optimal sum $x=u+v$ with $3^h$ dividing both children, the analogous bound is

$$D_h(x)\le D_h(u)+D_h(v)-3h.$$

Division now saves the scaling cost twice. For $h=1$, the other possibility is children in residue classes 1 and 2. Hence tracing products down at a drop eventually requires an additive explanation (possibly with further drops in its children). A rival additive root can also invalidate a proposed *zero*. Any optimality argument should cover every root or give an exhaustive substitute.

For $n=ab$, each $t$ gives the upper envelope constraint

$$F_n(t)\le\min_{0\le i\le t}\big(F_a(i)+F_b(t-i)\big).$$

Equality at one time says nothing by itself about other times. Taking limits gives $s(n)\le s(a)+s(b)$ by waiting for both tails. Saturation of the stable bound alone cannot prove saturation of the finite ones.

## Prospective falsifiers

* Seek a universal upper bound on $D_1$ by stripping a factor of three from arbitrary trees. The mixed-residue sum above is the first obstruction. Multiplication by a fixed small integer is cheap, but dividing such a sum cannot simply be done on its children.
* Try to force a new saving too early by moving the threes between optimally factored components. Identical components or common factors may create ties. Test consecutive unequal drops in both orders, long initial and interior plateaux and repetitions. Search for violations of both directions of the product tests.
* For a construction using large exponents, distinguish one threshold for a finite set of comparisons from a threshold for an unbounded family. Try diagonal parameter choices, moving minimizers and exceptional indices drifting to infinity. A final equality with an independently established stable cost would suffice to certify an entire flat tail.
* If an extension depends on a later choice, check that the earlier requirements survive. Check the empty pattern separately, divisibility of the resulting seed and unboundedness of the realized seeds for **each** pattern.

I have no seed-independent obstruction at this point. These tests are necessary conditions and attack plans. Neither finite-range absence nor these inequalities establish E.
