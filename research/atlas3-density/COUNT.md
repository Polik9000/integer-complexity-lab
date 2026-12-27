# Counting by deleting additions from an optimal expression

**Evidence.** Hand proof, self-checked, proposed for independent review. The only finite
input beyond elementary inequalities is $C(107)=16$. A complete, unpruned check is given
below. No assertion here requires a table at large $n$, an affine threshold, or a conjecture
on ternary digits. Logs without subscripts are natural.

## Theorem

Let $e=2-3\log_3 2$ and $0<\alpha< e/(1+e)$ (about 0.0968 for the endpoint).
For large integer $L$ put

$$W=\lfloor L/4\rfloor,\quad r=\lfloor L^\alpha\rfloor,\quad
 g=\lceil(\ln L)^2\rceil.$$

Take all sets $P\subset[0,W)\cap\mathbb Z$ of size $r$ containing 0 with consecutive
differences at least $g$. Put

$$H_P=3^L+\sum_{p\in P}3^p,\qquad N_P=107H_P.$$

For a fraction $1-o(1)$ of these sets,

$$ C(N_P)=3L+r+16=C(107)+C(H_P),\qquad C(3N_P)<C(N_P)+3. $$

Consequently for every such $\alpha$,

$$ \ln\#\{n\le X:3\nmid n,\ C(3n)<C(n)+3\}
 \ \ge\ (1-\alpha-o(1))(\log_3 X)^\alpha\ln\ln X. \tag{1}$$

This exceeds every fixed power of $\ln\ln X$ on the log-count scale. It does
not give a fixed positive multiple of $\ln X$. The fraction in the theorem
is relative to this particular family, which has zero natural density.

## 1. Why these integers

Selfridge's inequality $n^3\le3^{C(n)}$ follows by induction. Multiplication is immediate.
For $x+y$ with $2\le x\le y$ use $x+y\le xy$. For $x=1,y\ge3$ use
$(1+1/y)^3\le(4/3)^3<3$. The two smaller cases follow directly.
In particular $C(3^j)=3j$ for $j\ge1$. Here is the full finite recurrence needed for 107.

