# Reaching the square-root scale

**Theorem.** There is an absolute $c_0>0$ such that for each fixed
$0<c<c_0$ the tightness conclusion of [COUNT](COUNT.md) holds with
$W=\lfloor L/4\rfloor$, $r=\lfloor c\sqrt L\rfloor$ and $g=\lceil\ln L\rceil$.
In particular, for an absolute $\kappa>0$ and all sufficiently large $X$,

$$ \#\{n\le X:3\nmid n,\ C(3n)<C(n)+3\}
    \ \ge\ \exp(\kappa\sqrt{\ln X}\,\ln\ln X). \tag{16} $$

This is a hand proof for independent review. The implicit constants below
are absolute, uniformly for $1\le r\le\sqrt L$ in the range $r\to\infty$.
One chooses $c$ small **after** the counting estimates. No explicit numerical
value of $\kappa$ is claimed.

Use COUNT §§1–3 for an exception $N=107H_P$, the notation
$B,Z,Y,m,d,h,D,t,q_i,u_i$, and [REFINEMENT](REFINEMENT.md) for the
antichain identity and the ordering of the root multipliers.
Here $Z=107\cdot3^L$, $d=r-m$ and $u=d+3-h$ bounds $D$.

## 1. The loss is at least logarithmic

We first show that $B=Z$ is impossible for **any** exception. The cost
$b$ of the remaining forest is then at least $3L+15$ by
[ALL-SHIFTS §1](ALL-SHIFTS.md), so $\sum_i C(x_i)\le r$.
All the $u_i$ divide 107. Each translated copy of 107 occupies five
ternary places. For $g\ge5$, digit sums in (2) give

$$ 7r=s(N-B)\le\sum_i s(u_i)s(x_i)\le7\sum_i C(x_i)\le7r. $$

Equality forces every $u_i=107$. Since $3\nmid (N-B)$, one coefficient
is exactly 107. Its factors cost at least 16 and the complementary product
$3^L$ costs at least $3L$. This contradicts equality in the last inequality.

For $B\ne Z$, the argument of ALL-SHIFTS §4 gives
$D\ge(1-o(1))\log_2 L$ here too. To check the range change, suppose
$D\le2\log_2 L$. Then $t=O(\ln L)$ and the relative error of $B$ against
$Z$ is at most $3^{-(L-W)+O(r+\ln r)}$ by COUNT §2.
The largest remaining root has size at least $3^{\Omega(L/\ln L)}$.
Deleting its addend gives a number strictly below $Z$ with
$\Omega(L/\ln L)$ consecutive twos, since $r\le\sqrt L=o(L/\ln L)$.
Collapsing small subtrees as there now gives coefficients of log size
$O((\ln L)^2)$, still $L^{o(1)}$ on the digit-sum scale. All other
vertices cost at least $1-O(r^{-4})$ in charge. The same comparison
proves the stated lower bound. In particular **$d\ge\ln L$** for large
$L$, by (3). This step only uses the two local lemmas in ALL-SHIFTS,
never its conclusion for a different $r$.

## 2. Recovering the forest without a log factor per vertex

Put $R=\ln r$, $\eta=1/R$ and $J=\lfloor u/(1-\eta)\rfloor+1$.
For fixed $d,h$, the forest data through REFINEMENT §2 cost at most

$$ J!\exp(O(d+\ln r)) \tag{17} $$

choices. We give details of both improvements needed in that estimate.

**Small subtrees.** A vertex with $y_v<r^{12}$ requires at most
$O(R)$ choices of $k_v$. If $y_v<R^2$ this is only $O(1+\ln R)$,
which is $O(R^e)$ for $e=2-3\log_3 2>0$. At $R^2\le y_v<r^{12}$
its charge is at least $1-O(1/R^2)$, using $x_v=1,2$ directly and
$C(x_v)-3\log_3 2>1$ for $x_v\ge3$. Thus if the two classes contain
$l_1,l_2$ vertices, the choices cost at most
$\exp(O(t))R^{e l_1+(1-O(R^{-2}))l_2}$, where the implicit constant
in the exponent can be fixed using the same charge lower bound.
Class bits cost $\exp(O(t))$. For the $H$ active vertices with
$y_v\ge r^{12}$ the charge is at least $1-\eta$. Therefore
$e l_1+(1-O(R^{-2}))l_2\le u-(1-\eta)H\le J-H$.
Recording the active order costs at most $H!$, and

$$ H!\,R^{J-H}\le J!\frac{R^{J-H}}{(J-H)!}\le J!\exp(R). $$

All shape and addend data for this forest still cost $\exp(O(u+1))$.

**Active exponents.** Use the descending $z_v$ order of REFINEMENT §2.
For the initial part $z_i\ge A/Y$, with the same $A=4(r+1)3^{(h+1)/3}$,
let $E_i=Z/B_0-R_i$ just before activating vertex $i$, where $R_i$
is the already restored antichain sum. Then

