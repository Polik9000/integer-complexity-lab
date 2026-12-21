# What transfers to other questions?

## A single drop of known size

**PROVED, additional deduction after the test.** Let p>3 be a stable prime and $3^h\mid p+1$, $h\ge1$. Write $b=(p+1)/3^h$ and assume $s(b)>2$. Put $n=p3^k+b$. Then for all sufficiently large k the entire normalized trajectory is
$$
 C(3^j n)-3j=
 \begin{cases}
 3k+C(p)+s(b)&0\le j<h,\\
 3k+C(p)+2& j\ge h.
 \end{cases}
$$
In particular $K_C(n)=h$ exactly and the size of the single drop is $s(b)-2$.

For $j<h$ use $3^j b<p$ and [A](RIGIDITY.md). At j=h we reach $p(3^{k+h}+1)+1$. For this family apply [the path calculation in D](THEOREMS.md) with $t=1$. At every fixed outer shift, paths avoiding the prime have offset at least $C(p)+s(p+1)>C(p)+2$. Using the prime costs at least $C(p)+1+1$ because w and y are positive. As in D the uniform bound on the index of the stable minimum suffices to pass from fixed shifts to all shifts. The matching construction adds 1 after the prime. These statements imply the displayed formula.

**Examples using LITERATURE.** Altman, Theorem 8.2(1), gives the requisite stability for 23 and 71. Thus $23\cdot3^k+8$ and $71\cdot3^k+8$ eventually have one drop of two at steps 1 and 2, respectively. Finite inspection at $k=11$ and 10 gives the normalized sequences $(48,46,46,46,46)$ and $(48,48,46,46,46)$ through the atlas boundary. Finite matches can disappear. For the first family k=9 matches, k=10 fails, k=11 matches again. See [stress](data/stress.json). These calculations did not choose k for a theorem.

