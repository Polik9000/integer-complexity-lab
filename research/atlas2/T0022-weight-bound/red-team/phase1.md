# Red team J — phase 1 (written before reading T0022 README)

Sources read: Altman WO (w.txt) Def 2.3, 2.5, Prop 2.6, Thm 2.7, 2.9, Def 4.1, Prop 4.2, 4.5, Def 4.6–4.8, Prop 4.9, Thm 4.10;
Altman TCS (a.txt) Def 2.10–2.12, Prop 2.13, 2.14, Def 2.15–2.17, Thm 2.19, App. A; manuscript main.tex Lemma 2.1 (digit),
Lemma 2.2 (first attainment), Lemma 3.1 (separation); T0003 README §0–2 (Lemma 2.2', Lemma S, Obs P, Thm A); T0015 README.

## Claim (1) — reduction to pairs and regions: VALID
- n = 3^j m, m leader, delta(m)=delta(n) (WO Prop 2.6); s(3^j m)=s(m). OK.
- S_K = T0015 covering of B_{K delta(2)} (INV_K). m = f(3^e) [or 3^i f(3^e)] with ||m|| = C+3 sum e (+3i). Then
  delta(m) = ||m|| - 3log3 m = C + 3 sum e - 3 log3 f(3^e) = delta_{f,C}(e): EQUALITY by definition of efficient
  (WO Def 4.6). The 3^i factor cancels in both ||.|| and log. OK.
- Monotonicity: TCS Prop 2.14 (delta_{f,C} = C - 3 log3 g(3^{-k}), g reverse polynomial, strictly increasing in each
  variable). Independent check: f = A x_i + B with A,B >= 0 in other vars and B>0 (constant term >0, coefficients >=0),
  delta = const - 3log3(A + B 3^{-k_i}) strictly increasing in k_i for all real k_i >= 0. So for large vars e_i >= E+1,
  moving them one by one down to E+1 decreases delta: delta(m) >= delta_{f,C}(small, E+1,...). OK.
- Subadditivity: f multilinear, nonneg integer coeffs; f(3^e) = sum_{S subset L} 3^{sum_{i in S} e_i} P_S(3^{e_small}),
  so s(m) <= sum_S s(P_S(3^{e_small})) by s(x+y)<=s(x)+s(y), s(3^r x)=s(x). P_S must be evaluated at 3^{e_j} (not e_j).
  Valid. Non-efficient or non-leader points in the region only enlarge the max (over-approximation), harmless.
- Optional filter: a region/point with delta_{f,C}(small,E+1) >= K delta(2) is empty for leaders of B_{K delta(2)}; dropping
  it is valid. (Does not change the S_34 numbers below.)
- Dependencies (not re-proved here): INV_34 for T0015's pruned S_34 (Altman Thm 4.10 + rules R1–R5, D1, D2, T; red team G;
  table validation to 4e9). The bound is only as good as INV_K.

## Claim (2) — numbers
Own code: scratch/redteam/J/code/myweight.py (own parser of Altman format into multilinear
dict polynomials; no repo import). 8280 pairs, max degree 3.

| E | bound over S_34 (filtered; unfiltered identical) | argmax |
|---|---|---|
| 0 | 2.967259 | 32768(3x+1)(3y+1):38, (L,L) |
| 1 | **2.590458** | same, (L,L) |
| 2 | 2.458851 | same |
| 4 | 2.399325 | |
| 6 | 2.392671 | |
| 10 | 2.391890 | 32768(3x+1)(3y+1):38 (9,L) |

