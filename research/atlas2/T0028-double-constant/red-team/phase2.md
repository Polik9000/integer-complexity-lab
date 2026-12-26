# Phase 2 (after reading T0028 README)
- Lemma 1, Lemma 2, Thm 3, Thm 4 in README match phase 1 step for step. No mathematical error.
- Lemma 2 adds hypothesis 3∤b (unneeded; true for family). Holds for any 1<=b<a.
- Thm 3 step 1: gamma condition bound "2Phi(r+4)+3l_{r-1}+5" (phase1: +1) - looser, still valid; strict > holds.
  Omits Lemma C(ii)'s side condition l_r > L(c_r) (trivial: L(c_r) <= l_{r-1}+1).
  Step 3 silently uses 3log3(b+1)+log3(a+b) <= 4log3(a+b+1) - fine.
- Thm 4: matches; exponent and nonempty intervals OK; e/ln2 = 0.154672.
- Scope error in "Srovnani a meze": R-0319 (T0008 Cor 2) bounds S_sep (k >= kappa_B(a,b), Lambda_0 ~ 2r+4);
  new witnesses have k ~ 3Phi(r+5)+5l_r << 2M(2r+4) ~ L^{2theta}; for theta>1/2 none lie in S_sep. Also outside
  T0002 C' (one-sided certificate, Lambda = delta(a)+2 < delta(N)); delta(N) may reach 2r+4 > e log2 log3 N.
  Fix: cap for this family follows anyway: k >= 2M(delta(a)+2) => delta(a) < e(log2 log3 X - 1) - 2, N determined
  by (a,k), T0008 Thm 1 on a gives exp((beta+o(1))(lnlnX)^2), same beta = 1.524. Also re-scope T0007 l.18 density remark.
