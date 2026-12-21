# Secondary results and disposition

Numbering C0–C22 follows the [ledger](CLAIMS.md). Use $C,I,P_*,s,e,F,\gamma$ from [PROOF](PROOF.md). Literature keys refer to [PRIORITY](PRIORITY.md). These arguments are separate from the proof of E.

## 1. Quantitative theorem B

**PROVEN.** For any prescribed $h,G\ge1$ there are infinitely many $n$ with zero savings before $h$ and saving at least $G$ at $h$. Moreover on one sequence tending to infinity both $K(n)$ and $\Delta(n)$ are $\Omega(\log\log n)$. The quantitative part is a useful optional appendix. The qualitative part is subsumed by §5 of E, which also prescribes the exact tail. No requirement $3\nmid n$ or exact later profile is made in this size estimate.

Here is a verification of the quantitative route. For large $m$ and **one** chosen $1\le h\le m/1000$, take a prime $p\in[3^{m-1},3^m)$ such that

$$
\delta(p)\le .98m,\qquad s(\lceil p/3^h\rceil)\ge .99m .
$$

One can simultaneously impose $s(p+t)\ge .99m$ for a fixed number of shifts $|t|\le2m$. To see this, on all padded base-2 or base-3 strings of length $L$ the fourth centered moment of weight is $O(L^2)$. In the expansion every term with a singleton index vanishes by independence and centering. Only fourth powers and paired indices remain, with bounded expectations. Deviations of size at least a fixed proportion of $L$ therefore discard a fraction $O(L^{-2})$.

* For the binary condition take $L=\lceil m\log_2 3\rceil$. Except for $O(3^m/m^2)$ integers, $s_2(p)\le .501L$. Binary Horner cost is at most $2L+s_2(p)$. Since $3^{22}<2^{35}$ and $2.501(35/22)<3.98$, subtracting $3(m-1)$ leaves at most $.98m$ for large $m$.
* For each shift use $m+1$ ternary digits and translate the exceptions back injectively. For the ceiling use $m-h+1$ digits with mean at least $.999m$, allowing at most $3^h$ preimages. The same $O(3^m/m^2)$ exceptional count follows. There is no union over all possible shifts or all $h$.
* By the prime number theorem, e.g. A. Selberg, [*An elementary proof of the prime-number theorem*](https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf), Ann. Math. 50 (1949), 305–313, equations (1.1)–(1.2), there are $\gg 3^m/m$ primes in this interval. Removing every exceptional integer still leaves primes. Digit independence on primes is unnecessary.

Set $b=\lceil p/3^h\rceil$, $r=3^h b-p$, $n=p3^k+b$. Then $1\le r<3^h$, $3^{h-1}b<p$ for large $m$. For $0\le j<h$ A at the prime coefficient gives the exact common offset $C_*(p)+s(b)$. At $h$, $p(3^{k+h}+1)+r$ has offset at most $C(p)+1+C(r)$. As $\Delta(p)\le .98m$ and $C(r)\le1+3\lfloor\log_2 r\rfloor\le1+5h$, the first saving is at least $.01m-2-5h$. This proves the fixed-$h,G$ assertion by taking large $m$ first and then varying $k$.

For the size assertion choose $h=\lfloor m/1000\rfloor$. The last bound is at least $.005m-2$. In the recursion at offsets below $p$ all products use only powers of 3. Throughout, $D=2+10m$ bounds the needed defects by binary construction, including at the base. With $M,T,V$ as in §2, take

$$
k_0=10(M(D)+T(D)+V(D)+m+1),\qquad k=k_0+m.
$$

