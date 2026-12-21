# Priority, scope and primary sources

Review date 21 December 2026. **The candidate contribution is the inverse theorem with its full order of quantifiers.** For each finitely supported nonnegative integral pattern, one fixed pair $a,b>0$ with $3\nmid b$ works for every sufficiently large $k$ and every step $j\ge1$. No claim of priority for an arbitrary affine cost formula is needed.

## Evidence checked for the manuscript

Numbers below are tied to the indicated versions. The [bibliography](manuscript/refs.bib) includes the journal metadata and links. The proof in the paper does not invoke any of these results as a black box.

| Source and exact location | What the source supplies |
|---|---|
| Altman and Zelinsky, [online Integers 12A (2012), A1](https://math.colgate.edu/~integers/a1self/a1self.pdf#page=7), Prop. 9(3), Def. 11, Thm. 13, pp. 7–8. [Publisher record](https://doi.org/10.1515/integers-2012-0031) lists **12**(6), 1093–1125. | The decrease of defect, eventual stability and the numerical illustration $107,321$. The two paginations belong to the same work. |
| Altman, Michigan dissertation (2014), [author's copy](https://hjaltman.github.io/thesis-FIXED.pdf#page=133), Questions 5.1.11 and 6.5.1, printed pp. 121 and 183, Tables 5.1 and 6.1. | The questions predate the later article. The second explicitly asks about existence of density. The tables already use the language of drop patterns. |
| Altman, [Michigan Math. J. 64 (2015), 509–538](https://doi.org/10.1307/mmj/1441116656), [v2, Thm. 4.15](https://arxiv.org/pdf/1310.2894#page=15). Altman, [Theoret. Comput. Sci. 652 (2016), 64–85](https://doi.org/10.1016/j.tcs.2016.09.005), [v1, Thm. 4.9](https://arxiv.org/pdf/1603.06122#page=28). | Finite polynomial covers for bounded defect and the refinement for leaders. Expanding the first cover bounds the ternary weight by a finite maximum of sums of coefficient weights. This last observation is a deduction. |
| Altman, [Integers 18 (2018), A45](https://math.colgate.edu/~integers/s45/s45.pdf#page=10), §2.4, Question **2**, p. 10, Table 1, p. 11. [arXiv:1606.03635v2](https://arxiv.org/pdf/1606.03635#page=8), Question **2.5**, p. 8. | Asks about density, a priori bounds and unboundedness. The surrounding discussion distinguishes large values on the same input. It does not ask explicitly for an inverse theorem for every sequence. |
| Same journal article, Thm. 2 (p. 3), Thm. 6 (p. 20), Lemma 1 (p. 27), Algorithm 9 (§6.3, pp. 32–33). | Computability of stabilization, covers of leaders, valuation bound and determination of the drop pattern from the input. |
| Altman and Arias de Reyna, [Int. J. Number Theory 22 (2026), 1281–1326](https://doi.org/10.1142/S1793042126500697). See [published first page](https://www.researchgate.net/publication/400986646_Integer_complexity_Stability_and_self-similarity) and [arXiv:2111.00671v6](https://arxiv.org/pdf/2111.00671), §1.3, Cor. 5.4 and 5.5 (pp. 32, 36), bibliography item [8] (p. 38). | Exact eventual prices under stated conditions, including all outer powers for $a3^k+1$. The proof comparison and numbering here use v6, dated 17 October 2025. The publisher's complete text was unavailable in this check. |
| Arias de Reyna, [arXiv:2302.06224v1](https://arxiv.org/pdf/2302.06224#page=11) (2023), §5.2, pp. 11–12 and reference [12]. | Explicit prior report of the eventual ordinary price $3k+19$ at $73(3^k+1)+6=73\cdot3^k+79$. This is an announced result, with attribution to the joint work below. No separate proof of that price is required here. |

## Deductions from earlier results

* **Effective upper bounds.** If $K>0$, then $3^K n$ has strictly smaller defect than its predecessor, hence is a leader. Apply the 2018 Thm. 6 at a level strictly above the initial defect. The leader uses a polynomial in the cover directly, without a free outer factor of three. Lemma 1 bounds the valuation of its value by the sum of the ternary lengths of its nonzero coefficients, counted per monomial, minus one. Taking the maximum over that finite cover bounds $K$. The proof in the manuscript gives a direct formula without generating the cover. The bound for $\Delta$ is elementary.
* **Replication of an existing pattern.** For $x>1$ with $\Delta(x)\le1$, the two corollaries of the 2025 preprint imply $L_j(x(3^k+1))=L_j(x)+3k+1$ for every $j$ once $k$ is large. Before $K(x)$ put $b=3^j x$ and $a=1$ in Cor. 5.5(1). The ordinary cost $C(b)$ exceeds $C_*(b)$ by exactly one and $C_*(1)=0$. Use Cor. 5.4(3) with $a=1,b=x$ for the whole tail. Only finitely many thresholds enter. This deduction needs a starting witness. Cor. 5.4(1) already covers the stable offset-one family.
* **Necessity and immediate consequences.** Decreases are nonnegative integers of finite support by classical stabilization. The two statistics are the last positive index and the sum. The exact range of pairs, simultaneous unboundedness, and the number of distinct prime factors are consequences here. The first two also have the shorter single-drop proof.

## The announced affine paper

The two authors identify a project entitled *The Complexity of* $q3^k+r$ in the v6 bibliography above. The discussion on p. 6 explicitly points to more general degree-one polynomials. The 2023 attribution establishes concrete overlap at $(73,79)$. The DOI of the 2026 journal publication belongs to *Stability and self-similarity*. No DOI, theorem number or scope is assigned here to the announced work. A bibliographic description as “in preparation” records the cited version's statement. It does not establish current private status.

The extent of overlap remains unresolved. In particular, compare separately

1. eventual ordinary costs for arbitrary fixed coefficients and offsets,
2. enumeration of all optimal final operations and separation for products with bounded **stable** excess,
3. one threshold for every outer shift,
4. an exact minimum involving ordinary costs, and the inverse construction of a single drop,
5. simultaneous prescription of every size and wait with the exact infinite tail and one fixed family.

If only the affine result is earlier, attribute it and assess the inverse construction on its own. If single drops are earlier, narrow the contribution to what the multistep argument adds. If a prior theorem already implies the full assertion, withdraw the priority claim and reassess the value of the proof itself.

## Search boundary

The check used the primary texts above, [Altman's publication and draft list](https://hjaltman.github.io/), and targeted web and arXiv searches with the authors' names, the affine title and formula, “drop pattern”, “unstable numbers”, “stabilization length”, “unbounded” and tripling. The [earlier comparison matrix](https://github.com/Polik9000/integer-complexity-lab/blob/14f494b13ad7597f17dce659a85aeb3f89c2d93d/research/structure-atlas/D3-priority/PRIORITY-MATRIX.md) supplied leads. No separately inspectable text of the announced work or earlier equivalent complete theorem was located. Unindexed work, different terminology and inaccessible versions remain possible. No authors were contacted.

The proof leaves the existence and value of natural density, sharp growth, least witnesses and prime realizations unresolved. It establishes no unconditional priority, journal suitability or human endorsement.

## Checks at integration

G rechecked the two numberings of Altman's question, the three components, the announcements in the joint preprint and the specific attribution by Arias de Reyna. The third part asks whether $K$ and $\Delta$ can be arbitrarily large. A single input with both large follows by taking $h=G$. The universal prescription is a stronger inverse problem. The explicit estimates in §2 concern the second part and are not claimed as the first effective method. For $n=1$ the first bit still costs one leaf and $\Delta(1)=1$. No claim about density follows from these estimates.

The [first-contact brief](referee/BRIEF.pdf) poses the overlap question to a future reader. The review by Claude, the four suggestions attributed to Gemini, and the formal proof supply no bibliographic priority evidence. Targeted searches at integration did not settle the scope of the announced work. A comparison with any available full text remains important before a publication decision.
