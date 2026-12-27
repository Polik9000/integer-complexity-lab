# An upper bound on the count via simultaneous control of every shift

**Theorem (hand proof, self-checked, pending independent review).** Use the masks of
[COUNT.md](COUNT.md) with $W=\lfloor L/4\rfloor$, $g=\lceil(\ln L)^2\rceil$ and now

$$ r=\left\lfloor c\,\frac{(\ln L)^2}{\ln\ln L}\right\rfloor,
 \qquad 0<c<1/(2\ln2). $$

For a fraction $1-o(1)$ of masks, **simultaneously for all integers $j\ge0$**,

$$ C(3^j H_P)=3(L+j)+r,\qquad
 C(3^j\,107H_P)=3(L+j)+r+15+\mathbf1_{j=0}. \tag{8} $$

In particular these $H_P$ are stable and $107H_P$ have $K=\Delta=1$.
All are coprime to 3. Thus for every fixed $c<1/(2\ln2)$, $c>0$, and large $X$,

$$ U(X)\le \lfloor X\rfloor-
 \exp\left(c\,\frac{(\ln\ln X)^3}{\ln\ln\ln X}\right), \tag{9} $$

where $U(X)$ counts unstable integers through $X$. The same subtracted expression
is a lower bound for the count with $K=\Delta=1$. The upper bound on the count
still gives only $\overline d(U)\le1$. This argument works at smaller $r$
than the first-step theorem. One cannot apply its single-path decomposition to
arbitrary shifts.

## 1. Two elementary facts

Write $s$ for ternary digit sum. For all $x\ge1$, $s(x)\le C(x)$.
For $x\ge9$ use $s(x)\le 2\log_3 x+2\le3\log_3 x$, and check $1,\ldots,8$
directly. The digit sum is subadditive and submultiplicative by carrying.
For a finite sum of nonnegative ternary rationals with denominators powers of 3,
rounding the sum **up** to the next integer cannot increase the sum of their
digit sums. After carrying, any nonzero fractional part costs at least one
digit unit, which pays for the rounding.

Also $C(107\cdot3^j)=3j+15$ for $j\ge1$. The upper bound follows from the
expression for 321 in COUNT.md. For the lower bound suppose $j\ge1$ is least
with cost at most $3j+14$. A tight product would extract a power of 3 since
107 is prime, contradicting minimality or $C(107)=16$. At a tight sum
$x+y=w=107\cdot3^j$ with $2\le x\le y$, Selfridge gives at least
$3\log_3(2(w-2))>3j+14$, since $2(w-2)/3^j>210$ and $210^3>3^{14}$.
At $x=1$ we get $\delta(y)\le13-3\log_3(107-1/3)<0.3$.
In the forest of COUNT.md §2 this permits at most two sums since $3e>0.3$.
More directly, each terminal sum other than 2 with $x'\ge2$ costs at
least $2-3\log_3(1+2/3)>0.3$ if $x'=2,y'\ge3$, and at least
$3-3\log_3 2>0.3$ if $x'\ge3$. At $x'=1,y'\ge4$ the cost is at least
$1-3\log_3(5/4)>0.3$. The terminal values left are 2 and 4 (and 3 as a pure factor).
Since $3\nmid y$, this gives $y\le4^2$, contradicting $y\ge320$.

## 2. A forest at arbitrary height

Fix $a=1$ or 107 and write $s_a=0$ or 15, respectively. Seek a counterexample
to $C(M)\ge3(L+j)+r+s_a$, where $M=3^j aH_P$, $j\ge0$.
This will not yet give the extra unit at $(107,0)$. Put $Z=a3^{L+j}$ and
$Y=3^{L-W-3}$. Use the optimal expression and charge decomposition of COUNT.md §2,
now with total charge at most $r+O(1)$ uniformly in $j$. Mark all sums with
larger child $y\ge Y$ as large, and zero their smaller addends. There may be
many incomparable large sums. Write $m$ for their number and $B$ for the
remaining product, with expression cost $b$ and charge $D=b-3\log_3 B$.
Each small subtree is intact. All sums have smaller addends at most $3^{O(r)}$.
Restoring the large sums child-first gives

$$ 1\le M/B\le 1+3^{-(L-W)+O(r+\ln r)},\qquad
 0<(M-Z)/M\le1/(54Y). \tag{10} $$

Indeed each factor is at most $1+3^{O(r)}/Y$, with $m=O(r)$.
In particular $B/Z=1+3^{-(L-W)+O(r+\ln r)}$ in the sense of an absolute
error bound. Write $d=r-m$. Since $b+\sum_{v\ \mathrm{large}}C(x_v)=C(M)$,

$$ D\le d+O(1),\qquad
 \sum_{v\ \mathrm{large}}(C(x_v)-1)\le d+O(1). \tag{11} $$

## 3. Only the linear terms matter at the output precision

For each large vertex $v$ let $A_v$ be its larger child with all large
addends below it zeroed. It is an integer dividing $B$ and at least $Y/2$
by the same restoration bound. Apply the antichain identity (6) of
[REFINEMENT.md](REFINEMENT.md) to these vertices with $z_v=x_v/A_v$.
Since $\sum z_v\le 3^{-(L-W)+O(r+\ln r)}$, all terms with at least two
vertices contribute at most

$$ (B/3^j)\,O\left((\sum z_v)^2\right)
 \le 3^{-L+2W+O(r+\ln r)}=o(1) $$

after dividing by $3^j$. Here one can bound the sum of products by the tail
of the exponential series. All errors have the same sign. Hence

$$ aH_P=\left\lceil \frac{B}{3^j}\left(1+\sum_v z_v\right)\right\rceil. \tag{12} $$

