# Priority assessment · 21 December 2026

**Candidate contribution.** Prescribe the *entire* sequence, including all intervening zeros and the infinite stable tail, with every sufficiently large member of one fixed family $a3^k+b$ realizing it and $3\nmid b$. No earlier equivalent theorem was identified in the material examined. A negative search cannot establish priority. The most important unresolved comparison is with the announced work of Altman and Arias de Reyna.

## Primary sources and what they support

The following keys are also used in [the article plan](ARTICLE-PLAN.md). The [separate question analysis](ALTMAN-QUESTION.md) gives exact page references for all three versions of Altman's question.

| Key | Source | Relevant statement or limitation |
|---|---|---|
| AZ | H. Altman and J. Zelinsky, [*Numbers with Integer Complexity Close to the Lower Bound*](https://math.colgate.edu/~integers/a1self/a1self.pdf), Integers 12A (2012), A1 | Proposition 9 and Theorem 13, pp. 7–8, give monotonicity and stabilization. Definitions 15, 17–18 and the discussion of factorizations give background for leaders and solids. |
| D14 | H. J. Altman, [*Integer Complexity, Addition Chains, and Well-Ordering*](https://hdl.handle.net/2027.42/108986), University of Michigan PhD dissertation (2014) | Questions 5.1.11, 6.5.1 and Tables 5.1, 6.1. The terminology and observed patterns already existed. |
| W | H. Altman, [*Integer Complexity and Well-Ordering*](https://arxiv.org/pdf/1310.2894), Michigan Math. J. 64 (2015), 509–538 | Theorem 4.15, finite coverage at bounded defect. Expanding each polynomial bounds ternary weight by the sum of coefficient weights. |
| R | H. Altman, [*Integer Complexity: Representing Numbers of Bounded Defect*](https://arxiv.org/pdf/1603.06122), Theor. Comput. Sci. 652 (2016), 64–85 | Theorem 4.9, refined coverage. Describing some representations leaves work to exclude every competing split. |
| A18 | H. Altman, [*Integer Complexity: Algorithms and Computational Results*](https://math.colgate.edu/~integers/s45/s45.pdf), Integers 18 (2018), A45, [preprint](https://arxiv.org/abs/1606.03635) | Theorem 2, Question 2, Theorem 6, Lemma 1, Algorithm 9 and Theorem 9. Computing the profile from $n$ and constructing $n$ from a prescribed profile are different directions. |
| SS | H. Altman and J. Arias de Reyna, [*Integer complexity: Stability and self-similarity*](https://doi.org/10.1142/S1793042126500697), Int. J. Number Theory 22(6) (2026), 1281–1326 | Theorem numbers refer to the open [arXiv:2111.00671, v6](https://arxiv.org/pdf/2111.00671) of 17 October 2025, especially §1.3, Theorems 1.18, 1.20, Corollaries 5.4 and 5.5, pp. 32 and 36. Journal metadata, abstract and references checked at the publisher. Journal full text access was restricted. |
| AR23 | J. Arias de Reyna, [*Complexity of natural numbers and arithmetic compact sets*](https://arxiv.org/pdf/2302.06224#page=11) (2023) | §5.2, pp. 11–12, and reference [12]. Direct public attribution of the ordinary eventual price below. |
| AR24 | J. Arias de Reyna, [*Arithmetical Self-Similar Compact Sets*](https://math.colgate.edu/~integers/y21/y21.pdf#page=13), Integers 24 (2024), A21 | §4.2, pp. 13–14, including Remark 2. Compare the earlier explicit reference in AR23. |
| VL | J. Arias de Reyna and J. van de Lune, [*The question “How many 1's are needed?” revisited*](https://arxiv.org/pdf/1404.1850#page=9), arXiv:1404.1850 | §4.2, Conjecture 1 on adjacent differences, and the question about prime powers. See also their [algorithmic paper](https://arxiv.org/pdf/1404.2183#page=7), §2.8, on solids. |

### The announced paper Q

**Q** denotes Harry Altman and Juan Arias de Reyna, *The Complexity of* $q3^k+r$. The following distinctions are material.

1. [SS v1](https://arxiv.org/pdf/2111.00671v1#page=37) lists the project in 2021 as [9]. The [v6 discussion of higher generality in degree one](https://arxiv.org/pdf/2111.00671#page=6) and [v6 bibliography](https://arxiv.org/pdf/2111.00671#page=38) refer to [8]. In the published [World Scientific references](https://www.worldscientific.com/doi/10.1142/S1793042126500697), checked directly, it is [7], marked *in preparation*. The neighboring published [8] concerns substantial polynomials. SS's DOI belongs to SS alone. This is a dated publication record, not a finding about the current state of a private manuscript.
2. AR23 explicitly attributes the eventual ordinary equality $C(73(3^k+1)+6)=3k+19$ to Q. Since $73(3^k+1)+6=73\cdot3^k+79$, **the project has no claim to discovering that equality**. The report of an earlier proof is verifiable. Its full contents could not be inspected. AR24 has a broken cross-reference at that point. The separate finite check for $k=21$ through outer exponent 54 does not certify the infinite tail.
3. No public text of Q with reliable theorem statements was located. Its title does not establish full root enumeration, near-optimal stable separation, the restricted grammar, a simultaneous-in-$j$ assertion, (4) or E. Equally it is unsafe to assume those results absent. The risk for ordinary affine prices is high and the overlap at 73 is certain. The risk for complete trajectories is material but of unknown extent. Avoid percentages.

## How much is already obtainable?

**One existing pattern of saving at most one.** The following comparison, pointed out by D3, follows from SS itself. If $x>1$ and $\Delta(x)\le1$, then for all sufficiently large $k$ simultaneously for $j\ge0$,

$$
L_j(x(3^k+1))=L_j(x)+3k+1 .
$$

Indeed for $j<K(x)$ the remaining saving at $b=3^j x$ is exactly one. Corollary 5.5(1) with $a=1$ applies since $C_*(1)=0$, $b\ne1$, and $C_*(1)+C(b)=C_*(b)+1$. For the whole tail use a single instance of Corollary 5.4(3) with $a=1,b=x,\ell=j\ge K(x)$. Take the maximum over these finitely many thresholds. For stable $x$ only the latter is needed. This copies any already given such example, preserving coprimality to 3 when present. It provides no first witness for a prescribed arbitrary delay. Replacing the ordinary $C(b)$ in 5.5(1) by $C_*(b)$ would lose the premise of the argument.

**Examples from older inputs.** Exact small costs can be obtained by the full recurrence as in [the checks](REPRODUCE.md). A18 Theorem 9(1–2) shows stability once a number greater than one has defect strictly below that of 107. The following comparisons use $C(107)=16$.

| Seed | Ordinary costs through first minimum | Comparison for the terminal value | Entire pattern before the zero tail |
|---|---|---|---|
| 107 | 16, 18 | $\delta(321)=\delta(107)-1$ | $(1)$ |
| 3641 | 26, 29, 31 | $3^9\,107^3<3641^3$ | $(0,1)$ |
| 683 | 22, 23 | $3^4\,107^3<683^3$ | $(2)$ |

The SS copying argument covers the first two. The third already has total saving two. Corollary 5.4(1) supplies the simultaneous stable family $a3^k+1$. The more general SS statements about degree-one formulas have hypotheses on ordinary or stable factor costs. Merely knowing the order type of the defect set or the price of selected formulas does not specify the time and size of each saving.

**From coverings to A.** The argument from W to all eventual roots in [DEPENDENCIES](DEPENDENCIES.md) adds a product-separation argument and induction on the offset. It also explains why an effective bound on $K$ follows from older results. These are mathematical deductions made in the comparison. They are not evidence of an earlier publication of every intermediate claim.

**From A to E.** Even an oracle for all fixed affine prices would need a way to select coefficients, rule out competing proper-factor paths, price every use of the full coefficient and control all outer shifts. The new candidate is the inverse construction, in particular the ordinary running minimum, loss of $3q$ per inherited event and a compatible nested choice of digits. If Q already contains those steps the assessment must change.

## Decision under three possible histories

| Finding after full comparison | Surviving claim | Editorial decision |
|---|---|---|
| A was known, E was not | A proof of universal realization, including the zero tail and an eventual family. The single-event result might also be new. | Cite A. Retain the elementary proof only where it supplies extra hypotheses such as separation with slack or aids self-containment. |
| Single events or part of insertion were known | Only the steps beyond the precise older theorem, e.g. simultaneous control of arbitrary waiting times and sizes, the fixed family and inherited zeros. | Give a theorem-by-theorem comparison. Attribute all overlapping corollaries. Emphasize the missing induction only if genuinely missing. |
| E or a stronger equivalent result predates this work | No priority for universality or its automatic consequences. Check whether the older quantifiers also imply the fixed-family strengthening. A shorter proof or quantitative refinement needs its own assessment. | Withdraw novelty language and reassess the case for a separate paper. If the results coincide, a duplicate theorem alone cannot justify submission. |

## Suggested priority language

> Altman asked whether the stabilization length and the total saving under multiplication by three are unbounded. We construct, for each finitely supported nonnegative integer sequence, a fixed affine family in powers of three whose sufficiently large members have exactly that sequence of successive savings. This gives simultaneous unboundedness and all prescribed positive pairs. Earlier work treats important affine families, and further results on the complexity of $q3^k+r$ have been announced by Altman and Arias de Reyna. We make no priority claim for the general affine price problem or for the previously announced example with coefficients 73 and 79. We are unaware of an earlier proof of the full realization statement in the sources we could examine.

## Scope of the search

The [D3 dossier](https://github.com/Polik9000/integer-complexity-lab/tree/14f494b13ad7597f17dce659a85aeb3f89c2d93d/research/structure-atlas/D3-priority) was reviewed in full, including its report, source catalogue, matrix, search log, open questions and publication assessment. Its search log is a record of that stage. For this synthesis I checked the central primary texts above and repeated targeted web and arXiv searches using author names, the affine title and formula, integer complexity with *drop pattern*, *stabilization length*, *unstable numbers*, *unbounded* and related terminology. I also checked the publisher's references rather than inferring the journal numbering from arXiv. For [J. M. Campbell's related article](https://doi.org/10.1080/00150517.2025.2545251), the abstract alone does not settle the scope of results on cheaper multiples. Indexing gaps, unindexed talks, unavailable texts and alternate formulations remain possible. No private manuscript or correspondence was obtained. No authors were contacted.
