# Phase 2 — comparison with T0007 (Lemma 1–3, §2–3) and T0008 (Věta 1, Důsledek 2); Oponentura sections not read

## T0007
* Lemma 1 = my (1). T0007 has the hypothesis h ≥ 1 (the task's phrasing of (1) omitted it; T0007 is right).
  Case j ≥ h: lower bound C(a)+2 from (i)/(ii)/(iii) [gcd(a,b)=1 ⇒ a ∤ 3^x b ⇒ a subtraction precedes], upper bound at j = h by
  the explicit path and for j > h by monotonicity of L_j — correct (equivalent to my explicit 3^{j−h} path). OK.
* §2 / Lemma 2 = my (2). r = 1 convention ℓ_0 := 2 stated twice, consistently; it makes log₃(c+1) ≤ ℓ_0+1, ⌊log₃c⌋ = ℓ_0,
  L(c) = ℓ_0+1 true for c = 11. Inequalities re-derived: κ_B(1,c_r) ≤ 7Φ(r+3)+5log₃(c_r+1)+4 ≤ 7Φ(2r+4)+5ℓ_{r−1}+9;
  γ condition ≤ 2Φ(2r+4)+3ℓ_{r−1}+5 (actual ≤ …+1); κ_B(a,b) ≤ 7Φ(2r+5)+5log₃(a+b+1)+4 ≤ 7Φ(2r+5)+5ℓ_r+9. All correct.
  Nits: §2 states log₃c_r < ℓ_{r−1}+1 but the proof uses log₃(c_r+1) ≤ ℓ_{r−1}+1 (follows by integrality);
  ℓ_r > L(c_r) not mentioned explicitly (trivial).
* Lemma 3: digit positions correct (4 → positions 0,1; ℓ_i−1 ≥ 2; (102)₃ at k..k+2 with the 2 at k; ℓ_i+k ≥ k+3). OK.
* §3 Věta 1: lengths L/40−4 (actually ≥ L/40−3), L/56−A_r−1 ≥ L/60 ⇔ L ≥ 840(A_r+1), L/7−A'_r−1 ≥ L/8 ⇔ L ≥ 56(A'_r+1),
  N < 3^{ℓ_r+k+1} ≤ 3^{L+1} ≤ X. Correct. Věta 2: 2^{(2r+5)/e} ≤ 2^{5/e}L^θ, intervals nonempty when A_r,A'_r ≤ L/200
  (gaps ≈ 0.0129L and L/7 − L/200), binom ≥ (L/(50r))^{r−1}; exponent θ·e/(2ln2)·(ln L)². Correct; e/(2ln2) = 0.077336.
* Výsledek paragraph: "čísel s δ < e log₂log₃n je do X až řádově exp((e/ln2)(ln ln X)²)" has no evidence status and reads
  like an upper bound; it is (at best) a lower bound. See T0008 note below.

## T0008
* Věta 1 = my (4), same proof (skeleton, Catalan(m) ≤ 4^m, m+1 exponent labels, x ≤ 2·3^{s/3}). Correct.
  Cases: w = 2 handled (1+N_+(1) = 1 = δ(2)/e); powers of 3 → N_+ = 0; n = 1 covered only by "mocniny 3 (včetně 1)" —
  the Kostra definition says terminal factors are ≥ 2, so the skeleton of 1 (k=0, no children) should be stated.
  The label claim "δ(w) ≤ δ(n)" uses monotonicity down the tree, which fails on the edge w=2 → y=1 (δ(1)=1 > δ(2)=e);
  harmless (no labels below 1) but should be said.
* Důsledek 2: β = (ln2 + e ln3/3)/(ln2)² = 1.524412 ✓; the expansion of ln(bound) at s = eλ is correct.
  S_sep is defined via "Prop. 3.2 rukopisu nebo Věta A"; Prop. 3.2 has no explicit onset, so membership is only well defined with
  an explicit threshold (κ_B). With k ≥ κ_B ≥ 2M(Λ₀)+… and δ(N) < Λ₀ one gets δ(N) < e(log₂log₃N − 1), consistent with the
  quoted T0002 C′ (T0002 not read).
* Poznámky, last bullet: "aspoň exp((0,155 − o(1))…)" and "[0,155; 1,525]": e/ln2 = 0.154672 < 0.155 — rounded the wrong way
  for a lower bound. Also the claim can be made rigorous: products ∏_{i≤t}(3^{k_i}+1), k_i ≤ M = ⌊(Y−t)/t⌋, t = ⌊(1−η)e log₂Y⌋;
  if the k_i have distinct subset sums the ternary digits of n are 0/1 and n determines {k_i}; bad t-sets are a fraction
  ≤ 3^t/M = Y^{(1−η)e log₂3}·t/Y → 0; δ(n) < t. Count ≥ (1−o(1))(M/t)^t = exp((1−η)(e/ln2)(ln ln X)²(1−o(1))).
* Numerics: #{n ≤ 4·10^8 : δ ≤ 0.5} = 86 reproduced exactly ({3^k}∪{2^a3^k, a ≤ 4}); 421 for s = 1 reproduced by extrapolating the
  δ<1 structure seen in my exact table to 3·10^7 (333 there) — observation only.
* T0007 §4 spot check (my table): ℓ=6: d_1 = 1,1,0,0,1,1 for k = 2..7; ℓ=8: d_1 = 1 for k = 4,5 — matches.
