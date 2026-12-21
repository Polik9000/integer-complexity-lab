# Applications of the affine root theorem

**PROVED (PROVEN), analytic proofs subject to review.** Write $C$ for ordinary leaf cost, $I$ for the version allowing only increments and products, $P_*$ for stable cost, $K_P$ for the first index at stable cost and $s$ for ternary digit sum. Use [Theorem A and its corollary](RIGIDITY.md) throughout. The statements below do not assume any atlas price, heuristic primality model or equidistribution of primes.

## A supply of coefficients

Let $m$ run through large integers. There are $\gg 3^m/m$ primes p in $[3^{m-1},3^m)$ by the prime number theorem. We can impose the following conditions simultaneously, omitting only $O(3^m/m^2)$ candidates before even restricting to primes.

1. $C(p)-3\log_3 p\le .98m$.
2. $s(p+t)\ge .99m$ for any **fixed number** of prescribed integer shifts $|t|\le 2m$, possibly depending on m.
3. $s(\lceil p/3^h\rceil)\ge .99m$ for a prescribed $1\le h\le m/1000$, also allowed to depend on m.

Indeed among all padded strings of length L in base 2 or 3 the digit sum has fourth centered moment $O(L^2)$. Expand the fourth power of the sum of independent centered digits. Terms with a singleton index vanish, and the remaining single-index and paired terms have bounded expectation and number $O(L^2)$. Thus deviations by any fixed positive multiple of L discard $O(1/L^2)$ of the strings. For (1), pad to $L=\lceil m\log_2 3\rceil$ and use the binary Horner construction at cost at most $2L+s_2(p)$. Except for the stated set, $s_2(p)\le .501L$. Since $3^{22}<2^{35}$ and $2.501\cdot35/22<3.98$, subtracting $3(m-1)$ gives (1) for large m. For (2) pad to $m+1$ ternary digits and translate back injectively. For (3) pad to $m-h+1$ digits, whose expected weight exceeds the cutoff by at least $.009m$. Each output has at most $3^h$ preimages. The same exceptional-count bound follows. A finite union suffices. In all applications $C(p)-C_*(p)\le .98m$ follows without assuming p stable.

## Theorem B • arbitrarily late and arbitrarily large first savings

For any integers $h,G\ge1$ there are infinitely many n such that
$$
 C(3^j n)=C(n)+3j\quad(0\le j<h),\qquad C(3^h n)\le C(n)+3h-G.
$$
In particular **both** $K_C(n)$ and $\Delta(n)=C(n)-C_*(n)$ are unbounded, even simultaneously. This answers the boundedness part of Altman's Question 2.5. It does not give a density.

**Proof.** Choose m large, $h\le m/1000$, and p as in (1),(3). Put $b=\lceil p/3^h\rceil$, $r=3^h b-p$. Then $1\le r<3^h$ by primality and $3^{h-1}b<p$ for large m. Fix this choice before increasing k. For $n=p3^k+b$ and each $0\le j<h$ the prime case of Theorem A gives, simultaneously for all sufficiently large k,
$$ C(3^j n)=3(k+j)+C_*(p)+s(3^j b)=3(k+j)+C_*(p)+s(b). $$
At j=h the construction $p(3^{k+h}+1)+r$ costs at most $3(k+h)+C(p)+1+C(r)$. Binary construction gives $C(r)\le1+3\lfloor\log_2 r\rfloor\le1+5h$. The first saving is therefore at least
$$ s(b)-(C(p)-C_*(p))-1-C(r)\ge .01m-2-5h. $$
Take m large compared to the prescribed h and G. All sufficiently large k give distinct witnesses. The strict change at h implies $K_C(n)\ge h$ by monotonicity of the normalized prices. The stable price can only be lower. This proves the claim.

**Size refinement.** Along an infinite sequence both quantities are $\Omega(\log\log n)$. Take $h=\lfloor m/1000\rfloor$, giving saving at least $.005m-2$. To justify the size of k, trace only the ordinary recursion with $a=p$, offsets $0\le b' <p$. All defects needed in Section 3 of the proof of A are bounded by $D_0=2+10m$ by binary construction, as is the defect at p. The quantities M,T,V there are $\exp(O(m))$. For instance
$$ k_0=10(M+T+V+m+1) $$
suffices for the one-step separations and operand order at every positive offset since $L<m$, $\lfloor\log_3 p\rfloor<m$, and the digit sum after subtracting a positive number at most T from $3^k$ is at least $2k-2T$. At zero offset the bound V suffices. Along a recursion path only divisions by $3^r$ reduce the exponent, with total r at most $\log_3 b' <m$ for positive starting offset, since subtraction only reduces it. Hence $k=k_0+m$ suffices throughout, and $\log\log n=O(m)$. No claim that these cutoffs are practical is intended.

