# Tests of stronger statements

These examples reconstruct the objections in [D1 and D2](INPUTS.md). Offsets below subtract $3(k+j)$ at outer step $j$ of $a3^k+b$. The formulas and notation are from [PROOF](PROOF.md). The counterexamples refute stronger versions only. Examples invoking small prices have separate evidence below.

## A is eventual for fixed parameters

* The square $(3^m+1)^2$ costs at most $6m+2$. With $a=1,k=2m,b=2\cdot3^m+1$, an onset uniform in $b$ would give $6m+3$. With $a=3^m+2,k=m,b=1$, an onset uniform in $a$ would give the same false prediction by eventual stability at coefficient 1. The square is a cheaper competitor in both readings.
* At $a=b=2$ the eventual price and product label 2 hold at $k=1$. At $k=2$ the price 9 is correct but $20=4\cdot5$ ties $2\cdot10$. A matching value does not certify the full set of roots.
* In the finer width test using actual carry count $R$ and actual span $w$ one needs $k-L>R+w$. At $84=4\cdot21=3^4+3$ we have $L=1,R=2,w=1$. This tight split gives equality and $4\nmid3$. This test differs from the coarser sufficient cutoff in §3.
* At 38,249 the prices $34,37,40,43,46,49,51$ give five initial zeros. The abstract array $f_k(j)=\mathbf1_{\{j<k\}}$ even has every fixed column eventually 1 and every row minimum 0. Monotonicity and pointwise eventual agreement alone cannot justify minimizing over $j$.

## Changing the order or the hypotheses in (4)

**Growing coefficient at the last exponent.** Let $h=1,t=8,a=3^k+4,b=3^{k-1}+4$. For large $k$ both weights are 3, $C_*(a)=3k+2$, $\gamma(a)>3$ and every fixed size cutoff holds. Eight is stable by defect below one. At zero the predicted price would be $6k+5$, yet

$$
a3^k+b=(3^{k-1}+1)(3^{k+1}+4)
$$

costs at most $6k+3$ eventually by A. The final exponent cannot be chosen uniformly over these coefficients.

**No size bound relative to $t$.** For large $\ell$ take $a=3^\ell+11,t=3^{\ell-1}+4,h=1,b=4\cdot3^{\ell-2}+5$. Then $a,t$ are stable, $a>t$, $3\nmid ab$, $s(a)=4,s(b)=5,\gamma(a)>5$. Ignoring dependence on $t$ gives offset $C(a)+5$ at step two. In fact $9b=4a+1$, and $a(3^{k+2}+4)+1$ costs at most $C(a)+3$ in offset for every sufficiently large $k$ after fixing $\ell$. The small prime example $a=79,t=53,h=1,b=44$ similarly has $9b=5a+1$ and offsets $20,20,18$ from the finite recurrence instead of $20,20,20$. The competitor alone refutes the proposed third value since $C(79)=14$ and $s(5)=3$.

**Removing the split penalty.** Put $A=3^\ell+2,a=2A,t=2,h=1,b=2(3^{\ell-1}+1)$. Both weights are 4. In the coefficient-2 recurrence at offset $4\cdot3^j$, a pure path costs 4. The first non-pure multiplier costs at least 2 and leaves a positive offset. If preceded by a subtraction this totals at least 4. Otherwise the remaining offset has weight 2. Thus $C_*(a)=3\ell+4$ eventually, and factoring 2 gives $\gamma(a)=0$. Omitting the margin predicts $3\ell+8$ at step zero. Factoring 2 in the target gives at most $2+C_*(A)+2=3\ell+6$. Conversely $\gcd(a,t)=2$ is permitted at $a=3^\ell+37,t=2,h=1,b=3^{\ell-1}+13$. Here $S=4$, $\gamma(a)>4$ eventually, and (4) gives one drop of size one. This follows analytically even though D2's certified finite comparisons did not exercise a common factor.

