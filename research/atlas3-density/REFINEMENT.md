# A larger exponent from the order of the multipliers

**Theorem (hand proof, self-checked, pending independent review).** The theorem
of [COUNT.md](COUNT.md), including the asymptotic fraction of tight products
and the restriction $3\nmid n$, holds for **every fixed $0<\alpha<1/2$**.
In particular, writing $F_1(X)=\#\{n\le X:C(3n)<C(n)+3\}$,

$$ \liminf_{X\to\infty}\frac{\ln\ln F_1(X)}{\ln\ln X}\ge\frac12. $$

The exponent here concerns two logarithms of the count. It does not imply
$F_1(X)\ge X^{1/2}$ or any fixed power. The proof replaces §5 of COUNT.md.
Sections 1–4 there use only $r=o(L)$ and $\ln r=o(g)$, apart from the
definition of the masks. Their binomial estimate needs $gr^2=o(W)$, which
holds here. No lower bound on $C_*(107)$ is needed.

## 1. What must be counted

Use the notation of COUNT.md. For fixed $d=r-m\to\infty$ and $0\le h\le d+3$
put $u=d+3-h$, so the forest charge $D\le u$, with $t\le u/e$ vertices.
The removed addends $x_i$ have total excess cost $h$, so their maximum is
at most $3^{(h+1)/3}$. They have at most $(C_0r)^h$ possible lists.
Fix $\eta\in(0,1)$ small enough that

$$ \alpha(1+1/(1-\eta))<1. $$

Define $J=\lfloor u/(1-\eta)\rfloor+1$. We will bound the number of possible
outputs for these $d,h$ by

$$ \binom{W+9+m}{m}\, r^{h+J}
 \exp\big(O_\eta((d+3)\ln\ln(r+3)+\ln r)\big). \tag{5} $$

All counts allow descriptions which do not give optimal expressions.
Two costs which individually can be large cancel in the estimate. The order
in which the forest is recovered costs at most $J!$. The possible lengths of
the frequently used multiplier phases cost at most $(Cr)^J/J!$.

## 2. Recover the forest at cost $J!$ times smaller factors

Order the roots along the original path as in COUNT.md. Keep all shape and
addend data there; these cost $\exp(O(u+1))$ choices. First recover every
vertex with $y_v<r^{12}$. These form whole subtrees, since a child's value is
at most $y_v$. Mark them by bits. Each such $k_v$ is at most $12\log_3 r$,
so this costs $\exp(O((u+1)\ln\ln(r+3)))$. Regard these subtrees as constants.
Call the remaining vertices active, with count $H$.

**Small relative corrections.** For $w=x+y$, $x\le y$, at an optimal sum,

$$ 3\log_3(xy)\le C(w)\le 3\log_2 w+1 $$

by the binary method (start at 1, each bit costs at most 3). Thus
$x/y\le C y^{\log_2 3-2}$ for an absolute constant $C$.
For active vertices $x/y\le r^{-4}$ for large $r$, since
$12(2-\log_2 3)>4$. Each charge is at least $1-\eta$.
In particular $H\le J$. The same relative estimate applies at removed sums,
which have $y\ge Y>r^{12}$.

**Independent parameters.** Set all active addends to zero. Call the resulting
forest value $B_0$. It is known from the constants and $T$ of COUNT.md:
use the known small subtrees and the remaining total power of 3, subtracting
the exponents already inside these constants. For an active vertex let
$A_v$ be the value of its larger child with all active addends below it set
to zero. Then

$$ A_v=c_v3^{K_v},\qquad z_v=x_v/(c_v3^{K_v}), $$

where $c_v$ is the known product of the maximal constant subtrees below $v$
and $K_v$ is the sum of the active exponent labels in its subtree, including
$k_v$. One can recover every $k_v$ by subtracting the child totals, and $k_0$
from the total. The exact expansion is

$$ \frac{B}{B_0}=\sum_{S\ \mathrm{antichain}}\ \prod_{v\in S} z_v. \tag{6} $$

An antichain is a set containing no ancestor and descendant together, and
the empty term is 1. Indeed a sum uses either its own addend or an expansion
of the larger child. A product combines independent choices. Dividing by the
value with no addends proves (6) by induction. This expansion allows recovery
in an arbitrary order, without knowing the descendant labels first.

Restoring the active vertices in child-first order multiplies $B_0$ by
$\prod_v(1+x_v/y_v)$. Restoring also the removed sums recovers $N$.
As $H+m=O(r)$, $N/B_0\le2$ for large $L$. Also $z_v\ge 1/Y$ since
$A_v\le y_v<Y$. The target $Z=107\cdot3^L$ satisfies
$(N-Z)/B_0\le 1/(27Y)$.

**Order by decreasing $z_v$.** Record the order in at most $H!\le J!$ ways.
For a prefix let $R$ be the sum in (6) restricted to this prefix, and let
$z$ be the largest unrecovered correction. Singleton terms give
$B/B_0-R\ge z$. For the reverse bound, assign any omitted term to one
unrecovered vertex in it. The sum of the remaining products for that vertex
is at most $B/B_0$, so $B/B_0-R\le2Hz$.
Finally $(N-B)/B_0\le2m\,3^{(h+1)/3}/Y$ by restoration of the large sums.

Set $A=4(r+1)3^{(h+1)/3}$. Record how many corrections are at least $A/Y$.
While the next one has this property,

$$ z/2\ \le\ Z/B_0-R\ \le\ (2H+1)z. $$

