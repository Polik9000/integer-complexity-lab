# Stabilization, powers of two and low-defect polynomials

All results below have hand proofs (`PROVEN` relative to the [main theorem](PROOF.md)). Only the assertions invoking the digit growth of smooth numbers additionally use `LITERATURE`. We retain $e=2-3\log_3 2$, $p=2-e$ and write
$$
T=2^{c_\infty}=16\cdot2^{-15e}(59049/59048)^p
=5.2484272072009689\ldots .
$$
Thus $5.2<T<21/4$. For the latter bound, use $3^{18927}<2^{30000}<3^{18928}$, $p<2$, and the integer comparison $64^{10000}59049^{20000}<21^{10000}2^{15\cdot1072}59048^{20000}$.

## 1. Stable defect

The integers $C(3^j n)-3j$ are nonincreasing by the expression for 3 and bounded below by $3\log_3 n$. Let $C_*(n)$ be their minimum and $K(n)$ its first index. Put $D_n=\delta_{\rm st}(n)=C_*(n)-3\log_3 n$. The main theorem applied to $3^{K(n)}n$ yields
$$
s(n)<T\,2^{D_n}.
$$
The same argument transfers every defect cap and the equality cases. In the first interval of [the small supplement](SMALL.md), 1 now belongs as well. Indeed $K(1)=1$ and $D_1=0$. Every maximizing family is closed under shifts by three and division by three when possible, with this adjustment. For the main records $X_r$ there is no factor 3 to remove from $X_r$ itself.

## 2. A constant prefactor for the stabilization bound

**Theorem.** For every real $D\ge0$,
$$
K_{\max}(D)=\sup_{n\ge1,\ D_n\le D}K(n)
<\frac{T}{4}\,2^D<\frac{21}{16}\,2^D .
$$
The first prefactor is $1.3121068018002422\ldots$. No optimality claim is made for this prefactor or the exponential base of $K_{\max}$. The theorem uses only the main result and elementary facts below.

Take $n>1$ and $K=K(n)>0$. As in [T0048, Lemma 1](../atlas2/T0048-K-upper/README.md), factor $m=3^K n$ completely along products preserving optimal cost. Let $w$ run through the terminal factors with multiplicity. None can be 3. Otherwise $m>3$ and the remaining product gives $C(m/3)\le C(m)-3$, contradicting minimality of the first index. In particular no terminal factor is a power of three. Defects sum to $D_n$ and $K\le\sum_w\nu_3(w)$.

Consider only $v=\nu_3(w)\ge1$. Write $w=u3^v$ with $u\ge2$ and $w=x+y$, $1\le x\le y$, an optimal sum. Put $d=\delta(w)$. We show
$$
d\ge1,\qquad v<(T/4)2^d . \tag{8}
$$

**Cost of a positive valuation.** Necessarily $w\ge30$. For $w=3h$ with $h=2,\ldots,9$, the evident upper costs $l_h=2,3,4,5,5,6,6,6$ give $C(w)\le3+l_h$, whereas $(3h-1)^3>3^{2+l_h}$ implies that an optimal sum would cost more by (1) of the main proof. For every $x$ we have the exact identity
$$
2^d=2^{C(x)}(1-x/w)^p2^{\delta(y)}. \tag{9}
$$
For $x=1$ the number $y=w-1\equiv2\bmod 3$ is not a power of three. Hence $2^d\ge2(29/30)^2 2^e>2$ by $2^{-e}<.929$. For $x=2$ use $4(28/30)^2>2$. For $x\ge3$ use $8(1/2)^p>2$.

**The run of twos.** For $1\le x\le3^v$ the two disjoint parts of $y=(u-1)3^v+(3^v-x)$ give
$$
s(y)=s(u-1)+2v-s(x-1)\ \ge\ 1+2v-s(x-1), \tag{10}
$$
where $s(0)=0$. This retains the upper contribution even when $x=1$.