**Using an unstable remainder.** Take $t=4\,721\,323$ with verified $C(t)=50,C(3t)=49$. Set $B=3^{26}-1$, $c=3B-t$, $a=3^\ell+c$, $h=1,b=3^{\ell-1}+B$. Then $s(b)=53$, $3\nmid ab$, and $a$ is eventually stable with $\gamma(a)>53$ and bounded weight. Ignoring stability of $t$ predicts $C(a)+51$ at step two. But $(3a)(3^{k+1}+1)+3t$ costs at most $C(a)+50$ in offset. The independent single-event proof allows $t=1$ by a different lower bound.

## The wrong record function

At prime $a=683$, $t=4,h=1,b=229,S=7$ we have $C(a)=22,C(3a)=23$, with $3a$ stable so $C_*(a)=20$. The two true scores are 27 and 27 once available. A running minimum of $L_v(a)$ would give 25 at step two. This illustration needs a separate check since 683 does not meet the general size bound.

For a competitive full multiplier, $w\le9$ and $s(y)\le6$. For $u=0,\ldots,10$, the remainders of $687\cdot3^u$ modulo 683 are $4,12,36,108,324,289,184,552,290,187,561$. At 11 the quotient has weight 8. The quotient test in [DEPENDENCIES](DEPENDENCIES.md) leaves only $u=0,y=1$. The Horner charge in §6 gives at least $22+1+4=27$. A pure path attains 27 for every shift. A general reason for the distinction is that a saving $3q$ after a wait $q$ leaves the ordinary price unchanged, creating no new record. To inherit a unit drop after one step requires size 4 immediately before insertion.

## Which finite premises are used?

The [replays](REPRODUCE.md) supply the displayed finite prices, chains, label offsets and the actual carry example. The offset test at 683 uses stability of 2049, which follows from [Altman, Theorem 9](https://math.colgate.edu/~integers/s45/s45.pdf) by $3^4\cdot107^3<683^3$ and $C(2049)=23,C(107)=16$. The early primes below 107 also follow from that theorem. An independent smaller check for these primes and the 230 family is available as follows.

Let $S_0=\{2,\ldots,106\}\cup\{115,230\}$. This set contains all divisors greater than one of its members. D1's finite recurrence through 512, repeated in [the tests](checks/test_synthesis.py), gives $\delta_C(n)<23/8$ throughout and no saving up to 512 in any such chain.

If $3\nmid y$ and $\delta_C(y)<9/10$, then $y<512$. Indeed each terminal factor $w$ in a tight product expansion has a sum with smaller operand $x\le2\cdot3^{0.3}<3$. For $w\ge32$ the defect increase is at least the minimum of $1-3\log_3(32/31)$ and $2-3\log_3(32/30)$, greater than $9/10$. For $w=2,4$ we have $w=2^{\delta_C(w)/e}$. For $5\le w\le7$ and $x=1$ the gain exceeds $3e$ by using $5/4$. For $8\le w<32$ use $8/7$ to get more than $5e$. For $x=2,w\ge5$ use $5/3$ to get more than $5e$. This gives $w\le2^{\delta_C(w)/e}$ in every case, hence $y<2^9$ since $e>1/10$.

Now the least unstable $n\in S_0$ would be prime to 3 by minimality and stability of 3. At the first saving $m=3^k n>512$ we have $\delta_C(m)<15/8$. A pure power factor forces an earlier saving, and two proper cores of $n$ are stable by minimality so their product cannot save. Thus $m=x+y$ tightly, $x\le y$, with $x\le2\cdot3^{5/8}<5$. Since $3\log_3(513/509)<1/40$, the defect gain forces $x=1$ and $\delta_C(y)<15/8-1+1/40=9/10$. This contradicts $3\nmid y$ and $y\ge512$. This finite reduction is independent of the analytic trajectory theorem and does not reproduce Altman's full minimum-defect classification.
