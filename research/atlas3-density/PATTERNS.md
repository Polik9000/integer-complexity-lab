# Many realizations of a prescribed drop pattern

**Transfer theorem (PROVEN, hand proof for review).** Fix $a\ge2$,
$3\nmid a$. As in Atlas II let $L_j(a)=C(3^j a)-3j$,
$\Delta(a)=C(a)-C_*(a)$ and

$$ \gamma(a)=\min_{u\mid a,\ 1<u<a}
 \big(C_*(u)+C_*(a/u)-C_*(a)\big), $$

with empty minimum $+\infty$. Suppose

$$ \gamma(a)\ge\Delta(a),\qquad s_3(a)\ge 1+\Delta(a). \tag{27} $$

Use $H_P=3^L+\sum_{p\in P}3^p$ as in [COUNT](COUNT.md), with
$W=\lfloor L/4\rfloor$. For a fraction $1-o(1)$ of admissible masks,

$$ L_j(aH_P)=3L+r+L_j(a). \tag{28} $$

There are two different quantifiers here.

* **Full sequence.** With $r=\lfloor cL^{1/3}\rfloor$ and
  $g=\lceil(\ln L)^2\rceil$, (28) holds simultaneously for **all** $j\ge0$.
* **Finite prefix.** For any fixed integer $J_0\ge0$, with
  $r=\lfloor c\sqrt L\rfloor$ and $g=\lceil10\ln L\rceil$, (28) holds
  simultaneously for $0\le j\le J_0$.

In each case $c>0$ is fixed sufficiently small after fixing $a$ and, for the
second assertion, $J_0$. The sets of masks in the two assertions are different.
No claim of a uniform threshold in the seed or the prefix length is made.

**Corollary (PROVEN relative to the project manuscript cited in §5).**
For *each* fixed nonnegative integer sequence $(d_j)_{j\ge1}$ of finite support
there is $\lambda_d>0$ such that, for all sufficiently large $X$,

$$ \#\{n\le X:3\nmid n,\ \forall j\ge1,\
 C(3^{j-1}n)+3-C(3^jn)=d_j\}
 \ge \exp\big(\lambda_d(\ln X)^{1/3}\ln\ln X\big). \tag{29} $$

For a fixed prefix, with no condition beyond it, replace $(\ln X)^{1/3}$
by $\sqrt{\ln X}$ with a possibly different constant. For example, for
each fixed $h\ge1$ this gives the square-root scale for first drop exactly
at step $h$, and the cube-root scale if one also requires a drop by exactly
one and no later drop. These are counts inside the integers coprime to 3.
They give no fixed positive lower density.

## 1. The task and the cost budget

Horner's construction gives the upper bound in (28) for all $j$.
For the reverse inequality separate two tasks.

1. For all shifts under consideration rule out an optimal cost strictly below
   $3(L+j)+r+C_*(a)$.
2. At the finitely many relevant $j<K(a)$ rule out an optimal cost strictly
   below $3(L+j)+r+L_j(a)$.

For the full sequence we perform task 1 at all $j$ and task 2 at all
$j<K(a)$. For the prefix both tasks are restricted to $j\le J_0$.
Finiteness of $K(a)$ follows from monotonicity and the elementary lower
bound in COUNT §1.

Suppose a violation at $M=3^jaH_P$. Delete the large addends exactly as in
[ALL-SHIFTS §§2–3](ALL-SHIFTS.md), with $Z=a3^{L+j}$ and $Y=3^{L-W-3}$.
The same estimates apply to any fixed $a$, since the total defect is at most
$r+O_a(1)$. Write $b$ for the remaining expression cost,
$B$ for its value, $m$ for the number of large sums and $T_x=\sum_v C(x_v)$
for the cost of the deleted addends. Thus $b+T_x=C(M)$.
We first deal with the one case where the original proofs used the specific
arithmetic of 107.

## 2. A separated digit argument for the exact leading product

Suppose $B=Z$. Then $b\ge3(L+j)+C_*(a)$ and

$$ T_x\le r+\Delta(a)-1. \tag{29a} $$

Each singleton coefficient $B/A_v$ in the antichain expansion is an
integer divisor of $B$. Write it as $u_v3^{q_v}$, where $u_v\mid a$,
$q_v\ge0$. After dividing by $3^j$ and using all singletons we get

$$ 0\le a\sum_{p\in P}3^p-\sum_v u_v x_v 3^{q_v-j}<1/8 . \tag{29b} $$

