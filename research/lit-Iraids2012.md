# Literature note: Iraids et al. 2012 — Cor. 2, the definition of H, Observation 2

Read from the source on 2026-12-14 (Claude Code, thread "Verify Iraids source"), to settle BLOCKED.md B-5(c)
and the open labels of R-0206 (EXP-0008).

## Sources read

| Version | Where fetched | SHA-256 of the PDF as fetched |
|---------|---------------|-------------------------------|
| arXiv:1203.6462v1 (29 Mar 2012) | `https://arxiv.org/pdf/1203.6462v1` | `038e4d8afa005adf8ed11567019ae653e00ac586236b70f5eb82eebad1d651bf` |
| Journal: *Sci. Papers Univ. Latvia, Computer Science and IT* 787 (2012) 153–179 | `https://www.bjmc.lu.lv/fileadmin/user_upload/lu_portal/projekti/bjmc/Contents/787_9.pdf` | `a07ac7e32eb53aa2b77afe473df62b3d52787740b0d25bab56eed2d4e8a88a1f` |

Text was extracted with `pdftotext -layout`; the floor brackets survive in the arXiv extraction (`blog2 nc`) and are lost in
the journal extraction. The PDFs are not committed (copyright); re-fetch and compare the hash.

## Verbatim (arXiv v1; the journal text is the same apart from numbering)

**Corollary 2** (arXiv: after Theorem 6; journal: p. 163, after Theorem 8):

> Corollary 2. (Kaspars Balodis) If n > 1, then ‖2^n − 1‖ ≤ 2n + ⌊log₂ n⌋ + H(n) − 3,
> where H(n) is the number of 1-s in the binary representation of n, i.e., H(n) is the Hamming weight of n in binary.

Proof sketch in the source: from Thm 6/8 (a) A(2n) ≤ A(n) + B(n), (c) A(n+1) ≤ A(n) + 1, with B(n) = 1 and A(1) = A(2) = −1;
rule (c) H(n) − 1 times, rule (a) ⌊log₂ n⌋ − 1 times, giving A(n) ≤ H(n) − 1 + ⌊log₂ n⌋ − 1 + (−1).
Here A(n) = ‖2^n − 1‖ − 2n, B(n) = ‖2^n + 1‖ − 2n.

**Observation 2** (arXiv §5.3 after Table 3; journal p. 174, §5.3):

> Thus, it seems, the upper bound of Theorem 2 is exact for all n = 2^k, k > 0:
>
> Observation 2. For all 0 ≤ k ≤ 5, ‖2^(2^k) − 1‖ = 2 · 2^k + k − 2.

## What this settles

| Question | Answer | Status |
|----------|--------|--------|
| Is H the binary Hamming weight? | Yes, defined verbatim in Cor. 2. The floor is ⌊log₂ n⌋. | `LITERATURE` (source read) |
| Does our formula match the source's Table 3 bound column? | Yes: ⌊log₂ k⌋ + popcount(k) − 3 reproduces all 38 printed values of the column "⌊log₂ n⌋ + H(n) − 3" for n = 2..39 (script in RESEARCH_LOG 2026-12-14). | `COMPUTATIONALLY VERIFIED` (against the printed table) |
| Is the value 132 for 2^64 − 1 what Observation 2's formula gives at k = 6? | Yes: 2 · 2^6 + 6 − 2 = 132. Our plan note's form 2^(j+1) + j − 2 is the same expression. | `LITERATURE` (formula) |
| What does the source actually claim at k = 6? | Nothing proven: Observation 2 is stated for 0 ≤ k ≤ 5 only; the sentence before it says "it seems" the bound is exact for all n = 2^k. k = 6 (n = 64) is the first case beyond their 10¹² range. | `LITERATURE` |
| Relation between Observation 2 and Cor. 2 | For n = 2^j, ⌊log₂ n⌋ = j and H(n) = 1, so Cor. 2 gives ‖2^(2^j) − 1‖ ≤ 2^(j+1) + j − 2. Observation 2 at j is exactly "Cor. 2 is tight at n = 2^j". | `PROVEN` (one line of arithmetic) |

## Two small slips in the source (do not change any of our results)

1. **k = 0 in Observation 2.** For k = 0 the formula gives 2 · 1 + 0 − 2 = 0, but ‖2^1 − 1‖ = ‖1‖ = 1 (their own Table 3
   lists A(1) = −1, i.e. ‖1‖ = 1). So Observation 2 as printed is false at k = 0 and correct for 1 ≤ k ≤ 5
   (‖3‖ = 3, ‖15‖ = 8, ‖255‖ = 17, ‖65535‖ = 34, ‖2^32 − 1‖ = 67, all in Table 3 and in our tables). Cor. 2 itself requires
   n > 1, consistent with the k ≥ 1 reading. Status of the slip: `PROVEN` (‖1‖ = 1 by definition).
2. **"Theorem 2" cross-reference.** The sentence before Observation 2 and the sentence before Table 3 call the bound
   "the upper bound of Theorem 2"; Theorem 2 in both versions is the equality case of ‖n‖ = 3 log₃ n. The bound meant is Cor. 2
   (the Table 3 column is Cor. 2's expression).

## Consequences for our records

- R-0206 (EXP-0008) said "H = Hamming weight, our reading" and "(i) not checked against the source". Both are now
  source-checked; R-0206 is superseded by R-0207.
- With R-0203 (k = 64 certified), Observation 2 now holds for 1 ≤ k ≤ 6: the k = 6 case is `COMPUTATIONALLY VERIFIED`
  (not `PROVEN`), see R-0207. The general statement for all k ≥ 1 stays a `CONJECTURE` (H-0003).
- Tightness of Cor. 2 over all our data (k = 2..69): k ∈ {2, 3, 4, 5, 8, 10, 11, 16, 17, 32, 33, 34, 64, 65, 66, 67, 68, 69}.
  For k = 68, 69 the tightness rests on the `CONJECTURE` values of R-0204.
