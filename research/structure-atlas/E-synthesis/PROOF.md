# Prescribing the drops of integer complexity under tripling

**Proof for review · PROVEN in the sense of a written analytic argument.** This is a self-contained mathematical text. No finite computation, primality hypothesis, classification of small defects or theorem on polynomial coverings is required. Attribution and comparison with prior results are in [PRIORITY](PRIORITY.md). Statements about restricted addition below are confined to the preparatory lemmas unless explicitly indicated.

## 1. Statement and normalization

A formula is a finite binary tree with leaves 1 and internal nodes $+$ or $\times$. Its cost counts leaves, including repetitions. For a positive integer $n$, let $C(n)$ be the minimum cost of a formula of value $n$. Define

$$
L_j(n)=C(3^j n)-3j\quad(j\ge0),\qquad d_j(n)=L_{j-1}(n)-L_j(n)\quad(j\ge1).
$$

**Theorem E.** A sequence $(d_j)_{j\ge1}$ occurs as $(d_j(n))_{j\ge1}$ precisely when it consists of nonnegative integers and has finite support. In fact for each such sequence there are positive integers $a,b,k_0$, with $3\nmid b$, such that

$$
\forall k\ge k_0\quad \forall j\ge1\qquad
C(3^{j-1}n)+3-C(3^j n)=d_j,\qquad n=a3^k+b .
$$

In particular each sequence occurs at infinitely many distinct inputs coprime to three. Only differences are prescribed. The initial complexity is free.

We first prove a uniform stabilization bound, then an exact recurrence for the offset from $3k$ at $a3^k+b$. A large penalty for factoring the coefficient leaves just two competitive kinds of path through this recurrence. Their costs will give the insertion rule (4). Sections 7 and 8 construct the inputs that make this rule produce the requested drops.

For the preparatory results write $P=C$, or let $P=I$ be the cost when every sum must have an operand of value 1. Use one choice throughout each argument. An operation is **tight** if optimal children and this operation attain the minimum. Every subtree of an optimum is optimal by substitution, also under the restriction on sums. Products by 1 can be deleted at a strict saving.

For either cost, $n\le3^{P(n)/3}$. Indeed $P(1),P(2),P(3)$ are $1,2,3$ by inspection. Induct on the tree. Products multiply the bounds. At a sum $x+y$ with $2\le x\le y$ use $x+y\le xy$. At $1+y$ with $y\ge3$ use $1+1/y\le4/3<3^{1/3}$. Thus $P(3^r)=3r$ for $r\ge1$ by the matching product.

Now $L^P_j(n)=P(3^j n)-3j$ is a nonincreasing integer sequence by tripling and is bounded below by $3\log_3 n$. Denote its attained minimum by $P_*(n)$ and the first minimizing index by $K_P(n)$. Call $n$ stable when $K_P(n)=0$. Omitting an initial segment and multiplying two minimizing formulas respectively give

$$
P_*(3^r n)=P_*(n)+3r,\qquad P_*(xy)\le P_*(x)+P_*(y).
$$

In particular $P(1)=1$, $P_*(1)=0$, $K_P(1)=1$. For $C$ write $K=K_C$, $\Delta(n)=C(n)-C_*(n)$. Necessity in E follows, as do the exact identities

$$
\Delta(n)=\sum_{j\ge1}d_j(n),\qquad
K(n)=\max\big(\{0\}\cup\{j\ge1:d_j(n)>0\}\big).
$$

## 2. Defects, digits and a uniform first minimum

Write $\nu_3(x)$ for the exponent of 3 in a positive integer $x$, $s=s_3$ for ternary digit sum, $s(0)=0$, $\delta_P(x)=P(x)-3\log_3 x$, $\delta_{P,*}(x)=P_*(x)-3\log_3 x$ and $e=2-3\log_3 2>0$. Carrying three copies of $3^i$ into one $3^{i+1}$ reduces the number of copies by two. Thus $s(x+y)\le s(x)+s(y)$, $s(xy)\le s(x)s(y)$ and $s(3^i x)=s(x)$.