Indeed $L<m$, $\log_3(p+b')<m+1$ at every $0<b'<p$, $B(D)\le T(D)$, so $k_0$ exceeds every one-step separation, ordering and base threshold. Only divisions reduce the exponent and their total exponent along a path is at most $\log_3 b'<m$ from positive starting offset $b'$. Subtractions only reduce the offset. This includes all the earlier columns starting at $k+j$. Therefore this $k$ works simultaneously and is $\exp(O(m))$. Since $\log\log n=O(m)$, both claims hold on the same sequence. There is no assertion of a sharp growth rate.

## 2. Exact adjacent differences

**PROVEN.** For each integer $g\ge-1$ infinitely many $m\ge2$ have $C(m-1)-C(m)=g$. No lower integer is possible by adding 1. This is worth a short corollary if space permits. The following D3 route is shorter than the high-penalty construction of C and uses only coefficients 1 and 2.

For $c=1,2$ induction on $b$ gives $F(c,b)\ge C_*(c)+s(b)/c$. At zero this is equality. For a sum use $C(x)\ge s(x)$ and subadditivity of weight. For $d=3^r u$ with $u\mid c$ use $s(b)\le u s(b/d)$ and $C(d)-3r+C_*(c/u)\ge C_*(c)$. This proves the induction. In fact the same argument works for general $c$ using $s(u)\le u$. We need only $C_*(1)=0$, $C_*(2)=2$, the latter from the integral lower bound.

For fixed $g\ge0$ put $h=g+1$, $u=k+h$ and $m=3^h(2\cdot3^k+1)$. For all sufficiently large $k$, A gives $C(m)\ge3u+2+1/2$ at offset $3^h$, hence at least $3u+3$ by integrality. The displayed product attains it. At offset $3^h-1$ the same argument gives $C(m-1)\ge3u+2+h$. Equality holds by

$$
m-1=2\left(3^u+(3^h-1)/2\right),
$$

starting at $3^k$, performing $h$ triplings each followed by an increment and finally doubling. Subtraction gives $g$. For $g=-1$ take $m=3^k+1$, $k\ge1$. The onset matters, since $h=3,k=2$ gives $C(512)=C(513)=18$.

C's alternative takes $c=1+\sum_{i=1}^g3^i$, $a=3^\ell+c$ stable with $\gamma(a)>g+1$. Then $s(a-1)=g+1$. At offsets $a-1,a$, proper factors cannot win, the full factor is unavailable at the first and attains $C(a)+1$ at the second. This proves the same result at $m=a(3^k+1)$. Both arguments are valid. The D3 comparison is a later deduction, with no evidence it was published previously in this form.

The weaker limsup in VL Conjecture 1 already follows from W. The weight of $3^k-1$ is $2k$, incompatible with bounded defect. Quantitatively §2 gives

$$
C(3^k-1)-C(3^k)\ge e\log_2(2k)-3\log_3(3^k/(3^k-1)).
$$

This does not locate first occurrences of exact differences.

## 3. Cheaper multiples and prime powers

**PROVEN.** For fixed $d\ge2$, $C(n)-C(dn)$ is unbounded above. For $d=3^r$, use a single arbitrarily large first drop, giving $G-3r$ exactly. A large total saving alone could have been spread over many later events. For $d=3^r q$, $q>1,3\nmid q$, let $L$ be the order of 3 modulo $q$, $A=(3^L-1)/q$ and

$$
n_t=(3^{tL}+q-1)/q=1+A\sum_{i=0}^{t-1}3^{iL}.
$$

Since $A+1<3^L$, $s(n_t)=s(A+1)+(t-1)s(A)$ diverges. Its defect diverges by §2 or W. But $dn_t=3^r(3^{tL}+q-1)$ has bounded defect by construction. The price difference equals the defect difference minus $3\log_3 d$. This D3 proof avoids prime counting. Treat this as context, with the priority limitation for cheaper multiples in [PRIORITY](PRIORITY.md).

For $E_{\mathrm{add}}(n)=\sum_{p^v\parallel n}C(p^v)-C(n)$ and $3\nmid n$, one has $E_{\mathrm{add}}(3^j n)-E_{\mathrm{add}}(n)=\sum_{i=1}^j d_i(n)$. This follows by cancellation and the price of $3^j$. Even $3^k+1$ gives unbounded excess by §9, since each prime power has defect at least $e$ and the whole has defect below one. This is only a side consequence concerning VL §4.2.

## 4. Unique additive roots

**PROVEN.** A fixed $t\ge1$ is the smaller operand in the unique optimal root, a sum, of infinitely many composite targets greater than $2t$ precisely when it is solid, meaning it admits no tight sum. Necessity follows by regrouping a tight decomposition of $t$. For sufficiency choose $3\nmid c>0$ with $s(c+t)>1+C(t)$. Take $c+t$ with many high ones and a units digit different from $t\bmod 3$. Then for large $\ell$, $a=3^\ell+c>t$ is stable with $\gamma(a)>1+C(t)$ and $s(a+t)>1+C(t)$.

In the recursion at offset $a+t<2a$ a pure path and a proper-factor path each cost more than $C(a)+1+C(t)$. Before the full multiplier no division by three is possible because the offset would fall below $a$. Exactly $t$ must be subtracted in chunks. The remaining offset is 1 at coefficient 1. Thus the exact price at $a(3^k+1)+t$ is eventually $3k+C(a)+1+C(t)$ and the possible first subtractions are $t$ and all $0<x<t$ with $C(x)+C(t-x)=C(t)$. A fixed prime other than 3 dividing one sufficiently large term persists on a progression by §9, giving infinitely many composite targets. Such a divisor exists since the 3-adic valuation eventually equals $\nu_3(a+t)$.

The prime-coefficient version from C follows under $p>\max(3,t)$, $s(p+t)>1+C(t)+\Delta(p)$ by the same path test with full multiplier cost $C(p)$ and no proper core divisor. Such primes exist by §1. The nonprime route of D3 is simpler for just the equivalence. Reserve this result for separate work.

## 5. Stable separation for restricted addition

**PROVEN arithmetically.** For $N_k=73\cdot3^k+79$, eventually in $k$ simultaneously for $j\ge0$,

$$
C(3^jN_k)=3(k+j)+19,\qquad I(3^jN_k)=3(k+j)+20 .
$$

The first price at $j=0$ is **already announced** in AR23. The following checks the additional claims without attributing priority for them.

The prime 73 has both stable and ordinary prices 13 in both grammars by $8\cdot9+1$ and the following lower bound. If a multiple $73\cdot3^j$ had price at most $12+3j$, its defect would be less than $3e$ since $73>72=8\cdot9$. Any tight sum at a value at least 5 contributes an increase greater than $3e$ by considering smaller operand 1, 2 or at least 3. The lower bounds are $1-3\log_3(5/4)$, $2-3\log_3(5/3)$ and $3-3\log_3 2$, respectively. Terminal factors under tight products could then only be 2, 3 or 4, impossible. Also 6 has price 5 and no tight sum by direct inspection. The prime test in §4 with $s(79)=7$ proves uniqueness of the ordinary additive root with smaller operand 6 at $j=0$.

At any shift the pure path costs 20 in offset. On a path using a first multiplier $73\cdot3^v$, the reconstruction of PROOF §6 starting at $79\cdot3^j$ gives $79\cdot3^u=73y+w$, $u\ge0$, $1\le w\le\sum x_i$, and cost at least $13+s(y)+\sum P(x_i)$. This uses only $79<146$ and $73\nmid79$ for the exponent and positivity steps. An ordinary price at most 18 forces $\sum C(x_i)\le4$, hence $\sum x_i\le4$ by the size of their sum. An increment price at most 19 forces at most five unit subtractions. In either case $w\le5,s(y)\le5$. The remainders for $u=0,\ldots,6$ are $6,18,54,16,48,71,67$. At 6 the quotient is 788 of weight 6, and subsequent quotients append digits. No such path exists. Using $73(3^k+1)$ followed by a five-leaf 6 or six increments gives the matching upper bounds by tripling. Uniformity in A completes the argument. Neither the exact onset nor stability at $k=21$ follows.

### Unbounded stable gap

Here is a short variant in this synthesis using the tools already required for E. It avoids auxiliary prime selection. Fix an integer $m\ge1$, put $t=2m$, and choose $c>0$ prime to 3 with $s(c+t)>m$ as in §4. Let $a=3^\ell+c$ with $\ell$ so large that $a>t$, $s(a+t)>m$, $I_*(a)=C_*(a)=C(a)=3\ell+s(c)$ and $\gamma(a)>m$. Set $W=1+s(c)$, $B=\lceil m/3\rceil$. Require also $a>3^B$ and $a\ge t3^{B+\lfloor Wm/2\rfloor}$. This is possible by PROOF §4 with coefficient 1 in the two grammars.

At $N=a3^k+a+t$, consider the increment recurrence at offset $3^j(a+t)$ for arbitrary $j$. Pure paths exceed $C(a)+m$ in offset. Proper-factor paths also exceed this since $I_*\ge C_*$ on each factor and $\gamma$ is measured from $C_*(a)=C(a)$. A competitive full multiplier would require

$$
(a+t)3^u=ay+w,\qquad 1\le w\le\sum_i x_i,\qquad
s(y)+\sum_i x_i\le m ,
$$

where each $x_i=1$. Indeed the first full multiplier has cost at least $I_*(a)$, the remaining coefficient is 1, and $a+t<2a$, $a\nmid3^u t$. These are exactly the pre-charge inequalities of PROOF §6 with initial exponent $j$ and budget $m$. In particular $w\le3^{(m-s(y))/3}$ by the formula for the sum of the subtractions. The quotient argument there, which uses only these inequalities, $s(a)\le W$ and the two size conditions, forces $y=3^u$. Now $w=t3^u\ge2m$ contradicts the budget. This step uses no stability of $t$ or identity (4) at delay zero.

Hence for all sufficiently large $k$, A gives $I_*(N)\ge3k+C(a)+m$. The unrestricted expression $a(3^k+1)+t$ gives $C_*(N)\le3k+C(a)+1+C(2m)$. Their difference is at least $m-1-C(2m)\to\infty$.

The original C route also works. In §1 take $t=2m$, exclude all primes dividing $t3^u-w$ for $0\le u\le3m^2$, $1\le w\le m$. These $O(m^3)$ positive integers have $O(m^2)$ bits each so exclude only $O(m^5)$ primes. A cheaper increment offset than $3\log_3 p+.99m$ would need the full multiplier and $w,s(y)\le m$. For $z=y-3^u$ we have $0<z<3^u$ and $pz=t3^u-w$. Above the excluded range the last $u$ digits have weight $2u-s(w-1)>2m^2$, contradicting $s(p)s(z)\le2m^2$. The ordinary upper construction leaves a gap at least $.01m-1-C(2m)$.

**PROVEN implication under an external premise.** AR24 §4.2 relates equality of two compact sets, denoted $H,K$ there, to equality of the stable cost functions. Given that identification the price separation implies $H\ne K$. No independent reconstruction of those compact-set axioms is claimed. Keep this topic out of the trajectory paper.

## 6. Other consequences and limits

* **Many prime divisors.** Include PROOF §9 as a short corollary. Its progression argument uses the entire eventual family and gives infinitely many inputs for each fixed lower bound on the number of distinct primes.
* **Prime inputs.** Remain conjectural. A prime coefficient, large stable factor penalty, and primality of the final input are different properties. Even if a chosen family is always composite, this cannot refute existence on other families. The observed prefixes do not certify tails or infinitely many primes.
* **A stable prime coefficient.** For stable prime $p>3$ with $3^h\mid p+1$ and $s(p+1)>2$, the proof of PROOF §5 works with $a=p,b=(p+1)/3^h$. It gives a sole drop $s(p+1)-2$ at $h$. The additional restriction $3\nmid b$ requires exact 3-adic order $h$. No supply of stable primes in these classes is assumed by E.
* **Integer certificate.** With $r=\lfloor\log_2(s(n)^{32})\rfloor$, §2 and $3^e=9/8$ imply $3^{32C(n)}8^r\ge n^{96}9^r$. Failure excludes a trial budget. Success does not supply an expression. Keep with the data project.
* **Fermat masks (implication only).** Let $F_i=2^{2^i}+1$ and $Q(m)$ multiply the factors selected by the bits of $m>0$. If the full $j$-bit product achieves its construction cost $2(2^j-1)+j$, each nonempty submask must cost $2m+s_2(m)$ and all bipartitions give tight cuts by substitution. Distinct cuts follow from pairwise coprimality via $\prod_{i<l}F_i=F_l-2$. Regrouping twos in the largest factor similarly forces $C(2^r)=2r$ for $1\le r\le2^{j-1}$. When bit zero is absent from a submask, any actual tight divisor $d>1$ of its product, including the product itself, must satisfy $C(3d)=C(d)+3$ by using the free factor $F_0$. This conditional statement concerns only one tripling. It uses no gcd closure. The project conjecture H-0003 remains undecided here.
