# What actually breaks?

None of the examples below is a counterexample to E or to (4) with its stated quantifiers. Several rule out **infinite** uniform versions, independently of any finite database. Use $F(a,b)$ for the eventual ordinary offset in A, $s=s_3$, $L_j(x)=C(3^jx)-3j$ and $\gamma$ as in [C §1](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/PATTERNS.md). The arguments use [the independent check of A](RIGIDITY-CHECK.md), including $C_*(3^l+c)=C(3^l+c)=3l+s(c)$ eventually for fixed $c>0$. If $3\nmid c$, then also $\gamma(3^l+c)\to\infty$ by separation with any fixed slack. Neither fact needs E.

## 1. No universal onset in A, even with one input fixed

Take $N=(3^m+1)^2$, of price at most $6m+2$.

* Fix $a=1$, take $k=2m$, $b=2\cdot3^m+1<3^k$ for large m. A uniform application would cost $6m+s(b)=6m+3$.
* Fix $b=1$, take $k=m$, $a=3^m+2$. Then $F(a,1)=C_*(a)+1=3m+3$ eventually. Again the predicted price would be $6m+3$.

The moving coefficient in the second example even has bounded ternary weight. The equal-factor alternative is a genuine cheaper expression. Its optimality is immaterial.

## 2. In (4) the last exponent must be chosen **after** the coefficient

Set $h=1,t=8$, $a=3^k+4$, $b=3^{k-1}+4=(a+t)/3$. For large k we have $a>t$, $3\nmid ab$, $b<3^k$, $W=S=3$, $C_*(a)=3k+2$ and $\gamma(a)>3$. The stability of 8 follows from $C(8)=6$ and defect below 1. In particular every lower bound on a depending only on the four fixed parameters is eventually satisfied. At $j=0$ a **uniform in a** onset in k would give $6k+5$. But

$$
a3^k+b=(3^{k-1}+1)(3^{k+1}+4)
$$

costs at most $(3(k-1)+1)+(3(k+1)+2)=6k+3$ eventually, by A for coefficient 1. This also defeats a rule based only on disjoint high and low digit blocks. In the actual induction $a_{i-1}$ has already been fixed when $k_i$ grows.

## 3. Large a alone does not suffice if t moves

For large l take $h=1$, $a=3^l+11$, $t=3^{l-1}+4$, $b=4\cdot3^{l-2}+5$. Then $3b=a+t$, $3\nmid ab$, $W=4$, $S=5$, $a>t$, $\gamma(a)>5$ and both a and t are stable. At $j=2$ the proposed offset if one ignored dependence on t is $C(a)+5$. Yet $9b=4a+1$. Thus

$$
9(a3^k+b)=a(3^{k+2}+4)+1
$$

has offset at most $C(a)+3$ after subtracting $3(k+2)$ for every sufficiently large k. Here the rival really survives the limit in k for each such l. This gives an infinite analogue of the small-coefficient failure in C. It does not survive the instruction to fix t first.

At C's $a=79,t=53,h=1$ the independent reversed recursion gives $F(a,b),F(a,3b),F(a,9b)=20,20,18$ against $20,20,20$ without the size restriction. Indeed $9b=5a+1$. See [offsets.txt](offsets.txt). The stability inputs here and in §5 are specified in [TESTS.md](TESTS.md).

## 4. A large common factor is not needed to break a margin-free rule

Take $A=3^l+2$, $a=2A$, $t=2$, $h=1$, $b=2(3^{l-1}+1)$. Now $W=S=4$ and $3\nmid ab$. We have $C_*(a)=3l+4$ eventually. To see the lower bound apply A at coefficient 2 with offset $4\cdot3^j$. A pure path pays $2+s(4)=4$. A first non-pure multiplier $2\cdot3^v$ pays at least 2, then at least 1 for the remaining positive offset. If no subtraction preceded it, the remainder has weight 2. Otherwise the earlier subtraction costs at least 1. Uniform stabilization completes the bound. The upper bound follows by factoring out 2. Hence $\gamma(a)=0$.