The upper error follows from the estimate on higher-degree terms before
(12). Split each $x_v$ into $s_3(x_v)$ powers of three including repetitions.
This gives at most $T_x$ terms $u3^z$ since $s_3(x)\le C(x)$, with
$1\le u\le a$ and integer $z$ of either sign.

For every $p\in P$ at least one exponent must lie in $[p-g/3,p]$.
Indeed all terms below this window total at most
$a(r+\Delta(a))3^{p-g/3}<3^p/4$ for large $L$, in both parameter ranges.
Terms above it are multiples of $3^{p+1}$. On the left of (29b) the
target has residue between $3^p$ and $(2+1/4)3^p$ modulo $3^{p+1}$,
since $3\nmid a$ and the earlier positions contribute at most
$a3^p/(3^g-1)$. The error $<1/8$ cannot make these compatible.
This comparison works for $p=0$ too, even with fractional summands.
Disjointness gives $T_x\ge r$. This alone excludes task 1 violations when
$B=Z$, without (27).

## 3. Recovering a nonstable column

Now suppose the violation is in task 2. Here $j$ is bounded independently
of $L$. Since $Y^2>M$, all large sums are along one path. There are no
higher-degree terms in (29b). Before division by $3^j$ we have the exact
integer identity

$$ a\sum_{p\in P}3^{j+p}=\sum_v x_v u_v3^{q_v}. \tag{29c} $$

Each coefficient is the value of a subproduct of the remaining forest,
so its cost and the cost of the complementary factors are charged disjointly
to $b$. An empty complement represents the numerical factor 1 at zero
cost in this accounting, consistent with $C_*(1)=0$.

* If any $1<u_v<a$, the corresponding split gives
  $b\ge3(L+j)+C_*(a)+\gamma(a)\ge3(L+j)+L_j(a)$.
  With $T_x\ge r$ this contradicts the violation.
* If $u_v=a$ with $q_v\le j$, the complementary product is $3^{L+j-q_v}$.
  Therefore $b\ge C(3^{q_v}a)+3(L+j-q_v)\ge 3(L+j)+L_j(a)$,
  again impossible.

It remains to exclude coefficients with $u_v=1$ or with $u_v=a$ and
$q_v>j$. Use the individual terms of §2 before division by $3^j$.
There are at most $\Delta(a)$ of them below exponent $j+2g/3$ by
(29a), since the $r-1$ positive mask positions require disjoint terms
at or above this exponent. Fix $w$ with $3^w>4a(\Delta(a)+1)$.
Choose an integer $J$ between $j+g/4$ and $j+g/2$ with no term in
$[J-w,J)$. This is possible since at most a fixed number of intervals
of length $w$ are forbidden. The sum below $J$ is less than $3^J$.
By (29c) it equals $a3^j$ modulo $3^J$, hence equals it exactly.
A term of coefficient $a$ there would already exceed $a3^j$.
The sum thus consists of powers of 3 and requires at least $s_3(a)$
terms by carrying. This contradicts (27). Both tasks now exclude $B=Z$.

## 4. Counting the nonexact cases

Here are the changes in the estimates so that the range of the transfer
does not rely on treating a varying input as an absolute constant.

**Task 1 with all shifts.** Use [GROUPS §§1–4](GROUPS.md) for the fixed
$a$. In the proof of (22) the denominator if $L+j-k_0<0$ divides $a$,
and the run of twos below $a3^{L+j}$ is unchanged. The bound
$3^{-(L-W)+O_a(r+\ln r)}$ for the relative error, and the bound on
the higher-degree terms in (23), are uniform in $j$. Neither the list
of laminar products nor scale recovery uses primality. Thus (26) applies
with constants depending on $a$. The same summation proves the desired
$o(1)$ fraction in the cube-root range.

**Either task at a fixed shift.** Use [ENDPOINT](ENDPOINT.md) with
$M=3^j a H_P$ and $Z=a3^{L+j}$. The single path gives (2) with the
upper bound on $q_i$ changed to $W+C_{a,j}$, since each coefficient
is at most $M/Y$. Write $d=r-m$, $h=T_x-m$. Now (3) becomes
$D+h\le d+O_a(1)$, where $D=b-3\log_3 B$. The nonexact argument
still gives $d\ge\ln L$ as above. Store $T-(L+j)=O_a(t+1)$ for the
total power in COUNT §3. Estimate (17) allows the same constant change
in $u=d+O_a(1)-h$. All its upper bounds use $r\le\sqrt L$.