The middle quantity is known. Thus there are $O(1+\ln(r+1))$ choices of
its exponent $K_v$. For the remaining corrections record in order the integers
$\lfloor\log_3(Yz_v)\rfloor$. They form a weakly decreasing list between 0 and
$\lfloor\log_3 A\rfloor=O(h+1+\ln r)$. These labels determine the exponents
uniquely since changing $K_v$ by 1 changes the log by exactly 1.
The number of lists is at most $2^{H+1+\lfloor\log_3 A\rfloor}$ by stars
and bars. This completes the count of the forest with its outside power of 3.
Only the assignment of the ordered roots to the deleted sums remains.

## 3. Long phases require a definite amount of defect

A phase is a run of consecutive equal multipliers $u_i$ in (2). The possible
multipliers form the ordered list of 3-free parts of prefix products of the
forest roots, including the empty prefix. They strictly increase, since no
root here is a power of 3. Each successive ratio is an integer coprime to 3.

Choose a fixed integer $a=a(\eta)$ as follows. Any product of forest roots
whose total charge is less than $1-\eta$ has bounded size depending only on
$\eta$. Indeed it has fewer than $1/e$ factors. At a terminal sum, $x=1$
requires $1-3\log_3(1+1/y)<1-\eta$, bounding $y$. For $x=2$ use
$2-3\log_3(1+2/y)<1-\eta$, and $x\ge3$ is impossible. The factor 2 itself
is harmless. Choose $3^a$ larger than this bound, with $a\ge1$.

Call a possible multiplier aligned if $u\equiv107\bmod 3^a$.
Between successive aligned multipliers the 3-free ratio is $>1$ and
congruent to $1\bmod3^a$. Hence the intervening product costs at least
$1-\eta$ in charge. The intervals in the root list are disjoint, so
there are at most $J$ aligned multipliers.

Let $b'$ be the number of indices with $x_i=1$ and unaligned $u_i$.
There are at most $b'+h$ entries at unaligned multipliers. Given $b'$,
the numbers of entries assigned to those multipliers have at most
$2^{O(t+b'+h+1)}$ choices by weak compositions (including a slack variable).
Lengths at aligned multipliers have at most

$$ \binom{m+J}{J}\le (C_\eta r)^J/J! $$

choices since $m+J=O_\eta(r)$. These lengths specify the whole multiplier
list as a subsequence with repetitions in the prescribed order.

## 4. Unaligned positions are rarely free

Fix all the preceding data, including the multipliers and addends. Put
$Q_m=\binom{W+9+m}{m}$, the unrestricted number of sorted exponents.
For a valid list we have

$$ \sum_{p\in P}3^p=(B-Z)/107+\sum_{i=1}^m (x_i u_i/107)3^{q_i}. \tag{7} $$

All computations of digits of the right side can be made modulo $3^{W+10+a}$
using the inverse of 107. Negative partial sums present no problem. The left
side has digits 0 and 1 and at most one 1 in any $a$ consecutive places,
since $g>a$ for large $L$.

Take a fixed subset of $\lceil b'/2\rceil$ of the indicated unaligned indices,
no two consecutive (take alternate indices in their sorted list). At each
chosen $i$ there are two cases.

1. If $i<m$ and $q_{i+1}<q_i+a$, record $q_{i+1}-q_i$ using $a$ choices and
   omit $q_{i+1}$ from the freely specified list.
2. Otherwise omit $q_i$. Use the partial right side of (7) before index $i$.
   Below $q_i$ it already agrees with the mask, so there are at most $r$
   nonzero digits there. It must also have a nonzero digit in
   $[q_i,q_i+a)$. Otherwise that window of the final mask represents
   $u_i/107\bmod3^a$, a unit. The only possible unit represented by that
   sparse window is 1, contrary to the choice of $i$. Thus $q_i$ lies at
   distance $0,\ldots,a-1$ below one of the first $r+1$ nonzero digits of
   the partial expression. Record the rank and distance.

No omitted entries collide. Recording a bit per choice determines the omitted
indices, and decoding from the beginning always knows the required prefix.
For $k=\lceil b'/2\rceil$, the count is consequently at most

$$ [2a(r+1)]^k Q_{m-k}
 \le Q_m\,(C_\eta r^2/W)^k. $$

This uses $Q_{j-1}/Q_j=j/(W+9+j)$. The factor $2^{O(b')}$ from phase lengths
is absorbed on summing over $b'\ge0$, since $r^2/W\to0$. This is a count of
all lists meeting a necessary condition, without an independence assumption.

## 5. Conclusion

Multiply the bounds in §§2–4 and the removed-addend count. The factorials
cancel and give (5). As $h+J\le(d+3)/(1-\eta)+1$, division by $A_L$ as in
COUNT.md gives a log fraction at most

$$ -[1-\alpha(1+1/(1-\eta))]d\ln L
     +O_\eta((d+3)\ln\ln(r+3)+\ln L). $$

The sum over $h$ is absorbed in this error. The bounded-loss exclusion in
COUNT.md and a geometric sum finish the proof. In particular long carry
chains were allowed, with no bound on their lengths. The argument counts
exceptions to tightness in a family, and never needs to decide eventual
stability for any of the exceptions. $\square$

The three quantitative losses still visible here are the spacing count
$gr^2/W$, the factor $r^2/W$ in the digit code, and the term $r^{h+J}$.
Removing only one is insufficient to take $r$ proportional to $L$.
