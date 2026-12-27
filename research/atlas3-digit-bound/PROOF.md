# Sharp ternary digit sums at fixed integer complexity defect

**H-0010 · RQ-14.** Hand proof with small finite tables displayed below. Status `PROVEN` in the sense of the project after the checks recorded in [the review notes](CHECKS.md). Independent expert review and Lean verification are outstanding. The optional results below the first large record are in [SMALL.md](SMALL.md) and play no role here.

## 1. Statement

Let $C(n)$ be the minimum number of ones in an expression for $n\ge1$ with $+$ and $\times$. Write $s(n)=s_3(n)$ for the sum of the ordinary ternary digits, and put

$$
p=3\log_3 2,\qquad e=2-p,\qquad
\delta(n)=C(n)-3\log_3 n,\qquad W(n)=s(n)2^{-\delta(n)}.
$$

Use the indexing $X_r=N_{r+2}$ of [R-0406](../atlas2/T0059-H0010-bounded-defect/README.md) with $r\ge0$. Define

$$
X_r=2^{15}\prod_{i=0}^{r-1}(1+3^{10\cdot2^i}),\qquad
G_r=\sum_{h=0}^{2^r-1}3^{-10h}=\frac{1-3^{-10\cdot2^r}}{1-3^{-10}},
\qquad L_r=30\cdot2^r+r.
$$

The parameters
$$
d_r=L_r-3\log_3 X_r=15e+r-3\log_3 G_r,\qquad
c_{r+2}=4-15e+3\log_3 G_r
$$
are initially defined by the indicated **expression costs**. The formula for $X_r$ gives $C(X_r)\le L_r$ and $s(X_r)=16\cdot2^r$ by the geometric series and the ten-digit word $2^{15}=(1122221122)_3$. Both parameter sequences increase strictly, with $d_r\to\infty$.

**Theorem.** For every positive integer $n$,

$$
\log_2 s(n)-\delta(n)<c_\infty
=4-15e-3\log_3(1-3^{-10})=2.391885156050858991\ldots .
$$

This supremum is sharp and never attained. More precisely, for $d_r\le D<d_{r+1}$,

$$
\max_{\delta(n)\le D}\big(\log_2 s(n)-\delta(n)\big)=c_{r+2}.
$$

The maximizers are exactly $3^j X_r$, $j\ge0$, with $C(3^j X_r)=L_r+3j$. In particular these numbers are stable. The theorem includes all positive integers in the universal inequality, even when $\delta(n)<d_0$.

The proof establishes the stronger comparison below. Keeping the defect in this comparison will also identify the staircase of maxima.

> **Comparison.** Whenever $W(n)\ge 2^{c_2}$ there is an $r\ge0$ with $d_r\le\delta(n)$ and $W(n)\le 2^{c_{r+2}}$. Equality in the weight comparison is possible only for $n=3^j X_r$ with the stated cost.

## 2. Bookkeeping and a gap

For a value $u$ at assigned cost $l$, let
$$
d(u,l)=l-3\log_3u,\qquad W(u,l)=s(u)2^{-d(u,l)}=\frac{s(u)u^p}{2^l}.
$$
We allow the empty product $(1,0)$ as an auxiliary multiplier. Its weight is one. The actual complexity of 1 is one. For a nonempty expression a drop to optimal cost decreases the defect and increases the weight, strictly if the drop is positive.

In a product, assigned costs and defects add. Ordinary base-three addition replaces three units by one at the next position, losing two units each time. Hence $s(u+v)\le s(u)+s(v)$, with a loss of at least two if any carry occurs. Expansion into digit units gives $s(uv)\le s(u)s(v)$. A factor $3^j$ with cost $3j$ preserves both defect and weight.

We will use
$$
1.892<p<1.893,\quad .107<e<.108,\quad 2^{-e}<.929,\quad
2^{c_2}=16\cdot 2^{-15e}>5.2 .
$$
For instance, compare $3^{1892}<2^{3000}<3^{1893}$, $.929^{1000}2^{107}>1$ and $16^{100}>5.2^{100}2^{162}$.

**Gap lemma.** $\delta(n)\ge0$ for all $n$, and $\delta(n)\ge e$ if $n$ is not a power of three. Indeed $C(1),\ldots,C(4)=1,2,3,4$ directly. Induct on $n$, using optimal subexpressions. A product with factors greater than one adds their defects, and if it is not a power of three at least one factor is not a power of three. For an optimal sum $u=a+b\ge5$, $a\ge b$, we have
$$
C(u)\ge1+3\log_3(u-1). \tag{1}
$$
This follows immediately for $b=1$. For $b\ge2$ use $ab\ge2(u-2)\ge(3/2)(u-1)>3^{1/3}(u-1)$ and the induction bound on both costs. Thus the defect is at least $1-3\log_3(5/4)>e$ (equivalently $(8/5)^3>3$). The power $3^j$, $j\ge1$, has cost $3j$ by the matching product. This proves the lemma.

## 3. A sum inside an arbitrary product