**Update of 21 December 2026 • PROVED.** The [first report](https://github.com/Polik9000/integer-complexity-lab/blob/5b1aa2a54661a3bea475b8d8a735b13846f4a310/research/structure-atlas/C-patterns/TRANSFER.md) left arbitrary delay and arbitrarily large sole saving open. The seven prime/index pairs provided no evidence for its unbounded quantifier. [Theorem E §§1–2](PATTERNS.md) now gives any *exact* size and delay by allowing a composite coefficient whose proper splits are all expensive. Sections 3–5 give every finite pattern. The independent question of stable primes $p\equiv -1\pmod {3^h}$ with unbounded $s(p+1)$ remains open here.

## Why divisor closure fails

Let $T(n)$ include 1 and n and every divisor occurring on either side of a tight product. Complementation $d\mapsto n/d$ interchanges gcd and lcm, so failure of either closure is equivalent to failure of both. If a and b are in T with $a\mid b$ and both cuts refine a single good factorization this says nothing about unrelated cuts. Within any one common factorization the union and intersection of the chosen **factor positions** do give tight cuts by regrouping. They need not be the numerical lcm and gcd when factors share primes.

**PROVED using a published theorem and small exact costs.** At $N=230\cdot3^j$, $j\ge0$, both 2 and 5 belong to T, but 10 does not. Indeed $C(230)=17=2+15=5+12$, using 115 and 46, and $C(10)+C(23)=7+11=18$. These small values follow by the full recurrence, also tested in [stress.py](stress.py). The exact inequality $3^{17}107^3<3^{16}230^3$ shows $\delta(230)<\delta(107)$. By Altman's Theorem 8.2(1),(2), 230 and 23 are stable. Scaling the first two cuts gives the optimum since 230 is stable. The third cut costs exactly one more by stability of 23. Thus the failure persists, including when both original factorizations at j=0 have the same number of irreducibles. Minimality at 230 is computational, via the complete graph. The prior 4,838 example of Altman–Zelinsky shows nonunique factorization, which by itself does not imply this closure failure.

## Short lower checks

**PROVED.** For $s=s_3(n)\ge1$ put $r=\lfloor\log_2(s^{32})\rfloor$, computed by bit length. [The digit bound](RIGIDITY.md) implies
$$ (3^{C(n)})^{32}8^r\ \ge\ (n^3)^{32}9^r.$$
Indeed $3^e=9/8$ and $r/32\le \log_2 s$. A strict failure at a proposed budget is a short certificate of impossibility. It needs no factorization. This strengthens the plain logarithmic ceiling, which is weaker than some existing envelope and defect tests. It has not been benchmarked against the project's best rank methods or integrated into a checker.

**COMPUTATIONAL, post-test.** [bounds.py](bounds.py) on $2\le n\le10^6$ improves that ceiling 372,301 times out of 999,999. It newly reaches the exact price 344 times. On the 606 admitted sparse keys the respective counts are 231 and 21, including 145 improvements but no exact hits among the 282 beyond the dense cost range of 400 million. The sparse and continuous samples overlap. For Mersenne exponents 2 through 40 there are 15 improvements in 39 trials. This is an exact integer certificate calculation even at ties. A successful budget does not give a feasible expression.

## H-0003 and Fermat products

Use $F_i=2^{2^i}+1$, $Q(m)=\prod_{i:\,m_i=1}F_i$ with $m_i$ the binary digits of $m>0$. Direct construction costs $U(m)=2m+s_2(m)$. For $m=2^j-1$ the value telescopes to $2^{2^j}-1$ and the cost is $2^{j+1}+j-2$, as in H-0003.

**KNOWN and CONDITIONAL.** If the price equals this cost at j, every nonempty submask of the j bits must cost U, by substitution. The project already uses this obstruction in EXP-0009. All unordered partitions into two nonempty submasks then give distinct tight product roots (at least $2^{j-1}-1$). The $F_i$ are pairwise coprime since earlier factors multiply to $F_i-2$ and all are odd. Also every power $2^r$ with $1\le r\le 2^{j-1}$ must cost $2r$, by regrouping the twos within the last Fermat factor. Conversely any such saving suffices to refute equality at that and every higher j.

**Conditional additional filter.** If m omits bit zero, then for **every** $d>1$ in $T(Q(m))$ one must have $C(3d)=C(d)+3$ under H-0003, including $d=Q(m)$ and any non-mask divisor from an alternative tight cut. Regroup the tight factors of $Q(m)$ with the unused $F_0=3$. Any strict saving substitutes into the whole product. Even an upper expression beating $C(d)+3$ at $3d$ suffices given the stated exact input and tight cut. This is a first-step restriction. A delayed saving in B does not supply more factors 3 in a Fermat product. The divisor result above warns against extending the filter to arbitrary gcds of good divisors.

**COMPUTATIONAL • selected archive.** [sparse.py](sparse.py) joins the canonical decimal keys in both pins and checks all 606 admissions, including 324 overlaps with the wide prices. There are 154 admitted pairs $(n,3n)$, 56 with target above the wide limit. All 154 tie. This selected collection of witnesses and their constituents is highly dependent. It cannot estimate a general stability rate. In the fixed mask range 1–69, exactly 1–59 and 64–69 are admitted. All 65 have price U. All 242 cuts using admitted parent and children tie, including 32 transitions appending bit zero. These are arithmetic consequences of those prices. No inference for masks 60–63 uses the omitted entries.

Fresh complete enumeration on masks 1–28 (the only admitted masks inside the wide range here) finds precisely the product cuts above. For these masks only the first five Fermat factors occur and are prime, so there is no chance for a new non-mask factor. The 13 distinct d checked with $3d$ in range all tie. Thus this data gives no test on a non-mask cut of a composite Fermat factor. Mersenne exponents 2–40 use 30 sparse admissions and 9 explicit DP supplements (9–15, 18, 19). Exactly 12 of these 39 prices attain Balodis's bound. No claim for larger Mersenne exponents or new exact target. No search at $M_{128}$.
