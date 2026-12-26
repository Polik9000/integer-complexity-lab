# Phase 2 notes (T0014 README, azcheck.py, dips.py)
- Lemma 1 = my (B): correct. Rstar-1300.txt identical to my independent R* (code/rstar_mine.txt).
- Lemma 3 = my (C): correct; R*(c) = -C(c) for c=1,2,3 confirmed.
- Veta 2 = my (D): correct. Family (7) exclusion via a>=2 (c >= 2*3^{k-1}-4*3^{k/2}) is valid and simpler than mine.
  azcheck enumeration complete (k<=13, j<=k/2, a-range from y; c^2<=3^k exact). 20 candidates = my 20 (AZ route and
  brute force over N<=1e7). Output reproduced byte-identically. sigma >= 0 for all, so only R* <= -1 is needed.
  Bounds in README loose but safe (a<=2049 vs true <228; k<=12 README vs 13 script).
- Veta 3 = my (A): proof correct; dips.py 32 table cases OK (identity only machine-checked for k<=200; my script p<=3 all q).
- ERROR: (L1) in T0011 (line 122) requires a>=2, 3!|a, 3!|b. Veta 3 counterexample has a=1, so "(L1) REFUTED for all
  constants" and "route via T0011 Veta 7 closed" do not follow. Naive a=2 transfer (b=3^m-1-2*3^j) shows NO dips below
  plateau in table (plateau 5 < 2+s(b)=8). Theorem A sharpness (T0003 line 60, pointwise in k, any a) is fine.
- Gap: kappa(Lambda,1,b) > 2^{Lambda-2} needs b chosen with log b = O(Lambda) (p minimal with 2^{p+1}-2 >= Lambda).
- Data spot checks OK: C(14337)=29=C(14336)+1, C_*(59)<=14; 3^k+17 dips k=8..11,13,14,17, tight 2* for k=8..20.
- Unchecked: Dusledek (T0011 Lemma 6 thresholds), "Slabsi verze" (Altman Thm 9(2), 214 a, a=54683), Pozorovani 4 counts.
