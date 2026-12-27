# A cube-root scale for actual stability and for a prescribed single drop

**Theorem (PROVEN, hand proof subject to independent review).** Use
$W=\lfloor L/4\rfloor$, $g=\lceil(\ln L)^2\rceil$ and
$r=\lfloor c L^{1/3}\rfloor$ with any sufficiently small fixed $c>0$.
Among the $r$-element sets $P\subset\{0,\ldots,W-1\}$ containing 0 with
successive gaps at least $g$, a fraction $1-o(1)$ satisfy, for
$H_P=3^L+\sum_{p\in P}3^p$, **simultaneously for all $j\ge0$**,

$$ C(3^j H_P)=3(L+j)+r,\qquad
 C(3^j\,107H_P)=3(L+j)+r+15+\mathbf1_{j=0}. \tag{20} $$

In particular, for some absolute $\lambda>0$ and all sufficiently large $X$,

$$ \min\big(\#\{n\le X:3\nmid n,\ K(n)=0\},
            \#\{n\le X:3\nmid n,\ K(n)=\Delta(n)=1\}\big)
 \ge \exp\big(\lambda(\ln X)^{1/3}\ln\ln X\big). \tag{21} $$

Consequently $U(X)\le \lfloor X\rfloor-\exp(\lambda(\ln X)^{1/3}\ln\ln X)$.
This strengthens (9). It does not bound the upper natural density away from 1.
For the first drop alone [ENDPOINT](ENDPOINT.md) gives the larger square-root scale.

The difficulty with arbitrary shifts is that deleting large addends can
leave several branches. Sorting along a single path no longer works.
Instead we group terms of comparable *absolute* size in a signed sum.
One free position per group suffices even if cancellation changes the
scale by an arbitrarily large factor.

## 1. Data left after deleting the large sums

Use [ALL-SHIFTS](ALL-SHIFTS.md) §§1–4 with $a=1,107$. Take a violation
at any $j\ge0$ of the lower bound without the extra unit at $(107,0)$.
Keep its notation $M=3^jaH_P$, $Z=a3^{L+j}$, $Y=3^{L-W-3}$,
$m$ large sums, remaining forest value $B$, charge $D$, $t$ remaining
sums and $d=r-m$. Write $h=\sum_{\rm large}(C(x_v)-1)$.
For this range the same arguments give

$$ B\ne Z,\qquad D+h\le d+C_0,\qquad d\ge\ln L,\qquad t=O(d). \tag{22} $$

Here and below constants are absolute. For the second inequality use
$b+m+h=C(M)$, $D=b-3\log_3 B$ and $B/Z\to1$. To check the range in the other
arguments, all errors in (10)–(12) have $O(r+\ln r)$ in the exponent.
The error from the terms of degree at least two after dividing by $3^j$
is at most $3^{-L+2W+O(r+\ln r)}$. The digit-sum contradiction for $B=Z$
needs only $g\ge5$. If $B\ne Z$ and $D\le2\log_2 L$, deleting the largest
remaining root addend leaves the long run of twos of §4 since
$r=o(L/\ln L)$. The logarithm of each coefficient after collapse is now
$O((\ln L)^2)$, still $L^{o(1)}$. Thus $D\ge(1-o(1))\log_2 L$ as before,
which gives (22).

Let $\beta=B/(a3^j)$, a positive rational. For each large sum let $F_v$
be the product of the remaining forest roots in its larger child.
When the other large addends are zeroed this child has value
$A_v=F_v3^{s_v}$ with integer $s_v\ge0$. Including **all** singleton
terms in the expansion from (12), we have the real inequality

$$ \left|(3^L-\beta)+\sum_{p\in P}3^p
        -\sum_{v\ {\rm large}}(\beta x_v/F_v)3^{-s_v}\right|<1/8 . \tag{23} $$

The exponent $s_v$ need not be bounded. The constant $3^L-\beta$ is
nonzero by (22).

## 2. A small list of possible coefficients

For given $d$ the following data can be specified in at most

$$ r^d\exp(O(d+\ln r)) \tag{24} $$

ways. They are $\beta$, the ordered remaining forest with its integer
root values, and a list of $O(d+1)$ possible $F_v$, including 1.
The data need not identify the large vertices.

**Remaining forest.** We spell out the uniformity of the argument of
[ENDPOINT §2](ENDPOINT.md). Store $T-j=L+O(t+1)$ in place of $T$ in
[COUNT §3](COUNT.md). This follows by the same restoration ratios.
Use $u=d+C_0$, $\eta=1/\ln r$ and $J=\lfloor u/(1-\eta)\rfloor+1$.
For the shape, addends, small exponents and order of the active vertices
use the first half of the proof of (17). It uses only $D\le u$, optimality
of the retained sums, and the known total exponent up to the exterior
shift. Thus the cost is at most $J!\exp(O(d+\ln r))$. More explicitly,
if there are $H$ active vertices with $y_v\ge r^{12}$, the small exponents
cost at most $\exp(O(t))(\ln r)^{J-H}$ and the active order costs $H!$.

For the active exponents, the quantity $B_0/3^j$ with active addends
zeroed is known from $T-j$ and the collapsed constants. In the proof of
(17) use $Z/B_0=a3^L/(B_0/3^j)$. Restoring **all** the large sums in
child-first order gives $M/B_0\le 2$, since every active or large sum has
$x/y\le r^{-4}$ by [REFINEMENT §2](REFINEMENT.md). In particular

$$ (M-Z)/B_0\le1/(27Y),\qquad (M-B)/B_0\le 2m\,3^{(h+1)/3}/Y. $$

These are precisely the two estimates needed for the descending order
in (17). The antichain identity there is applied only within the remaining
forest. With the cut at $4(r+1)3^{(h+1)/3}/Y$, its two weakly monotone
codes cost $\exp(O(H+h+\ln r+1))$ choices. They determine every internal
exponent, and only the difference between the exterior exponent and $j$
is needed. Hence they determine $\beta$. We may sum over $h\le d+C_0$
at this cost. Since $J=d+O(1+d/\ln r)$ and $d\le r$, the factorial is
at most $r^d\exp(O(d+\ln r))$.

**Products.** In a planar drawing of the original expression, list the
remaining roots in their left-to-right order, the order already used to
encode the forest. The sets of these roots below large vertices are nested
or disjoint and each is an interval. Keep distinct nonempty sets, adjoin
all singletons and the full set, then order by inclusion. If there are $t_0$
roots, the resulting tree has $t_0$ ordered leaves and every non-leaf has
at least two children. So there are at most $2t_0-1$ nodes for $t_0>0$.
Its plane shape costs $\exp(O(t_0))$ by balanced parentheses. Take all
node products and the empty product as the list. With no roots take just 1.
This finishes (24) without a permutation cost for this second tree.

## 3. Grouping a signed sum

Regard the left side inside the absolute value in (23) as a list of real
terms. There is one fixed term, $r$ positive mask terms and $m$ negative
terms. Repeatedly replace two nonzero terms whose absolute values have
ratio between $1/3$ and 3 by their sum. Keep a zero as a finished group.
Stop when all remaining absolute values are below $1/2$.

Such a pair always exists before stopping. Otherwise the nonzero magnitudes
in decreasing order have successive ratios greater than 3. All terms below
the largest would have total magnitude less than half the largest. With the
largest at least $1/2$ this contradicts (23), which is invariant under
merging. This proves termination after finitely many merges. Equal signs
are permitted. The binary trees of merges are disjoint, and the group
containing the fixed term is called distinguished. No other group containing
a mask term can lack a negative term, since a sum of powers $3^p$ with
$p\ge0$ is at least 1.

**Scale recovery.** Suppose a leaf is specified up to an integral power
of 3, with its exact nonzero signed coefficient known. A tree with these
leaf data and one known absolute exponent can be recovered with at most
three choices per internal node. In fact, recursively express each child
sum as $b_i3^{z_i}$ with $z_i$ the exponent of its leftmost leaf and $b_i$
known from the relative data within that child. No child of a merge has
zero sum. The ratio condition determines $z_2-z_1$ within an interval of
length 2 given $|b_1/b_2|$. Record its index among at most three integers.
This gives the parent coefficient $b_1+b_2\,3^{z_2-z_1}$ relative to $z_1$.
The relative exponents of all leaves are now known, including when the
parent is exactly zero. One known leaf exponent fixes every other exponent.
There is no bound required on the size or precision of the rational
coefficients.

## 4. Counting masks rather than expressions

Let $k$ count the non-distinguished groups containing at least one mask
term. Then $k\le m$. Put $w=m-k$, $s=r-k=d+w$. Choose one representative
mask position per such group, for instance the smallest. Record the $k$
representatives as a subset of $[0,W)$ in $\binom Wk$ ways. Discard groups
without mask terms except for the distinguished group. Also discard every
non-distinguished group with exactly one mask term and one negative term
after recording its representative. Their effects are irrelevant to
recovering the positions in the other groups.

Let $l$ be the number of retained non-distinguished groups. Each needs
an additional mask term or an additional negative term besides its first
pair. Thus $l\le s+w$. A useful sharper observation is that **all**
non-distinguished groups with just one mask term may be discarded, whatever
their number of negative terms. Adopt that convention, so $l\le s$.
Mark the $l$ representatives among the $k$ in $\binom kl$ ways.
The retained groups including the distinguished one have at most $s+l$
mask terms and at most $w+l$ negative terms. These inequalities follow by
subtracting at least one term of each kind per discarded representative.
They hold also when the distinguished term forms a singleton.

Order the retained groups by their representatives, placing the distinguished
one first. Their binary shapes, leaf types, distinguished and representative
marks cost $\exp(O(s+1))$ choices since the number of leaves is $O(s+1)$.
The integer addends $x_v$ of the retained negative terms cost
$\exp(O(s+1))$ choices by composition and Selfridge, because their total
cost is at most $w+l+h$. Give each negative term an index into the product
list in (24). This and the representative marks among the original $k$ cost

$$ \binom kl (C(d+1))^{w+l}
    \le r^{l+w}\exp(O(d+w+1))
    \le r^{d+2w}\exp(O(s+1)). \tag{25} $$

Indeed $\binom kl\le r^l/l!$, $(C(d+1))^l/l!\le\exp(C(d+1))$ and
$d\le r$. The coefficients are now known. Use §3, with exponent 0
for the fixed term and the recorded representative for each other tree.
All mask positions are determined. In particular no assignment of labels
to the discarded pairs, and no global order of the merges, was charged.
An encoding need only recover a possible mask. A single mask may admit
many encodings.

Combining (24) and (25), including relative choices, gives for fixed $d,w$

$$ \binom W{r-s} r^{2s}\exp(O(s+\ln r)). \tag{26} $$

The number of admissible masks is $(1+o(1))\binom W{r-1}$ since
$gr^2/W=o(1)$. The successive binomial ratios in COUNT §5 bound the
fraction from (26) by

$$ (2r^3/W)^s\exp(O(s+\ln L)). $$

As $s\ge d\ge\ln L$, the error is at most $\exp(C_1s)$ for an absolute
constant. For each $s$ there are at most $s+1$ pairs $d,w$.
Choose $c>0$ sufficiently small that $10c^3\exp(C_1)<1/2$.
The resulting tail tends to zero. The constants above are uniform for
$r\to\infty$ with $r\le L^{1/3}$, before this choice of $c$.

This excludes violations at **any** shift for either choice of $a$ on
a fraction $1-o(1)$ of masks. For the extra unit when $a=107,j=0$,
apply [REFINEMENT](REFINEMENT.md) at exponent $1/3$ with fixed multiplier
$c$ in $r$. Its argument uses $\ln r=(1/3)\ln L+O(1)$ and $gr^2/W=o(1)$,
so is unchanged by that multiplier. The upper expressions follow from
Horner and the formula for $C(107\cdot3^j)$. This proves (20).
Finally $\ln\binom W{r-1}=(2c/3+o(1))L^{1/3}\ln L$.
Take $L=\lfloor\log_3(X/214)\rfloor$ to obtain (21). $\square$