- For $x=1$, $(2v+1)(1-1/w)^p\ge2v$. Indeed $(1-1/w)^p\ge1-2/w$ and $w\ge 4v+2$ since $2\cdot3^v\ge4v+2$. By (9), (10) and $s(y)<T2^{\delta(y)}$, we obtain $v<(T/4)2^d$.
- For $2\le x\le v$ we have $v\ge2$ and $x/w\le v/(2\cdot3^v)\le1/9$. If $x=2$, then $s(y)\ge2v$ and $2^{C(x)}(1-x/w)^p\ge4(8/9)^2>2$. If $x\ge3$, then $s(y)\ge v+2$ since $s(x-1)\le x-1$, and $2^{C(x)}(1-x/w)^p\ge8(8/9)^2>4$. Both cases give (8) by (9).
- For $x\ge v+1$, (9) gives $2^d\ge(x/2)^p\ge((v+1)/2)^p\ge v$. The last step holds at $v=1$, at $v=2$ by $p>7/4$ and $3^7>2^{11}$, and for larger $v$ by monotonicity of $((v+1)/2)^p/v$ on $[2,\infty)$. Now use $T>4$.

This proves (8). For $a,b\ge1$, $2^a+2^b\le2^{a+b}$. Combining the nonempty list of positive valuations and using nonnegativity of the other defects gives
$$
K\le\sum_{v>0}v<\frac{T}{4}\sum_{v>0}2^{\delta(w)}
\le \frac{T}{4}\,2^{D_n}.
$$
For stable $n$ and for 1 the inequality is immediate. The set at each cap contains 1 as an input and the possible indices are bounded integers, so its supremum is a maximum. This justifies the strict inequality for the supremum.

Together with [R-0399](../atlas2/T0049-r-seeds/HLAVY.md), for $D\ge9$ this gives
$$
3^{\lfloor D/3\rfloor-1}\le K_{\max}(D)<(T/4)2^D.
$$
The lower bound is quoted from Atlas II. In the product part of the affine separation argument one can also replace the growing digit factors by $s(a)s(b)<T^2 2^\Lambda$ when $\delta(a)+\delta(b)\le\Lambda$. A full optimization of that threshold is outside this claim.

## 3. Sharp restricted constant for powers of two

For $a\ge1$, $b\ge0$ one has
$$
C(2^a3^b)\ge 3b+pa+\log_2 s(2^a)-c_2,\qquad c_2=4-15e.
$$
Equality occurs exactly at $a=15$ for every $b$. This constant is slightly smaller than $c_\infty$.

To see this, first observe a rigidity consequence for **any** integer of weight at least $2^{c_2}$. The reductions (2) and (3) in the main proof are impossible. Their coefficients sum to at most
$$
q=\max\{2(15/28)^{3/2}, (56/55)^2(1+.929)/2\},
\qquad q(59049/59048)^2<1.
$$
Both child weights are at most $T$ at their assigned costs, even for an empty product. The reduction would give weight $<2^{c_2}$. The same reasoning excludes three equal shifts by the factor $\frac12(82/81)^6$. The small-factor and starting-word estimates now force an optimal product of the form
$$
3^j\,2^{15}\prod_i(1+3^{t_i}),\qquad t_i\ge4,
$$
with the multiplicities of §4 of the main proof. This conclusion allows carries. A shift factor is prime to 3, exceeds 4 and is congruent to 2 or 4 modulo 8, hence has an odd prime divisor other than 3. Therefore none occurs in $2^a3^b$. Conversely $2^{15}3^b$ attains the restricted bound by the main theorem. Taking the stable minimum gives the identical lower bound for $C_*(2^a)$ at $b=0$.

