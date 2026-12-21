# Proof comparison with Atlas E

The reference is [PROOF.md at 6dfb0af8a752e8113a3c94cca9c653ac443e9076](https://github.com/Polik9000/integer-complexity-lab/blob/6dfb0af8a752e8113a3c94cca9c653ac443e9076/research/structure-atlas/E-synthesis/PROOF.md). Numbers without the prefix E below refer to [the review manuscript](manuscript/main.pdf). The comparison covers the mathematical route, additions and omissions. Line breaks and copy editing are excluded.

**Result of reconstruction.** The F2 reconstruction and G integration found no unresolved gap in the realization proof under its stated hypotheses. This is the assessment of the AI-assisted checks, subject to the limits below. The full family, simultaneous quantifiers, restriction on $b$ and exact tail are unchanged. No claim is made for prescribed starting complexity, a varying offset, or prime witnesses. Human review remains outstanding.

## Correspondence

| E | Manuscript | Treatment |
|---|---|---|
| §1 | Theorem 1.1, Corollary 1.2, (1)–(4) | Move the size proof to §2. Give the range of pairs up front by telescoping. |
| §2 | Lemmas 2.1 and 2.2, (5)–(7) | Prove only the digit inequality needed. Isolate complementation for three later uses. |
| §3 | Lemma 3.1, Proposition 3.2, Corollary 3.3, (8)–(11) | Preserve the carry proof, all ties for positive offset and the finite reduction for the tail. |
| §4, E(1)–(3) | Lemmas 4.1 and 4.2, (12)–(14) | Separate the path argument, proper factor bound and initial stable family. |
| §5 | Proposition 4.3, Example 4.4 | Retain a proof of one drop independent of insertion. |
| §6, E(4) | Lemma 5.1, (15)–(20) | Give the two bounds separately and make the cost of all earlier subtractions explicit. |
| §7, E(5)–(6) | Lemma 6.1, Example 6.2, (21)–(24) | Separate the change of records from the conditional induction. |
| §8, E(7)–(8) | §7.1, Lemma 7.1, proof of Theorem 1.1, (25)–(30) | Separate the formal weights, digit proof and choices of exponents. Move the empty pattern to the start of the final proof. |
| §9 | Corollary 8.1 | Keep the subprogression argument, including primes of valuation zero at the reference term. |

## Changes of scope and derivations

1. **One cost function.** E also proves preliminary statements for sums restricted to increments. F2 consistently specializes to ordinary integer complexity. Only this cost enters Theorem E. The claim that equality in $s(x)\le C(x)$ occurs exactly at 1 and 2 and the consequent special listing of ties for coefficient one or a large prime are omitted. For ternary length $l\ge3$, the weak inequality $2l\le3(l-1)$ now suffices. For length two, separate 3 and use $C(x)\ge4$ for the rest. The general enumeration of minimizing labels remains exact.
2. **Consequences and context.** The range of pairs includes the degenerate $(0,0)$ by (3). The expression $C(n)-C(3n)=G-3$ is (1) at the first step. The elementary binary input bound following Lemma 2.2 comes from the discussion in E's [Altman comparison](https://github.com/Polik9000/integer-complexity-lab/blob/6dfb0af8a752e8113a3c94cca9c653ac443e9076/research/structure-atlas/E-synthesis/ALTMAN-QUESTION.md). Each bit costs at most two leaves for doubling and one for the possible increment. Thus $D_n\ge\delta(n)\ge\Delta(n)$ and Lemma 2.2 applies with $D_n$. The deductions from finite covers, the bound for leaders and replication for $\Delta\le1$ are contextual alternatives, with citations and hypotheses in the text and [priority note](PRIORITY.md). None is a premise of the proof.
3. **Fixed offset.** The moving square after (11) illustrates the boundary of the recurrence. At $k=2m$, $s(2\cdot3^m+1)=3$ for $m\ge1$. Substituting this varying offset in a hypothetical uniform formula would cost one more than the displayed product. This observation is independent of every later construction.
4. **Worked examples.** The calculation at $107$ is credited to the earlier paper. Example 4.4 substitutes $h=G=2$ into E §5. Example 6.2 expands E's pair example and checks the failed choice without precompensation. Example 7.2 specializes (22)–(29) to $m=3d$ and displays both stages. The symbol $d$ here is a free positive integer taken sufficiently large. None of the examples supplies a numerical onset or enters the proof.

## Rechecks of the critical steps

### E §3

* Ordinary tightness gives an identity of ordinary defects. Bounded stable excess gives an inequality of stable defects. Each separately controls the **product** of digit weights by $M(D+H)$. The proof uses no inference that ordinary tightness implies stable tightness.
* With $l=\lfloor\log_3 b\rfloor$, (9) implies $k-M'-l>(k+\log_3(a+b))/2\ge(\log_3 N)/2$. Each carry merges three units, preserves value and reduces the number of units by two. A chain has length at most $M'$. Thus a final low unit uses only low ancestors and all low ancestors end low. A whole shifted copy of the smaller factor has too little span to meet both groups, even for equal factors. The two divisibilities follow for every allowed split.
* In the converse direction of Proposition 3.2 we explicitly impose the harmless extra condition $N>b^2+2b$. It makes $x\le b<N/2$ and $d\le b<\sqrt N$ automatic for every listed operation. Each product child is evaluated at $k-r$. Its threshold is increased by $r$. The recursive choice is described in the proof without a separate algorithm for a numerical onset.
* For every fixed $j>V$, a comparison at a possibly $j$-dependent $k$ proves an identity between two **constants** $F(a,3^j b)$ and $F(a,3^V b)$. Only then do we choose a common threshold for $0\le j\le V$. There is no infinite maximum of thresholds.

### E §§4–6

* The transfer of $\gamma$ uses the stable bound for the quotient for each possible smaller divisor of the **fixed** $b$. With $3\nmid b$ and $b<a$ this divisor is proper in $a$. A common factor between $a$ and $b$ is allowed. In Proposition 4.3 the distinguished multiplier is the first one other than a power of three. Earlier pure divisions cannot create divisibility by $a$. Stability of 1 would be false, so this proposition remains separate.
* In (18), $r$ includes $v$, whereas each $r_i$ ends before that multiplier. The positive quotient gives $r\le j-h$. In (19), integrality and nonnegativity follow from different expressions. Zero would imply $a\mid t$. Formula (20) applies the size bound to a single formula for the sum of **all** the $x_i$.
* We explicitly identify $y$ as the Euclidean quotient once $0<w<a$. If $z>0$, then $u\ge\beta+\lfloor WS/2\rfloor+1$, so $2u-2\beta\ge2\lfloor WS/2\rfloor+2>WS$ irrespective of parity. Complementation forces the contradiction for this same path.
* Horner evaluation begins at the largest occupied exponent, at most $r-v$, and continues through zero, including any terminal multiplications. This gives $\sum C(x_i)\ge C(t)+3u+3v$. Cancelling the multiplier's $-3v$ yields the ordinary cost in (16). Omitting the $3v$ would invalidate the rule for records.

### E §§7–8

* The strict condition $f>3q$ is used only for pairs being inherited. The final prescribed pairs may have any positive sizes. The induction checks $D_i$ by summing the **current** list, which can decrease in total saving. In particular $D_i$ need not be $D_{i-1}+g_i$.
* The low part named $r_i$ in E §8 is now $\rho_i$ to distinguish it from the path exponents in (18). The adjustment remains $3^{\varepsilon_i}-1\in\{0,2,8\}$. The table lists digits in increasing order of position. Starting from three ones, addition of $8=(22)_3$ gives $(0,1,2)$ in this order and two carries. The last of the three positions is $Q_{i-1}-1$ even at $Q_i=1$.
* Lemma 7.1 tracks three kinds of digits. High copies stay at or above $P-J$, low changes stay below $Q_0$, and previous unshifted middle units remain above $Q_0$ and below the next $z_i$. Thus the new middle unit cannot cause an additional carry. The proof holds for every later enlargement respecting (28).
* Each $i$ has only three possible low parts for $t_i$. Fix the common $m$ first, then $\ell$, then each $k_i$ with $a_{i-1},b_i$ fixed. The next size requirement depends only on fixed weights and remainders. Transfer spends at most $S_i$ of the margin (30). There is no appeal to the next insertion threshold while its inputs are still moving. At the final step every sufficiently large $k_R$ works, with the same coefficient and offset.

These are clarifications, specializations and additional derivations. The carry separation, exact insertion and low-block construction follow the route of E. There is no substitution of a finite search or of another project's verdict for any implication.

## Changes from the fixed F2 manuscript to G

Baseline [81d6c29](https://github.com/Polik9000/integer-complexity-lab/blob/81d6c29439bb827f5fb1bb4db325c33e237d4bbb/papers/integer-complexity-drop-patterns/manuscript/main.tex). Equations (1)–(30) and the numbering of mathematical results are retained. The earlier comparison above uses current symbols. The [response](REVIEW-RESPONSE.md) identifies the review item behind each clarification.

* **§§1–2.** Added a notation table. For the insertion parameter $B$ read $\beta$. For the total shift $H$ and high position $M$ in the construction read $J$ and $P$. The functions $B(D),M(D)$ and the excess allowance $H$ keep their meanings. The example $s(9)=1<C(9)=6$ separates weight from cost. At the first stable multiple, each split may use any tight product. Descending factor sizes ensure termination independently of choices.
* **§3.** Expanded the carry proof into five steps. At most $\lfloor(M'-1)/2\rfloor$ merges occur. The coarser displacement bound $M'$ still suffices for (9). Any attempted merger between the two initial ranges would give a final unit with incompatible origins. The statement about all minimizing labels is separated from the price formula. Its hypotheses, including $b>0$, stand. The new example $3^3+17=44$ uses $4(2\cdot5+1)$ costing at most $4+2+5+1=12$. With $a=1,b=17$ we have $C(a)+C(b)\le10$ and $(9/8)^9<3$, so $M(10)>2^{90}$ and (9) with this admissible bound requires $k>2^{91}$. No estimate of the optimal threshold follows.
* **§4.** Added the path state and its transition costs. Optimality is equality of two finite minima by grouping the paths according to the first label, including the terminal case. Proposition 4.3 makes coprimality explicit. The first non-pure multiplier cannot appear before an additive step merely by removing threes.
* **§5.** The chain now starts with $a\ge3t$. At a prefix state $(a,B',p)$ preceding the first non-pure multiplier the original offset is $3^pB'$ plus the weighted subtractions. An induction handles subtraction and pure division separately. Immediately before the multiplier, $p=r-v$. In the branch $z>0$ the lower block $3^u-w$ lies strictly between zero and $3^u$. Thus (5) gives the full equality $s(az)=s(t-1)+2u-s(w-1)$. The evaluation of the shifted sum now has an explicit initial value and descending recurrence. The bound is $3m_0\le3(r-v)$ for the extra cost, with no expression for zero.
* **§§6–7.** The planner is unchanged. The new partial sums $J_i$ specify the position of the unit inserted at stage $\lambda$ as $z_\lambda-(J_i-J_{\lambda-1})$. Within $[Q_0,P-J_i)$ these are the only nonzero digits. Each right shift subtracts $h_i$, the old high block remains outside the interval and the new high copy starts above it. The consecutive differences are $z_{\lambda+1}-z_\lambda+h_\lambda>0$. This records the invariant needed to justify (29). The proof retains the direct empty case, fixed low block and order of choices.
* **§§8–9.** The analytic prime-divisor proof is retained. The new verification section supplies separate evidence for the listed statements. No Lean theorem, finite experiment or audit has been introduced as a premise of the analytic proof. The explicit estimates and choices for which the formal proof uses alternatives are identified in [FORMALIZATION.md](FORMALIZATION.md).