Factor an optimal expression into factors $u>1$ by repeatedly taking a cost-preserving product of two integers greater than one whenever possible. Each remaining factor has an optimal sum at the root. The remaining factors other than one selected $u=a+b$, $a\ge b$, form a product $M$ of cost $L$ (possibly empty). Write $A=C(a),B=C(b)$. We compare **the whole product** $M(a+b)$ with smaller numbers. This avoids multiplying two estimates that each contain the universal constant.

**Case $u\ge56,\ b\ge2$.** Pay the assigned costs $L+A$ and $L+B$ on $Ma$ and $Mb$. Digit subadditivity gives
$$
W(Mu,L+A+B)\le
\frac{(1+b/a)^p}{2^B}W(Ma,L+A)
+\frac{(1+a/b)^p}{2^A}W(Mb,L+B). \tag{2}
$$
Each coefficient is at most $(1/a+1/b)^p$ by the gap lemma. The sum is at most $2(15/28)^{3/2}<1$, since $a\ge28,b\ge2,p>3/2$. Each coefficient is $2^{d_{\rm child}-d_{\rm parent}}$. Both defects strictly decrease, and at least one new weight is strictly larger than the original.

**Case $u\ge56,\ b=1,\ a$ not a power of three.** Omit the redundant unit in the second product. Now
$$
W(Mu,L+A+1)\le
\frac{(1+1/a)^p}{2}\bigl(W(Ma,L+A)+2^{-\delta(a)}W(M,L)\bigr). \tag{3}
$$
The sum of the coefficients is at most $(56/55)^2(1+.929)/2<1$. Again one obtains strictly higher weight at strictly lower defect. If $M$ is empty its weight is one, so it cannot be the improving choice for weight at least $2^{c_2}$. The case of lower weights used in [SMALL.md](SMALL.md) works just as well above weight one.

Neither comparison assumes that the new products are optimal. Replacing the improving product by its optimal expression only helps. This is a descent on positive integer values, since all the compared values are strictly smaller than $Mu$.

**Surviving products.** For the comparison in §1 it therefore suffices to treat the other factors. Remove factors of 3 temporarily. The number 4 splits optimally as $2\cdot2$. For $5\le u\le55$ a terminal sum has
$$
\eta(u,C(u)):=u^2/2^{C(u)}\le25/32. \tag{4}
$$
Here is the whole check from (1). For cost $l$ use $u\le \min(55,1+\lfloor3^{(l-1)/3}\rfloor)$, with $l\ge5$.

| $l$ | 5 | 6 | 7 | 8 | 9 | 10 | 11 | $\ge12$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| upper bound for $u$ | 5 | 7 | 10 | 13 | 19 | 28 | 39 | 55 |

Each square is at most $(25/32)2^l$. The other surviving factors are 2 at cost 2 and
$$
F_t=1+3^t,\quad t\ge4,\qquad l_t=3t+1,\qquad
d(F_t,l_t)=1-3\log_3(1+3^{-t})>0.
$$
Only a surviving optimal root of this type is assigned this cost. The construction alone gives an upper bound for an arbitrary $F_t$.

## 4. Multiplicities and the total remaining gain

If three identical $F_t$ occur, discard these three. Indeed $s(F_t^3)\le4$ by expanding $1+3\cdot3^t+3\cdot3^{2t}+3^{3t}$. The ratio of the original weight to the weight after deletion is at most
$$
\frac48(1+3^{-t})^{3p}\le\frac12(82/81)^6<1.
$$
Deletion lowers the defect strictly and raises the weight strictly. It is another valid descent. If two copies of $F_4$ remain, group them with the small factors, since $\eta(82^2,26)=82^4/2^{26}<25/32$.

We have reached a product $3^j X\prod_{i=1}^r F_{t_i}$ at summed costs, where $4\le t_1\le\cdots\le t_r$, 4 occurs at most once and all other shifts occur at most twice. $X$ contains the twos, the small factors of (4), and any grouped pair. It has cost $l$, with $X=1,l=0$ allowed. A shift multiplies weight by at most $(1+3^{-t})^p$ because it at most doubles the digit sum. The natural logarithm of the cumulative gain is at most
$$
p\sum_i3^{-t_i}\le 2\left(3^{-4}+2\sum_{t\ge5}3^{-t}\right)=4/81. \tag{5}
$$
The gain is thus strictly less than $81/77$ by $\exp(x)<1/(1-x)$ for $0<x<1$. For any suffix starting at shift $t$ we may also use the logarithmic bound $6\cdot3^{-t}$.

## 5. The only possible large starting weight

The normalization in (4) is multiplicative at summed costs and
$$
W(X,l)=\eta(X,l)\,\frac{s(X)}{X^e}.
$$

