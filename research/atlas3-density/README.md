# Atlas III B · Density of unstable integers

Question [RQ-10](../../RESEARCH_QUESTIONS.md), first part of Altman, *Integer complexity:
algorithms and computational results*, [Question 2.5](https://arxiv.org/abs/1606.03635) in the preprint.

- Base [PR #32](https://github.com/Polik9000/integer-complexity-lab/tree/55a658676d225ed96fc865cfdc28e9222249f496), including the corrections after review.
- Separate [PR #33](https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/PROOF-CHECK.md#L104-L113). The review concerns the older `ec0eee3`. Its additional counting argument needs its own check.
- [Experimental plan](../../experiments/EXP-0022-atlas3-density/).

Write C for minimum ones using addition and multiplication. The sequence C(3^j n) − 3j
is nonincreasing by multiplication and bounded below by 3 log₃ n. Write C* for its eventual
value, U for C* < C, and F₁ for C(3n) < C(n)+3. All counts include 1 unless specified.
Separate counts for all integers and those coprime to 3. A lower density bound is weaker
than a natural density formula. Neither follows from observations at a fixed scale.
