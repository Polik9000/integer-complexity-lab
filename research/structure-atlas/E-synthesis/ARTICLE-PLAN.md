# Proposed research article

**Working plan for external review.** This is a proposal for a stand-alone article. Authors, venue and final manuscript remain undecided.

## Title

**Prescribing Drop Patterns in Integer Complexity Under Multiplication by Three**

## Proposed abstract

The integer complexity $C(n)$ is the least number of ones needed to express $n$ using addition and multiplication. The sequence $C(3^j n)-3j$ is nonincreasing and eventually constant. We prove that its successive decreases can be prescribed arbitrarily, subject only to being nonnegative integers of finite support. For each prescription we construct positive integers $a,b$ with $3\nmid b$ such that every sufficiently large member of the family $a3^k+b$ has exactly these decreases, including the entire constant tail. In particular every positive pair of stabilization length and total decrease occurs infinitely often, even with a single strict decrease. This answers the unboundedness part of a question of Altman. The proof uses a ternary digit estimate to control all optimal factorizations, derives an eventual recurrence for affine families, and inserts prescribed decreases by tracking successive minima of ordinary complexity.

## Main theorem as proposed

Let $C$ denote integer complexity with formulas over $1,+,\times$. The set of sequences

$$
\big(C(3^{j-1}n)+3-C(3^j n)\big)_{j\ge1},\qquad n\in\mathbb Z_{>0},\quad 3\nmid n,
$$

is exactly the set of finitely supported sequences in $\mathbb Z_{\ge0}$. More precisely, for each such sequence $(d_j)$ there exist $a,b,k_0\in\mathbb Z_{>0}$ with $3\nmid b$ such that for every $k\ge k_0$ and every $j\ge1$,

$$
C\big(3^{j-1}(a3^k+b)\big)+3-C\big(3^j(a3^k+b)\big)=d_j .
$$

No initial cost, least input or bound on the number of digits of the smallest witness is prescribed. State the corollary for $(K,\Delta)$ immediately, including the exceptional pair $(0,0)$.

## Proposed order of exposition

1. **The inverse problem.** Normalize the prices. Give the small example $107\mapsto321$ only if its external and finite inputs are documented. Alternatively use the fully analytic example $3^k+1$. Identify the exact question, the empirical patterns and older affine results.
2. **Uniform first attainment.** Prove the ternary digit estimate and the bound on $K$ under bounded defect. Explain the distinction between an exposed factor of value 3 and a terminal factor divisible by 3. Include the elementary bound depending only on $n$ in a remark.
3. **Affine families.** Establish separation for sums and for products with bounded stable excess. Derive the recurrence by strong induction on the offset, including all ties. Pass to all outer shifts by one uniform first-attainment bound.
4. **A single event.** Introduce the excess for proper stable factorizations and prove the pure-path and proper-factor estimates. The special family $3^\ell+c$ then gives a short, logically separate proof for one event. It illustrates how a later multiplication makes one previously impossible factor available.
5. **Insertion.** Prove (4) including the quotient argument and the Horner charge. Highlight the ordinary running minimum. Show the effect on a list of events and work through $(0,1,0,0,4)$ before introducing general indices.
6. **Realization.** Plan backward. Prove the formal weight identities first, then realize the digits with one low-block convention. State the order of the large parameters explicitly. Finish the full induction and give the empty case.
7. **Consequences and limitations.** Include distinct prime divisors. Discuss the prime-input question and density separately. If length allows, add the two-coefficient proof of the adjacent differences. A quantitative appendix can give the simultaneous $\Omega(\log\log n)$ subsequence at the expense of prime counting. Omit the data audit, masks, restricted grammar and compact sets from the main paper.

## Minimal proof checklist for the author

| Required statement | Exact place in [the proof](PROOF.md) | Failure it prevents |
|---|---|---|
| Size bound, stable identities and telescoping | §1 | Off-by-one indices and an incorrect empty case |
| Digit bound for ordinary and stable costs | §2 | Ignoring costly-looking factors whose stable prices are small |
| First minimum uniformly bounded by defect | §2 | A later unobserved drop |
| All-root separation, also with stable slack | §3 | Missing a rival product or tie |
| Affine recurrence and one onset | §3 | A wrong base, shifted exponent or infinite maximum |
| Path inequalities and transfer of $\gamma$ | §4 | A proper divisor becoming cheap after nesting |
| Full-multiplier lower bound and matching upper bound | §6 | Losing $3v$ and tracking normalized records |
| Strict record transformation and reverse compensation | §7 | Disappearance of a small inherited event |
| Finite residue choices, carry counts, disjoint supports and parameter induction | §8 | Circular choice of thresholds or spurious carries |

The separate §5 is dispensable for the main implication. Keeping it makes the answer to Altman's boundedness question independently reviewable. The core proof is elementary. A covering-theorem route would obscure the explicit thresholds and give a longer list of dependencies.

## Literature placement

Use the full bibliographic entries and version-specific pointers in [PRIORITY](PRIORITY.md). The minimum primary list is AZ (stabilization), D14 and A18 (the question and patterns), W and R (bounded-defect polynomials), SS (existing affine families) and AR23 (the announced work Q). Include AR24 if discussing its example, VL for adjacent differences and Selberg or an equivalent primary PNT reference only for the quantitative appendix. Distinguish the journal Question 2 from arXiv Question 2.5. Cite Q as an announcement through the sources that actually mention it. Do not assign Q a DOI, theorem number or verified scope.

**Suggested relationship to prior work.** Altman asked about the size of $K(n)$ and $\Delta(n)$ and the density of unstable integers. The theorem gives arbitrary simultaneous values in the positive quadrant, and resolves the unboundedness question. A direct bound on the first stable index also follows from the proof. Coarse bounds on savings follow from classical estimates, and earlier work yields effective bounds for the index through leader coverings. The density question remains open here.

Use the qualified priority paragraph in [PRIORITY](PRIORITY.md) only after updating the literature check. The candidate contribution is the realization theorem with its exact infinite tail. Treat the eventual equality for $73\cdot3^k+79$ as prior work.

## Likely referee objections

| Objection | Required response |
|---|---|
| An earlier degree-one theorem may imply this. | Compare exact hypotheses for arbitrary offsets, arbitrary profiles and one onset for all outer shifts. Report inaccessible text. Avoid a claim of precedence. |
| A representation theorem does not exclude other optima. | Show the span bound on the full smaller-factor block and prove both directions of the recurrence. |
| The limit in $k$ may hide a saving at a moving $j$. | Give the finite $V$ argument before using any stable minimum. |
| A proper divisor may be shared by the coefficient and remainder. | Use the strict excess budget on stable splits. The proof never assumes $\gcd(a,t)=1$. |
| The second branch appears to use the wrong normalization. | Price the preceding subtractions as a polynomial of degree at most $r-v$ and display the cancellation. |
| The digit choices may depend on future exponents. | Exhibit all formal weights and finitely many candidate remainders before selecting the seed. |
| The theorem may rely on experimental costs or automated endorsement. | Separate the analytic proof, optional examples, code and [AI record](AI-USE.md). A human reader must verify the mathematics. |

A referee can work directly from [PROOF](PROOF.md) and [the checklist](REFEREE-CHECKLIST.md). The complete article should be drafted only after mathematical and priority review.