$$ z_i/2\le E_i\le(2H+1)z_i,\qquad 0\le E_i-E_{i+1}\le 2z_i. $$

Indeed each newly introduced term contains $i$, and removing it
leaves a subcollection of the full antichain sum, at most 2.
Record $b_i=\lfloor\log_3(E_i/z_i)\rfloor$.
The known $E_i$ and the coefficient $x_i/c_i$ determine $K_i$
from $b_i$ uniquely, as $z_i=(x_i/c_i)3^{-K_i}$.

The integers $b_i$ range from $-1$ to $\lfloor\log_3(2H+1)\rfloor$.
If $b_i\ge2$ then $E_{i+1}\ge E_i/3$ and $z_{i+1}\le z_i$, hence
$b_{i+1}\ge b_i-1$ while in this initial part. Otherwise
$b_{i+1}\ge b_i-2$ suffices. So $b_i+2i$ is weakly increasing
in a range of length $O(H+\ln(H+2))$. Stars and bars costs
$\exp(O(H+1))$ for the **whole list**. The second part is unchanged:
its weakly decreasing labels $\lfloor\log_3(Yz_i)\rfloor$ have
$O(h+\ln r+1)$ possible levels. Their joint cost, including the split,
is $\exp(O(H+h+\ln r))$. This proves (17).

## 3. A growing congruence window and ranks in order

Choose $a=O(1+\ln R)$ so $3^a$ exceeds the size of every product
of remaining roots of charge less than $1-\eta$. Such a product has
at most $1/e$ factors. In a terminal sum, $x=1$ implies
$1/R<3\log_3(1+1/y)\le 3/(y\ln3)$, while $x=2$ gives a bounded $y$
and $x\ge3$ is impossible. The product is at most $(C R)^{1/e}$
for an absolute constant $C$. Thus this choice is possible and $a<g$.
There are at most $J$ possible aligned multipliers by REFINEMENT §3.

Use the same $b'$ unaligned unit entries and chosen $k=\lceil b'/2\rceil$
nonadjacent indices as in REFINEMENT §4. In the second case of its code,
use the **first** nonzero digit at or above $q_i$ in the partial right
side of (7). Its rank is exactly

$$ 1+\#\{p\in P:p<q_i\}. $$

Indeed all digits below $q_i$ are already final. Thus the recorded
ranks are weakly increasing even though each is read from a different
partial expression. Including the choice of cases and the distances,
at most $(2a)^k\binom{r+k}{k}$ codes are needed besides the freely
recorded list of length $m-k$. Decode in the same increasing order.

With $Q_m=\binom{W+9+m}{m}$, this costs at most

$$ (2a)^k\binom{r+k}{k}Q_{m-k}
    \le Q_m \frac{(C a r^2/W)^k}{k!}. $$

The factor $2^{O(t+h+b'+1)}$ from unaligned lengths contributes only
$\exp(O(d+1))$ and a constant to the power $k$. There are at most two
possible $b'$ per $k$. Summing thus costs
$Q_m\exp(O(d+1+a r^2/W))$.
The aligned lengths cost at most $(C r)^J/J!$ with an absolute constant,
since $\eta\le1/2$ eventually. Use (17), and allow the removed-addend
list at cost $(C r)^h$. As $h+J\le d+O(1+d/R)$, the total for given $d$
including all $h$ is bounded by

$$ Q_m\, r^d\exp(O(d+\ln r+a r^2/W)). \tag{18} $$

## 4. Choosing the constant

For $gr/W=o(1)$ the mask count in COUNT §5 satisfies
$A_L\ge\binom{W}{r-1}\exp(-O(gr^2/W+1))$ by the product of successive
binomial ratios. Inflating the top argument of $Q_m$ costs
$\exp(O(1+r^2/W))$. Thus (18) divided by $A_L$ is at most

$$ \left(\frac{2r^2}{W}\right)^d
   \exp(O(d+\ln L+gr^2/W)). $$

Here the extra factor $W/(2r)$ from the $d-1$ downward binomial steps
was included in the error. For $r\le\sqrt L$, $g=\lceil\ln L\rceil$
and $d\ge\ln L$, the error is bounded by $\exp(C_1 d)$ for an absolute
$C_1$. Choose $c_0>0$ sufficiently small that
$10c_0^2\exp(C_1)<1/2$. For fixed $0<c<c_0$ the sum over $d\ge\ln L$
then tends to zero. Finally
$\ln A_L=(c/2+o(1))\sqrt L\ln L$, proving (16) with
$L=\lfloor\log_3(X/214)\rfloor$. $\square$

The factor $(r^2/W)^d$ in the last comparison still prevents a
linear number of free positions. It is an upper bound on exceptions,
not evidence that the actual exceptions have this order.
