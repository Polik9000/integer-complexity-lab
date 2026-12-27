# Ten prescribed doubling savings and a sharp limit of one family

For $j\ge1$ put

$$
 d_j(n)=C(2^{j-1}n)+2-C(2^jn).
$$

Thus a saving of 0 means the price rose by 2, a saving of 2 means
equal prices, and a saving of 3 means the price fell by 1. The
support of a finite vector lists the positions with positive saving.

**Theorem D.** Every vector in $\mathbb Z_{\ge0}^{10}$ is
$(d_1(n),\ldots,d_{10}(n))$ for infinitely many $n$. In fact it holds
for $n=b(3^k+B)$ with fixed $b\in\{1,2,4,5,8,16,32\}$ and $B>0$ for
all sufficiently large $k$. All eleven numbers are stable under
tripling. The [level and progression conclusion](LEVELS.md) applies.

**Theorem M.** For the restricted family $n=3^k+B$ with a fixed
nonnegative offset, the eventual nine-step profiles are **exactly**
the vectors whose support is different from the following four sets

$$
 \{3,7\},\quad\{2,3,7\},\quad\{3,8\},\quad\{3,7,8\}.
$$

All eight-step profiles are possible in this family. The obstruction
concerns eventual prices with a fixed offset. Theorem D itself
supplies witnesses for each exceptional support in a larger family.

**Status `PROVEN` with `COMPUTATIONALLY VERIFIED` finite premises.**
The general arguments are hand proofs using [TRANSFER.md](TRANSFER.md)
and [PROFILES.md](PROFILES.md). Exact finite checks in
[EXP-0024](../../experiments/EXP-0024-atlas3-discovery/) do not use
the four-billion table. They range over supports, never over a bounded
set of saving magnitudes. No tail after the specified steps is claimed.

## 1. A fixed number of binary and base-five places

We first verify the small coefficient prices used throughout. For
$v=2^a5^e$, take $e=0,\ 0\le a\le15$ or $e=1,\ 0\le a\le10$.
Write $c(v)=2a+5e$. Then $C_*(v)=c(v)$ and
$C(3^t v)=3t+c(v)$ when $3^t v>1$.

Indeed, a saving of at least one would give defect at most
$c(v)-1-3\log_3 v<1-3\log_3(10/9)$. The strict inequality is
checked at the two upper endpoints by
$3^{c(v)-1}10^3<3\cdot9^3 v^3$, then by monotonicity in $a$.
Split an optimal expression at all top products. Factors 1 can be
discarded. The defects of the remaining terminal factors add and
are nonnegative. None with an additive root $x+y=N\ge10$,
$x\le y$, can have so small a defect. For $x=1$ the lower bound is
$1-3\log_3(10/9)$, and for $x\ge2$ it is
$3\log_3(xy/N)\ge3\log_3(8/5)$. Below 10 the possible factors
are $2,3,4,5,6,8,9$, with costs $2,3,4,5,5,6,6$ by the elementary
recurrence. All have the claimed additive costs in their prime
exponents. Summing contradicts the saving.

Let $R_v(x)$ be the minimum **digit sum** of $x$ in a mixed
representation using exactly the prime factors of $v$ as nonternary
places in any order, with powers counted with multiplicity, and
arbitrarily many ternary places. Leading zero digits are allowed.
$R_1=s$ and $R_v(0)=0$. Otherwise minimize

