# D2 · Audit of the transition and quantifiers

Target [PATTERNS.md at 48f5a47](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/PATTERNS.md). Line numbers below are for that file unless stated otherwise. [RIGIDITY-CHECK.md](RIGIDITY-CHECK.md) treats the underlying theorem A separately, including the two grammars, all root ties and the order of the stable minimum. The examples that break stronger readings are in [COUNTEREXAMPLES.md](COUNTEREXAMPLES.md).

Let $L_j(n)=C(3^jn)-3j$, $C_*(n)=\min_{j\ge0} L_j(n)$, $K(n)$ the first minimizing index and $\Delta(n)=C(n)-C_*(n)$. Write $s$ for ternary digit sum. Use A with $F(a,0)=C_*(a)$. A path is one sequence of labels of that finite recurrence down to offset zero. Costs on labels are **ordinary** and the terminal cost is stable. The argument must cover every minimizing path, including ties.

## Attack 1. Hide a factor in a competing root (lines 13–39)

Multiplying two minimizing multiples gives $C_*(df)\le C_*(d)+C_*(f)$, including 1. Also $C_*(3^v d)=C_*(d)+3v$ by deleting a finite prefix of an eventually constant sequence. Thus for $b>0$

$$C_*(a)\le F(a,b)\le C_*(a)+s(b).$$

For the lower bound induct on b. A product by $3^v d$ with $3\nmid d$ has label cost $C(3^v d)-3v\ge C_*(d)$ and leaves coefficient $a/d$. For the upper bound subtract units and divide by 3. Among paths with only pure powers as multipliers the upper bound is exact, since $C(x)\ge s(x)$ and $s(x+b')\le s(x)+s(b')$. A first non-pure multiplier involving $1<d<a$ forces at least $C_*(d)+C_*(a/d)\ge C_*(a)+\gamma(a)$ even if every subsequent choice is optimal. A strict margin above S excludes all such ties. For the price alone a margin equal to S would already prevent a strict improvement.

For $N=a3^k+b$ a hypothetical proper split within H of $C_*(N)$ has bounded product of digit sums, with the bound independent of k at fixed $a,b,H$. The smaller factor d divides both $b$ and $a3^k$ by the block proof in [RIGIDITY-CHECK.md](RIGIDITY-CHECK.md). If $3\nmid b$ and $b<a$, then $1<d<a$ and $d\mid a$. The possible d form a **fixed finite set**. The stable version of A and the two bounds just proved give, eventually for every such d,

$$
C_*(d)+C_*(N/d)-C_*(N)
\ge C_*(d)+C_*(a/d)-C_*(a)-s(b)
\ge\gamma(a)-s(b).
$$

If the right side exceeds H there is no such split. If the set is empty, the contradiction occurs already at divisibility. This verifies (2) with common factors allowed. In (3), $N=3^\ell+c$ with $3\nmid c$, separation alone excludes any fixed slack. For **each** fixed $c>0$, A gives $F(1,3^j c)=s(c)$ for every fixed j. The uniform first-minimum bound for this family gives eventual stability at price $3\ell+s(c)$. This last price statement does not require the margin lemma.

## Attack 2. Bypass the running minimum (lines 49–96)

Fix $h\ge1$, stable $t>0$, $W\ge s(a)$, $S=s(b)$ with $a>t$, $3\nmid a$, $3^h b=a+t$ and $\gamma(a)>S$. The following is an explicit sufficient extra size condition on **a** for (4). The threshold for k will still depend on the chosen pair. Put $B=\lceil S/3\rceil$ and require

$$
a>3^B,\qquad a\ge t\,3^{B+\lfloor WS/2\rfloor}.
\tag{D2}
$$

For fixed j the object to minimize is $F(a,3^j b)$, after subtracting $3(k+j)$ from the price at $3^j N$. The pure path realizes $C_*(a)+S$. For $0\le v\le j-h$, using
$3^{h+v}N=(3^v a)(3^{k+h}+1)+3^v t$
and then tripling gives at most $1+C(t)+C(3^v a)$. These are upper bounds. The issue is the opposite inequality.