**Two elementary consequences.** With fixed integer $d\ge2$, take primes satisfying (1) and $s(\lceil p/d\rceil)\ge .99m$ by the same fourth-moment argument (bounded preimages). Now $b=\lceil p/d\rceil$ and $dn=p(d3^k+1)+(db-p)$ give unbounded $C(n)-C(dn)$ by the same subtraction, with constant extra costs depending only on d. Also
$$ C(3^k-1)-C(3^k)\ge e\log_2(2k)-3\log_3(3^k/(3^k-1)) $$
by the digit bound. In particular adjacent drops are unbounded (Arias de Reyna–van de Lune, Conjecture 1). The latter qualitative fact also follows from the known finite polynomial covering for every bounded defect, since such a covering bounds ternary weight. No priority claim is made for it. At a fixed prime p, the analogous price cliff at $p(3^k+1)$ is eventually $s(p-1)+C_*(p)-C(p)-1$ **if** $F_C(p,p)=C(p)+1$. This condition holds for stable p, since paths avoiding the factor p pay at least $C_*(p)+s(p)$.

## Theorem C • exactly which sole additive roots are possible infinitely often

For a fixed $t\ge1$, there exist infinitely many **composite** integers $n>2t$ whose only unordered optimal root is $t+(n-t)$ if and only if t is solid (no tight sum, including 1 as vacuously solid). For every fixed t there is in fact an exact eventual list at a suitable prime p.

**Proof.** If t has a tight sum, associativity gives another optimal root with a strictly smaller operand. Conversely choose any prime $p>\max(3,t)$ satisfying
$$s(p+t)>1+C(t)+C(p)-C_*(p).$$
Such primes exist by (1),(2). Consider the offset recursion at $a=p,b=p+t<2p$. A path avoiding a product label divisible by p pays at least $C_*(p)+s(p+t)$ by the same digit accounting as in Theorem A. A path using p cannot previously divide by 3 (the remaining offset would be below p). It must subtract exactly t in chunks and divide by p at offset p, leaving $(a,b)=(1,1)$ at cost offset 1. Its least possible total is $C(p)+C(t)+1$, attained with a single subtraction. Thus all sufficiently large k have
$$C(p(3^k+1)+t)=3k+C(p)+1+C(t).$$
All tight roots add t or add some $0<x<t$ with $C(x)+C(t-x)=C(t)$. Indeed any first chunk in a minimum-cost sum of chunks must satisfy that equality, and each equality gives such a path. This proves uniqueness in the solid case.

Finally fix one sufficiently large index $k_0$ where the value has a prime divisor $q\ne3$. Such an index exists since its 3-adic valuation eventually equals the fixed valuation of $p+t$ while its size grows. The subsequence $k\equiv k_0\pmod{q-1}$ retains this divisor, including the case $q=2$. All later members are composite. This finishes the proof. Powers $3^i$, $i\ge2$, are unbounded solid choices by the defect increment at sums.

## Theorem D • stable separation of the two grammars

For all sufficiently large k and **all** $j\ge0$, with $N_k=73\cdot3^k+79$,
$$ C(3^jN_k)=3(k+j)+19,\qquad I(3^jN_k)=3(k+j)+20. $$
At j=0 the only optimal ordinary root adds 6. Moreover $I_*(n)-C_*(n)$ is unbounded on the positive integers.

### A path calculation for outer factors

