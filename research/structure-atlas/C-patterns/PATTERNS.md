# Realizing every finite drop pattern

**Theorem E • PROVED (PROVEN), analytic, awaiting independent review.** This is a further result from 21 December 2026 after the tests and the [first report](https://github.com/Polik9000/integer-complexity-lab/commit/5b1aa2a54661a3bea475b8d8a735b13846f4a310). It uses the elementary lemmas and Theorem A of [RIGIDITY](RIGIDITY.md) for ordinary integer complexity. It requires no table of costs, distribution theorem for primes or assumption about stable primes.

Write $L_j(n)=C(3^j n)-3j$, $C_*(n)=\min_j L_j(n)$, $\Delta(n)=C(n)-C_*(n)$ and let $K(n)$ be the first minimizing index. For **every** finitely supported sequence of nonnegative integers $(d_j)_{j\ge1}$, infinitely many positive integers $n$ coprime to 3 satisfy
$$
 L_{j-1}(n)-L_j(n)=d_j\qquad\text{for every }j\ge1.
$$
This characterizes the possible sequences since monotonicity and stabilization give the converse. In particular every positive pair $(K,\Delta)$ occurs infinitely often, even with just one strict drop. A pattern specifies the differences, leaving $C(n)$ free. There is no density or small-witness assertion.

The main operation puts a new drop before a prescribed list of drops. It transforms the rest by taking running minima of the **ordinary** costs $C(3^v a)$. The resulting loss of $3h$ at a drop separated by h steps can be budgeted in advance. Sections 1–2 already give a short proof for a single drop. Sections 3–5 handle an arbitrary list.

## 1. Excluding cheap proper factorizations

Write $s=s_3$ and
$$
 \gamma(a)=\min_{d\mid a,\ 1<d<a}
 \big(C_*(d)+C_*(a/d)-C_*(a)\big),
$$
with empty minimum $+\infty$. Stable cost is subadditive under multiplication by combining minimizing multiples of the factors. Thus $\gamma\ge0$. For every x,
$$s(x)\le 2^{(C_*(x)-3\log_3 x)/e},\qquad e=2-3\log_3 2,$$
by the digit bound applied at a minimizing multiple. The ternary weight is unchanged there.

**Separation with slack.** Fix $a,b>0$ and a real $H\ge0$. For sufficiently large k, any proper split $df=N=a3^k+b$ with $C_*(d)+C_*(f)\le C_*(N)+H$ has its smaller factor dividing both $b$ and $a3^k$. Indeed the product $s(d)s(f)$ is bounded independently of k by the preceding inequality, since $C_*(N)-3\log_3 N$ is bounded above. Section 3 of [RIGIDITY](RIGIDITY.md) uses only that bounded product of weights in the carry argument. The same proof applies with the larger constant.

Write $F$ for the ordinary offset recursion of Theorem A. At every state
$$ C_*(a)\ \le\ F(a,b)\ \le\ C_*(a)+s(b). \tag{1}$$
For the lower bound induct on b. A product by $d3^v$ with $3\nmid d$ costs at least $C_*(d)$ in offset and leaves coefficient $a/d$. The sum case is immediate. The upper bound follows by subtracting units and dividing by 3. In fact among paths with **only** powers of 3 as product labels, the best score is exactly the upper bound. Each subtraction x costs at least $s(x)$, and $s(b)\le s(x)+s(b-x)$. For any first product label $d3^v$ with $1<d<a$ after sums and powers of 3, the path costs at least $C_*(a)+\gamma(a)$.

**Passing the inequality to a new coefficient.** If $3\nmid b$, $b<a$ and $\gamma(a)>H+s(b)$, then
$$ \gamma(a3^k+b)>H \quad\text{for all sufficiently large }k. \tag{2}$$
Otherwise a split as in the separation argument has smaller factor $d>1$ dividing a and b, so $d<a$. By Theorem A, including its uniform stable version, and (1),
$$
 C_*((a3^k+b)/d)\ge 3k+C_*(a/d),\qquad
 C_*(a3^k+b)\le 3k+C_*(a)+s(b).
$$
The finitely many $d\mid b$ allow one threshold. This contradicts the hypothesis on $\gamma(a)$. No coprimality between a and b is needed. Also, for fixed $c>0$ coprime to 3,
$$ a=3^\ell+c \quad\Longrightarrow\quad \gamma(a)\longrightarrow+\infty\quad(\ell\longrightarrow\infty), \tag{3}$$
since a smaller factor dividing both $3^\ell$ and c is impossible. These a are stable eventually at cost $3\ell+s(c)$ by Theorem A for coefficient 1. Indeed $s(3^j c)=s(c)$ for each fixed j, and the stable minimum needs only finitely many j uniformly in $\ell$.

## 2. A direct proof for one exact drop and for adjacent differences

Take $h,G\ge1$, $B=1+3+\cdots+3^G$, $c=3^h B-1$, $a=3^\ell+c$ with $\ell$ sufficiently large. Then $a$ is stable, $3\nmid a$, $\gamma(a)>G+2$, and $b=(a+1)/3^h$ has weight $S=G+2$ and is coprime to 3. Put $n=a3^k+b$.

In $F(a,3^j b)$ the best path using only sums and pure powers costs $C(a)+S$, and a first non-pure multiplier involving a proper divisor of a costs more. A multiplier $a3^v$ is impossible for $j<h$. For $j\ge h$ such a label requires at least one previous subtraction since $a\nmid 3^j b$. Its own offset is $C(a)$ and its remaining positive offset at coefficient 1 costs at least one. Equality at $C(a)+2$ is attained at $j=h$ by $a(3^{k+h}+1)+1$ and propagated by tripling. Thus for all sufficiently large k the unique strict drop is exactly G at h. Here and below a fixed-j formula holds simultaneously up to the uniform bound on $K(n)$ from [RIGIDITY §2](RIGIDITY.md), enlarged to include h, so later drops are excluded.

**Adjacent differences.** For every integer $g\ge0$ there are also infinitely many m with $C(m-1)-C(m)=g$. Take $c=1+\sum_{i=1}^{g}3^i$, allowing the empty sum, and use (3) with $\gamma(a)>g+1$. Then $s(a-1)=g+1$. At offsets $a-1$ and a, proper divisors cannot improve (1). At $a-1$ the full multiplier is impossible. At a it attains $C(a)+1$, and no path can beat this since the remaining offset is positive and $s(a)\ge1$. Thus for $m=a(3^k+1)$ and all sufficiently large k the offsets differ by g. The remaining possible value $-1$ occurs at $m=3^k+1$. This strengthens the unboundedness statement in [B](THEOREMS.md).

## 3. The exact formula for inserting a drop

Fix $h\ge1$, a positive stable t, and positive bounds W and S. Suppose $a$ is sufficiently large in terms of these four parameters,
$$
 3\nmid a,\quad s(a)\le W,\quad b=(a+t)/3^h\in\mathbb N,\quad s(b)=S,\quad
 \gamma(a)>S.
$$
Take $a>t$. For $N=a3^k+b$, for all sufficiently large k depending on the fixed a and b, **simultaneously for all j**,
$$
 L_j(N)-3k=
 \min\left\{ C_*(a)+S,\quad 1+C(t)+\min_{0\le v\le j-h} C(3^v a)\right\}. \tag{4}
$$
An empty inner minimum equals $+\infty$.

For the upper bounds use (1) at fixed j, and, at $j=h+v$, the representation
$$
 3^{h+v}N=(3^v a)(3^{k+h}+1)+3^v t.
$$
Subtracting $3(k+h+v)$ gives the second score since $C(3^v t)=C(t)+3v$. Further triplings preserve the upper bound.

For the lower bound consider a path in $F(a,3^j b)$ costing at most $C_*(a)+S$. By §1 we need only consider a first product other than a pure power with label $a3^v$. The starting offset is below a for $j<h$, so $j\ge h$. Write r for the total exponent of 3 divided out through this label, including v. Let $x_i$ be the earlier subtractions and $r_i\le r-v$ the exponents divided out before them. If y is the remaining offset then
$$
 3^{j-h}(a+t)=a3^r y+\sum_i3^{r_i}x_i,\qquad y\ge1.
$$
As $a+t<2a$, $r\le j-h$. With $u=j-h-r$ the integer
$$ w=(a+t)3^u-ay=\sum_i 3^{r_i-r}x_i $$
is positive because $a\nmid t3^u$. The multiplier costs at least $C_*(a)$ in offset and the remainder costs at least $F(1,y)=s(y)$. Hence
$$
 s(y)\le S,\quad \sum_i C(x_i)\le S,\quad 1\le w\le\sum_i x_i\le 3^{S/3}.
$$

**Forcing y.** Take $a>3^{S/3}$. Then $y=3^u+z$ for an integer $0\le z<3^u$, as $az=t3^u-w$. If $z>0$ then $3^u>a/t$, and
$$
 WS\ge s(a)s(z)\ge s(az)\ge 2u-s(w-1).
$$
For the last inequality take a large enough that $3^u>w$ and read the last u digits of $t3^u-w$. The right side exceeds WS for all sufficiently large a because w is bounded and $u>\log_3(a/t)$. This contradiction is uniform in j and the path. So $y=3^u$ and $w=t3^u$.

**Accounting for every factor of three.** We have
$$
 t3^{u+r}=\sum_i 3^{r_i}x_i,\qquad 0\le r_i\le r-v.
$$
Grouping equal exponents and using Horner evaluation (skip a missing addition) costs at most $3(r-v)+\sum_i C(x_i)$. Stability of t now gives
$$
 \sum_i C(x_i)\ge C(t)+3(u+v).
$$
The full label costs $C(3^v a)-3v$ and the remaining weight is 1. Thus the score is at least $C(3^v a)+1+C(t)+3u$, as required. Using a normalized price for a in the inner minimum of (4) would lose the charge $3v$ for the other summand.

This proves (4) at each fixed j. For fixed a,b, the left side is constant past a common finite index for all k by [RIGIDITY §2](RIGIDITY.md). The right side is constant from $h+K(a)$ onward since $C(3^v a)$ grows by 3 at each step after $K(a)$. Apply the fixed-j result through the larger of these two indices. This proves the claimed order of quantifiers.

## 4. Planning the drops in reverse order

A list of pairs $(h,g)$ means wait h steps from the preceding drop (initially from index 0), then drop by g. There are no further drops after the list. Suppose the list for a consists of pairs $(q,f)$ with $f>3q$ at each entry. Between those drops $C(3^v a)$ grows by 3 per step. At the end of each wait q the ordinary price is lower than the preceding record by $f-3q$. Consequently (4), provided that
$$
 g=S-1-C(t)-\Delta(a)>0, \tag{5}
$$
gives the new initial pair $(h,g)$ followed by the old list with each $(q,f)$ changed to $(q,f-3q)$.

Number the desired pairs **backwards**, so their chronological order is
$$ (h_R,G_R),\ (h_{R-1},G_{R-1}),\ \ldots,\ (h_1,G_1). $$
Every wait and size here is positive. Start with a stable $a_0$. For $i=1,\ldots,R$ we will insert a drop of size
$$ g_i=G_i+3(R-i)h_i \quad\text{after waiting }h_i. $$
After step i the current list, ordered by decreasing index $l=i,\ldots,1$, has sizes $G_l+3(R-i)h_l$ and waits $h_l$. This follows by induction from (4)–(5). Every inherited drop is strictly larger than three times its wait just before the transformation. In particular
$$ D_i=\Delta(a_i)=\sum_{l=1}^i\big(G_l+3(R-i)h_l\big),\qquad D_0=0 \tag{6}$$
is known in advance. Here $D_i$ denotes total saving, unrelated to real defect. For example, to realize $(2,1),(3,4)$ we first build $(3,13)$. Its absolute price at step 3 is lower by $13-9=4$, so inserting $(2,1)$ gives precisely the requested pair of drops. With no requested pairs, (3) already supplies infinitely many witnesses.

## 5. Choosing stable remainders with exactly the required savings

We must achieve (5) at each step, while keeping $\gamma$ large enough for the next one. This is the reason for using a freely chosen stable t. The choices below have three scales. First fix the list. Next choose a single large integer m for the digit counts. Only then take the successive exponents sufficiently large, with all earlier choices fixed.

### Digit positions

Count ternary positions from zero. Let $Q_R=1$, $Q_{i-1}=h_i+Q_i+3$, $H=\sum h_i$, $M=(2^R+2)m$. Start at
$$
 c=\frac{3^{Q_0}-1}{2}+3^M\frac{3^m-1}{2},\qquad
 a_0=3^\ell+c,\qquad \ell>M+m.
$$
This has $W_0=s(a_0)=m+Q_0+1$. The lowest $Q_0$ digits are ones. The block of m ones beginning at M supplies weight far from the positions used for adjustment. We can make $\ell$ arbitrarily large, so (3) gives stability and any required initial margin.

At step i let $a=a_{i-1}$, $h=h_i$ and $W_{i-1}=s(a)$. The lowest $Q_{i-1}$ digits are all ones except that the units digit is 2 after step 1 (and remains 2). The new values will be
$$
 t_i=3^{z_i}+r_i,\qquad b_i=(a+t_i)/3^h,\qquad
 a_i=a3^{k_i}+b_i.
$$
Choose $k_i>M+H$ with $3^{k_i}>b_i$ and take it as large as required below.

Choose the unique $\epsilon_i\in\{0,1,2\}$ making
$$
 z_i=\frac{W_{i-1}-D_{i-1}-g_i-2(h+\epsilon_i)}{3}
 \tag{7}
$$
integral. Put $p=h+Q_i$ and
$$
 r_i=3^h-(a\bmod 3^h)+\lambda_{\epsilon_i}3^p,\qquad
 (\lambda_0,\lambda_1,\lambda_2)=(0,2,5).
$$
For each step these positive remainders $r_i$ range over a fixed finite set independent of m and the large exponents.

Adding the first term of $r_i$ produces exactly h ternary carries. Indeed it complements the lowest h digits to $3^h$, starting with a nonzero units digit. The digit in position h goes from 1 to 2. At positions $p,p+1,p+2$ the original digits are all 1. Adding 0, 2 or 5 in this block gives respectively 0, 1 or 2 further carries, all confined to the block. The third digit absorbs the last possible carry. After dividing by $3^h$, the lowest $Q_i$ digits have precisely the required form with units digit 2. In particular $3\nmid b_i$ and $3\nmid a_i$.

The extra unit at position $z_i$ lands on a zero above these low positions. To check this without circularity, first compute the formal counts by (7) and
$$
 S_i=W_{i-1}+1+s(r_i)-2(h_i+\epsilon_i),\qquad
 W_i=W_{i-1}+S_i. \tag{8}
$$
Here $a\bmod 3^h$ in the definition of $r_i$ uses just the prescribed low digits. Thus $W_i=2^i m+O(1)$ and $z_i=2^{i-1}m/3+O(1)$ as m grows with the list fixed. For sufficiently large m,
$$ Q_0+H<z_1<\cdots<z_R<M-H. $$
The original high digits and every copy shifted left by $k_i$ stay at or above $M-H$ even after all subsequent right shifts. All earlier inserted units in the middle have only moved to the right (towards smaller indices) in the unshifted part, and all low-block carries stay below $Q_0$. Consequently the asserted zero is present at every step. Since one ternary carry decreases weight by two and the copies in $a_i$ are disjoint, (8) gives the actual weights $S_i=s(b_i)$ and $W_i=s(a_i)$.

### Costs and order of choices

By Theorem A for coefficient 1, exactly as in (3), $t_i$ is stable with $C(t_i)=3z_i+s(r_i)$ for all sufficiently large m. This use is uniform over the finitely many possible $r_i$. Substitution of (7)–(8) yields
$$
 S_i-1-C(t_i)-D_{i-1}=g_i.
$$
This is (5). Now fix such an m. All $t_i,W_i,S_i$ are fixed before $\ell$ and the $k_i$ are selected.

Take $\ell$ large enough that $a_0$ is stable, that $\gamma(a_0)>\sum_{l=1}^R S_l$, and that $a_0$ is large enough for §3 at step 1. At step i the induction hypothesis gives $\gamma(a_{i-1})>\sum_{l=i}^R S_l$ and $a_{i-1}$ large enough for §3, including $a_{i-1}>t_i$. Thus $b_i<a_{i-1}$. Choose $k_i$ sufficiently large for (4) with these fixed inputs, for the digit conditions, and for (2) with margin $\sum_{l>i}S_l$. Increase it if necessary so that $a_i$ meets the size requirement for the next step. This works even if $a_{i-1}$ shares a divisor with $t_i$. The induction in §4 therefore applies. All sufficiently large choices of the **last** exponent give distinct solutions, proving Theorem E.

## 6. Composite witnesses and the prime question

**Corollary.** For any prescribed pattern and any fixed positive integer r, infinitely many witnesses have at least r distinct prime divisors. Indeed the last free exponent gives every sufficiently large k in $a3^k+b$ with $3\nmid b$ (use $3^k+1$ for the empty pattern). In any infinite arithmetic progression of such k, infinitely many different primes occur across the terms. Otherwise fix an index $k_0$ in it and let the finite set of possible primes be P. All are different from 3. Restrict k further to $k\equiv k_0$ modulo the product over $p\in P$ of $\varphi(p^{1+v_p(a3^{k_0}+b)})$. Euler's theorem then keeps every valuation unchanged, contradicting growth. Thus one can select a new prime and retain it throughout a subprogression by fixing the index modulo that prime minus one. Repeat r times. This gives many composite witnesses. Whether one can insist on prime witnesses is [open here](NEXT.md).

## Checks and boundaries

- Equation (4) uses the stability of t, not of a. A bounded common factor of a and t cannot be discarded by assuming generic coprimality. Inequality (2) pays for it explicitly.
- The [regressions](tests/test_trajectory.py) separately exercise the finite digit arithmetic and running minima. Their sample exponents guarantee separated digit positions only. They are **not** certified witnesses at the deep asymptotic thresholds.
- [A counterexample at a=79](COUNTEREXAMPLES.md) shows why the size requirement on a in (4) matters even when a is prime.
- The proof is post-test. [Theorem B](THEOREMS.md) remains useful for its separate size estimate. No such estimate for general lists is inferred here. For context on the published definition and prior examples see [SOURCES](SOURCES.md).