$$
 x\bmod p+R_{v'}(\lfloor x/p\rfloor)
$$

over $p=3,v'=v$ and $p\mid v$ prime, $v'=v/p$. In particular
$R_v(3x)=R_v(x)$ if $v\mid x$. A ternary place at the bottom gives
one direction. In the other direction all nonternary places before
the first ternary place have zero digits, as does this ternary
place, so it can be commuted to the bottom. Append a zero ternary
place at the top if necessary.

This use of mixed bases builds on a known representation.
[Amano, ISAAC 2022, equations (4)–(5)](https://doi.org/10.4230/LIPIcs.ISAAC.2022.29)
minimizes the expression cost including variable bases 2 and 3.
Here the nonternary factor budget is fixed and its cost has
already been paid. Our claim is an equality for the affine path
problem below.

For $d\mid a$ with $a$ in the above range the **exact** entry is

$$
 M_w(a,d)=c(a/d)+R_{a/d}(aw)-s(w). \tag{12}
$$

To see this, split every division into prime divisions. This is
legal, including at zero, and leaves its cost unchanged by the
coefficient prices. The total nonternary cost is $c(a/d)$.
For a fixed order of the divisions append infinitely many ternary
places. The digit sum of any positive integer $x$ in any such
system is at most $C(x)$. In fact it is at most $\lceil 3\log_3 x\rceil$
for $x\ge3$. For $3\le x\le14$ take the maximum recursively
over the three possible next bases, giving the values listed
in the finite check below. For $x\ge15$ the quotient is at
least 3 and $p-1\le3\log_3 p$ for $p=2,3,5$. Induct.
The cases $x=1,2$ give at most 1 and 2 directly.

A subtraction $x$ in a path contributes its digits in the
remaining bases, shifted past the divisions already made.
Adding these digit strings and carrying only decreases their
combined weight. Thus even allowing arbitrary summands cannot
beat $R_{a/d}(aw3^\ell)$. Conversely subtract each digit using
that many ones and execute the indicated division. Removing
padding proves (12). The same proof, using the zero-offset
convention for the terminal cost, gives $F(a,x)=c(a)+R_a(x)$
for any offset. In particular for fixed $B$ and all large $k$,

$$
 C(a(3^k+B))=3k+c(a)+R_a(aB). \tag{13}
$$

**Small check.** For $x=0,\ldots,14$ compute $m(0)=0$ and
$m(x)=\max_{p=2,3,5}(x\bmod p+m(\lfloor x/p\rfloor))$.
The list is `[0, 1, 2, 3, 4, 3, 3, 4, 4, 5, 4, 5, 4, 5, 6]`. For each $x=3,\ldots,14$,
$3^{m(x)-1}<x^3$.

**Example.** With $B=3301$ the three mixed weights for
$a=1,2,4$ are $9,6,3$. Thus the costs of $n,2n,4n$ are
$3k+9,3k+8,3k+7$ for all large $k$. The finite search found
no such chain through $4n=4\cdot10^9$.

## 2. Certificate for all magnitudes

For a length $h$ and support $I$, put $a_j=b2^j$ for $0\le j\le h$,
where $b$ is a base multiplier selected by the certificate.
Use the divisors of $a_h$, no initial $P$ (the identity), and
$G=M_w$ from (12). The certificate supplies $u_0=1$ and, for
each $i\in I$, an even $u_i\mid a_i$ not dividing $a_{i-1}$.
These are distinct and $u_i\mid a_j$ exactly for $j\ge i$.
For each selected $u_i$ check

* $G(v,v)>G(u_i,u_i)$ for every proper multiple $v$ in this state set,
* for all $i\le j\le h$,

$$
 \lambda(a_j,u_i)-\lambda(a_i,u_i)
     \ge 2(j-i)-\#(I\cap(i,j]). \tag{14}
$$

Here $\lambda$ is (5), using just the required columns as allowed
in [the interpolation lemma](PROFILES.md). Compute each column
starting at zero at $u_i$ and minimizing
$G(a,v)-G(u_i,u_i)+\lambda(v,u_i)$ over proper divisors $v$ of $a$
which are multiples of $u_i$.

For arbitrary positive values at the selected positions let
$P_j=\sum_{\ell=1}^j d_\ell$ and $P_0=0$.
In (6) take $U=\{u_i:i\in I\}$ and set

$$
 z_{u_i}=\lambda(a_0,1)+2i-P_i-\lambda(a_i,u_i).
$$

The formula also gives $z_1=0$ at $i=0$. Since
$P_j-P_i\ge\#(I\cap(i,j])$, every eligible term for row $a_j$
is at least $\lambda(a_0,1)+2j-P_j$. Equality holds at zero
and at all positive saving positions by the corresponding term.
Between these positions $C(2x)\le C(x)+2$ forces equality as well.
By (4) this gives exactly the desired profile on $b(3^k+B)$.

[The verifier](../../experiments/EXP-0024-atlas3-discovery/doubling.py)
recomputes (12) both recursively and on the grid of products of
consumed bases. It checks every distance again by a fixed matrix
power. The [full list](../../experiments/EXP-0024-atlas3-discovery/supports.csv)
reads bits in chronological order. Each state list begins at 1.
The checks cover 32/32 supports at five steps with $w=26380$,
256/256 at eight steps and 508/512 at nine steps with $b=1$.
At ten steps they cover **1024/1024**. Here are the four
ten-step rows with $b=5$ and no final saving. The same blocks
also cover the variants with a final saving.

| Support | $w$ | States in time order |
|---|---:|---|
| 1,4,8 | 20471 | 1, 2, 80, 256 |
| 1,3,4,8 | 19717 | 1, 10, 8, 16, 256 |
| 1,4,9 | 31 | 1, 10, 16, 2560 |
| 1,4,8,9 | 1786 | 1, 10, 16, 1280, 2560 |

The state order in this table indexes the desired savings.
The phases **in the proof of (6)** are always run in increasing
numerical order of the states. Missing certificates alone could
never prove an exclusion. The next section gives a separate proof.

## 3. Four impossibilities for a fixed monic offset

Use $b=1$, $h=9$. For $B=0$ all savings are zero. Otherwise strip
its ternary zeros by the padding identity. Define for $0\le i<9$

$$
 x_i(t)=2^iB\bmod 3^t,\qquad
 g_i(t)=s(x_i(t))-s(2x_i(t)).
$$

The cumulative saving in (13) has the exact form

$$
 P_j=s(B)-R_{2^j}(2^j B)
    =\max_{0\le t_{j-1}\le\cdots\le t_0}
       \sum_{i=0}^{j-1} g_i(t_i). \tag{15}
$$

Indeed $t_i$ counts the ternary places already read when taking
the binary place reducing $i+1$ remaining binary places to $i$.
The quotient after $t$ ternary places and $j-i$ binary places
is $\lfloor 2^i B/3^t\rfloor$, regardless of their order.
At a switch the low $t$ ternary digits at level $i+1$ together
with that binary digit have weight $s(2x_i(t))$, since the binary
digit is its possible carry past $3^t$. Replacing these by the
low digits at level $i$ saves the displayed difference in the
comparison of the pure level-$i$ cost with the mixed cost.
Telescoping gives (15). Equivalently, writing
$Y_i(t)=s(x_i(t))$, each ternary run costs a difference of two
$Y_i$ values and each binary digit costs $s(2x_i(t))-Y_{i+1}(t)$.

Suppose $i>0$ is in the support. The first cut in any maximizing
path for $P_i$ has $g_{i-1}(t_{i-1})>0$, since the remaining terms
give at most $P_{i-1}$. Thus until and **including** the first
depth $t$ with $g_{i-1}(t)>0$, every optimal first cut is at
least $t$. If $P_j=P_i$ for $j>i$, prepend $j-i$ binary cuts
all at depth $t$ to such a path. Equation (15) forces

$$
 \sum_{r=i}^{j-1}g_r(t)\le0. \tag{16}
$$

For $i=0$ this test holds forever when $P_j=0$.

**Finite start.** At depth zero keep the residue 0 with live
indices $\{0\}\cup I$. Extend each residue by one ternary
digit, excluding multiples of 3 at depth one. At each new depth
discard an extension if it violates (16) for any live index up to
but excluding the next positive saving, or through 9 if none.
Then retire a positive index $i$ if $g_{i-1}(t)>0$.
This only discards impossible prefixes. The
[short enumeration](../../experiments/EXP-0024-atlas3-discovery/exclude.py)
and [all survivors](../../experiments/EXP-0024-atlas3-discovery/exclusion.txt)
give the following table. In all survivors index 3 is still live.

| $I$ | residues mod $729$ | $-8B\bmod729$ |
|---|---|---|
| 3,7 or 2,3,7 | 91,182 | 1,2 |
| 3,8 or 3,7,8 | 91,727 | 1,16 |

**Infinite continuation.** Suppose $M=3^t$, $t\ge6$,
$8B\equiv-q\pmod M$, and 3 is live. For $q=1,2$ the next
residue of $8B$ is $aM-q$ with $a=1,2,3$. For $a=1,2$ the
next gains are

| $q$ | $a$ | $(g_3,g_4,g_5)$ |
|---:|---:|---|
| 1 | 1 | $(0,0,1)$ |
| 1 | 2 | $(1,-1,2)$ |
| 2 | 1 | $(-1,2,-1)$ |
| 2 | 2 | $(0,1,0)$ |

To verify the table, at the $r$-th doubling ($r=0,1,2$) use
$z=cM-2^r q$ where $c\in\{1,2,3\}$ represents $2^r a$ modulo 3.
Then $s(z)=s(c-1)+2t-s(2^r q-1)$ and the same expression with
$c,q$ doubled gives $s(2z)$. Each row violates (16) for a
$j\in\{4,5,6\}$. Thus $a=3$. In this case $2x_2(t+1)$ is
$3M-1$ for $q=1$ and $6M-2$ for $q=2$ by parity.
Both have weight $2(t+1)$, so $g_2(t+1)\le0$ and 3 stays live.

For $q=16$ the surviving supports have $P_2=0$ and
$B\equiv-2\pmod M$. Write the next residue of $B$ as $aM-2$.
The same complement calculation gives $(g_0,g_1)=(-1,2)$
or $(0,1)$ for $a=1,2$, contradicting (16) at index zero.
At $a=3$ we have $8B\equiv-16\pmod{3M}$ and $g_2=-1$,
so again 3 stays live.

Inductively $8B+q$ is divisible by arbitrarily high powers of 3,
impossible for this positive fixed integer. This rules out the
four supports for **all** choices of their positive magnitudes.
Together with the finite certificates it proves Theorems D and M. ∎
