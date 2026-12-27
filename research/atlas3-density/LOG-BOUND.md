# An unconditional upper bound for first drops in logarithmic density

Write $F_1=\{n\ge1:C(3n)<C(n)+3\}$, with **all** integers as the
population, including multiples of three. For nonnegative $f$ write
$S_X f=\sum_{1\le n\le X} f(n)/n$. Upper logarithmic density is
$\overline d_{\log}(A)=\limsup_{X\to\infty} S_X\mathbf1_A/\ln X$.

**Theorem (PROVEN, hand proof for review).** If
$C(n)\ge \rho\log_3 n$ outside a set of natural density zero, then

$$ \overline d_{\log}(F_1)
 \le \frac{53/2-(6+\log_3 2)\rho}{7}. \tag{30} $$

In particular the elementary $\rho=3$ gives a bound below **0.944**.
Using $\rho=3.06$ from [Konyagin–Oganesyan, Theorem 2](https://arxiv.org/pdf/2603.20876)
(LITERATURE) gives a bound below **0.888**. The elementary result does
not need that paper. Both also bound the **lower natural density** of
$F_1$, hence its natural density if it exists. No upper natural density
conclusion follows from this averaging alone.

## 1. Two budgets for the average savings

For $b=2,3$ set

$$ D_b(n)=C(n)+b-C(bn),\quad G_{b,i}(n)=C(bn)+i-C(bn+i), $$
$$ E_b(n)=D_b(n)+\frac1b\sum_{0\le i<b}G_{b,i}(n)
 = b+(b-1)/2+C(n)-\frac1b\sum_{0\le i<b} C(bn+i). $$

All the savings are nonnegative by multiplication and adding ones.
For integer $X\to\infty$ we have

$$ S_X E_b\le \big(b+(b-1)/2-\rho\log_3 b+o(1)\big)\ln X. \tag{31} $$

Indeed, write $m=bn+i$ in the last sum. Replacing the weight $1/(bn)$
by $1/m$ costs $O_b(1)$ over the entire range, since $C(m)=O(\ln(m+1))$
by the binary construction and the weight difference is $O_b(m^{-2})$.
After cancellation with $S_X C$, the cost to subtract is
$\sum_{X<m<b(X+1)} C(m)/m+O_b(1)$. The exceptional integers in this
interval are $o(X)$ and have total reciprocal weight $o(1)$. On the rest
use $\rho\log_3 X$ (it suffices to take $\rho\ge0$). Their weight is
$\ln b+o(1)$. This proves (31).

## 2. Paying for an immediate drop by a second decomposition

Write $I=\mathbf1_{F_1}$, $R=D_3-I\ge0$ and $G_i=G_{3,i}$.
Since $6n+2=2(3n+1)$,

$$ G_2(2n)\ge C(6n)-C(3n)-1+G_1(n)
 =1-D_2(n)+D_3(n)-D_3(2n)+G_1(n). $$

Use $I(2n)\le1$ and $D_2\le E_2$. Rearranging gives

$$ I(n)+R(n)+G_1(n)
 \le E_2(n)+G_2(2n)+R(2n). \tag{32} $$

For nonnegative $f$ we have $S_X(f(2\,\cdot))\le2S_{2X} f$.
Keep the larger cutoff on the right, since individual savings need
not be uniformly bounded. Adding (32) with reciprocal weights to the
identity $6E_3=6I+6R+2G_1+2G_2$ yields the finite inequality

$$ 7S_X I+5S_X R+3S_X G_1\le 6 S_{2X} E_3+S_X E_2 . \tag{33} $$

Explicitly, the terms $2S_{2X}(G_2+R)$ pay for the right side of
(32) apart from $S_X E_2$. The remaining $6I+4R+2G_1$ can be
restricted from $2X$ to $X$ by nonnegativity. Now divide by $\ln X$,
apply (31), and drop the last two nonnegative terms on the left.
This proves (30). For the rounded bounds, $\log_3 2>41/65$ follows
from $2^{65}>3^{41}$. Partial summation gives
$\underline d(F_1)\le\underline d_{\log}(F_1)\le\overline d_{\log}(F_1)$
by integrating the eventual lower bound on $F_1(t)/t$. $\square$

## 3. Implication and limitation for eventual instability

Let $V=U\setminus F_1$. Equation (30) with the literature input implies
that if $U$ has natural density 1, then $\underline d_{\log}(V)>0.112$.
Indeed $S_X\mathbf1_V=S_X\mathbf1_U-S_X I$ and the first term divided
by $\ln X$ would tend to 1. The same implication with 0.056 follows
elementarily. More generally, if $\overline d_{\log}(V)<1-B$ with $B$
the right side of (30), then $\overline d_{\log}(U)<1$.

The crucial uncontrolled quantity is the density of **delayed** first
drops. Neither the finite scans nor this inequality prove that it is
small. In particular 0.888 is **not** an upper bound for $U$, for
$\overline d(F_1)$, or for the fraction conditional on $3\nmid n$.