Let $p>3$ be prime, $1\le t<p$. At fixed j apply A with coefficient p and initial offset $B=3^j(p+t)$, using exponent $k+j$. On a path without a p-containing product, the offset cost is at least $P_*(p)+s(p+t)$. Otherwise consider the first label $p3^v$. All earlier multipliers are powers of 3. Let r count the total exponent of 3 divided out through this label, including v. Let $x_i$ be the earlier subtractions and $r_i\le r$ the exponents divided out before them. If y is the remaining offset then
$$3^j(p+t)=p3^r y+\sum_i 3^{r_i}x_i.$$
Since $y\ge1$ and $p+t<2p$, $r\le j$. Set $u=j-r$, $w=\sum_i3^{r_i-r}x_i$. Then
$$ (p+t)3^u=p y+w,\qquad 1\le w\le\sum_i x_i.$$
Here w is an integer by the equation and cannot vanish since p does not divide the left side. After the label, the coefficient is 1. By A the remaining cost offset is $s(y)$. The whole offset is therefore at least
$$P_*(p)+s(y)+\sum_i P(x_i),$$
since $P(p3^v)-3v\ge P_*(p)$ and the pure powers have zero offset. All calculations are in the finite recursion for fixed j. Section 2 of [the proof of A](RIGIDITY.md) permits minimizing these eventual bounds over j.

### The case 73

The prime 73 has $C_*(73)=I_*(73)=C(73)=I(73)=13$. The construction $8\cdot9+1$ suffices above. For the lower bound a price at most $12+3j$ at $73\cdot3^j$ would give defect less than $3e$ since $73>72=8\cdot9$. Any tight sum at a number at least 5 contributes more than $3e$ above the larger child's defect. For smaller operand 1, 2 or at least 3, use respectively $1-3\log_3(5/4)$, $2-3\log_3(5/3)$ and $3-3\log_3 2$, each greater than $3e$. A full expansion of tight product roots would therefore have terminal factors only 2, 3 or 4, impossible here. Also $C(6)=5$ by $2\cdot3$ and the general lower bound. It is solid by checking 1, 2, 3 as smaller summands. Since $s(79)=7$, Theorem C gives the ordinary unique root at j=0.

Without the prime label the offset is at least 20. With it, consider a possible ordinary offset at most 18 or increment-only offset at most 19. In the first case $\sum C(x_i)\le4$, hence $\sum x_i\le4$ by the cost bound applied to their sum. In the second, each $x_i=1$ and $\sum x_i\le5$. In both cases $1\le w\le5$ and $s(y)\le5$. Since $79\cdot3^u=73y+w$, we have $y=\lfloor79\cdot3^u/73\rfloor$. Its ternary weight is nondecreasing in u, since each step appends one digit. The first seven remainders for $u=0,\ldots,6$ are $6,18,54,16,48,71,67$. At $u=6$ the quotient is 788 with digit sum 6. Thus neither case is possible. Matching upper bounds for every j are given by $73(3^k+1)+6$ with a five-leaf 6 or with six increments, then multiplication by $3^j$ when needed. The stable minimum and the j=0 cost coincide in each grammar, proving the simultaneous assertions. This does **not** locate the threshold or settle the specific index 21.

### Unbounded stable gap

For large m take $t=2m$ and p satisfying (1),(2). Additionally exclude primes dividing any
$$t3^u-w,\qquad 0\le u\le 3m^2,\quad 1\le w\le m.$$
This excludes only $O(m^5)$ primes. There are $O(m^3)$ positive integers listed, each of bit length $O(m^2)$. Hence admissible primes still exist.

In the increment grammar, paths without p cost at least $3\log_3 p+.99m$ in offset. Suppose a path with p has offset less than this. The path calculation gives $w\le m$ and $s(y)\le m$. We have $y=3^u+z$ with $0<z<3^u$, since $w<t<p$. Thus $s(z)\le m$ and
$$ pz=t3^u-w,\qquad s(pz)\le s(p)s(z)\le 2m^2.$$
If $u>3m^2$, the last u ternary digits have sum $2u-s(w-1)>2m^2$, impossible. For smaller u the prime was excluded. Consequently the stable restricted offset is at least $3\log_3 p+.99m$. The unrestricted construction costs at most $C(p)+1+C(t)$ in offset. For each such fixed p and all sufficiently large k the stable gap is at least $.01m-1-C(2m)$, tending to infinity by binary construction. This proves D.

**Scope for compact sets.** Arias de Reyna, §4.2, identifies equality of the two compact sets H and K there with equality of these stable complexities. Thus the prices above entail $H\ne K$ under that identification. The present proof of separation concerns the two cost functions directly. It does not reconstruct the compact-set axioms for H or rely on their validity.