For clarity, the congruence in [REFINEMENT §4](REFINEMENT.md) is now

$$ \sum_{p\in P}3^{p+j}
   =(B-Z)/a+\sum_i(x_i u_i/a)3^{q_i}. $$

The modulus can be taken as $3^{W+C_{a,j}+b_0+1}$ with $C_{a,j}\ge j$,
where $b_0=O(1+\ln\ln r)$ is the window length of ENDPOINT §3.
Use alignment $u_i\equiv a\bmod3^{b_0}$. Division is legal since $3\nmid a$.
Between successive aligned multipliers the 3-free ratio is still
$1\bmod3^{b_0}$ and greater than 1. The left side still consists of $r$
separated units. Its first nonzero digit need not be at 0. The ordered
ranks are now $1+\#\{p\in P:p+j<q_i\}$, so the same count in (18)
applies. With $Q_m=\binom{W+C_{a,j}+m}{m}$ the fraction at fixed $d$ is
at most

$$ (2r^2/W)^d\exp(O_{a,j}(d+\ln L+gr^2/W)). $$

For the square-root range $gr^2/W=O(\ln L)$, and for the cube-root
range it is $o(1)$. Since $d\ge\ln L$, the sum tends to zero for
sufficiently small $c$. Take the minimum permitted constant over the
finitely many fixed shifts. The all-shifts count already included every
possible $j$ for task 1 in the full-sequence case. This proves (28).
$\square$

## 5. Obtaining the seeds for (29)

This step uses [the manuscript of PR #30, revision 3276432](https://github.com/Polik9000/integer-complexity-lab/blob/32764320a3d6c7f7e135da40c3287abe8b28c435/papers/integer-complexity-drop-patterns/manuscript/main.tex).
We need the construction in its proof, since existence of a realization
alone does not assert (27).

For the zero sequence use $a=2$, stable by the strict integer bound
$3\log_3(2\cdot3^j)>3j+1$ and the matching expression. Otherwise put
$D_0'=\sum_j d_j$. In the manuscript's notation fix the nonempty list
and use [the weight plan and digit induction](https://github.com/Polik9000/integer-complexity-lab/blob/32764320a3d6c7f7e135da40c3287abe8b28c435/papers/integer-complexity-drop-patterns/manuscript/main.tex#L854-L911).
The final weight is $s_3(a_R)=W_R=2^R m+O(1)$. Choose the planning
parameter $m$ sufficiently large that $W_R>D_0'$, in addition to the
requirements in that proof. Fix this $m$ and the remainders.

In [the choice of the large exponents](https://github.com/Polik9000/integer-complexity-lab/blob/32764320a3d6c7f7e135da40c3287abe8b28c435/papers/integer-complexity-drop-patterns/manuscript/main.tex#L973-L1011)
strengthen the initial margin to $\gamma(a_0)>D_0'+\sum_{i=1}^R S_i$.
The [excess transfer lemma](https://github.com/Polik9000/integer-complexity-lab/blob/32764320a3d6c7f7e135da40c3287abe8b28c435/papers/integer-complexity-drop-patterns/manuscript/main.tex#L541-L579)
allows this for that fixed offset, and at stage $i$ transfers it to
$\gamma(a_i)>D_0'+\sum_{\lambda>i}S_\lambda$ by taking $k_i$ sufficiently
large. Its hypotheses $0<b_i<a_{i-1}$, $3\nmid b_i$ hold at that stage.
All additional conditions are eventual lower thresholds on the current
exponent. The digit weights and the insertion identity are unchanged.
Consequently $a=a_R$ realizes the prescribed pattern, $3\nmid a$,
$\Delta(a)=D_0'$ and (27) holds.

Fix this one seed before letting $X$ grow. Take
$L=\lfloor\log_3(X/(2a))\rfloor$. All $aH_P$ are distinct, coprime to
3 and at most $X$. Taking successive differences in (28) preserves the
specified drops. The logarithm of the number of masks is asymptotic to
$(2c/3)L^{1/3}\ln L$ or $(c/2)\sqrt L\ln L$, respectively.
This proves (29) and its prefix version by extending a prefix by zeros
only for the choice of seed. $\square$

The implication from (27) to (28) is independent of the manuscript.
The existence of a suitable seed for every pattern uses its realization
argument. Its Lean implementation does not formalize this transfer.
