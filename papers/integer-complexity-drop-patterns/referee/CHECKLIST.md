# Independent review sheet

This is a blank instrument for a human reviewer. An unchecked item records no assessment. Use [the manuscript](../manuscript/main.pdf) for all numbering. [The dossier](DOSSIER.md) includes test cases and dependencies.

| Review record | To be completed |
|---|---|
| Revision or PDF digest | |
| Date and scope of reading | |
| Sections left unchecked | |
| Relevant prior involvement or limitations | |

## Exact statement and base cases

- [ ] The formula model counts repeated leaves and uses only 1, addition and multiplication. Optimal subtrees may be substituted without changing the model.
- [ ] The size bound deals with 1, 2 and 3. Stabilization gives a minimum, and the least minimizing index is the last strict drop, including the empty support convention.
- [ ] Equation (2) fixes $a,b,k_0$ before both universal indices. The condition $3\nmid b$ is preserved. No starting price or prime input is prescribed.
- [ ] The range in Corollary 1.2 follows, including the missing mixed zero pairs and simultaneous growth.
- [ ] $C_*(1)=0$, $K(1)=1$ and the family $3^k+1$ for the empty list are consistent.

## Uniformity and recurrence, pp. 3–6

- [ ] Verify (4) by shifting indices and multiplying minimizing formulas. Check the domain of the complement identity (5).
- [ ] Redo both inductions in Lemma 2.1, especially $x=1$, $x=y=2$ and the passage to the stable defect at a minimizing multiple.
- [ ] In Lemma 2.2 verify $m=3$, exposed factors of 3, terminal factor 2, the bound on their count and the valuation bound even when a terminal factor is divisible by 3.
- [ ] Verify the binary input bound after Lemma 2.2 separately from the comparison with the leader-cover method.
- [ ] In Lemma 3.1 handle $x>b$ by complementation. Derive the bound on $s(d)s(f)$ independently for tightness and (8).
- [ ] Check the strict width in (9), ancestry of units, equality of the low total with $b$, and whole copies of $d$ including $d=f$.
- [ ] In (10) test both directions of the list of labels, the shift $k-r$, smaller operands, induction on the offset, ties and the limited assertion at offset zero.
- [ ] In Corollary 3.3 derive equality of the constants beyond $V$ before taking a finite maximum. Check that arbitrarily late $j$ are covered.

## Costs of paths and one drop, pp. 6–8

- [ ] Derive (10) by grouping paths by first label. Verify the state and charge at every transition.
- [ ] Confirm (12) and attainment over paths using only powers of three as multipliers. Include the terminal price at offset zero.
- [ ] Bound a path through its **first** multiplier other than a power of three and verify the convention for empty minima in (13).
- [ ] In Lemma 4.2 check $0<b<a$, the role of $3\nmid b$, simultaneous control of the finite set of possible divisors and the absence of a coprimality assumption on $a,b$.
- [ ] Derive (14) for every fixed excess. Check the stable price for arbitrary fixed positive $c$ separately.
- [ ] Reprove Proposition 4.3 without Lemma 5.1. Check the mandatory subtraction before using $a3^v$, the positive offset afterwards and the exact tail. Verify Example 4.4.

## Insertion and records, pp. 8–11

- [ ] Derive both upper bounds from (15)–(17). Identify each use of stability of $t$. Allow $a$ to be unstable.
- [ ] Check $\beta\ge1$, $a\ge3t$ and $a+t<2a$. Reconstruct $3^j b$ by induction at every prefix up to the multiplier.
- [ ] In (18) allow all earlier subtractions and divisions. Check $y\ge1$, $0\le r_i\le r-v$ and $0\le v\le r\le j-h$.
- [ ] Show integrality, nonnegativity and nonvanishing of $w$ separately. Bound the total of all subtractions by the size of one sum formula in (20).
- [ ] Verify $0<w<a$ and $y=3^u+z$ with $0\le z<3^u$. In the branch $z>0$, prove $0<w<3^u$ before deriving $s(az)=s(t-1)+2u-s(w-1)$. Check the complement contradiction when $WS$ is odd and the case $u=0$.
- [ ] In the Horner construction account for empty positions and trailing multiplications down to zero. Recover $+3v$ before cancelling the multiplier correction.
- [ ] Check the ordinary inner costs, the empty minimum, a single threshold in $k$, and the absence of new records after $h+K(a)$.
- [ ] Verify strictness in Lemma 6.1 and what happens at equality. Recompute Example 6.2 and the conditional induction (22)–(24), including $D_0=0$ and all intermediate zeros.

## Realization and scope, pp. 11–14

- [ ] Derive (25)–(27), unique residue choice, growth uniform in that choice, and simultaneous stability for the finite collection of possible low parts.
- [ ] In (28)–(29) check the starting weight, $h_i$ carries, the adjustments $0,2,8$ and cases $h_i=1$ and $Q_i=1$. Confirm the digit order in the table.
- [ ] In Lemma 7.1 recover the exact positions in $[Q_0,P-J_i)$ and the positive spacing $z_{\lambda+1}-z_\lambda+h_\lambda$.
- [ ] Prove the vacancy at $z_i$ under every earlier shift, exact division, the preserved low block, both weights and nondivisibility by 3.
- [ ] Verify (30) and the order of choices. Make sure each application of insertion has fixed inputs. Check that all sufficiently large **last** exponents work with the same $a,b$.
- [ ] Recompute Example 7.2, including both costs of $t_i$, the inherited saving and the infinite tail.
- [ ] For Corollary 8.1 keep valuations at zero as well as positive valuations. Check growth on progressions, preservation of earlier primes and the distinction between many prime divisors and prime inputs.

## Formalization, attribution and review boundaries, pp. 15–16

- [ ] Read the F5 definition of formula size, attainment and universal lower bound before the proof. Inspect all four clauses, including positivity, signed subtraction, index zero and both universal quantifiers.
- [ ] Compare the additive identity and natural-number subtractions with signed differences. Check the bridge between the two tree languages on positive inputs.
- [ ] Consult the [formalization map](../FORMALIZATION.md). Compare the coarser estimates, remainder argument, path aggregation, record calculation and movable high block with the paper. Mark each printed claim left unchecked.
- [ ] If reproducing, fetch both pinned commits, confirm the toolchain and tree, and verify both successful and negative controls. Distinguish the three standard axioms from any new assumption.
- [ ] Distinguish statement fingerprints from type checking, same-kernel replay from external designs, and the two related implementations con-leche and con-ron.
- [ ] Separate the published question, already announced affine prices, deductions from published statements, candidate contribution and remaining questions. Consult [the bibliographic note](../PRIORITY.md).
- [ ] Check whether the standalone disclosure of AI use, lack of assigned authorship and absence of a human review claim accurately convey the manuscript's current status.

## Findings

Use one row per finding. Leave a line of reasoning explicit even for a proposed small correction.

| Location | Contested implication or attribution | Evidence and consequence | Suggested repair |
|---|---|---|---|
| | | | |

Record separate conclusions on the full theorem, the independent single-drop route, the novelty comparison, and suitability for any subsequent step. No decision is preselected.
