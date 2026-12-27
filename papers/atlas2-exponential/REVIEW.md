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

The review of the earlier snapshot was AI-assisted. The response in #32 and
the direct proof in #34 still call for independent scrutiny. No human approval
is inferred from a green CI job or an open pull request. Authorship, consent to
submission and priority remain matters for the human project lead.