We have $s(x)\le P(x)$ with equality just at 1 and 2. For ternary length $l\ge4$, use $2l<3(l-1)$. For $l=3$, equality would require $x=9$ and $s(x)=6$. For $l=2$, check 3 and 4 and use $P(x)\ge5$ from 5 through 8.

**Digit lemma.** Except at positive powers of 3, $\delta_P(x)\ge e$. For every $x\ge1$,

$$
s(x)\le 2^{\delta_{P,*}(x)/e}\le 2^{\delta_P(x)/e}.
$$

First prove the ordinary estimate and the defect gap simultaneously by induction. The cases $1,2,3$ are immediate. At a tight product the ordinary defects add and weights are submultiplicative. At a tight sum $n=x+y\ge4$, $x\le y$,

$$
\delta_P(n)-\delta_P(y)=P(x)-3\log_3(1+x/y)\ge e.
$$

For $x=1$ the gain is at least $1-3\log_3(4/3)=2e$ and $s(n)\le2s(y)$. For $x\ge2$ use $P(x)\ge2$. The gain over $\delta_P(x)$ is then also at least $e$, exactly $e$ when $x=y=2$, and otherwise at least $3\log_3(xy/(x+y))\ge3\log_3(6/5)>e$. Adding the two induction bounds proves the estimate. Apply it at a minimizing multiple to get the stable version. Also any tight sum with $x\le y$ satisfies $xy\le3^{P(n)/3}$, hence $x\le2\cdot3^{\delta_P(n)/3}$.

**Uniformity lemma.** Given a real $D\ge0$, put

$$
M(D)=\lceil2^{D/e}\rceil,\quad T(D)=\lceil2\cdot3^{D/3}\rceil,\quad
B(D)=\lceil\log_3 T(D)\rceil,\quad
V(D)=\lfloor D/e\rfloor\big(B(D)+\lfloor M(D)/2\rfloor\big).
$$

If $\delta_P(n)\le D$, then $K_P(n)\le V(D)$.

Suppose $K=K_P(n)>0$, $m=3^K n$. The case $m=3$ has $n=1$, $D\ge1$, so assume $m>3$. We have $\delta_P(m)\le D$. In any expansion by tight product roots, an exposed factor of value 3 would give $P(m/3)\le P(m)-3$ by regrouping the other factors. This contradicts first attainment. Higher pure powers split tightly and are excluded too. Expand until no tight product remains. Each terminal factor $w$ has a tight sum, has defect at least $e$ and may still be divisible by 3. There are at most $\lfloor D/e\rfloor$ factors with multiplicity.

For $w=x+y$, $x\le y$, we have $x\le T(D)$ and $s(y)\le M(D)$ by the sum estimate, treating $w=2$ directly. If $v=\nu_3(w)>B(D)$, the last $v$ ternary digits of $y$ represent $3^v-x$. Complementing $x-1$ in a string of twos yields

$$
M(D)\ge 2v-s(x-1)\ge 2v-2B(D).
$$

Thus always $v\le B(D)+\lfloor M(D)/2\rfloor$. Sum over factors and use $K\le\nu_3(m)$. The case $K=0$ needs no estimate. This proves uniformity even for an infinite family if its defect bound is fixed.

## 3. All eventual optimal roots

Fix positive $a,b$ and put $N=a3^k+b$. Its defect is at most $D=P(a)+P(b)$ for ordinary addition or $D=P(a)+b$ for increments, by direct construction. All sufficiently large exponents below are taken **after** fixing these parameters.

**Separation lemma.** Eventually every tight sum has smaller operand $x\le b$. Every tight product $df=N$, $1<d\le f$, satisfies $d\mid b$ and $d\mid a3^k$. The product conclusion also holds, for fixed $H\ge0$, for every such split satisfying $P_*(d)+P_*(f)\le P_*(N)+H$.

Indeed $x\le T(D)$. If $x>b$ then $y=a3^k-(x-b)$ has weight at least $2k-s(x-b-1)$ for $3^k>T(D)$, impossible for $2k-2B(D)>M(D)$.