**Follow the first non-pure label.** A competitive path has price at most $C_*(a)+S$. By Attack 1 it either uses only pure powers, or the first other label is $3^v a$. For $j<h$ the offset is below a, excluding the label. Otherwise let r be the cumulative exponent divided out through this label, $r_i$ the exponent already removed before a preceding subtraction $x_i$, and y the offset left by the label. Then

$$
3^{j-h}(a+t)=3^r a y+\sum_i3^{r_i}x_i,\quad
0\le r_i\le r-v,\quad y\ge1.
$$

The positivity of y follows from exact division of a positive offset. Since $a+t<2a$, $r\le j-h$. With $u=j-h-r$, the weighted remainder
$w=3^u(a+t)-ay=\sum_i 3^{r_i-r}x_i$
is an integer, even though its individual summands may not be integers. It is positive because $a\mid3^u t$ would imply $a\mid t$. This uses only $3\nmid a$ and $0<t<a$. Common factors with t are harmless here. The full label costs at least $C_*(a)$, and $F(1,y)=s(y)$. Thus

$$
s(y)+\sum_i C(x_i)\le S,\qquad
1\le w\le\sum_i x_i\le3^{(S-s(y))/3}.
$$

The last step builds the sum of all $x_i$ by additions. It does not bound the sum by the maximum individual operand.

**Force the quotient uniformly.** By (D2) we have $w<a$, hence $y=\lfloor3^u(a+t)/a\rfloor=3^u+z$ with $0\le z<3^u$. If $z>0$ then $t3^u=az+w>a$ and $u>B+\lfloor WS/2\rfloor$. Also $s(z)=s(y)-1$ since the leading unit is separate. Reading the last u digits of $az=t3^u-w$ gives

$$
WS\ge s(a)s(z)\ge s(az)\ge2u-s(w-1)\ge2u-2B>WS.
$$

The strict final inequality holds also for odd integral $WS$ and for real W. This proves $z=0$, with no threshold depending on j, v, r or the number of earlier subtractions.

**Alternative certificate for concrete a.** If $a^3>3^{S-1}$, the only possible $y,w$ are the Euclidean quotient and remainder of $(a+t)3^u$ by a. Enumerate these for increasing $u\ge0$. Reject a rival $y\ne3^u$ whenever $w^3>3^{S-s(y)}$. Stop when $s(y)\ge S$, which also excludes all later u. The quotients append one ternary digit at each step. The weights grow without bound because $t/a$ is nonzero and nonterminating in base three. Indeed $a\mid 3^u t$ is impossible. A surviving rival makes this test inconclusive. The test only replaces (D2), leaving the other assumptions in force. See [offsets.py](offsets.py) and the example at 683.

**Charge the other summand.** Now $y=3^u$ and
$t3^{u+r}=\sum_i3^{r_i}x_i$.
Start at the highest occupied exponent, group additions at equal exponents and multiply by three down to exponent zero, including any final empty positions. This costs at most $\sum_i C(x_i)+3(r-v)$. There is at least one summand. No zero-valued leaf is needed. By stability of t the left side costs $C(t)+3(u+r)$, so $\sum_i C(x_i)\ge C(t)+3(u+v)$. Adding $C(3^v a)-3v$ and $s(y)=1$ gives at least $C(3^v a)+1+C(t)+3u$. In particular $0\le v\le r\le j-h$. This proves the matching lower bound for **every** competitive path at fixed j.

**Close the infinite tail.** For a,b fixed, take $V$ from A with $D_0=C(a)+C(b)$. The actual normalized price as a function of j is constant from V on, for all k. The proposed running minimum is constant from $h+K(a)$ on, since the ordinary costs then increase by 3 per step. Apply A to the finitely many offsets $3^j b$ through $\max(V,h+K(a))$, then increase k past all these thresholds. This yields exactly

