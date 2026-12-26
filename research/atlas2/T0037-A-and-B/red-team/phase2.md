# Phase 2 (after reading README)
- Veta 1: proof step 2 "2^{5.39267} < 42" false (42.010) -> own route needs r>=40. Statement for r>=39 still true via integrality:
  delta_st(a)>=2 => C_*(a)>3l+2 => C_*(a)>=3l+3 => Delta<=r-1; delta<2 => s<=21 => r<=18. So r>=19 (R-0341; S_34 suffices),
  r>=2501 unconditional (Veta W(2)=2503.7). README's 8150 from bound <8153 is valid but loose.
- "(A) platí" used for the GOOD case (F >= C(a)+3) while (A) is defined as F <= C(a)+2: inversion in Verdikt 1-2, 2(a), 2(c).
- 2(b): "6 000 náhodných členů" = 6000 samples, 2568 distinct (r=1: 15, r=17: 1). Qualitative: distinct 2196/2568 flagged (<=C+2),
  2028/2568 with <=C+1. Example 2391482 verified (2+42=44<=46). odd r: 1274/1277 distinct have d=2 flagged. r>=7 all C<Horner OK.
  Verdikt "gamma(a)>=3 mostly fails": test bounds C_*(d)+C_*(e)-C(a), i.e. gamma <= Delta(a)+2 with Delta uncertified; not gamma<=2.
  "defect grows only like log2 #digits (Veta W)": Veta W is a lower bound; upper bound is T0031 Cor. 5 (repunits).
  r=1 d=2 strict split impossible for l>=79 under R-0341 (s(a/2)=l).
- 2(c): prefix with free x3 steps: sum C(t_i) can be < C(t) (-1,x3,-1: 2 vs C(4)=4). Use P>=max(1,s(t)).
- Lemma 3 correct; label: second part PROVEN vs LITERATURE (Veta W).
- §4 labelled analysis (good) but (BA) is FALSE as stated: Y=X(3^K+1), A=B=X=R_m, K>=2cm: delta(Y)<=delta(X)+1 while
  RHS >= delta_st(X)+delta(X)-O(1), delta_st(R_m) >= log2 m - (2+o(1))loglog m -> inf. "Data jí neodporují / otevřené" wrong.
  Also motivating example y=N-c has B~3^k so K>=c log3(AB) fails: (BA) would not even apply.
  Product case not analysed (admitted).
- Verdict Outcome C: honest for (A) (relative inequality); for (B) "přesná překážka" overclaims: candidate (BA) refuted, products open.