=> 2.5905 is REPRODUCED, and it corresponds to E = 1. It is a valid but loose upper bound; E=10 gives 2.39189.
Independent table scan (own C, cost.bin to 4e9, code/scan.c, output code/scan4e9.txt): max over all n <= 4e9 of
log2 s - delta = 2.391885 at n = 1934950400 = 2^15(3^10+1) (delta ~ 2.608); for delta < 34 delta(2) and < 43 delta(2) the
same. So the S_34 bound is essentially sharp at E=10 (sup ~ 4 - delta(2^15) = 2.391839 + O(3^-10)).
S_43 value 2.6898 NOT recomputed (second implementation's file not used in phase 1); by analogy it is presumably also an
E=1 figure and would drop to ~2.392 with larger E, if S_43 is a correct covering.

## Claim (3) — conditional Theorem A with kappa_H
Places where the digit bound (Lemma 2.1 eq. weight) enters the proof of Theorem A:
 a) Lemma S(i) (= Lemma 3.1 first paragraph): s(y) for the larger operand of a tight sum of N; delta(y) < delta(N) <= Lambda
    (Obs P). Replacement s(y) <= 2^{Lambda+3}. Aux conditions: 3^k > T(Lambda) and 2k - 2B(Lambda) > 2^{Lambda+3}; both follow
    from k > 2^{Lambda+7} (2k - 2^{Lambda+3} >= 31*2^{Lambda+3} > 2B). OK.
 b) Lemma S(ii): tight product s(d)s(f) <= 2^{delta(d)+delta(f)+6} = 2^{delta(N)+6} <= 2^{Lambda+6}; slack version via
    s(d)=s(3^K d) <= 2^{delta_st(d)+3} gives 2^{Lambda+H+6}. Then M' = 2^{Lambda+6} (H=0), width condition
    k > 2(M'+l)+log3(a+b), and k >= kappa_H gives it since V_H + 3log3(b+1)+3 > 2 floor(log3 b). M' need not be an integer.
    OK.
 c) Lemma 2.2/2.2' (first attainment), used for K(a) <= V(Lambda) (b=0) and K(A) <= V(Lambda+1) (upper bound):
    s(y) <= 2^{delta(y)+3} <= 2^{D+3}, 2v - 2B(D) <= 2^{D+3}, v <= B(D) + 2^{D+2}. V_H(D) = floor(D/e)(B(D)+2^{D+2}),
    monotone. The defect-gap part (count <= floor(D/e)) and x <= T(D) are not digit bounds; unchanged.
 No other use of the digit bound in Thm A (Obs P uses the gain e, not the digit bound; kappa recursion in b is unchanged
 because the Lambda-part is the same for all children).
 **ERROR found**: with D = Lambda+1, c) gives V_H(Lambda+1) = floor((Lambda+1)/e)(B(Lambda+1) + 2^{Lambda+3}), not
 2^{Lambda+2} as written in kappa_H. The claim's own corollary (4) with beta=3 gives 2^{Lambda+beta} = 2^{Lambda+3},
 confirming the inconsistency. Fix: write 2^{Lambda+3}; OR rescue 2^{Lambda+2} with an extra argument: in the upper bound
 delta_st(A) <= Lambda + 3log3(1 + b 3^{-k}/a), and for k >= kappa_H this excess is < e, so delta(y) <= delta_st(A) - e <
 Lambda for the terminal-sum operand y, giving s(y) <= 2^{Lambda+3} and v <= B + 2^{Lambda+2}. Either way must be stated.
 Remark: kappa_H < kappa only for Lambda >~ 0.85 (2^{Lambda+7} vs 2*ceil(2^{Lambda/e})); for small Lambda kappa_H is larger.
 Both thresholds are valid, so min(kappa, kappa_H) may be used; "improvement" only for Lambda >~ 0.8.

## Claim (4) — unconditional for Lambda < 43 delta(2) - 1
Numbers whose digit sums are bounded: (a) y with delta(y) < Lambda; (b) tight factors d,f with delta <= Lambda (H=0, only
tight products used in Thm A); (c) operands y inside Lemma 2.2' with delta(y) <= delta(w) - e <= D - e, D = Lambda (b=0) or
delta_st(A) < Lambda+1. All < 43 delta(2) when Lambda + 1 <= 43 delta(2) (even Lambda < 44 delta(2) - 1 would do for (c)).
Formula 2^{Lambda+2beta+1} + floor((Lambda+1)/e)(B(Lambda+1)+2^{Lambda+beta}) + logs: consistent (products 2^{Lambda+2beta},
sums 2^{Lambda+beta}, first attainment B + 2^{D+beta-1}). Aux: 2k - 2B > 2^{Lambda+beta} holds. VALID given (1) with a
correct S_43. Caveat: Lemma C / slack products (H>0) are NOT covered by (4) unless Lambda+H < 43 delta(2).
Caveat: (4) rests on S_43 being a correct covering of B_{43 delta(2)} from a second implementation — check its validation.
