# Prescribing costs of many multiples

**Status `PROVEN` relative to (1) of [TRANSFER.md](TRANSFER.md).**
These arguments use no assumption on $C(2^j)$ and no finite data.

## Theorems

Let $S$ be a finite set of positive integers prime to 3, with $1\in S$.
A profile $f$ means the **signed difference** $C(mn)-C(n)=f(m)$ on
$S$, with $f(1)=0$.

1. **Separated profiles.** There is an integer $B_S\ge1$ such that
   **every** integer profile satisfying
   $f(m)\le f(d)-B_S$ whenever $d\mid m$ and $d<m$ in $S$ occurs
   infinitely often. There are no restrictions between incomparable
   elements. In particular for every fixed $q>1$, $3\nmid q$, and
   length $h$, arbitrary sufficiently large **exact** successive
   decreases can be prescribed along $n,qn,\ldots,q^h n$.
2. **Antichains.** If the elements of $S$ above 1 are pairwise
   incomparable under divisibility, **every** choice $f(m)\le C_*(m)$
   occurs simultaneously. These are precisely the possible profiles
   when $n$ and the listed multiples are stable. In particular this holds on any finite set of
   distinct primes other than 3, including 2.
3. In both results we can take $n=2(3^k+B)$ for a fixed positive
   integer $B$ and all $k\ge k_0$, with **all** $mn$ stable. The
   stronger level and progression assertions in [LEVELS.md](LEVELS.md)
   also hold.

A fixed multiplier $q=3^r q_0$ with $q_0>1$ prime to 3 has the
same conclusion about large decreases, by subtracting $3r$ per
step from the desired signed differences for $q$ when planning for
$q_0$. Multipliers which are pure powers of 3 have constant positive
increments on our stable witnesses. The separate Atlas I theorem
addresses unstable witnesses for that case.

## The interpolation lemma

Use the matrices of [TRANSFER.md](TRANSFER.md). The following abstract
argument is the main step. All words are read from low to high.
Write $P$ for any fixed initial matrix product, possibly empty.
Choose $G=M_w$ with diagonal $g_1=0$ and $g_a>g_d$ whenever
$d\mid a$ properly. Lemma 2 permits $g_a=2a$ for $a>1$.
For $d\mid v$ define

$$
 E_G(v,d)=\min_{\pi:v\to d}\sum_{a\to b\ {\rm in}\ \pi}
                  (G(a,b)-g_d),
$$

where the minimum is over strictly descending chains, empty for $v=d$.
Set

$$
 \lambda(a,d)=\min_{d\mid v\mid a}
    \{P(a,v)-P(d,d)+E_G(v,d)\}. \tag{5}
$$

In particular $\lambda(d,d)=0$. This is a fixed finite collection
of integers, independent of any requested profile.

Let $U\subset D$ consist of even indices. For **arbitrary** integers
$z_u$, $u\in U$, a product $M$ of block matrices exists with

$$
 M(a,1)=\min\left(\{\lambda(a,1)\}\cup
     \{\lambda(a,u)+z_u:\ u\in U,\ u\mid a\}\right)
       \quad(a\in D). \tag{6}
$$

Moreover $M$ can end with an arbitrarily long string of copies of $G$
and a minimizing path can already be at 1 before this string.
Only finitely many matrices are used for fixed $D,P,G,U$.

**Weaker diagonal requirement.** It suffices to have strict increase
$g_a>g_d$ on proper multiples of **each $d$ in $U\cup\{1\}$ only**.
Use (5) and (8) only for these columns. For a state $b$ properly
above a required column $d$, every path in $PG^L$ ending at $b$
has cost at least $L(g_d+1)-O(1)$. Indeed all its $G$ loops are on
multiples of $b$, and there are at most $r-1$ strict moves.
This lower bound replaces (8) for those other endpoints in both
comparisons below. All constants are uniform on the finite state set.

### Proof

Order $U$ increasingly. For each $u$ choose $H_u=M_{w(u)}$ with
diagonal $h_u(u)=-1$, $h_u(1)=0$ and $h_u(a)>0$ elsewhere,
strictly increasing with $a$ outside $\{1,u\}$ (Lemma 2).
Use the word

$$
 P G^L \prod_{u\in U}^{\rm increasing} H_u^{N_u}\ G^J . \tag{7}
$$

Here $L$ will be large, $N_u$ will be chosen successively and $J$
can be any sufficiently large integer. A path is a nonincreasing
sequence of divisor states, paying one matrix entry per letter.
A match in phase $u$ means that the path visits state $u$ at any
vertex of that phase, including either boundary. It can match at most
one phase, since the phase labels increase.

**Initial segment.** Put $r=|D|$. For $L\ge r$ and each required $d$,

$$
 (PG^L)(a,d)=P(d,d)+L g_d+\lambda(a,d). \tag{8}
$$

After subtracting $g_d$ per copy of $G$, every loop above $d$ has
positive cost and the loop at $d$ costs zero. An optimal strictly
descending chain can be padded at $d$. This proves (8).

**Paths without a match.** Their least cost is $\lambda(a,1)$ for
large $L$. This is attained by reaching 1 in (8) and staying there.
If the state after (8) exceeds 1 its initial cost tends to infinity
with $L$. The rest has nonnegative loops and at most $r-1$ strict
moves with costs bounded below independently of **all** lengths.