For all $X\ge1$ we have
$$
s(X)\le2\log_3(X+1),\qquad \frac{s(X)}{X^e}<6.3. \tag{6}
$$
For the first inequality put the units as low as possible, at most two at each position. The smallest integer of digit sum $2h$ is $3^h-1$, and that of sum $2h+1$ is $2\cdot3^h-1$. For the second, $X<27$ is immediate. Otherwise put $z=\ln X$, use $\ln(1+1/X)\le1/27$ and maximize $(z+1/27)\exp(-.107z)$ by differentiation. This gives
$$
\frac{s(X)}{X^e}\le
\frac{2}{.107\ln3\ \exp(1-.107/27)}
<\frac{2}{.107\cdot1.098\cdot2.706}<6.3.
$$
The logarithm lower bound follows from the first five terms of $2\sum_{i\ge0}2^{-(2i+1)}/(2i+1)$, and the exponential lower bound from terms of degree 0 through 6 at $.996$.

Since $\eta(2,2)=1$, any factor covered by (4) or the grouped pair bounds the final weight by
$$
(25/32)\cdot6.3\cdot(81/77)<5.2 .
$$
Thus $X=2^a$ with assigned cost $2a$. For $a\ge26$ the weight is at most $(1.262a+.1)2^{-.107a}<4.8$, by (6) and $\ln(1+2^{-a})\le2^{-a}$. The bound is below $4.8$ at 26 and decreases by the ratio of successive terms, at most $(27/26)\cdot.929<1$. Here is the full remaining table.

| $a$ | $s(2^a)$ in increasing order |
|---|---|
| 0–8 | 1, 2, 2, 4, 4, 4, 4, 6, 4 |
| 9–17 | 8, 8, 10, 10, 8, 10, 16, 12, 14 |
| 18–25 | 12, 16, 14, 18, 16, 12, 10, 12 |

For $a\ne15$ every entry has $s(2^a)2^{-.107a}<4.8$ (compare $(5s)^{1000}<24^{1000}2^{107a}$). Even after (5), $4.8\cdot81/77<5.2$. Only the ten-digit word $X=2^{15}$ remains.

## 6. The first carry controls the entire suffix

Expand a prefix of $h$ shifts into $2^h$ copies of the ten-digit word, one for each subset sum of the shifts, with multiplicity. As long as no carry occurs the total digit sum is $16\cdot2^h$. Two copies at distance below 10 always force a carry. Indeed the word has no zeros, and the units digit of the higher copy is 2. This also covers coincident sums. Thus a carry-free prefix has all subset sums separated by at least 10. Conversely such separation suffices.

Suppose the first carry is at step $i$, numbered from 1. Compared with the carry-free count at step $i$, the digit sum loses a fraction of at least
$$
\lambda_i=\frac{2}{16\cdot2^i}=\frac1{8\cdot2^i}.
$$
All later shifts at most double the digit sum each time. Relative to the weight of the prefix **ending before step $i$**, the final weight is at most
$$
(1-\lambda_i)\prod_{h=i}^r(1+3^{-t_h})^p. \tag{7}
$$
For $i=1$ the logarithm of the product is at most $4/81<1/16=\lambda_1$. For $i\ge2$ the previous singleton shifts and 0 are separated by at least 10, so $t_i\ge t_{i-1}\ge10(i-1)$. The logarithm is at most $6\cdot3^{-10(i-1)}<\lambda_i$. The last comparison holds at $i=2$, and the left side decays faster. Hence (7) is strictly below one by $\ln(1-\lambda_i)<-\lambda_i$. Deleting the suffix lowers the assigned defect as well. This argument uses a loss only at the first carry, without any assumption about later carries.

## 7. Packing without carries and equality

A carry-free prefix of length $h$ has ordered subset sums $0=z_0<\cdots<z_{2^h-1}$ with $z_m\ge10m$. Consequently
$$
P=\prod_{i=1}^h(1+3^{-t_i})=\sum_{m=0}^{2^h-1}3^{-z_m}\le G_h.
$$
Its assigned defect is $15e+h-3\log_3 P\ge d_h$, and its weight is $2^{c_2}P^p\le 2^{c_{h+2}}$. Equality requires $z_m=10m$ for every $m$. In sorted order the shifts must then be $10,20,40,\ldots,10\cdot2^{h-1}$. After the first $i$ such shifts all multiples $10m$ for $0\le m<2^i$ occur exactly once. The next shift cannot duplicate one and cannot skip $10\cdot2^i$ because all remaining shifts are at least as large. This proves the assertion also for the empty list.

This finishes the comparison. Every strict reduction raised weight and lowered defect. The terminal carry-free prefix bounds both in the right directions, and equality excludes every strict reduction. Only powers of three could have been suppressed without changing either quantity.

For the converse, the displayed cost of $3^jX_r$ gives defect at most $d_r$ and weight at least $2^{c_{r+2}}$. The comparison forces the index $h$ to satisfy $h\le r$ by defect and $h\ge r$ by weight. Therefore the cost is exact for every $r,j$. The comparison and both strict monotonicities give precisely the claimed maximizers for each cap. Finally $G_r$ tends strictly increasingly to $(1-3^{-10})^{-1}$. Thus no integer attains the limiting exponent offset, but no smaller offset works. This proves the theorem, including H-0010 since $c_\infty<3$ (already $15e>1.6$ and $-3\log_3(1-3^{-10})<.001$).