$$
L_j(N)-3k=
\min\left(C_*(a)+S,\ 1+C(t)+\min_{0\le v\le j-h}C(3^v a)\right)
$$

for all j at once, with empty minimum infinite. The finite threshold for k depends on a and b. Neither a uniform onset in a nor an exchange of an infinite minimum and a limit was used.

## Attack 3. Erase an interior zero or create a spurious drop (lines 98–112)

A wait q is the **distance** between two drop indices, with previous index 0 at the start. It contains $q-1$ intervening zeros. On an old trajectory with pair $(q,f)$, the ordinary cost changes by $3q-f$ between endpoints and increases by 3 at each intermediate step. If each $f>3q$, every old drop makes a fresh strict ordinary record. In (4) the first record at index zero costs $C(a)$ before the surcharge. It wins at j=h by exactly $g=S-1-C(t)-\Delta(a)$ provided $g>0$. It then stays below the constant branch. Every later record transfers a saving of $f-3q$ at exactly the old distance q. No earlier or intervening index can make another record. This proves both the nonzero entries and the zeros, including $q=1$. Equality $f=3q$ would lose the entry.

Number the target events backwards as in C. At insertion i the new size is $G_i+3(R-i)h_i$. For each inherited index $l<i$, immediately before insertion its size is $G_l+3(R-i+1)h_l>3h_l$. The record rule subtracts $3h_l$ once. Thus at stage i the list in descending index has precisely the sizes $G_l+3(R-i)h_l$ for $1\le l\le i$, at unchanged waits. This is a conditional induction, given the margins and (5). It specifies the **required** total $D_i$ by summation before choosing digits. The actual equality $\Delta(a_i)=D_i$ is proved only after each insertion. No measured or assumed late minimum of an unconstructed integer enters the plan.

## Attack 4. Force a carry into a future digit or break stability (lines 114–163)

Set $Q_R=1$, $Q_{i-1}=h_i+Q_i+3$, $H=\sum h_i$, $M=(2^R+2)m$. The initial blocks of ones are $[0,Q_0)$ and $[M,M+m)$, plus the single unit at $\ell>M+m$. For large m these are disjoint. The initial weight is $W_0=m+Q_0+1$. The low block at step i is specified in advance, with units 1 for the first input and 2 thereafter. Thus $a\bmod 3^h$ below is known, where $h=h_i$.

* Because 2 is invertible modulo 3, exactly one $\epsilon\in\{0,1,2\}$ makes $3z=W_{i-1}-D_{i-1}-g_i-2(h+\epsilon)$ a multiple of 3. Put $p=h+Q_i$ and $r=3^h-(a\bmod3^h)+\lambda_\epsilon3^p$, with $\lambda=0,2,5$. The possible r at each step are positive, nonmultiples of 3 and form a fixed finite set. No growing exponent occurs in this set.
* The low complement produces one carry at each position $0,\ldots,h-1$ since the units digit is nonzero. Position h becomes 2 without a further carry. At $p,p+1,p+2$ the original digits in order from low to high are $(1,1,1)$. Adding $0,2,5$ yields respectively $(1,1,1),(0,2,1),(0,0,2)$ with 0, 1, 2 extra carries. The last of these positions is exactly $Q_{i-1}-1$. Even at $Q_i=1$ the three positions for the correction exclude position h. Low digits after division are therefore as prescribed and the quotient is coprime to 3.
* Use the intended counts $S_i=W_{i-1}+1+s(r)-2(h+\epsilon)$ and $W_i=W_{i-1}+S_i$ provisionally. At fixed list, $W_i=2^i m+O(1)$ and $z_i=2^{i-1}m/3+O(1)$, with bounded errors even when residues change. Thus $Q_0+H<z_1<\cdots<z_R<M-H$ for every sufficiently large m. Original high digits and shifted copies remain at or above $M-H$ since $k_i>M+H$ and cumulative right shift is at most H. Older inserted units in the unshifted part have strictly smaller positions and stay above the low block. Its carries stop below $Q_0$. Hence position $z_i$ really is zero. Taking $3^{k_i}>b_i$ prevents overlap in $a_i$. Each carry costs two units of weight, proving the provisional counts.
* For every possible r, A at coefficient 1 gives eventual stability of $3^z+r$ at $3z+s(r)$ by Attack 1. Take a maximum over the **finite** remainder sets and steps, then increase m so all $z_i$ suffice. The finiteness of the set of possible r is essential to this step. Consequently $S_i-1-C(t_i)-D_{i-1}=W_{i-1}-2(h+\epsilon)-3z_i-D_{i-1}=g_i$.

