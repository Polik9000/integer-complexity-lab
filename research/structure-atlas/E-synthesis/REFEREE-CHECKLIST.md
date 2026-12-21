# Independent mathematical review sheet

The boxes below are for a **future human reviewer**. They are intentionally empty. Please identify the exact revision read, distinguish gaps in proof from stronger statements that fail, and record a reason for each substantive objection. The [proof](PROOF.md) is intended to be readable first, without the prior reviews or experimental tables.

## First reading

- [ ] Write the quantifiers for the target in your own notation. The final coefficient and offset must be fixed before the last exponent grows. A common threshold must work for all outer shifts.
- [ ] Check that the ordinary formula grammar counts repeated leaves and that optimal subtrees can be substituted. Verify the small values and $C_*(1)=0$.
- [ ] Derive nonnegativity, finite support, the sum of the drops and the index of the last one. Check the zero case separately.
- [ ] Test whether any step in §§1–8 requires either computed data or a statement available only in the announced paper Q. No such input is intended.

## Uniformity and roots

- [ ] Check both defect increments for a tight sum, including $1+3$ and $2+2$. Verify the stable digit inequality by passing to an attaining multiple.
- [ ] At the first minimizing multiple, justify the exclusion of an exposed factor of value 3, including the exception when the whole value is 3. Bound the total valuation of terminal factors even if some are divisible by 3.
- [ ] Prove that a tight sum cannot borrow across the gap for arbitrarily large exponents.
- [ ] For an arbitrary product within fixed **stable** excess, bound the number of uncarried unit monomials. Track both their possible positions and the value of the low group after all carries.
- [ ] Check the strict span inequality and the grouping into entire translates of the smaller factor. Include an equal-factor competitor.
- [ ] Verify necessity and sufficiency of all labels in A, induction on the offset for **all** coefficients, the shift $k-r$, and eventual equality of the complete set of minimizers.
- [ ] Recover the single onset for all outer shifts. Explain why the column equality for a fixed $j>V$ is independent of $k$ before using it simultaneously.

## Factor costs and insertion

- [ ] Verify (1) on an arbitrary path. Price a first non-pure multiplier involving a proper divisor using stable costs. Check the minimum over the empty divisor set.
- [ ] Reprove (2) with the full excess budget. Test the case of a factor common to $a$ and $t$. Verify (3) and stability independently.
- [ ] Derive the exact one-drop family for arbitrary $h,G\ge1$ without (4). In particular $t=1$ is unstable.
- [ ] Check both constructions giving the upper bounds in (4), including propagation from each earlier shift.
- [ ] Reverse the operations before the first full multiplier. Check $r_i\le r-v$, $0\le v\le r\le j-h$, $y\ge1$, and the distinct reasons that $w$ is integral and positive.
- [ ] Bound the sum of **all** subtractions by the size of one formula. Check $w<a$, $0\le z<3^u$, the complement estimate on $az$ and strictness for odd $WS$.
- [ ] Compute the Horner degree with exponents missing at either end. Show where the term $3v$ is recovered, and why the running minimum is of ordinary prices.
- [ ] Check constancy after $h+K(a)$ and the absence of an implicit assumption about when a numerical onset occurs.

## Realization

- [ ] Derive (5) with the correction $\Delta(a)$. Prove that the strict inequality $f>3q$ is available **before** every inheritance, including adjacent unit events in the desired output.
- [ ] Reconstruct a pattern such as $(0,1,0,0,4)$ backward and forward. Verify every zero and the infinite tail.
- [ ] Check the new seed block $U_q+1$ and adjustments $0,2,8$ directly. Check (7), the count of $h+\epsilon$ carries, the digit absorbing the last carry, and the weight recurrence (8).
- [ ] Show the middle unit stays on a zero after every permitted shift. Verify $3\nmid b_i$, no overlap, $Q_R=1$ and the cases $h=1$ and $R=1$.
- [ ] Check the order of finite choices, then $m,\ell,k_1,\ldots,k_R$. Each $t_i$ must be stable before choosing the coefficient. Establish the margin and next-size invariants without changing earlier choices.
- [ ] Check that increasing the last exponent produces infinitely many distinct inputs. Verify the empty support using $3^k+1$.
- [ ] Verify the progression argument of §9 including primes that divide the coefficient and primes of valuation zero at the reference term. It proves no primality assertion.

## Independent secondary assessment

- [ ] Compare [Altman's question](ALTMAN-QUESTION.md) with the original journal, preprint and thesis. Separate joint unboundedness, quantitative bounds, density and bit complexity.
- [ ] Compare [earlier work](PRIORITY.md), especially SS Corollaries 5.4–5.5 and AR23 §5.2. If Q becomes accessible, check arbitrary offsets, all optimal roots, stable splits, insertion and exact infinite profiles individually.
- [ ] For optional B, check the fourth-moment exceptional count relative to the prime supply and the **sum** of exponent losses along an entire recursion path.
- [ ] For the optional adjacent differences, verify the coefficient-2 lower bound and both exact constructions. For the separate gap result check the new quotient argument without importing stability of $t$.
- [ ] If assessing the computational archive, apply [the patch](atlas-c.patch) to the specified C object only. Check both gcd and lcm, all denominators, and [the scope of replays](REPRODUCE.md). These are independent of the analytic verdict.
- [ ] Read [the AI disclosure](AI-USE.md) and distinguish the parts actually checked in this review.

## Requested review record

Record the reviewer, date, exact Git commit, sections independently checked, first failing implication if any, proposed correction or counterexample, scope of any literature comparison and whether the candidate is suitable for preparation as a paper. Give separate assessments for E, the short one-event proof, optional results and originality. Silence about a section should be treated as unreviewed.