This is a logarithmic digit correction to the elementary lower bound. It does not settle $C(2^a3^b)=2a+3b$ ([Altman–Zelinsky, Conjecture 1.3](https://arxiv.org/pdf/1207.4841#page=2)).

## 4. An asymptotic saving on a fixed prime support

Let $P$ be a fixed nonempty finite set of primes excluding 3. Let $m$ run through positive integers supported on $P$. Then
$$
\limsup_{m\to\infty}\ \sup_{b\ge0}
\frac{s(m)}{2^{\delta(3^bm)}}\le \frac T2 .
\tag{11}
$$
Equivalently $\delta_{\rm st}(m)\ge\log_2s(m)-c_\infty+1-o(1)$. The extra unit is asymptotic. It is not asserted for every $m$.

**External input** (`LITERATURE`). [Bugeaud and Kaneko, Corollary 1.5, pp. 3–4](https://arxiv.org/pdf/1704.00432#page=4) gives, for fixed $\varepsilon>0$ and all sufficiently large such $m$, more than $(1-\varepsilon)\ln\ln m/\ln\ln\ln m$ nonzero base-three digits. We use $3\nmid m$. In particular $s(m)\to\infty$. No effective numerical threshold is computed here.

**Proof.** In any optimal product decomposition of $3^bm$ into terminal factors, let $u$ have a largest 3-free part $h=u/3^{\nu_3(u)}$. If $h\le H$ for fixed $H>1$, at least $\ln m/\ln H$ factors have 3-free part bigger than one. Each costs at least $e$ in defect. Consequently the weight is at most $2\log_3(m+1)2^{-e\ln m/\ln H}=o(1)$ for fixed $H$, uniformly in $b$.

For $h\to\infty$, write $3^bm=Mu$ and take an optimal sum $u=x+y$, $x\le y$. If $x\ge R$, (2) bounds the weight by $2T(2/R)^p$. If $x<R$, use $s(Mx)\le s(M)s(x)$ on the small branch and keep the full product on the other. The result is
$$
W(3^bm)\le T\left(2^{-C(x)}(1+x/y)^p+s(x)2^{-\delta(u)}\right).
$$
Here $u\ge h$ and $2^{-\delta(u)}<T/s(h)\to0$ by the main theorem and the external input applied to $h$, also supported on $P$. For fixed $R$ this gives at most $T/2+o(1)$ uniformly in $x<R$ and $b$. Choose $R$ so the first bound is below $T/2$, then $H$ large for the second bound when $h>H$, and finally let $m$ grow for the bounded-$h$ case. This proves (11).

In particular, for $a\to\infty$ uniformly in $b\ge0$,
$$
\delta(2^a3^b)
\ \ge\ \log_2 s(2^a)-c_\infty+1-o(1)
\ \ge\ \log_2\left(\frac{\ln a}{\ln\ln a}\right)-c_\infty+1-o(1).
$$
The last inequality follows by taking $m=2^a$, then letting $\varepsilon$ tend to zero in the asymptotic lower bound. It makes no digit equidistribution assumption.

## 5. Low-defect polynomials

Consider a multilinear polynomial $f=\sum_I a_I\prod_{i\in I}x_i$ with nonnegative integer coefficients in $d$ variables, $A=a_{\{1,\ldots,d\}}>0$, and an assigned cost $c$ with
$$
C(f(3^{k_1},\ldots,3^{k_d}))\le c+3\sum_i k_i
$$
for all sufficiently large exponents. This is the only expression hypothesis needed here. In particular it applies when the cost bound is supplied by a low-defect expression as in [Altman, §4](https://arxiv.org/pdf/1310.2894#page=12). Then
$$
\sum_I s(a_I) < T\,2^{c-3\log_3 A}.
$$
Indeed, take $k_i=2^{i-1}h$ with $h$ large enough to separate all coefficient blocks. Then the digit sum equals the left side exactly. Since $f(3^{\mathbf k})\ge A3^{\sum k_i}$ the assigned defect is at most $c-3\log_3 A$. Apply the strict main inequality at this single substitution. No passage to a limit of strict inequalities is necessary.

The factor $T$ is sharp even at each fixed degree. Use $f=X_r\prod_{i=1}^d(3x_i+1)$ with $c=L_r+4d$. The coefficient digit sum is $2^d s(X_r)$ and $c-3\log_3 A=d_r+d$. The normalized weight is $2^{c_{r+2}}$ and tends to $T$. At arbitrary, possibly overlapping substitutions the ordinary inequality applies directly to the value, with its actual defect.
