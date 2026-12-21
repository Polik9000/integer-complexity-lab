# A finite recursion for all eventual roots

**PROVED (PROVEN), analytic argument.** This note uses no computed optimum. For every fixed pair of positive integers a,b we obtain the eventual price and **all** unordered optimal root operations at $a3^k+b$. The result holds separately in two grammars. This is the common lemma for [applications](THEOREMS.md).

## 1. Two grammars and two elementary bounds

Write $P=C$ for leaf cost using binary sums and products of positive integers from 1. Write $P=I$ when each sum must have an operand 1. The proof works in either grammar with the same letter throughout. Products by 1 can be deleted at positive saving. Children of optimal operations are optimal, since substitution preserves values and in particular the restriction on a sum. Let $s$ be ternary digit sum, $s(0)=0$.

For either grammar,
$$
 n\le 3^{P(n)/3},\qquad s(n)\le P(n),
$$
with equality in the second exactly for $1,2$. For the first inequality use induction on optimal trees. Products multiply the bounds. For a sum $x+y$ with $2\le x\le y$ use $x+y\le xy$, and for $x=1,y\ge3$ use $1+1/y\le4/3<3^{1/3}$. Check $1,2,3$ directly. For the second, a number of ternary length $m$ has $s(n)\le2m$ and $P(n)\ge3(m-1)$. For $m\ge4$ this is strict. At $m=3$ equality would require both $n=9$ and $s(n)=6$, impossible. At $m=2$, check 3, 4 and use $P(n)\ge5$ for $n\ge5$ in that range.

In particular $P(3^j)=3j$ for $j>0$. Thus $P(3^j n)-3j$ is nonincreasing and bounded below, with integer values. Write $P_*(n)$ for its attained minimum, $K_P(n)$ for its first minimizing index, and $D(n)=P(n)-3\log_3 n$. Thus $P_*(1)=0$. These are standard stability notions. Throughout, D is the real defect in the chosen grammar, unrelated to the integer defect sometimes denoted by D.

**Digit bound.** Put $e=2-3\log_3 2>0$. Then
$$s(n)\le 2^{D(n)/e}.$$
For a tight product the defects add and $s(xy)\le s(x)s(y)$ by carrying. For a tight sum $x+y=n$, $x\le y$, with $n\ge4$, one has
$$D(n)-D(y)=P(x)-3\log_3(1+x/y)\ge e.$$
For $x=1$ the right side before bounding is at least $1-3\log_3(4/3)=2e$. Use $s(n)\le 2s(y)$ in this case. For $x\ge2$ the same lower bound e holds with x and y exchanged. Indeed if $y=x=2$ this is equality. For $y\ge3$ use $P(y)-3\log_3(1+y/x)\ge 3\log_3(xy/(x+y))\ge3\log_3(6/5)>e$. Now add the two induction bounds. The cases $1,2,3$ are immediate. The same proof by induction shows $D(n)\ge e$ except at positive powers of 3.

**Small operand.** Any tight sum with $x\le y$ satisfies $xy\le 3^{P(n)/3}$ by the first bound, so $x\le2\cdot3^{D(n)/3}$. This standard pruning observation applies even when tracking ties.

## 2. Uniformity under outer factors of three

This step prevents an interchange of two eventual quantifiers. If $D(n)\le D_0$ for a fixed nonnegative real $D_0$, put
$$
 M=\lceil 2^{D_0/e}\rceil,\quad T=\lceil 2\cdot3^{D_0/3}\rceil,\quad
 V=\lfloor D_0/e\rfloor\,(\lceil\log_3 T\rceil+M+1).
$$
Then $K_P(n)\le V$. In fact, if $K=K_P(n)>0$, no tight factorization of $m=3^K n$ can have a factor 3, since regrouping would realize the same minimum at $K-1$. Here $m=3$ is exceptional (then $n=1,K=1$ and the displayed bound holds since $D_0\ge1$). For $m>3$, fully expand tight product roots until there are none. Each terminal factor has a tight sum, cannot be a positive power of 3, and contributes at least e to the total defect, which is at most $D_0$. There are at most $\lfloor D_0/e\rfloor$ of them.

For such a factor $w=x+y$, $x\le y$, we have $x\le T$. Also $s(y)\le M$ by the defect increment above (at $w=2$ use $s(1)=1$). If $3^v\mid w$ with $v>\lceil\log_3 T\rceil$, the last v ternary digits of y represent $3^v-x$. They have sum $2v-s(x-1)\ge 2v-2\lceil\log_3 T\rceil$. Hence $v\le\lceil\log_3 T\rceil+M+1$ in all cases. Add valuations. Since $3^K\mid m$, this proves the bound. The very loose constants are useful for finiteness only.