## Attack 5. Make the choices circular (lines 165–169)

| Choice | Already fixed | Requirements met before moving on |
|---|---|---|
| Target list | Finite support | Waits, inflated sizes, planned totals, low blocks, possible remainders |
| One m | Entire list | Separated positions and stable $t_i$, all $W_i,S_i$ and size cutoffs (D2) for the inputs to future steps |
| $\ell$ | m and hence the constant c of the initial blocks | $a_0=3^\ell+c$ stable, $\gamma(a_0)>\sum S_i$, size for step 1 |
| $k_i$ | Actual $a_{i-1},t_i,b_i$ | (4) for all j, nonoverlap, margin $>\sum_{l>i}S_l$ for $a_i$, size for the next step if any |
| Last $k_R$ | All earlier choices | Every sufficiently large value works, giving distinct seeds |

The margin induction is strict since $\gamma(a_{i-1})>S_i+\sum_{l>i}S_l$, $3\nmid b_i$ and $b_i=(a_{i-1}+t_i)/3^{h_i}<a_{i-1}$. Apply (2) at the current fixed pair. Increasing $k_i$ for the next size condition preserves **all** current eventual requirements, with the digit weights unchanged. In particular no threshold for the next application of A has to be known while selecting $k_i$. The inductively proved old profile, together with the preceding digit calculation, now licenses Attack 3. The last seed has residue 2 modulo 3 for a nonempty list. For the empty list use $3^\ell+1$ for large $\ell$. The last varying exponent proves infinitude **per list**.

For the additional composite-witness claim, take the progression of sufficiently large exponents. If only finitely many primes occurred, fix one index and for each prime p freeze the value modulo $p^{1+\nu_p(N)}$ using Euler's theorem on 3, possible also at 2. Intersect the resulting congruences with the progression at that same index. All valuations would be constant on an infinite subsequence, contradicting growth. So one can choose a fresh prime and fix it as a divisor on a subprogression, repeatedly. This supplies no primality conclusion.

## What survives without the general insertion mechanism? (lines 41–47)

An independent path from A and separation to a single drop avoids (4), the stable remainders and the entire planning argument. For $h,G\ge1$ put $B=1+3+\cdots+3^G$, $c=3^hB-1$, $a=3^\ell+c$ and $b=(a+1)/3^h$. For fixed $h,G$ choose $\ell$ so a is stable, $\gamma(a)>G+2$ and $3^{\ell-h}$ lies above B. Then $s(b)=G+2$ and $3\nmid b$. No full label is possible before h. From h on, $a\nmid3^j b$ forces a subtraction before the full label and at least one unit of cost remains after it. So its path costs at least $C(a)+2$. At h the exact construction $a(3^{k+h}+1)+1$ attains this bound and tripling propagates it. The finite uniform first minimum excludes later savings. This gives infinitely many $3$-free witnesses for **each** $(K,\Delta)=(h,G)$, including simultaneous unboundedness. The special remainder 1 here is unstable. No stability of 1 was used.

For adjacent differences take $c=1+\sum_{i=1}^{g}3^i$ and $\gamma(a)>g+1$. At offset $a-1$ there is no full label and $s(a-1)=g+1$. At a the full label costs $C(a)+1$, minimal since every path pays a positive residual or digit cost and proper splits cannot improve it. This includes $g=0$. The difference $-1$ at $3^k+1$ follows from the strict size lower bound above $3^k$ and the unit construction. These by-products require no hypothesis about stable primes.

