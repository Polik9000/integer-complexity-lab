# Can an unlisted root beat A?

Audit target [RIGIDITY.md at 48f5a47](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/RIGIDITY.md). Here is a derivation including an alternative separation argument. No empirical stable costs enter.

## Two induction checks (lines 7–23)

Use one grammar throughout, ordinary or increment-only. Let $P$ denote its cost. A replacement of a child by an optimum preserves its value, hence preserves the unit-summand rule. A tight product cannot have a child 1. Write $D=P-3\log_3$ (as a function), $s=s_3$ and $e=2-3\log_3 2>0$.

* The size bound $n\le3^{P(n)/3}$ holds at 1, 2, 3. At a tight sum with children at least 2 use $x+y\le xy$. At $1+y$ with $y\ge3$ use $4/3<3^{1/3}$. Products preserve the inequality. In particular $P(3^r)=3r$ for $r>0$. Normalized costs are nonincreasing bounded integers, so the minimum is attained. $P_*(1)=0$, whereas $P(1)=1$.
* For $n\ge4$ with a tight sum $x+y$, $x\le y$, the defect exceeds that of y by at least e. Indeed the increment is $P(x)-3\log_3(1+x/y)$, at least $2e$ for $x=1$ and at least e otherwise. For $x\ge2$ the same comparison to x follows from $xy/(x+y)\ge6/5$ unless both children are 2, when the gap is e. The exceptional $n=3$ must **not** enter this step.
* Consequently $D(n)\ge e$ outside positive powers of 3, by addition of defects at tight products and direct checks at 1, 2, 3. Also $s(n)\le2^{D(n)/e}$ by induction. At a sum add the two half-bounds, or use $s(1+y)\le2s(y)$ for a unit. At a product multiply the bounds, since base-three carries only reduce the expanded digit sum. The bounds hold at 1, 2, 3 directly. Applying this last digit bound to a minimizing multiple proves it with stable defect too.
* $s(x)\le P(x)$ with equality just for 1, 2. At length $l\ge4$ compare $2l$ to $3(l-1)$. At length 3 equality would need $x=9$ and weight 6. At length 2 check 3, 4 and use $P(x)\ge5$ from 5 onwards. At a tight sum $xy\le3^{P(n)/3}$ and $y\ge n/2$, so $x\le 2\cdot3^{D(n)/3}$.

## Can the first minimum escape to infinity? (lines 25–36)

Fix $D_0\ge D(n)$ and let $M=\lceil 2^{D_0/e}\rceil$, $T=\lceil 2\cdot3^{D_0/3}\rceil$, $l=\lceil\log_3 T\rceil$. For the **first** minimizing $K>0$, set $m=3^K n$. Then $D(m)\le D_0$. If $m>3$, an exposed 3 in any tight product expansion would give $P(m/3)\le P(m)-3$ by regrouping all remaining factors, contradicting first attainment. An exposed higher positive power also splits optimally. Expand products until the remaining factors have no tight product. There is at least one such factor, possibly m itself. None is 1. Each has a tight sum and costs at least e in defect, so there are at most $\lfloor D_0/e\rfloor$ of them.

For each terminal $w=x+y$, $x\le y$, we have $x\le T$ and $s(y)\le M$ by the increment bound, using $s(1)=1$ separately at $w=2$. If $v=\nu_3(w)>l$, the bottom v digits of y have sum $2v-s(x-1)\ge2(v-l)$. So $v\le l+\lfloor M/2\rfloor$. Adding these bounds gives

$$
K\le\nu_3(m)\le\lfloor D_0/e\rfloor(l+\lfloor M/2\rfloor)
$$

in this case. For $m=3$ necessarily $K=1,n=1,D_0\ge1$. This verifies the looser V of C including the exceptions. No uniformity over unbounded defect follows.

## Separating all products by the smaller factor (lines 38–49)

For $N=a3^k+b$ with fixed $a,b>0$, the defect is bounded by $P(a)+P(b)$ in the ordinary grammar and $P(a)+b$ with increments, by direct construction. A sum with smaller operand $x>b$ would force at least $2k-s(x-b-1)$ units in the last k digits of its other child. The finitely many $x\le T$ therefore leave only $x\le b$.

More generally, suppose $N=df$, $1<d\le f$ and $s(d)s(f)\le M$ with **any fixed M**. Put $L=\lfloor\log_3 b\rfloor$. In the product of ternary expansions there are at most M unit monomials. Each carry reduces the count by two. Tracing any monomial through carries can move it up by at most M positions. Thus initial exponents are either $\le L$ or $\ge k-M$. Choose k so large that

$$
k-M-L>\tfrac12\log_3 N.
$$

This is possible since $\log_3 N\le k+\log_3(a+b)$. For each unit $3^r$ of f, the exponents in the **entire block** $d3^r$ span at most $\log_3 d\le(\log_3 N)/2$. No block straddles the gap, even if $d=f$. Low monomials cannot reach position k and high ones cannot end at or below L. Hence the final low part b is a sum of whole blocks and is divisible by d, as is $N-b$. This argument replaces the two mixed-exponent tests in C. It allows arbitrary carries and ties. For tight products the defect bound supplies M. For stable near-minimizers use the sum of the two stable defects bounded by $D(N)+H$ when $P_*(d)+P_*(f)\le P_*(N)+H$. Tightness of the **ordinary** split is unnecessary here.

## Exact minimum and all ties (lines 51–70)

At $b=0$ the offset is eventually $P_*(a)$, with no assertion on roots. For $b>0$, every remaining sum subtracts $1\le x\le b$ (only 1 in the restricted grammar). Each remaining product has $d=3^r u\mid b$, $3\nmid u$, $u\mid a$, $d>1$. Conversely all labels give legal splits for large k, with displayed operand smaller. The other children are respectively $a3^k+(b-x)$ and $(a/u)3^{k-r}+b/d$. This gives exactly the two scores of A by strong induction on b, quantifying over all positive a. In particular the threshold for a product child must be increased by r. There are finitely many labels and the smaller constants strictly decrease. Once all child prices are exact, taking the minimum gives both the price and every minimizing label. No claim is made that every legal label is optimal.

For $a=1$, or $a=p>3$ prime and $b<p$, induction has only pure powers as multipliers. Subtract units and divide when possible to pay $s(b)$ above $P_*(a)$. A sum can tie only at $x=1,2$ without carry, i.e. $x\le b\bmod 3$, subject to the grammar. Each permitted pure power ties.

For fixed a,b, the above V is independent of k. Apply A to $(a,3^j b)$ at exponent $k+j$ only for $0\le j\le V$. One may take the maximum of these finitely many onset thresholds, shifted down by j. Hence the minimum over this **fixed finite set** computes $P_*(N)-3k$ eventually. Pointwise eventual agreement alone would be insufficient. The failures for varying parameters are explicit in [COUNTEREXAMPLES.md](COUNTEREXAMPLES.md).