At $j=0$ the prediction in (4) without the margin is $3l+8$ above $3k$. The factor 2 gives instead at most

$$
2+F(A,3^{l-1}+1)\le 2+(3l+2)+2=3l+6.
$$

Here l is fixed before k. Conversely a common factor is compatible with the **actual** hypotheses. Take $a=3^l+37$, $t=2$, $h=1$, $b=3^{l-1}+13$. For large l we have $\gcd(a,t)=2$, $S=4$, $a$ stable and $\gamma(a)>4$. Formula (4) gives one drop of size 1. This last assertion is an application of the proof, not a numerically certified witness.

## 5. Replacing the ordinary running minimum is wrong

Take $a=683$ (prime), $h=1,t=4,b=229,S=7$. The finite prices at $a,3a,9a$ are $22,23,26$. Altman's Theorem 8.2 and its proof give stability of $2049$, hence $C_*(683)=20$ and $\min_{v\ge0}C(3^v a)=22$. Four has cost 4 and defect less than 1. The two competing scores of (4) are 27 and, once available, 27. At $j=2$ substituting $\min_{v\le1}L_v(a)$ would give **25**.

Here is a check that 27 is exact for every j, despite the lack of a numerical general onset for a. In the full-label analysis of [ATTACKS.md](ATTACKS.md), $w\le 3^{(S-1)/3}=9<a$ and $s(y)\le6$. So $y=\lfloor687\cdot3^u/683\rfloor$. For $u=0,\ldots,10$ the remainders modulo 683 are

$$4,12,36,108,324,289,184,552,290,187,561.$$

At 11 the quotient has weight 8. Its weight cannot decrease as u grows, since taking the next quotient appends one ternary digit. Only $u=0$ is possible and $y=1$. The Horner bound now gives at least $22+1+4=27$ on any competitive full-label path. The path without that label costs at least $20+7$, attained. Use the uniform first minimum to pass to all j. This finite quotient argument establishes the conclusion directly for these parameters. It does not simply declare 683 sufficiently large.

## 6. Dropping stability of t can change the answer

Use the audited exact costs $C(t)=50$, $C(3t)=49$ at $t=4\,721\,323$, with $3\nmid t$. Put $B=3^{26}-1$, $c=3B-t>0$, $a=3^l+c$, $h=1$ and $b=3^{l-1}+B$ for large l. Then $W=1+s(c)$ is fixed, $S=53$, $3\nmid ab$, a is stable and $\gamma(a)>53$ eventually. At $j=2$ the rule with this unstable t would give $C(a)+51$. The expression

$$
9(a3^k+b)=(3a)(3^{k+1}+1)+3t
$$

has offset at most $C(a)+50$. This is a counterexample to omitting stability even in the iterated large-parameter regime. It uses two audited finite costs, not a claim about the infinite trajectory of t. The distinct $t=1$ argument in C §2 does not use (4).

## 7. Other tempting shortcuts

* A correct price at one k need not give the right roots. For $a=b=2$, $k=1$ the predicted product 2 is the only optimum at 8. At $k=2$ the price 9 at 20 is correct but $4\cdot5$ also ties alongside $2\cdot10$.
* In the observed chain starting at 38,249, the costs $34,37,40,43,46,49,51$ give five zeros and then a unit drop. Flatness in a finite prefix does not certify the tail.
* A previous normalized drop of size $3q$ after a wait q leaves the ordinary price unchanged, hence gives no new record. A planned later unit drop after one step needs size 4 immediately before insertion, not 1 or 3. This is a statement about the record transformation, not a forbidden pattern.
* Pointwise eventual convergence would not justify the stable minimum. The abstract arrays $f_k(j)=\mathbf1_{j<k}$ are nonincreasing in j and eventually constant for each k. Every fixed column tends to 1, but every row has minimum 0. The independent bound on the first minimum rules out precisely this escape.