~~~python
c = [0, 1]
for n in range(2, 108):
    sums = [c[i] + c[n-i] for i in range(1, n)]
    products = [c[i] + c[n//i] for i in range(2, n) if n % i == 0]
    c.append(min(sums + products))
assert c[107] == 16
~~~

Both lists enumerate possible optimal roots (a product by 1 would waste a one).
Also 107 is prime by division through 10, and $321=5\cdot 2^6+1$ costs at most 18.
Horner evaluation gives $C(H_P)\le3L+r$. Thus it suffices to show that only a
vanishing fraction have an optimal expression costing at most $3L+r+15$.
Call these sets **exceptions**. We bound all such expressions, including those
which still lead to instability. Tight multiplication transfers the known drop of 107.

## 2. A decomposition at one scale

Fix an exception and such an optimal expression for $N=N_P$. Flatten products.
Within each product, split all tight products down to terminal factors, stopping at
3 and at factors with a sum at the root. Always choose a product if available, so
a power of 3 splits into threes. At a sum $w=x+y$, $x\le y$, store $x$ and continue
only into $y$. Every visited subexpression is optimal. A factor 2 uses $1+1$.

At each retained sum, the increase in defect over the larger child is

$$ a_w=C(x)-3\log_3(1+x/y)\ge e $$

for $w\ne2,3$. Indeed for $x\ge2$ use $C(x)\ge2$, and for $x=1$ use $y\ge3$.
For 2 charge $a_2=e$ and stop there, treating the remaining 1 as a numerical
unit with no further charge. Products add defects and 3 contributes zero.
The charges therefore sum to $\delta(N)<r+3$, since $107>3^4$.
Every $C(x)\le a_w+2$. These assertions also hold for a forest of such factors
with the sum of their costs as the cost of the forest.

Set $Y=3^{L-W-3}$. Call a retained sum large if $y\ge Y$.
Two large sums cannot be in different branches of a product, since $Y^2>N$.
They are all on one path. Their smaller children have
$x\le3^{(r+5)/3}\ll Y$ by the charge bound. Replace every such sum by its larger
child, retaining all multipliers. Write $B$ for the resulting product, $m$ for
the number of replacements, and $x_1,\ldots,x_m$ for the removed addends in
order from the root inwards. Then, exactly,

$$ N=B+\sum_{i=1}^m x_i u_i 3^{q_i},\quad
 0\le q_1\le\cdots\le q_m\le W+9,\quad 3\nmid u_i. \tag{2} $$

The coefficient is the product of the sibling factors passed before that sum.
It divides $B$ and is at most $N/Y<3^{W+9}$. The non-3 parts are cumulative
products in this order. The remaining forest consists of unchanged optimal
sibling subexpressions and a final product or factor. Every retained sum in it
has $y<Y$. Its expression cost $b$ may exceed $C(B)$.

Let $D=b-3\log_3 B$, $h=\sum_i(C(x_i)-1)$, $d=r-m$.
Since all charges are nonnegative, $m=O(r)$. Formula (2) gives
$|B-107\cdot3^L|\le 3^{W+O(r+\log r)}$. In particular $3\log_3 B>3L+12$ for
large $L$. Hence

$$ D+h\le d+3,\qquad d\ge-2,\qquad t\le D/e, \tag{3} $$

where $t$ is the number of retained sums in the forest for $B$. Here $D$ is
exactly their total charge, without the need for optimality of the whole product.
We used $b+\sum C(x_i)=C(N)\le3L+r+15$.

## 3. Recovering a forest from the leading digits

Use an ordered rooted forest with one vertex per sum. Each vertex $v$ stores
$x_v$ and represents $x_v+y_v$, with $y_v$ equal to $3^{k_v}$ times the
product of the child values. A vertex 2 has $x_v=1$, $k_v=0$ and no children.
The forest product has also an outside factor $3^{k_0}$. These conventions
include a product with no sums. Put $T=k_0+\sum_v k_v$.
Deleting every stored addend gives $3^T$. Restoring a vertex after its descendants
multiplies the value by $1+x_v/y_v$. Thus $T=L+O(t+1)$, since each factor is at
most 2 and $B/3^L\to107$ uniformly.

Order the vertices by increasing $y_v$, breaking ties arbitrarily. This puts
each child before its parent. After $j$ restorations the value
$P_j=3^T\prod_{i\le j}(1+x_i'/y_i')$ is known from the recovered parameters
(primes refer only to this sorted list). It is an integer because the deleted
operations leave a product of intact subexpressions and powers of 3.

Put $Z=107\cdot3^L$. For $j<t$ we have

$$ \frac{N-P_j}{P_j}\ \ge\ 1/y'_{j+1}>1/Y,\qquad
 0<\frac{N-Z}N\le 3^{W-L}/2=\frac{1}{54Y}. $$

Since $(N-P_j)/N\ge1/(Y+1)$, we get $P_j<Z$ and
$N-P_j\le2(Z-P_j)$. To bound the other direction, the remaining forest
restorations have denominators $\ge y'_{j+1}$, and the removed large sums
also have denominators at least $Y$ when restored from the inside out.
All multiplicative ratios are exact in this order. With $M$ the largest
stored or removed addend (or 1 if none),

$$ \frac{Z-P_j}{Z}\le\frac{N-P_j}{N}
 \le \frac{(t+m)M}{y'_{j+1}}. $$

This uses $1-\prod(1+z_i)^{-1}\le\sum z_i$ for nonnegative $z_i$.
Combining with $(N-P_j)/N\ge1/(y'_{j+1}+1)$ gives

$$ \frac{Z}{4(Z-P_j)}\le y'_{j+1}\le
 \frac{(t+m)M Z}{Z-P_j}. \tag{4} $$

The children are known. Therefore only $O(1+\log(r+2)+\log M)$ values of the
**exponent** $k_v$ are possible at this step, even if $Z-P_j$ is exceptionally
small. We will account for the dependence on $M$ in §5. No $L$-sized choice of a
position is needed to specify the next restoration.

### Bounded losses

Along any sequence with $d$ bounded above, $t,h,M$ are bounded by (3) and
the charge bound. In this case $(t+m)M$ in (4) may be replaced by a constant:
the contribution to $(N-P_j)/N$ of the large sums is $O(r/Y)$, giving first
$y'_1=O(1)$ since $P_0/3^L$ is one of finitely many powers of 3 distinct
from 107. More explicitly, whenever $P_j/3^L$ belongs to a fixed finite set
and $j<t$, $(Z-P_j)/Z$ is bounded below by a positive constant, and

$$ (Z-P_j)/Z\le t M/y'_{j+1}+m M/Y. $$

It follows that $y'_{j+1}=O(1)$, so $P_{j+1}/3^L$ is again in a fixed finite set.
Induction for bounded $t$, followed by $B/3^L\to107$, forces **$B=Z$**.
For $t=0$ the same finite-set conclusion applies directly.

## 4. No bounded loss can give exceptions at arbitrarily large scales

Suppose otherwise and take the sequence in §3. Since $B=107\cdot3^L$, (2) has
$u_i\in\{1,107\}$ and all $x_i$ are bounded. For each $p\in P$ at least one $q_i$
must lie in $[p-g/3,p]$. Indeed the terms below this window total
$O(r)3^{p-g/3}<3^p/2$, and the terms above it vanish modulo $3^{p+1}$.
But the target residue for $N-B$ is at least $3^p$, since $107\equiv2\bmod3$
and the smaller powers contribute less than $3^p/2$. These windows are disjoint.
So $m\ge r$.

The forest cost is at least $3L+13$ by Selfridge. Thus the total addend cost is
at most $r+2$. Reserve one term in each of the $r-1$ positive windows.
There are at most three unreserved terms, of total cost at most 3. If any
coefficient $u_i3^{q_i}$ equals 107, the forest splits as a subproduct 107
and a complementary product $3^L$. This costs at least $16+3L$, impossible.
Otherwise the low terms cannot make 107. To see this, choose an integer
$10\le j<g/2$ with no $q_i\in[j-9,j)$, possible because only three unreserved
terms could occur this low. The sum below $j$ is less than $3^j$ since the
addends cost at most 3 in total and $3\cdot107\cdot3<3^9$.
It is 107 modulo $3^j$, hence equals 107. No term there can use $u_i=107$
as that would require $q_i\ge1$. The sum thus has ternary digit sum at most
3 (each $x_i\le C(x_i)$ at these costs), whereas $107=(10222)_3$ has
digit sum 7. This contradiction proves that the minimum $d$ over exceptions
tends to infinity, interpreting an empty minimum as infinity.

## 5. Counting the remaining exceptions

Fix $d$ and $h$ and write $u=d+3-h$ so $D\le u$. All implicit constants below
are absolute. We count possible values, allowing inconsistent descriptions.

* An ordered forest on $t$ vertices has at most $4^t$ shapes by balanced
  parentheses. Its stored $x_v$ have total cost at most $D+2t=O(u)$.
  The list of costs is a composition of size $O(u)$ and Selfridge gives at
  most $3^{C(x_v)/3}$ choices at a vertex. The combined cost of specifying
  the shape, all $x_v$, $T$ and the small/large flags below is $\exp(O(u+1))$
  choices.
* Write $t'$ for the number of vertices with $y_v\ge100$.
  Each such vertex costs at least $2e$ in charge. For $x=1,2$ use
  $3\log_3(1+2/100)<0.06$, and for $x\ge3$ use $3-3\log_3 2>1$.
  Consequently $t+t'\le u/e$. The other vertices have bounded $k_v$.
  The sorted restoration order has at most $t!$ choices. Since $\ln M=O(r+1)$,
  (4) costs at most $O(r+1)$ choices for each of the $t'$ vertices.
  The remaining $k_0$ is fixed by $T$. This accounts for a large addend in
  the bound for $M$ without paying an extra power of $r$ at small vertices.
* To specify the $u_i$ in (2), put the forest roots in path order, with
  final factors last, and assign them in nondecreasing order to the $m+1$
  gaps before, between and after the deleted sums. The number of choices
  is at most $\binom{m+t}{t}$. A root divisible by 3 contributes its 3-free
  part to $u_i$. Its 3-adic valuation is covered by the separate $q_i$ list.
  Every actual path admits this description since a product can be flattened
  before any of its factors is processed. Combining order and positions costs
  at most $t!\binom{m+t}{t}\le(m+t)^t$, interpreted as 1 at $t=0$.
* For the $m$ removed addends, distribute $h$ excess ones in at most
  $\binom{m+h}{h}$ ways. At most $h$ entries are different from 1,
  with combined cost at most $2h$, so their numerical choices cost at most
  $3^{2h/3}$. This is at most $(C_0 r)^h$ choices including the distribution,
  for an absolute $C_0$ and all large $L$.

The total apart from the $q_i$ is therefore at most
$\exp(O(d+3))\,r^{(d+3)/e}$, including the choices of $h,t,t'$.
The exponent uses $t+t'+h\le(d+3-h)/e+h\le(d+3)/e$.
The weakly increasing $q_i$ cost at most $\binom{W+9+m}{m}$ choices.
All the data now determine $N$ by (2). The map $P\mapsto N$ is injective
by uniqueness of base 3.

The total number of masks is

$$ A_L=\binom{W-1-(g-1)(r-1)}{r-1}
       =(1+o(1))\binom W{r-1} $$

by subtracting $(g-1)i$ from the $i$th position after 0, since $gr^2/W=o(1)$.
Uniformly for $1\le d\le r$,

$$ \frac{\binom{W+9+m}{m}}{A_L}
 \le (1+o(1))\left(\frac{2r}{W}\right)^{d-1}. $$

Indeed inflating $W$ by $9+m$ changes the binomial by $\exp(O(r^2/W))$,
and successive downward ratios from $r-1$ are at most $2r/W$.
The log of the fraction with loss $d$ is at most

$$ -[1-\alpha(1+1/e)]\,d\ln L+O(d+\ln L). $$

The coefficient in brackets is positive. By §4 we can omit any fixed initial
segment of $d$ for all sufficiently large $L$. The rest is bounded by a
geometric series with ratio at most $L^{-[1-\alpha(1+1/e)]/2}$ after taking
the initial segment large enough. This proves the theorem.
For (1) take $L=\lfloor\log_3(X/214)\rfloor$ so all outputs are at most $X$.
Use $\ln A_L=(1-\alpha+o(1))L^\alpha\ln L$. This is uniform in real $X$,
not just a subsequence of scales. $\square$

## Where the proof loses a power bound

The exponent budget is spent on recording a forest order, the locations of
its multipliers and ambiguities in (4). A large fixed ternary gap alone gives
none of the counting savings in (4). The ordered list of tail exponents and
the requirement that a growing number of positions be missing are both essential
to this proof. For a positive density of free positions the current upper bound
on decorations exceeds the entropy saved by losing a position. Even reaching
a fixed power count in this sparse family would not imply positive density.