For fixed a,b, taking $D_0=P(a)+P(b)$ works for every $n=a3^k+b$ in the ordinary grammar. In the increment grammar take $D_0=I(a)+b$ instead, by repeated increments. Consequently it will suffice to consider finitely many outer multipliers $3^j$ to compute the eventual stable price. No bound used here makes a small experimental cutoff sufficient.

## 3. Separation of the low and high ternary digits

Fix $a,b\ge1$ and let $n=a3^k+b$. Its defect is bounded as above, independently of k. For all sufficiently large k the only possible tight roots are of the following forms.

- A sum with smaller operand $1\le x\le b$ (only 1 for I).
- A product with smaller operand $d\ge2$ satisfying $d\mid b$ and $d\mid a3^k$.

For sums the smaller operand is at most T. If $x>b$ then $y=a3^k-(x-b)$ has at least $2k-s(x-b-1)$ units in its ternary digits for large k, contradicting $s(y)\le M$. All bounds are uniform over this finite set of x.

For a tight product $n=uv$ expand the two canonical ternary representations into unit powers of 3, and distribute the product. There are $s(u)s(v)\le 2^{D(n)/e}\le M$ unit terms. Carrying three equal powers to one higher power decreases their number by two. Each initial term ends in a final digit at most M positions higher. With $L=\lfloor\log_3 b\rfloor$ and $k>L$, all final digits are at positions $\le L$ or $\ge k$. Every initial exponent is thus $\le L$ or $\ge k-M$. Take k so large that $k-M>2L$ and $2(k-M-L)> k+\lfloor\log_3 a\rfloor$.

Write $i,I'$ for the smallest and largest exponents of u, and $j,J$ for those of v. The exponent $i+j$ is low since a low final digit exists. The exponent $I'+J$ must be high, since a high digit exists and low terms cannot reach it. Consider the two mixed exponents $I'+j$ and $i+J$. They cannot both be low, since then $I'+J\le2L$. They cannot both be high, since then $I'+J\ge2(k-M-L)$ exceeds the highest final position. Swap factors so $I'+j$ is low. Then $I'\le L$. For each exponent r of v, **all** terms of $u3^r$ lie on the same side of the gap, since their span is at most L. Thus each of the low and high subsums is divisible by u. They equal b and $a3^k$ respectively, because no low term carries across the gap and no high term can end low. Now $u\le b$ and eventually $u<v$. This proves the assertion for every tie, without assuming that a chosen parametrization captures every optimal expression.

## 4. Price and root theorem

Put $F_P(a,0)=P_*(a)$. For $b>0$, take the minimum over the following **labelled** scores.

| Label | Conditions | Score |
|---|---|---|
| $+x$ | $1\le x\le b$, with $x=1$ for I | $P(x)+F_P(a,b-x)$ |
| $\times d$ | $d\ge2$, $d\mid b$, $d=3^r u$, $3\nmid u$, $u\mid a$ | $P(d)-3r+F_P(a/u,b/d)$ |

**Theorem A.** For each fixed $a,b\ge1$ and either grammar, for all sufficiently large k,
$$P(a3^k+b)=3k+F_P(a,b).$$
The complete unordered root list is exactly the minimizing labels with the complementary operand determined by n. For b=0 only the price statement is asserted.

Induct on b for all a. The zero case is stabilization. By Section 3 the list contains every possible optimum, and each candidate gives a legal operation for all large k. The large product child is $(a/u)3^{k-r}+b/d$, explaining the shift $-3r$. Apply the induction hypothesis simultaneously to the finitely many smaller constants, and increase k until the labelled operands really are smaller. Thus the scores are actual child costs minus $3k$, proving both conclusions. In particular
$$P_*(a3^k+b)=3k+\min_{0\le j\le V}F_P(a,3^j b)$$
eventually, by Section 2 applied before taking the maximum of finitely many thresholds. For each fixed j the offset at $(a3^k+b)3^j$ after subtracting $3(k+j)$ is $F_P(a,3^j b)$. This last assertion alone would not have justified the minimum.

**Corollary.** For $a=1$ with any $b>0$, or for $a=p>3$ prime and $0<b<p$, the offset is $P_*(a)+s(b)$. The product labels are precisely $3^r\mid b$, $r>0$. The ordinary sum labels are $1,\ldots,b\bmod 3$ (empty when the residue is 0), restricted to 1 if necessary for I.

Indeed no product label except a power of 3 is available, and these labels preserve digit sum at zero extra offset. Every sum costs at least its increase in digit sum. Equality needs $x\in\{1,2\}$ and no carry. Subtracting a unit until divisible by 3 and then dividing attains the bound. The same argument applies when b decreases within the indicated range.
