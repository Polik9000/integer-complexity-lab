# Complexity levels, iterates and prime factors

**Status `PROVEN` relative to [PROFILES.md](PROFILES.md).**
Here $C^r$ means $r$-fold functional composition.

## Progressions on every sufficiently high level

Fix any one profile constructed by (6), including either theorem in
[PROFILES.md](PROFILES.md). For each $l\ge1$ and $t\ge1$, for **every
sufficiently large integer** $c$, the set

$$
 \{ n:C(n)=c,\ C(mn)=c+f(m)\ (m\in S),\
       \text{all listed multiples including }n\text{ stable}\}
$$

contains a proper $t$-dimensional arithmetic progression of side length
$l$. This means all $l^t$ distinct values
$n_0+\sum_{j=1}^t i_j d_j$ with $0\le i_j<l$ and positive integer steps.
The steps can be fixed independently of $c$ after fixing the profile,
$l$ and $t$. The assertion also applies to the direct construction on
powers of two, where the base multiplier is 1 instead of 2.

*Proof.* First we verify a useful consequence of the final $G^J$ in
(7). Any **finite menu** of extra words may be appended without changing
the profile, taking $J$ sufficiently large. Indeed fix a sufficiently
long original ending. Minimizers already at state 1 extend at zero
normalized cost. Insert an additional $R$ copies of $G$ just before
the menu. An alternative still above state 1 after the $R$ copies
paid at least $R-O(1)$ there, since all its loops cost at least one
and it has boundedly many strict moves. The menu can improve the
cost by at most a fixed constant. An alternative already at 1 cannot
improve the old minimum, by the last assertion of (6). This proves
the consequence, including for a one-row menu of inputs.

Choose $3^b>l$. Give the $j$-th extra block the value
$w_i=i(3^b-1)$ for $1\le i\le l$. Each choice has weight $2b$,
by writing it as $(i-1)3^b+(3^b-i)$. Also append one, two or three
extra blocks of value 1 for the three possible residues. Use the same
positions within each family, large enough for every word on the menu
by Lemma 1. Then $s(B)$ is independent of the $t$ indices for each
residue. The value of $C(n)$ is $3k+s(B)$ plus a fixed matrix entry
(the row for the base multiplier). The three residues and all large
$k$ cover every sufficiently large $c$. The $t$ independent block
choices change $n$ linearly with steps equal to the base multiplier
times $3^{e_j}(3^b-1)$, where $e_j$ are the chosen positions. They
are distinct by disjoint ternary supports. The thresholds involve
only finitely many offsets. ∎

In particular equal-cost levels contain arbitrarily long arithmetic
progressions once the cost is high enough. One can also prescribe
equality of the costs of any given finite set of pairwise
divisibility-incomparable multipliers and the source. This does not
assert an interval of consecutive integers or an infinite progression
at a fixed cost.

## Any finite profile reappears after a second application

Let $S$ be as above, $r\ge2$ fixed. For arbitrary signed integers
$y_m$ with $y_1=0$ there are infinitely many **stable** $n$ with

$$
 C^r(mn)-C^r(n)=y_m\quad(m\in S).
$$

All $mn$ can be stable, and the first-step prices can be made
strictly decreasing along divisibility in $S$. No inequality between
the $y_m$ is necessary, even for chains.

*Proof.* We prove the stronger statement that the common reference
$C^r(n)$ may be any sufficiently large integer. For $r=2$, choose
positive $b_m$ with $s(b_m)=A+y_m$ for a large fixed $A$.
Multiplication by any power of 3 preserves this weight. Starting
with maximal elements of $S$ and working downwards, place the
$b_m$ so that $b_d-b_m\ge B_S$ whenever $d\mid m$ properly.
This is possible since every positive ternary weight has unbounded
representatives. For large $j$ the desired first-step prices are
$x_m=3^j+b_m$, and (1) gives $C(x_m)=3j+A+y_m$.
The differences $x_m-x_1=b_m-b_1$ are **fixed**, so the preceding
level result for separated profiles applies at $c=x_1$ for every
large $j$. Three consecutive choices of $A$ cover all large
reference prices. This proves the assertion for $r=2$.

For the induction step choose fixed positive $b_m$ of weights
$A+y_m$ and request the differences $b_m-b_1$ at iterate $r-1$,
with reference $3^j+b_1$. The hypothesis gives all these large
reference prices. Apply (1) again and use the same three residues.
The first-step inequalities are inherited. ∎

This concerns fixed iterates at large inputs. The eventual fixed point
of repeated complexity on $n\ge5$ is still 5. The record times in
[Atlas II T0005](../atlas2/T0005-iterated/README.md) concern another
statistic.

## Coexistence with many distinct primes

Every realization by the matrix construction, at fixed profile, can
also require the source to have arbitrarily many distinct prime
factors. This assertion is about infinitely many sources, independently
of the assertion for **every** large level.

Indeed fix a positive offset $B$. Suppose a finite list of primes
divides $3^k+B$ at one sufficiently large exponent $k$. They are
different from 3 after omitting 3. Keep the congruence of the exponent
modulo the product of their Euler totients. To see that a new prime
can be added, first choose a member $x=3^k+B$ of that progression.
Include all its prime divisors except 3 in the list. Refine the
exponent progression through this $k$ so that $3^{k'}\equiv3^k$
modulo $p^{v_p(x)+1}$ for every such prime, using Euler's theorem.
The valuation at 3 is fixed at $v_3(B)$ when $k>v_3(B)$.
All old valuations are now fixed, while $3^{k'}+B$ is unbounded.
A new prime must occur. Iterate finitely many times, retaining an
infinite exponent progression. Multiplying by the fixed base
multiplier retains all these divisors. ∎