**Cost at and after a match.** Start phase $u$ at $u$.
Subtract $-1$ per step of $H_u$, i.e. add one to each of its entries.
Every loop now costs at least zero, with the loop at $u$ free.
In the following phase $Q$ (the next $H$ or the final $G$), all
reachable states divide $u$, so the loop at 1 is free and every
other reachable loop costs at least one. For lengths at least $r$
in both phases the minimum cost to end the second phase at 1 is

$$
 -N_u+\rho_u,\qquad
 \rho_u=\min_{d\mid u}\left\{
   \min_{\pi:u\to d}\sum_{\pi}(H_u(a,b)+1)
   +\min_{\pi:d\to1}\sum_{\pi}Q(a,b)\right\}. \tag{9}
$$

Both inner minima use strict chains. Pad at $u$ in the first
phase and 1 in the second. Ending the second phase above 1
would cost at least its length minus a fixed constant after
normalization, even after continuing through all remaining phases.
Indeed all later reachable loops are nonnegative and there are at
most $r-1$ strict moves in total. Thus (9) is the cost through
the very end when all lengths are sufficiently large. All constants
in this paragraph depend only on the finite matrices.

**Before a match.** A path matching $u$ must have state a multiple
of $u$ throughout the preceding phases following (8). If the state
at the end of (8) is $u$, it stays there until phase $u$. Its minimum
total cost is therefore

$$
 \lambda(a,u)+P(u,u)+L g_u+
   \sum_{v\in U,\ v<u}N_v h_v(u)-N_u+\rho_u . \tag{10}
$$

Starting those preceding phases at any larger multiple $b$ costs
at least an additional $L-O(1)$ by the preceding loop bound. Subtract $h_v(u)$ per
letter in each preceding phase $v$. All loops on multiples of
$u$ then have nonnegative cost. Add one per letter in phase $u$.
All loops there have nonnegative cost as well. After the match
only divisors of $u$ are reachable and subsequent loops are again
nonnegative. With fewer than $r$ strict moves, the total possible
advantage in these normalized costs is bounded by a fixed constant.
The initial extra cost exceeds this bound for large $L$, uniformly
in every $N_v$ and $J$. This proves optimality of (10) among the
paths with this match.

**Setting the lengths.** In increasing order take

$$
 N_u=P(u,u)+L g_u+\sum_{v\in U,\ v<u} N_v h_v(u)+\rho_u-z_u .
$$

These integers all tend to positive infinity with $L$, since
$g_u>0$ and earlier diagonal contributions here are positive.
Thus one sufficiently large $L$ works for all rows, phases and
length requirements. Formula (10) becomes $\lambda(a,u)+z_u$.
Taking the minimum over the possible match and no match proves
(6). For the claim about a long final string, use one sufficiently
long final $G$ phase, then append as many further copies as desired.
The value in (6) is unchanged and the paths already ending at 1
extend at zero cost. ∎

## Proof of the theorems

Use the divisor closure $D$ of $\{2m:m\in S\}$ and take
$U=\{2m:m\in S\}$. This doubling of the indices permits exact
integer control even when all requested multipliers are odd.
We prescribe $z_{2m}=Z+f(m)$, where $Z$ is sufficiently negative
that $\lambda(2m,1)\ge Z+f(m)$ for all $m$. In view of (6), the
diagonal term gives the intended minimum whenever

$$
 f(m)-f(d)\le\lambda(2m,2d)
       \qquad(d\mid m,\ d<m,\ d,m\in S). \tag{11}
$$

By (4), $C(2mN)-C(N)=Z+f(m)$ and $C(2N)-C(N)=Z$.
Use $n=2N$. For the first theorem take empty $P$ and, for example,
$B_S=1+\max_{a,d\in D,\ d\mid a}|\lambda(a,d)|$. This threshold
is sufficient and may be far from optimal.

For the antichain theorem only $\lambda(2m,2)$ matters. We show
how to make it exactly $C_*(m)$. Choose $3^b>\max D$ and
$w=(3^b+1)/2$. Take $P=M_w^R$ for a large fixed $R$. For even
$a=2c$ the diagonal before normalization is $2s(c)$.
For every transition $a\to d$ between even states at least two
units of subtraction cost are required. Indeed a single unit
would give $aw3^\ell=v3^t$ with $v\mid a/d$, impossible on
removing powers of 3 since $aw>a/d$ and $3\nmid aw$.
Thus $M_w(a,d)-t_2(w)\ge C_*(a/d)$. At $d=2$ equality is attained
by (2). All higher even loops cost strictly more than $t_2(w)$,
since $s(c)>1$ for $c>1$ prime to 3. It follows that
$P(2m,2)-P(2,2)=C_*(m)$ and
$P(2m,v)-P(2,2)$ tends to infinity for every even $v>2$
dividing $2m$. In (5) take $R$ large enough to leave only the
minimum at $v=2$ for all such rows. This proves (11) for the
claimed range.

Conversely, for stable $n$ and stable $mn$,
$C(mn)-C(n)=C_*(mn)-C_*(n)\le C_*(m)$.
The necessity statement uses simultaneous stability of the listed
multiples. For a stable source alone this calculation only bounds
$C_*(mn)-C(n)$. ∎
