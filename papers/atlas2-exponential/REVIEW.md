# Scope and review record

Internal manuscript for mathematical review. No submission, distribution to
reviewers or merge is requested by this pull request. The repository is public.

## Source snapshots

| Input | Commit | Use |
| --- | --- | --- |
| [#32](https://github.com/Polik9000/integer-complexity-lab/pull/32) | [55a6586](https://github.com/Polik9000/integer-complexity-lab/tree/55a658676d225ed96fc865cfdc28e9222249f496) | Corrected T0049, R-0398 and R-0399, earlier upper bounds in T0031 and T0048. This is the base of the paper branch. |
| [#33](https://github.com/Polik9000/integer-complexity-lab/pull/33) | [63331d2](https://github.com/Polik9000/integer-complexity-lab/tree/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit) | Review of **ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4**, including the terminal summand and the real parameter. |
| [#34](https://github.com/Polik9000/integer-complexity-lab/pull/34) | [afaa260](https://github.com/Polik9000/integer-complexity-lab/tree/afaa260b3f3eb2186c1112396678a887c81560f2) | Arbitrary number of factors, real statements, new direct proof of the explicit upper bound and verification record. Separate tree based on ec0eee3. |

The distinction between branches matters. The older two-factor status in #32
describes the code present there. The statement for arbitrary length lives in
#34. Its constant 4096 comes from the direct expression argument. The
older covering estimates have other constants. No supplementary claims from
the reviewer's research extensions are used.

## Subsequent formalization review

While the manuscript was being prepared on 27 December 2026,
[#35](https://github.com/Polik9000/integer-complexity-lab/pull/35)
appeared at [0b5d2a4b02cf9607dd9519c8d072597f1d8e0172](https://github.com/Polik9000/integer-complexity-lab/blob/0b5d2a4b02cf9607dd9519c8d072597f1d8e0172/research/atlas2-formalization-audit/POSUDEK.md).
It reviews afaa260, confirms both formal statements and reports 11 minor and
four informational findings. It independently restates the definitions and
extremal conclusions while reusing the core arithmetic. It does not review
this manuscript. All four input PRs were open at this check.

| Points from #35 | Resolution in this manuscript |
| --- | --- |
| A1, A2, A12 | Theorem 1.1 spells out the pointwise estimate, stable-defect convention, witnesses and attainment for all nonnegative budgets. Appendix A separates the two boundedness arguments. |
| A3 | The incorrect decimal smoothing is absent. The lower estimate is rounded down for real budgets, then bounded by the exact smooth expression. No shared register is edited here. |
| A4, A5, A13 | Sections 5–8 treat arbitrary groups, the positively weighted sum, cuts, carries and a coefficient comparison after a common shift. The formal map distinguishes direct dependencies from checked corollaries. Levels are existential. |
| A6, A8 | Sections 2–3 give the full induction and digit-sum bound, including the tighter count, cost identity, small children and reduced products. The theorem keeps 4096 for direct comparison. |
| A7, A9–A11 | Section 1.2 credits the qualitative implication of Altman's work, earlier internal results and announced affine work. Appendix B evaluates both T0048 expressions at five budgets. |
| A14, A15 | File imports are distinguished from theorem dependencies. Axiom checking and kernel replay are reported separately. This branch changes no verification code in the input projects. |

## Review questions

- Does the first occurrence of the minimum agree with the definition via
  a stable tail, including the exception at 1?
- In the upper bound, check both charges at an optimal sum, inheritance of
  reducedness at a product and the transition from an integer to a real budget.
- Check that the common affine threshold is chosen after all fixed data.
  Products can have composite factors and repeated prime divisors.
- In the digit argument, check carries across a gap separately from subtraction
  within a block. Check the last cost even when the remaining product is 1.
- Compare the final types, pinned imports and axioms against the printed theorem.
  A machine check of a formal statement cannot establish priority or certify a
  typeset proof.

The review of the earlier snapshot was AI-assisted. PR #35 supplies a further AI-assisted check of #34. Independent human
scrutiny of the revised paper and the prior art remains open. No human approval
is inferred from a green CI job or an open pull request. Authorship, consent to
submission and priority remain matters for the human project lead.
