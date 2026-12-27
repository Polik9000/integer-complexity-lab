# A finite matrix for separated ternary blocks

**Status `PROVEN` relative to the Atlas affine recurrence.** This is a hand
proof. The new matrix identity and its applications have no Lean or
independent review status. Neither a large cost table nor an estimate on
the complexity of arbitrary powers of two is used.

## Input and notation

Write $C(x)$ for integer complexity, $s(x)$ for the ternary digit sum
with $s(0)=0$, and $C_*(x)=\min_{j\ge0}(C(3^jx)-3j)$.
In particular $C_*(1)=0$. We use $s(x)\le C(x)$, subadditivity of $s$
under addition, submultiplicativity of $s$ under multiplication and
$C_*(xy)\le C_*(x)+C_*(y)$. See the
[Atlas manuscript](https://github.com/Polik9000/integer-complexity-lab/blob/32764320a3d6c7f7e135da40c3287abe8b28c435/papers/integer-complexity-drop-patterns/manuscript/main.tex)
and [Affine.lean](../../lean/IntegerComplexity/Atlas/Affine.lean)
(`Path`, `affine`, `trajectory`). Here is the full interface we need.

For $a\ge1,b\ge0$, start at $(a,b)$. A path may

* subtract $x$ from the offset, $1\le x\le b$, paying $C(x)$, or
* divide the offset by $3^r u>1$ and the coefficient by $u$, paying
  $C(3^r u)-3r$. Both divisions must be integral, $r\ge0$ and $3\nmid u$.

At zero offset the terminal price is $C_*(a')$ for the remaining coefficient
$a'$. The minimum total is $F(a,b)$. For fixed $a,b$ and **every sufficiently
large** $k$, simultaneously for all $j\ge0$,

$$
 C(3^j(a3^k+b))=3(k+j)+F(a,3^j b). \tag{1}
$$

Division charges are nonnegative by $C(x)\ge3\log_3 x$ and at least
$C_*(u)$. The terminal price can equivalently be implemented by permitting
divisions at offset zero until the coefficient is 1. Subadditivity gives
the lower bound and one division with a stabilizing exponent attains it
when $a'>1$ and $3\nmid a'$. We only use this convention with
coefficients prime to 3. Empty terminal paths cost zero at coefficient 1.

## Block matrices

Fix a finite divisor-closed set $D$ of positive integers prime to 3
containing 1. Indices move from $a$ to $d$ only when $d\mid a$.
Matrices are composed in low-to-high digit order by

$$
 (AB)(a,d)=\min_{d\mid v\mid a} (A(a,v)+B(v,d)).
$$

Off the divisibility relation the entries are $+\infty$. A power below
means repeated composition, including the identity at power zero.

For $w\ge1$ let $A_w(a,d)$ be the minimum cost of going from
$(a,aw3^\ell)$ to $(d,0)$ by the two operations, over **all**
$\ell\ge0$, with zero-offset divisions allowed and no further terminal fee.
Set $M_w(a,d)=A_w(a,d)-s(w)$. The minimum exists as a least nonnegative
integer cost before subtraction. An initial division by $3^\ell$
and, if needed, a zero-offset division make the entry finite.
For $d\mid a$ one has

$$
\begin{aligned}
 M_w(a,a)&=t_a(w):=s(aw)-s(w),\\
 C_*(a/d)+1-s(w)&\le M_w(a,d)\le C_*(a/d)+t_d(w).
\end{aligned} \tag{2}
$$

Indeed the diagonal allows only powers of 3 as divisors. Subtracting
one unit at a time and dividing by 3 reads the digits optimally, since
subtracting $x$ can lower $s$ by at most $C(x)$. In general there is
at least one subtraction and the division charges total at least
$C_*(a/d)$. For the upper bound first divide by $a/d$ with sufficient
initial ternary padding to pay its stable price, then read $dw$.

**Lemma 1 (exact composition).** For a fixed finite nonempty list
$w_1,\ldots,w_l$ put $B=\sum_i 3^{e_i}w_i$ and $M=M_{w_1}\cdots M_{w_l}$.
For sufficiently large $e_1$ and successive gaps $e_{i+1}-e_i$,
uniformly for $a\in D$ and $j\ge0$,

$$
 F(a,a3^j B)=s(B)+M(a,1),\qquad s(B)=\sum_i s(w_i). \tag{3}
$$

Consequently for each such $B$, all sufficiently large $k$ give
$N=3^k+B$ with **all** $aN$ stable and

$$
 C(aN)-C(N)=M(a,1),\qquad C(N)=3k+s(B). \tag{4}
$$

*Upper bound.* Pick minimizing paths for the finitely many block
entries. Before a block starting at exponent $e_i+j$, the divisions
so far have removed a product $(a/a_i)3^t$ from the original offset.
The current coefficient is $a_i$. Arrange $e_i+j-t\ge\ell_i$ by
taking the gaps large, where $\ell_i$ is the padding of the selected
block path. Remove the surplus by a free ternary division. Execute the
block path, carrying all higher blocks along. Each of them is divisible
by every prefix product used here because its coefficient before the
block is $a_i$ and its exponent can cover the entire finite ternary
consumption of this path. This includes any divisions made at local
offset zero. At the next boundary the coefficient is the selected
endpoint. In detail the new cumulative exponent is
$e_i+j-\ell_i+r_i$ with $r_i$ the sum of ternary exponents used in
the block path, independent of earlier gaps. Thus fixed lower bounds
on the gaps suffice. This proves the upper bound.

*Lower bound.* Fix a constant $H\ge1$ bounding the unnormalized costs in
that upper bound for all rows, independently of the exponents and $j$.
Take an optimal path, including a terminal reduction to 1. A subtraction
of $x$ expands in original units to a whole summand $3^t v x$,
where $v\mid a$ is the product of the nonternary parts of earlier
divisions, and $t$ is nondecreasing along the subtractions. All these
summands add up to $a3^j B$. We have $\sum C(x)\le H$ and
$x\le3^{H/3}$. Thus the ternary expansion of each summand starts no
lower than $t$ and ends at most a fixed distance $R$ above $t$, and
all of them together contain at most
$J=H\max_{v\in D}s(v)$ unit powers before carrying.

Carrying three units into one takes at most $\lfloor J/2\rfloor$ moves.
Track the final descendant of every unit. Let
$W=\max_{a,i}\lfloor\log_3(aw_i)\rfloor$. Final units are in the
disjoint intervals $[e_i+j,e_i+j+W]$. For any summand with a descendant
in the $i$-th interval,

$$
 e_i+j-R-J\le t\le e_i+j+W .
$$

Make the widened intervals disjoint in increasing order. All units of
each whole summand then have descendants in exactly one block.
No carry merges groups assigned to different blocks. Thus the original
summands assigned to block $i$ sum to exactly $a3^{e_i+j}w_i$ and are
consecutive in the path. Every block receives at least one summand.

Cut immediately after the last subtraction of each nonfinal block.
Leave the trailing divisions in the final segment. At a segment's start
the cumulative product is $(a/a_i)3^{t_i}$ with $t_i\le e_i+j$ by the
preceding interval bound, or $t_1=0$. Divide the assigned sum by this
product. Running the segment alone starts it at
$(a_i,a_iw_i3^{e_i+j-t_i})$ and ends it at $(a_{i+1},0)$.
Legality also follows by reading the segment backwards from zero,
multiplying and adding the assigned summands. Its cost is at least
$A_{w_i}(a_i,a_{i+1})$. Summing proves (3). Equation (1) with
$b=aB$ proves (4), since the only entry for row 1 is zero. ∎

## Which diagonals can be built?

**Lemma 2 (simultaneous ternary digit sums).** The vectors $t(w)$
for positive integers $w$ are precisely the integer vectors $z$ on $D$
with $z_1=0$, all odd coordinates (indices odd) even, and all even
indices having the same parity as each other.

*Proof.* The restrictions follow from $s(x)\equiv x\pmod2$.
Concatenating two numbers with enough intervening zeros adds their
vectors, as no $a\in D$ causes overlap. We show the set is a group.
For $3^L>\max_{a\in D}ax$ the complement identity is

$$
 t(3^L-x)=t(1)-t(x).
$$

Indeed $s(a3^L-ax)=s(a-1)+2L-s(ax-1)$,
$s(a-1)=s(a)-1$, and $s(ax-1)=s(ax)-1+2v_3(x)$.
Taking $x=1$ gives zero. Taking $x=1+3^h$ with $3^h>\max D$
gives $-t(1)$. Adding this to the complement gives $-t(x)$.

For $m>1$ in $D$, the $a$-th coordinate of $t(x+1)-t(x)$ is

$$
 a-1-2\sum_{i=1}^{a}v_3(ax+i)+2v_3(x+1).
$$

Choose positive $x,x'$ with $v_3(mx+1)=T$ and
$v_3(mx'+1)=T+1$ for large $T$, possible since $3\nmid m$.
In $m(ax+i)=a(mx+1)+mi-a$ the valuation is unchanged unless
$mi=a$, and in that case it rises by exactly one. Here $T$ exceeds
the valuations of all nonzero constants $mi-a$ and $m-1$.
Subtracting the two differences gives $-2$ times the indicator of
the multiples of $m$ in $D$. Descending through $D$ gives $2$
times each individual coordinate vector except the first.
Finally $t(1)$ is odd at every even index. This proves sufficiency. ∎

In particular a single block can have strictly increasing positive
diagonal entries on all indices above 1. For a selected even $u$ it
can instead have entry $-1$ there and strictly increasing positive
entries elsewhere above 1, for example $2a+1$ at the other even
indices and $2a$ at odd $a>1$. The off-diagonal entries are allowed to
vary. The [next proof](PROFILES.md) accounts for that variation.