For either type of product $s(d)s(f)\le M'=M(D+H)$ by the digit lemma and the sum of the appropriate defects. Set $L=\lfloor\log_3 b\rfloor$. It suffices that

$$
k>2(M'+L)+\log_3(a+b).
$$

Indeed $k-M'-L>\tfrac12\log_3 N$. Expand the product of ternary representations into at most $M'$ unit powers of 3. Each initial unit can be followed through the carries to a final unit at most $M'$ places higher. The final positions are at most $L$ or at least $k$. Thus every initial position is at most $L$ or at least $k-M'$. Units on the low side cannot reach $k$, and those on the high side cannot end low. Consequently the sum of all initial low units equals $b$.

For each unit $3^r$ of $f$, the entire block $d3^r$ has exponent span at most $\log_3 d\le\tfrac12\log_3 N$. It cannot straddle the gap. Therefore $b$ is a sum of whole blocks and is divisible by $d$, as is $N-b$. This argument includes equal factors, carries, ties and the allowed stable excess.

**Theorem A (affine recurrence).** Set $F_P(a,0)=P_*(a)$. For $b>0$ define $F_P(a,b)$ as the minimum over the following labelled scores.

| Operation | Range | Score |
|---|---|---|
| Add $x$ | $1\le x\le b$, only $x=1$ for $I$ | $P(x)+F_P(a,b-x)$ |
| Multiply by $d$ | $d=3^r u\ge2$, $3\nmid u$, $d\mid b$, $u\mid a$ | $P(d)-3r+F_P(a/u,b/d)$ |

Then eventually $P(a3^k+b)=3k+F_P(a,b)$. For $b>0$ the minimizing labels give exactly all unordered optimal root operations. At $b=0$ only the price is asserted.

**Proof.** Induct on $b$ for all $a$. The base is stabilization. Separation includes every optimum. Conversely all listed splits are legal for large $k$, with the displayed operand smaller. The other product child is $(a/u)3^{k-r}+b/d$, giving the shift $-3r$. Both kinds of child have strictly smaller offset. Take the maximum of the finitely many child thresholds, adding $r$ to the product thresholds, and impose separation and $3^k>b$. This proves both the price and the tie statement. For an explicit recursive onset take at zero the bound $V(\delta_P(a))$. At a positive offset impose also $N\ge4$ and the three strict inequalities in the separation proof with $H=0$. Increasing $k$ preserves them.

**One onset for the whole trajectory.** For $b>0$ and $V=V(D)$ we have, simultaneously for every $j\ge0$ once $k$ is sufficiently large,

$$
L^P_j(N)-3k=F_P(a,3^j b),\qquad
P_*(N)-3k=\min_{0\le i\le V}F_P(a,3^i b).
$$

For fixed $j$, the first equality follows from A at exponent $k+j$. For each $j>V$, compare it with the fixed column $V$ at some $k$ large enough for those two columns. Uniformity gives $F_P(a,3^j b)=F_P(a,3^V b)$, an identity independent of $k$. Now take one maximum of thresholds for $0\le j\le V$ only (subtract $j$ from the onset for column $j$). Both sides are constant afterwards. This proves the asserted quantifier order without taking a maximum over infinitely many onsets.

## 4. Controlling all proper factors

A path in the recurrence follows the large child until offset zero, accumulating the indicated costs including the terminal stable base. For all $a,b$,

$$
P_*(a)\le F_P(a,b)\le P_*(a)+s(b). \tag{1}
$$

The lower bound follows inductively since $P(3^r u)-3r\ge P_*(u)$ and $P_*(a)\le P_*(u)+P_*(a/u)$. Among paths with only powers of 3 as multipliers the best price is exactly the upper bound. Each subtraction costs at least its digit weight and can lower the weight by at most that much, while pure divisions have zero offset cost. Subtract units until divisible by 3, divide, and repeat to achieve equality. Thus $F_P(1,b)=s(b)$, and for prime $p>3$, $b<p$, $F_P(p,b)=P_*(p)+s(b)$. In these two cases every available pure power ties and a sum ties just for $x=1,2$ with $x\le b\bmod 3$, subject to the grammar. Indeed equality needs $P(x)=s(x)$ and no carry.

Use ordinary $C$ henceforth and abbreviate $F=F_C$. Put

$$
\gamma(a)=\min_{d\mid a,\ 1<d<a}\big(C_*(d)+C_*(a/d)-C_*(a)\big),
$$

with empty minimum $+\infty$. This quantity is nonnegative. If the first multiplier other than a pure power is $3^v d$ with $1<d<a$, the whole path costs at least $C_*(a)+\gamma(a)$ by (1), regardless of subsequent operations.

**Transfer.** If $3\nmid b$, $0<b<a$, $H\ge0$ and $\gamma(a)>H+s(b)$, then

$$
\gamma(a3^k+b)>H\qquad\text{for all sufficiently large }k. \tag{2}
$$

Otherwise separation with excess $H$ forces a smaller factor $d>1$ dividing both $b$ and $a$ for arbitrarily large $k$. It is proper since $b<a$. By the stable formula and (1), simultaneously over the finitely many possible $d$,

$$
C_*(N/d)\ge3k+C_*(a/d),\qquad C_*(N)\le3k+C_*(a)+s(b).
$$

The excess is at least $\gamma(a)-s(b)>H$, a contradiction. No coprimality of $a,b$ is needed.

For any fixed $c>0$, $3^\ell+c$ is eventually stable of cost $3\ell+s(c)$ by the whole-trajectory assertion at coefficient 1. If also $3\nmid c$, then

$$
\gamma(3^\ell+c)\longrightarrow+\infty. \tag{3}
$$

Indeed for any fixed excess, separation would require a factor greater than 1 dividing both $3^\ell$ and $c$.

## 5. A single drop, independently of insertion

Given integers $h,G\ge1$, set $B_0=\sum_{i=0}^G3^i$, $c=3^h B_0-1$, $a=3^\ell+c$. Take $\ell>h+G$ sufficiently large that $a$ is stable and $\gamma(a)>G+2$. Then $3\nmid a$ and $b=(a+1)/3^h=3^{\ell-h}+B_0$ is prime to 3 with $s(b)=G+2$. Fix these choices before taking $k$ large in $N=a3^k+b$.

In $F(a,3^j b)$ the pure path minimum is $C(a)+G+2$. A first non-pure multiplier involving a proper divisor is too expensive. A multiplier $a3^v$ is impossible for $j<h$ since $3^j b<a$. At $j\ge h$ it requires some preceding subtraction, as $a\nmid3^{j-h}(a+1)$. Its own offset price is $C(a)$ by stability, and the remaining positive offset at coefficient 1 costs at least one. Hence every such path costs at least $C(a)+2$. Equality is attained at step $h$ by $3^h N=a(3^{k+h}+1)+1$ and propagated by tripling. Section 3 guarantees this entire comparison at one onset in $k$. The unique drop has size $G$ at step $h$. This argument uses no stability of 1.

Consequently even without the next sections every positive pair $(K,\Delta)$ occurs infinitely often. Taking $h=G$ arbitrarily large gives simultaneous unboundedness. Taking $h=1$ makes a single saving unbounded.

## 6. Exact insertion lemma

Fix an integer $h\ge1$, a positive stable integer $t$, and positive integers $W,S$. Put $B=\lceil S/3\rceil$. It suffices to require

$$
a>3^B,\qquad a\ge t\,3^{B+\lfloor WS/2\rfloor},\qquad
3\nmid a,\quad s(a)\le W,\quad b=(a+t)/3^h\in\mathbb N,\quad s(b)=S,\quad\gamma(a)>S.
$$

Then for this fixed $a,b$, for all sufficiently large $k$ and **every** $j\ge0$, with $N=a3^k+b$,

$$
L_j(N)-3k=
\min\left\{C_*(a)+S,\quad
1+C(t)+\min_{0\le v\le j-h} C(3^v a)\right\}. \tag{4}
$$

The empty minimum is $+\infty$. The inner prices are ordinary. The coefficient $a$ need not be stable.

**Upper bounds.** The first score follows from (1). At $j=h+v$ use

$$
3^{h+v}N=(3^v a)(3^{k+h}+1)+3^v t .
$$

Since $C(3^v t)=C(t)+3v$, subtracting $3(k+h+v)$ gives the second score for this $v$. Further triplings preserve that upper bound.

**All other paths.** By §3 it is enough to evaluate $F(a,3^j b)$ for arbitrary $j$. Consider a path costing at most $C_*(a)+S$. If it uses only pure powers as multipliers, its cost is at least this first score. Otherwise §4 excludes every first non-pure multiplier except $a3^v$. For $j<h$ the offset is below $a$ because $a>t$. Hence $j\ge h$.

Let $r$ be the total exponent of three divided out through that multiplier, including $v$. Write $x_i$ for all prior subtractions, $r_i$ for the exponent already divided out before subtraction $i$, and $y\ge1$ for the offset immediately after the multiplier. Reversing the operations gives

$$
3^{j-h}(a+t)=a3^r y+\sum_i3^{r_i}x_i,\qquad 0\le r_i\le r-v .
$$

As $a+t<2a$, we have $v\le r\le j-h$. Set $u=j-h-r$ and

$$
w=(a+t)3^u-ay=\sum_i 3^{r_i-r}x_i .
$$

The first expression makes $w$ an integer, the second makes it nonnegative. It cannot vanish since $a\mid3^u t$ would give $a\mid t$ with $0<t<a$. In particular there is at least one subtraction. The multiplier costs at least $C_*(a)$ in offset and what remains costs at least $s(y)$. Thus

$$
s(y)+\sum_i C(x_i)\le S,\qquad
1\le w\le\sum_i x_i\le3^{\sum_i C(x_i)/3}\le3^{(S-s(y))/3}.
$$

The penultimate inequality uses a formula adding **all** the $x_i$ and the size bound of §1.

**Forcing the quotient.** Write $y=3^u+z$. Since $az=t3^u-w$, $w<a$ and $t<a$, we have $0\le z<3^u$. If $z>0$, then $t3^u=az+w>a$, so $3^u>a/t$. Thus $u>B+\lfloor WS/2\rfloor$ and $3^u>w$. We have $s(z)=s(y)-1$. The last $u$ digits of $az$ give

$$
WS\ge s(a)s(z)\ge s(az)\ge2u-s(w-1)\ge2u-2B>WS.
$$

This contradiction also covers odd $WS$ because $u$ is integral. Hence $y=3^u$ and $w=t3^u$. The size requirement was uniform over paths and $j$.

**Charging the second summand.** The previous identity is now

$$
t3^{u+r}=\sum_i3^{r_i}x_i.
$$

Group equal exponents, start at the largest occupied exponent and descend to zero by multiplying by 3 at each step and adding only occupied groups. This needs at most $3(r-v)+\sum_i C(x_i)$ leaves, including trailing multiplications. Stability of $t$ gives

$$
C(t)+3(u+r)\le3(r-v)+\sum_i C(x_i).
$$

Adding the multiplier cost $C(3^v a)-3v$ and remaining weight 1 shows that the path costs at least $C(3^v a)+1+C(t)+3u$. In particular it cannot beat (4). The $3v$ from the previous subtractions is essential. This completes the proof for all $j$ by the single onset in §3. Independently the right side is constant from $h+K(a)$ since the ordinary costs then increase by three per step.

## 7. Planning in reverse

A pair $(q,f)$ means a drop of size $f\ge1$ at distance $q\ge1$ from the previous one, starting at index zero. There are $q-1$ intervening zeros and only zeros after the final pair. Suppose each old pair satisfies $f>3q$. The ordinary price rises by three at each intervening step. At the endpoint its change from the previous endpoint is $3q-f<0$. Thus every old endpoint, and only such an endpoint after time zero, sets a new strict running minimum of the ordinary price.

In (4) the first available value of the inner minimum is $C(a)$. Before index $h$ the first score is constant. Consequently, if

$$
g=S-1-C(t)-\Delta(a)>0, \tag{5}
$$

the new trajectory begins with $(h,g)$ and continues with each old pair replaced by $(q,f-3q)$. Once the second score wins it stays below the first. The tail has no further record. This proves the zero entries too. Equality $f=3q$ would erase a drop.

Number the desired nonzero events in **reverse** time order, writing their chronological list as $(h_R,G_R),\ldots,(h_1,G_1)$. Start with stable $a_0$. At stage $i=1,\ldots,R$ request a new first drop

$$
g_i=G_i+3(R-i)h_i,\qquad
D_i=\sum_{\ell=1}^i \big(G_\ell+3(R-i)h_\ell\big),\quad D_0=0. \tag{6}
$$

Here $D_i$ is a planned integer saving. Inductively the stage-$i$ list in decreasing order of $\ell=i,\ldots,1$ has waits $h_\ell$ and sizes $G_\ell+3(R-i)h_\ell$. Indeed immediately before insertion each inherited size exceeds three times its wait and loses exactly that amount. The new entry has its requested size by (5) if $\Delta(a_{i-1})=D_{i-1}$ and $S_i-1-C(t_i)-D_{i-1}=g_i$. Summing the resulting list proves $\Delta(a_i)=D_i$. This is an induction conditional on being able to choose the inputs, which we now verify. For example, $(2,1),(3,4)$ requires first building $(3,13)$, then prepending $(2,1)$, since $13-3\cdot3=4$.

## 8. Achieving all parameters

Assume $R>0$. Write $U_q=(3^q-1)/2$, a string of $q$ ternary ones. We use a low block $U_q+1$ throughout, with units digit 2 and the other $q-1$ digits 1. This convention and the adjustment $3^\epsilon-1$ make the weight recursion independent of the residue correction.

### 8.1 Formal choices before any coefficient is built

Put $H=\sum_i h_i$, $Q_R=1$, $Q_{i-1}=h_i+Q_i+3$. For a positive integer $m$ put $M=(2^R+2)m$ and $W_0=m+Q_0+2$. For each $i=1,\ldots,R$ compute, with $h=h_i$,

$$
z_i=\frac{W_{i-1}-D_{i-1}-g_i-2h-2\epsilon_i}{3},
\qquad \epsilon_i\in\{0,1,2\}\ \text{chosen for integrality}. \tag{7}
$$

There is exactly one choice since 2 is invertible modulo 3. Define

$$
\begin{aligned}
p_i&=h+Q_i,\qquad r_i=U_h+(3^{\epsilon_i}-1)3^{p_i},\\
S_i&=W_{i-1}+1-h,\qquad W_i=W_{i-1}+S_i.
\end{aligned} \tag{8}
$$

Here $r_i$ is a new low part, unrelated to the exponents used locally in §6. The two summands occupy disjoint positions, so $s(r_i)=h+2\epsilon_i$. For the fixed list, $W_i=2^i m+O(1)$ and $z_i=2^{i-1}m/3+O(1)$, with bounded errors even when the residues change. Hence we can take $m$ so large that all counts are positive and

$$
Q_0+H<z_1<\cdots<z_R<M-H.
$$

Set $t_i=3^{z_i}+r_i$. For each $i$ there are only three possible $r_i$ independent of $m$. By §4 we can and do choose $m$ so large that every $t_i$ is stable of cost $3z_i+h_i+2\epsilon_i$ as well. This is a finite maximum of thresholds, since every $z_i$ tends to infinity. Equations (7)–(8) give exactly

$$
S_i-1-C(t_i)-D_{i-1}=W_{i-1}-2h_i-2\epsilon_i-3z_i-D_{i-1}=g_i .
$$

Fix $m$ now. All these targets, including the $t_i$, are fixed.

### 8.2 Actual digits

Set

$$
c=U_{Q_0}+1+3^M U_m,\qquad a_0=3^\ell+c,\qquad \ell>M+m.
$$

For each $i$ put $a=a_{i-1}$ and construct

$$
b_i=(a+t_i)/3^{h_i},\qquad a_i=a3^{k_i}+b_i,
\qquad k_i>M+H,\quad 3^{k_i}>b_i.
$$

Larger lower bounds on $\ell,k_i$ will be imposed below. We prove that the weights are $s(a_i)=W_i$, $s(b_i)=S_i$, and the lowest $Q_i$ digits of $a_i$ form $U_{Q_i}+1$. The initial weight and block follow by disjointness. At stage $i$ the first $h=h_i$ digits of $a$ represent $U_h+1$. Adding $U_h$ produces $3^h$ there, with exactly $h$ carries. The digit in position $h$ rises from 1 to 2. At positions $p_i,p_i+1,p_i+2$ all digits were 1. Adding $0,2,8$ at position $p_i$ produces respectively zero, one or two carries, all absorbed in these three positions. For 8 the local addend is $22$ in base three. The two regions are disjoint since $Q_i\ge1$. Indeed the first ends at $h$, the next starts at $p_i=h+Q_i$ and its last position is $Q_{i-1}-1$. No carry reaches position $Q_{i-1}$.

Position $z_i$ is zero before adding its new unit. To see this, regard division by $3^h$ as a right shift after the low digits vanish. The initial high block and each copy shifted left by $k_j$ stay at positions at least $M-H$ even after all remaining right shifts. All low changes stay below $Q_0$. Earlier middle units in the unshifted parts only move right and started below $z_i$. Thus there is no further carry. After division the digit formerly at $h$ is 2 in position zero, the next $Q_i-1$ digits are ones and the adjustment begins no lower than $Q_i$. The new low block is $U_{Q_i}+1$. In particular $3\nmid b_i$. The weight is

$$
s(b_i)=W_{i-1}+1+h+2\epsilon_i-2(h+\epsilon_i)=S_i.
$$

The two pieces of $a_i$ are disjoint by $3^{k_i}>b_i$, and $k_i>Q_i$. This gives weight $W_i$, the required low block and $3\nmid a_i$. This digit induction works for every enlargement of the exponents respecting the stated inequalities.

### 8.3 Existence in the required order

Choose $\ell$ so large that $a_0$ is stable, $\gamma(a_0)>\sum_{l=1}^R S_l$ and the two size inequalities of §6 hold at stage 1. This is possible by §4 since $3\nmid c$. At stage $i$ assume the preceding coefficient already satisfies the size inequalities for $t_i,W_{i-1},S_i$ and

$$
\gamma(a_{i-1})>\sum_{l=i}^R S_l .
$$

The digits give all congruences, weights and integrality just proved. In particular $a>t_i$, hence $0<b_i<a$. With $a,b_i$ now fixed choose $k_i$ sufficiently large for (4), for the digit inequalities, and for (2) with excess $\sum_{l>i}S_l$. Increase $k_i$ if necessary to make $a_i$ large enough for the next stage. These are all eventual requirements with fixed earlier inputs. The invariant on $\gamma$ propagates even when $a$ shares factors with $t_i$. Section 7 now proves the exact list by induction. At $i=R$ every sufficiently large last exponent works with identical $a_{R-1},b_R$, proving the stronger family statement.

If $R=0$, take $n=3^k+1$, $k\ge1$. The lower bound $3\log_3(3^j n)>3(j+k)$ and the matching construction give $C(3^j n)=3(j+k)+1$ for every $j$. This also explains why using $n=1$ for the empty list would be incorrect. Theorem E follows.

## 9. Many distinct prime factors

For any prescribed pattern and integer $r\ge1$, infinitely many of its inputs coprime to three have at least $r$ distinct prime divisors. Use the final family $n_k=a3^k+b$ in E. In any infinite arithmetic progression of sufficiently large indices, infinitely many primes occur across the terms. Otherwise choose one index $k_0$ there and, for each prime $p$ in the finite set, put $e_p=\nu_p(n_{k_0})$ (possibly zero). None is 3. Some positive power of 3 equals 1 modulo $p^{e_p+1}$, since powers of a unit repeat and can be cancelled. Pass to the subprogression from $k_0$ with step a multiple of all these periods and the original step. Every valuation then stays exactly $e_p$, contradicting growth. Select a new prime from a term and preserve divisibility on a subprogression by the same argument modulo this prime. Iterate $r$ times. The final progression is infinite. This gives no assertion about prime inputs.