We can also omit terms with $A_v\ge3^{2L}$, since their total scaled size
is at most $3^{-L+O(r+\ln r)}$. The two errors together are less than 1.

If $B=Z$, then $b\ge3(L+j)+s_a$ by §1. The large addends cost at most $r-1$.
In (12) use all singleton terms. After the integer $a3^L$ is removed,
each term is $x_v$ times a possibly negative power of 3 times either 1 or
$a$, since $B/A_v$ divides $a3^{L+j}$ and $a=1$ or prime.
The rounded sum has digit sum at most $s(a)(r-1)$ by §1. But the required
tail has digit sum $r s(a)$ by spacing. This excludes $B=Z$.

## 4. A nonexact product spends at least $(1-o(1))\log_2 L$ defect

Here is a self-contained argument for this step. Let $t$ be the number of
remaining small sums, so $t\le D/e$. It suffices to treat $D\le2\log_2 L$.
Write $B=3^{k_0}\prod_i w_i$ using the roots of the remaining forest.
Since $B\ne Z$, the relative closeness in (10) forces

$$ \prod_i w_i\ge 3^{L-W-O(r+\ln r)}. $$

Indeed if $L+j-k_0<0$, the ratio $B/Z$ has denominator dividing the fixed
integer $a$ and cannot be this close without equality. Otherwise the integer
$\prod w_i$ differs from $a3^{L+j-k_0}$ by at least 1, proving the bound.
There is thus a root of size $3^{\Omega(L/\ln L)}$ or greater.

Delete the addend at a largest root $x+y$ to get the integer $B'$. Then

$$ B'< Z,\qquad 0<(Z-B')/Z \le 3^{-\Omega(L/\ln L)}. $$

For the strict sign use $y<Y$, whence $B'\le B/(1+1/Y)\le M/(1+1/Y)<Z$.
For the size use $y\ge(x+y)/2$, $x\le3^{O(r)}$ and (10).
The subtraction from $a3^{L+j}$ leaves $\Omega(L/\ln L)$ consecutive twos:
if the difference is at most $3^{L+j-b_0}$ then the top $b_0$ positions
below $L+j$ are twos, for $b_0$ a sufficiently small constant times $L/\ln L$.

For an upper bound on $s(B')$, collapse all subtrees with $y_v<r^{12}$
to constants as in REFINEMENT §2. There are $O(\ln L)$ such maximal subtrees,
each of size at most $2r^{12}$. At remaining vertices the charge is at least
$1-O(r^{-4})$ by the binary estimate there. Their number is at most
$D/(1-O(r^{-4}))$, including the deleted root if applicable. Expand the products
and sums, keeping all powers of 3 as shifts. There are at most
$2^{D/(1-O(r^{-4}))}$ terms. In each term the unshifted coefficient has log
$O((\ln L)\ln(r+2))$, since the total cost of stored small-forest addends
is at most $D+2t$, and the collapsed constants satisfy the bound just given.
The deletion introduces no new coefficients. The digit sum of each coefficient
is at most twice its base-3 length. Comparing the resulting upper bound with
$\Omega(L/\ln L)$ gives $D\ge (1-o(1))\log_2 L$, as claimed.
In particular $d\ge(1-o(1))\log_2 L$ by (11).

## 5. Counting without a union bound over $j$

Encode the entire ordered forest, indicating the large vertices, by $\exp(O(r))$
choices (balanced parentheses and bits). The lists of all addends also cost
$\exp(O(r))$ choices by §2 and the composition argument in COUNT.md §5.
Recover the remaining forest as in COUNT.md §3 **after division by $3^j$**.
Here are the details ensuring uniformity.

* Store $T-j=L+O(t+1)$, where $T$ counts all explicit threes in the remaining
  product, including the exterior power. The estimate follows from $B/Z\to1$
  and the $t$ restoration ratios at most 2.
* The sorted small-vertex order costs $t!$ choices. In (4) replace $N$ by
  $M$, $Z$ by $a3^{L+j}$, the bound $M$ for addends there by $3^{O(r)}$,
  and divide the partial products and target by $3^j$. The argument uses
  only (10), $y_{\rm small}<Y\le y_{\rm large}$, and child-first restoration
  of all large sums. It still gives $O(r+1)$ choices for each small exponent.
  Thus $B/3^j$ and the exact small-root values cost
  $\exp(O((d+1)\ln(r+2)))$ choices, since $t\le(d+O(1))/e$.
* For each large vertex the product of the small roots below it is now known.
  Its $A_v$ is this product times a nonnegative power of 3. Either record
  omission in (12), or the exponent, strictly below $2L$. There are at most
  $(2L+1)^m$ choices. No encoding of the exterior exponent or of $j$ is required.

By (12) these data determine the integer $aH_P$ and hence the mask.
The log of the fraction of bad masks at given $d$ is at most

$$ -d\ln L+r\ln r+O\big(r+(d+1)\ln(r+2)+\ln L\big). $$

This uses the mask count from COUNT.md §5 with $\ln A_L\ge(r-1)\ln L-r\ln r-O(r)$.
Now $r\ln r=(2c+o(1))(\ln L)^2$ and $d\ge(1/\ln2-o(1))\ln L$.
Since $2c<1/\ln2$, summing over at most $r+O(1)$ values of $d$ still gives
$o(1)$. This proves both simultaneous lower bounds. The upper expressions
are given by Horner and §1.

For the additional unit at $(107,0)$ use COUNT.md §§1–5 with this slower $r$.
Their counting error is $O(d\ln r+\ln L)$ versus the negative term $-d\ln L$,
and bounded $d$ is excluded there. Finally take $L=\lfloor\log_3(X/214)\rfloor$
and choose the construction constant strictly between the desired constant
in (9) and $1/(2\ln2)$. This proves (8) and (9). $\square$
