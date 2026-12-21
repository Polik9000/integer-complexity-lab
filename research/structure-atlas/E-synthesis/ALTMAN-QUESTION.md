# Altman's question, clause by clause

## Original formulations

I checked the University of Michigan dissertation and the author's copy, the arXiv paper and the journal PDF. The numbering matters.

| Primary source | Location and scope |
|---|---|
| Harry J. Altman, *Integer Complexity, Addition Chains, and Well-Ordering* (Michigan, 2014), [archived dissertation](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/108986/haltman_1.pdf?sequence=1), [author copy](https://hjaltman.github.io/thesis-FIXED.pdf) | Questions 5.1.11 and 6.5.1, printed pp. 121 and 183. The latter explicitly asks about existence of density. Tables 5.1 and 6.1 already concern drop patterns. Question 6.5.2 is a separate addition-chain problem. |
| Harry Altman, *Integer Complexity: Algorithms and Computational Results*, [arXiv:1606.03635](https://arxiv.org/abs/1606.03635) | [v2, §2.4, Question 2.5, p. 8](https://arxiv.org/pdf/1606.03635v2#page=8), Table 1 on p. 9. |
| Same title, *Integers* 18 (2018), A45, [journal version](https://math.colgate.edu/~integers/s45/s45.pdf) | [§2.4, Question 2, p. 10](https://math.colgate.edu/~integers/s45/s45.pdf#page=10), Table 1 on p. 11. Definitions 2–3 and Theorem 2 on p. 3. Algorithm 9 in §6.3. |

The journal question asks “What is the natural density of the set of unstable numbers?” It next asks for explicit upper bounds, then asks whether the two measures can be arbitrarily large. The preceding text separates computing an individual trajectory, bounding a quantity in advance and constructing witnesses. It records individual lower bounds and the difficulty of observing *both* quantities large on the same input. It introduces the pattern as successive differences of defects, which are exactly our $d_j$, after shifting the index from zero to one. The joint formulation is meaningful even if one reads the last clause distributively. Prescribing every pair and every pattern goes beyond the stated question.

## Answers

Use $C_*=\min_{j\ge0}(C(3^j n)-3j)$ at the given $n$. Altman's $K$ is the **first** minimizing index, and $\Delta=C(n)-C_*(n)$. This is neither the real defect $\delta=C(n)-3\log_3 n$ nor the integer defect measured against the inverse maximum.

| Item | Mathematical answer | What remains |
|---|---|---|
| A. $K$ | Unbounded, even for $\Delta=1$ and $3\nmid n$. Prescribe $d_h=1$ only. | Order of growth of its maximum up to $X$. |
| B. $\Delta$ | Unbounded even for $K=1$. Prescribe $d_1=G$ only. In particular $C(n)-C(3n)=G-3$. | Order of maximal savings and efficient constructions. |
| C. Both together | $\sup_{3\nmid n}\min\{K(n),\Delta(n)\}=\infty$. Use $h=G$ on the same input. Quantitative B also gives both $\gg\log\log n$ on one subsequence. | Optimal joint rates. |
| D. Exact pairs | The image, even on inputs prime to 3, is $\{(0,0)\}\cup\mathbb Z_{>0}^2$. Every pair has infinitely many witnesses. | Least witnesses, distribution and prime witnesses. |
| E. Explicit upper bounds | Yes in the literal sense of a priori functions of $n$. The bound for $\Delta$ is elementary. For $K$ there is a direct, very loose polynomial in the numerical value, and an older effective route via coverings. | Sharpness, a useful elementary cutoff, and computational complexity in the bit length. |
| F. Natural density | Unresolved here, including existence. | Determine whether the limit exists, and its value if it does. |

For D, [§1](PROOF.md) proves $K=\max(\{0\}\cup\operatorname{supp}d)$ and $\Delta=\sum d_j$, hence both zero or both positive. [§5](PROOF.md) gives every positive pair with a single event and §8 gives the empty sequence. For $K=h,\Delta=G>0$ the full theorem even realizes every one of the $\binom{G+h-2}{h-1}$ profiles, by reserving one unit at $h$ and distributing the other $G-1$ units among the first $h$ slots.

### How independent is the short proof?

Take $a=3^\ell+3^h(1+3+\cdots+3^G)-1$ with $\ell$ sufficiently large. It is stable and all proper stable product splits have excess greater than $G+2$. Then $b=(a+1)/3^h$ has weight $G+2$. The full coefficient cannot divide an available offset before step $h$. Later a path using it has to spend at least one leaf before the division and one after it. At $h$ the identity $3^h(a3^k+b)=a(3^{k+h}+1)+1$ attains this lower bound. After that, tripling preserves the bound and uniformity excludes further savings. This proves A–D without the multistep machinery and without using stability of 1, which would be false. D2's route and C's one-event proof share this idea. [Dependencies](DEPENDENCIES.md) identifies precisely what they still use. The quantitative proof [B](ADDITIONAL.md) uses an independent choice of coefficients but still uses A.

## The upper bounds, with checks

For either $P=C$ or the increment version $I$, reading the binary expansion from its first 1 costs at most $1+3\lfloor\log_2 n\rfloor$. Each additional bit costs two leaves to double and at most one more to increment. Set

$$
U=1+3\lfloor\log_2 n\rfloor-3\log_3 n,\quad e=2-3\log_3 2,
\quad M=\lceil 2^{U/e}\rceil,\quad
B=\lceil\log_3\lceil2\cdot3^{U/3}\rceil\rceil .
$$

Since $\delta_P(n)\le U$, the uniformity lemma, monotonicity of its bound and integrality give

$$
0\le P(n)-P_*(n)\le\lfloor U\rfloor,\quad
K_P(n)\le\lfloor U/e\rfloor(B+\lfloor M/2\rfloor)
\le\underbrace{\lfloor U/e\rfloor(B+M+1)}_{\text{D1}} .
$$

These hold at 1 too. D1 reused C's uniform defect cutoff and made the dependence on $n$ explicit. D2 sharpened the per-factor allowance. The crucial input is the prohibition of an exposed factor 3 at **first** attainment, followed by the valuation bound on terminal sums. Counting drops by $\Delta$ alone cannot bound the location of the last one, as A already shows.

If an integer-only bound is wanted, use $D=1+3\lfloor\log_2 n\rfloor-\lfloor\log_3(n^3)\rfloor\ge U$. Since $(9/8)^{10}>3$, $e>1/10$. As $\lceil 2\cdot3^{D/3}\rceil\le3^{1+\lceil D/3\rceil}$, we may take $10D(1+\lceil D/3\rceil+2^{10D})$ for $K_P$ using only integer operations. No delicate comparison of floating-point ceilings is needed.

For $n\ge2$ the D1 upper bound for $K_P$ is

$$
O\!\left(n^{\,3(1-\log_3 2)/e}\log n\right)
$$

by $U\le 1+3(1-\log_3 2)\log_2 n$. The exponent is about 10.33. For illustration $U(107)\approx6.24$ gives a D1 bound near $1.9\cdot10^{19}$ while $K(107)=1$. This is a genuine termination guarantee without computing the trajectory or enumerating polynomials. It supplies neither a practical search procedure nor a polynomial bound in the bit length. In particular it settles no complexity-class question in the neighboring discussion of the paper.

### What follows from earlier work?

1. **Saving.** Always $\Delta\le\delta$ since $C_*\ge3\log_3 n$. The journal text already gives $\delta(n)\le3\log_2 n-3\log_3 n$ on p. 9 for the usual range $n\ge2$. One can start the binary argument at 2 or 3 and induct on the half to prove $C(n)\le3\log_2 n$ there. Taking the floor and using $\Delta(1)=1$ suffices. The two binary estimates can be minimized. No priority claim is warranted for a logarithmic upper bound.
2. **Index.** [Altman 2018](https://math.colgate.edu/~integers/s45/s45.pdf) already proves computability. More specifically choose $r>D_0\ge\delta(n)$ and use a good finite cover of leaders at $r$ by Theorem 6 (p. 20). For an effective choice take a sufficiently large multiple of an admissible step size and generate the covers as in the first part of Algorithm 8 (p. 30, using Algorithms 1, 2 and 5). If $K>0$, then $m=3^K n$ has strictly smaller defect than $m/3$, hence is a leader of defect below $r$. It is represented directly by some $f$ in the cover, **without** an unbounded outer power of 3. Each such polynomial has nonzero constant term. Lemma 1 (p. 27) bounds the valuation of its evaluation by
   $R_f=\sum_{c>0}(\lfloor\log_3 c\rfloor+1)-1$
   where $c$ runs over the nonzero coefficients by monomial. Thus $K\le\max(0,\max_f R_f-\nu_3(n))$, taking zero if there is no relevant polynomial. This is a uniform effective bound for a defect layer after constructing the cover. The same derivation uses Theorem 3.23 and Lemma 6.1 in the preprint. The unrestricted covering of *all* values with a free outside exponent would not by itself prove it.
3. **Interpretation.** Altman explicitly contrasts an algorithm with an explicit bound. No growth class or sharpness target is stipulated there. The closed estimate for $K$ meets that literal request and is useful for the proof of uniformity. Earlier results already imply a procedure producing bounds. I have not identified the same elementary quantitative formula in those sources. That is insufficient to claim the first bound of any kind or to make the estimate the principal novelty.

## Density

For $U_{\mathrm{inst}}=\{n:\Delta(n)>0\}$ the missing limit is $X^{-1}\#(U_{\mathrm{inst}}\cap[1,X])$ as $X\to\infty$. Each fixed family $a3^k+b$ contributes only $O(\log X)$ terms. A countable union of such sets admits no density conclusion from this fact. The approximately three percent discussion on journal p. 10 is empirical. Observing finite prefixes can miss later drops and a selected population of seeds does not sample the full set uniformly. E gives no proof of positive density, zero density or nonexistence of the limit.