## Cross-check of [THEOREMS.md](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/THEOREMS.md)

These are additional applications of A. None supplies an input to E.

**Supply and B (lines 5–35).** The fourth centered moment of a sum of L independent bounded digits is $O(L^2)$ by grouping the single-index and two-pair contributions. The implied digit cutoff constants are fixed. In the binary estimate $2.501(35/22)=3.97886\ldots<3.98$, leaving room to absorb the ceiling of the length and subtraction of $3(m-1)$. For the shifted windows, translation is injective separately for each shift. For the ceiling use $3^h$ preimages times $O(3^{m-h+1}/(m-h+1)^2)$, still $O(3^m/m^2)$ uniformly for $h\le m/1000$. No assertion for all h simultaneously is needed. By the prime number theorem the discarded set is smaller than the supply. For $b=\lceil p/3^h\rceil$ the early offsets are below p. Thus the price is exact through $h-1$, whereas the construction at h only has to be an upper bound. With $C(3^h b-p)\le 1+5h$, the first saving is at least $.01m-2-5h$. This already gives simultaneous unboundedness, without prescribing the tail or excluding $3\mid b$.

For the size refinement, $1+3\lfloor\log_2 x\rfloor\le1+5m$ when $x\le3^m$. In the prime recursion with positive offset below p, coefficients do not change and total exponent loss cannot exceed $\log_3 b<m$, by multiplying the pure divisors and ignoring subtractions. The zero state uses V for p alone. At positive states the proposed $k_0$ exceeds the carry and borrow separations and forces the smaller operands below half the target, since $L<m$ and the leading exponent is at most $k+m$. Thus $k_0+m=\exp(O(m))$ suffices for the finitely many early prices. This yields the stated $\Omega(\log\log n)$ along the B family, with no transfer of the size estimate to arbitrary patterns. For fixed $d\ge2$ the same comparison simply loses the fixed costs of d and $db-p\in[1,d-1]$ once $p>d$. At $3^k-1$ the digit bound uses weight $2k$.

**C (lines 37–47).** If t has a tight sum, regrouping yields a different optimal root at $n>2t$. In the other direction the strict prime test excludes a path without the p label by its weight cost. Since $p+t<2p$, no pure division can precede that label and the remaining offset just before it is exactly p. The subtractions form a partition of t, with cost at least $C(t)$, attained in one subtraction. More than one chunk at this minimum forces a tight sum of t by grouping the first chunk against the rest. The prime divisor used for an infinite composite subsequence is available since $\nu_3(p3^k+p+t)$ eventually equals $\nu_3(p+t)$ while the values grow. This handles t equal to 1 too.

**D (lines 49–81).** At a proposed cost $12+3j$ for $73\cdot3^j$ the defect would be below $3e$ because $73>72$. The cheapest possible defect increment at a tight sum of value at least 5 exceeds $3e$ in each of the three operand ranges in D. Expansion of products would leave only factors 2, 3 or 4. This excludes the price in either grammar. For a competitive path using 73, the cheap-path bounds in D imply $w\le5,s(y)\le5$. Direct division of $79\cdot3^u$ by 73 gives remainders $6,18,54,16,48,71,67$ for $0\le u\le6$. The quotient at 6 is $788$ of weight 6, excluding the whole tail by digit extension. The ordinary and increment-only constructions attain 19 and 20 above $3(k+j)$ respectively.

For the general gap, $2m3^u-w$ is positive, so each exclusion removes at most $O(m^2)$ prime divisors by bit length. The excluded $O(m^5)$ primes are negligible. At $u>3m^2$, $s(w-1)\le m-1$ and the borrow exceeds $2m^2$, contradicting the multiplication bound. The ordinary upper bound loses only $O(\log m)$ on $2m$. I found no dependency on the conditional interpretation in terms of compact sets, and did not verify that separate identification.
