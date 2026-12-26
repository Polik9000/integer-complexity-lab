# Red team V — Phase 2 (T0041-bridges)

Files read: README.md, PREREG.md, t41.py/t41b.py/t41c.py/paths.py/lem2check.py and outputs; T0037 (Lemma 3, §4), T0039
(Věta 1, Věta 5), T0040 (Věta 3), Atlas/Affine.lean (Path, F), Atlas/Stable.lean (L, star), Atlas2/SubCount.lean,
Atlas2/Family.lean (fama/famb/famr), RESULTS rows R-0308/0356/0358/0361. Git history: PREREG commits 4652965 (21:52) and
52ca29a (22:03) precede the draft with outputs 02b740a (22:13); PREREG unchanged afterwards. Scripts were first committed
with the outputs, so only the registered text (not the code) is time-stamped before the runs.

My scripts (all in this folder): lemcheck.py (Lemma 1/2 exhaustive), pathcheck.py / pathcheck2.py (Věta 4 on the exact
table, all tight decompositions), regime.py / regime_strict.py (RA/RP statistic for all heads < 3^7), overest.py
(is dst_obs overestimated?), constants.py (constants of the RA/RP-from-Věta-W derivations), reruns *.rerun.txt.
Total CPU well under 2 minutes.

## L1. Lemma 1 and Lemma 2 — correct

- Lemma 1: proof correct. Exhaustive check (α ≤ 3, W ≤ 5, H ≤ 30, all L, all x < 3^β; 8 923 800 cases): 0 failures.
- Lemma 2: proof re-derived line by line; correct. y' < 3^β in (b), e ∈ [1, u−1] (e = 0 ⇒ u | h0), non-overlap needs
  e < u ≤ 3^W, s(3^W − e) = 2W − s(e−1), s(e−1) ≤ 2 len3(e−1) ≤ 2⌈log3 u⌉, submultiplicativity. "iff" in the summary is
  right (in (b) Y ≥ 1). The remark Y = first W ternary digits of h0/u is right (⌊(m+ε)/u⌋ = ⌊m/u⌋ for 0 ≤ ε < 1).
  Example 3^{3m}+1: e = 3^{m−1}, block of m twos in y at positions [m,2m) — checked.
- Factor 3: correct; note the text's "3^r | L" needs r ≤ β (true: if r > β then 3^β | L < 3^β ⇒ L = 0). Fine.
- Independent exhaustive check (lemcheck.py; α ≤ 5, W ≤ 7, H ≤ 100, every u ≤ 3^W with 3∤u and every admissible L):
  678 519 cases, 109 164 in case (a), 0 failures of (a) [u | L, y = (H/u)3^β + L/u, zero digits], of the identity
  uY = (h0−1)3^W + 3^W − e with 1 ≤ e ≤ u−1, or of the bound. Minimum slack of the stated bound = 1 (never tight).
- Sharper statement (mine, phase 1, column-carry argument), exhaustively confirmed and tight (Z = 10 = 2·5):
  in case (b), s(u)s(y) ≥ s(Z) + 2(W − len3(u) + 2). Not needed; just shows the stated bound is lossy by ≥ 5.

## L3. Lemma 3 — correct
Identity, x ≤ 2·3^{δ(Z)/3}, δ(Z) − δ(y) = C(x) − 3log3(1+x/y) > 0 for x < 0.44y (3log3 1.44 = 0.996 < 1 ≤ C(x)), and
δ_st(uc) ≤ δ(3^r u) + δ_st(c) all verified. pathcheck found no tight sum with x > 2·3^{δ/3} (searched up to 4× the bound).

## T4. Věta 4 — correct, all hypotheses used
- W ≥ α + λ: gives u ≤ √N < 3^{(W+α+λ)/2} ≤ 3^W (Lemma 2 applicable) and 3^r ≤ √Z_i < 3^{β_i} (λ ≤ β_i), hence
  3^r | L_i and r < α_i (L_i > 0). H_i ≤ H < 3^λ since H_{i+1} | H_i. OK.
- W > D/3 + 2: x ≤ 2·3^{D/3} < 3^{β_i}; Z_{i+1} ≥ 3^W > 9·3^{D/3} ⇒ x < 0.44 Z_{i+1}. δ(Z_i) ≤ D by induction. OK.
- (P) bound: 2⌈log3 u⌉ ≤ W+α+λ+1, so 2W − 2⌈log3 u⌉ ≥ W − α − λ − 1 ≥ W − α − λ − 2. OK.
- (S): len3(c) ≤ len3(x) ≤ D/3 + log3 2 + 1 < D/3 + 2, β_m ≥ W ⇒ W_c ≥ W − D/3 − 2. OK.
- Termination Z_{i+1} < Z_i; no factor 1; y | H_i impossible when x ≤ y (would force x ≥ 3^{β_i}), so going to the larger
  factor loses nothing. OK.
- Certificate vs Lean grammar (Affine.lean): stop (H_m, 0, star H_m) with C(H_m3^{β_m}) = 3β_m + L H_m β_m ≥ 3β_m + star;
  plus needs hx: 0 < x (x_i ≥ 1; the README's grammar summary omits this side condition — harmless); times needs
  hu (u ≥ 1), h3 (u 3-free), hd (3^r u = x_i ≥ 2), hy (L_{i+1} > 0 because L_i = x_i L_{i+1} > 0), and produces
  Path (u·H_{i+1}) (3^r·u·L_{i+1}) (L u r + z) = (H_i, L_i, …). L u r = C(3^r u) − 3r (Stable.lean). All match.
- Defect accounting: both inequalities correct.
- Independent numerical check (pathcheck2.py, 4000 random N = H3^β+L, dense and sparse heads, λ ≤ 7, satisfying both
  hypotheses; ALL tight decompositions explored at each inherited node, 17 269 nodes, 9 687 tight sums, 10 860 tight
  products): 0 failures of any assertion (Lemma-3 bound, x < 3^β_i, (+) child and strict defect drop, (×) child value,
  x | L_i, r < α_i, u ≤ √N ≤ 3^W, (×) defect identity, (P) bound, Lemma-2 bound, defect accounting along paths).
  No (S) node occurred at all; 2 621 (P) nodes. Conversions also occur for heads with ≥ 2 nonzero digits outside the
  T41b family, e.g. N = 5 845 892 = 11·3^12 + 41 (11 = 102_3), N = 4385 = 2·3^7 + 11, N = 387 101 = 59·3^8 + 2
  (README's "no conversion for heads with ≥ 2 digits" is true only for its digit-1, gap ≥ 2 family).

## C5. Důsledek 5 — correct; honesty OK with one caveat
Both exclusions verified ((S): 2(W − D/3 − 2) > 2^{D+ψ(D)}; (P): W − α − λ − 2 > 2^{D+2ψ(D)}). Specialisation
k ≥ 3ℓ+4+2^{D+2ψ(D)} correct (α+λ = 2ℓ+1). 2^{2ψ} formula correct. "Práh se nezlepšuje" is honest. Caveat: Důsledek 5
yields only the lower bound C(N) ≥ 3k + F(a,b); Theorem A/R-0358 gives the equality. The comparison "stejného tvaru"
should say so. "O(log δ(N))" should be O(log(δ(N)+2)).

## D. (RA)/(RP)
- RA_{c1+4}(H) for δ_st(H) ≤ c1 from Věta W: correct (s(H3^K − c) ≥ 2W_c; log2(14.5+2.53t) ≤ t+3.1 holds on t ≥ 1,
  equality-ish at t = 1: 4.090 ≤ 4.1). In fact numerically δ_min(W) − (log2 W − θ(W)) ≥ +5 for all W ∈ [1, 2^120]
  (constants.py), so κ = c1 would do. Loose but correct.
- RP_{c1+11}: derivation correct (2log2(14.5+2.53t) ≤ t+7.2 on t ≥ 1; numerically κ = c1 suffices) BUT only under
  the side condition W ≥ 2(α + len3H + 2), while RP is *defined* for W ≥ α + len3H + 2. Near the lower end
  2W − 2⌈log3 u⌉ can be ≤ 0 (u up to 3^{(W+α+λ)/2}), so Věta W gives nothing there. The sentence "vede k (RP_{c1+11})(H)"
  and "Obsah (RA)/(RP) je jen v hlavách s velkým δ_st" overclaim for RP. Věta 6 only uses W ≥ 4ℓ+7 ≥ 2(α_m+len3H_m+2)
  = at most 4ℓ+6, so the fix is free: put W ≥ 2(α + len3H + 2) into the definition of RP.
- a_m refutation (T0040 Věta 3, PROVEN): A_m = 2·3^m − 4 (digits 1 2…2 1 2, s = 2m, len3 = m+1), K = 3m−1, c = 1,
  W_c = 3m−2 ≥ len3(A_m)+len3(1)+2 = m+4 for m ≥ 3; δ(a_m) < 3.142 + t (m−1 = 2^t) vs RHS ≥ 2log2 m − O(log log m) − κ.
  Correct for every κ, large t.
- θ: log2 W − θ(W) > 0 only for W > 2^{23.3}. So the final (RA)/(RP) assert only δ ≥ δ_st(H) − (≈7…9) − κ on the
  whole table range; they are untestable there (the README says "nevíme nic" — honest).

## T6. Věta 6 — correct
Checked every inequality: D < δ(a)+2; Věta 4 hypotheses (W ≥ 4ℓ+7 ≥ 2ℓ+1, W > D/3+2); (S, H_m>1): W_c ≥ W − D/3 − 2 ≥
λ + len3(c) + 2 needs W ≥ ℓ + 6.63 + 2D/3, covered by ⌈2(δ(a)+2)/3⌉; W_c ≥ T ≥ W*(t0+κ); δ(Z_m) > δ(y) because
x/y ≤ 2/7 < 0.44 (not spelled out, true); (P, H_m>1): α_m ≥ 1 (else L_m = 0 = dno), W ≥ α_m + len3H_m + 2; final chain
δ(N) > δ_st(H_m) + Σδ(x_i) + t0 ≥ δ_st(a) + Δ(a) + 2 = δ(a)+2. H_m = 1: (S) W_c > 2^{t0+ψ(t0)} (even 2^{t0+ψ(t0)−1}
suffices); (P) s(u)s(y) ≥ W − 2ℓ − 3 ≥ W/2 (W ≥ 4ℓ+6), W > 2^{t0+2ψ(t0)+1}; δ_st(1) = C_*(1) = 0. Only divisors H > 1
need (i); prime a ⇒ only H = a. All correct. Remark: θ is NOT needed for Věta 6 (the proof is easier without it); θ only
keeps the hypothesis consistent with Věta W at H = 1.

## C7. Důsledek 7 — correct in substance, three wording/formal gaps
- Lean statement: hP1 (l+1 ≤ P) OK; hP2 with d = 1: P + l + 1 = 6l + 8 + ⌈(2r+8)/3⌉ + T ≤ (14+T)(l+r) for r ≥ 1,
  any l ≥ 0 (incl. l = 0): needs 34 ≤ 40r. OK. Counting: n+1 < len3X/(A(5G+2)) ⇒ 2^n/q(n) ≥ X^c for every
  c < log3 2/(A(5G+2)), X large. OK.
- (ii) from T0039 Věta 1: min(s(b), 1+μ+γ) ≥ Δ+3 ⇔ Δ ≤ r−1 and Δ ≤ μ+γ−2 (s(b) = r+2). OK. T0039 Věta 1 is itself
  conditional on the manuscript path calculus — README says so in "Co ověřeno", but not in the Důsledek 7 label.
- δ(a) ≤ r+2: true but unjustified in the text: Horner with leading digit 1 gives C(a) ≤ 3ℓ + s(a) − 1 = 3ℓ + r + 2
  (s(a) = r+3), so δ(a) < r+2.
- WRONG: "a = fama es l s r nenulovými číslicemi": fama es l = 3^l + Σ3^{e_i} + 11 with |es| = r−1 has r+2 nonzero
  digits (s(a) = r+3).
- FORMAL GAP: L1StarOn quantifies over all (es, l) with Asc 3 es, e < l, GapsGe G (es++[l]) and good = true, including
  degenerate l ≤ 3 with es = []. Example es = [], l = 0: a = 12, famb = 4, famN = 4(3^{P+1}+1) has C ≤ 3P+8 <
  3P + C(12) + 3 = 3P+10, so (L1*) is FALSE there. The README's good excludes it only incidentally (μ(12) = 1, γ(12) = 0,
  μ+γ−2 = −1 < 0 = Δ in ℤ; with Nat truncation, as a Lean `good` would compute, it is not excluded). Věta 6 also needs
  len3 a = l+1, which fails for es = [], l ≤ 1. Fix: put the shape conditions (l ≥ 4, or the fam_info hypotheses) into
  good; the count is unaffected since block members have l = G(3+2n)+1 ≥ 4.
- T(c0) is not defined in the text (should be T with t0 = c0+2, using monotonicity). Size: for t0 ≥ 2, T ≥ W*(t0+κ) ≥
  2^{26}, so A ≥ 7·10^7 and c ≲ 10^{-9}: worth stating next to "mocninný počet".
- Summary item 4 "S omezenou nestabilitou na polynomiálním podílu …" omits that good also needs (i) and Δ ≤ μ+γ−2.

## E. Evidence handling
- Reruns: t41.py, t41b.py, t41c.py, paths.py reproduce the committed outputs exactly (diff empty; *.rerun.txt).
- P1, P2, Q1, Q2, Q2′, Q3 are evaluated with the registered statistics, bands and thresholds. Verdicts correct:
  P1 holds (−1.70 ≥ −2.5); P2 fails (first-to-last drop 0.70, consecutive 0.58 > 0.5 — "těsně" is spin);
  Q1 holds (−2.00 ≥ −3); Q2 fails (−2.00 < m0−1 = −1.907); Q2′ fails (−2.00 < −1.807); Q3 fails (−3.585 < −3).
- PROBLEM 1 (registered decision rule is logically wrong, silently not applied). PREREG: "Porušení (P1) vyvrací (BA*)",
  "Porušení (Q1) nebo (Q3) vyvrací (RA) nebo (RP) s κ=3". Since δ_st^obs ≥ δ_st, D_obs ≤ D_true: passes are conclusive,
  violations are not. The README reports Q3 as "neplatí … nepotvrzují" (correct reading) without saying it deviates from
  the registered rule or why.
- PROBLEM 2 (registered interpretation of Q2 omitted). PREREG: "Porušení (Q2)/(Q2′) je známka sdílení, proti
  aditivitě." The README never states that, by its own registration, the Q2/Q2′ failures count as evidence for sharing;
  instead it offers post hoc reasons.
- PROBLEM 3 (unsupported excuse). "nadhodnocené δ_st^obs" (verdict item 6, as fact) / "nejspíš nadhodnocené" (data).
  Check (overest.py): for every sparse T41b-type head whose table j-range is ≥ 6 (610 heads; ≥ 8: 233; ≥ 12: 34),
  min_{j≤1} L_j(H) already equals the minimum over the full range — no instability at all is visible. The violators
  themselves have constant L_j over their whole range (16122655: 51,…,51 for j = 0..5; 145142713: 57 ×4;
  4981996: 47 ×7). The data give no support for overestimation; if anything they suggest δ_st^obs is exact and the
  violations are genuine (below the regime, as the README also says).
- Minor numeric: "Všechna porušení mají malé W (2–4)": the RA instances below m0−1 in the top band have W ∈ {1,2,4}
  (2 of 12 have W = 1); "δ_st^obs vychází z j ≤ 5": H = 4981996 has j ≤ 6. All 42 RP instances with E < −3 have W = 3,
  j-range 4–5.
- PROBLEM 4 (post hoc changes under-reported). The final (RA)/(RP) differ from the registered ones not only by θ(W)
  (which the README discloses) but also by the regime restriction W_c ≥ len3H + len3c + 2, resp. W ≥ α + len3H + 2,
  α ≥ 1, and by the decomposition class (x = 3^r u, 2 ≤ x ≤ y, instead of u ≤ min(√Z,3^W) with 3∤Z). The regime
  restriction is what excludes every registered violation (they all have W ≤ 4 and len3 H ≥ 15). Also "θ se ukázal
  nutný až při psaní Věty 6" contradicts the README's own (correct) reason (consistency with Věta W at H = 1).
- PROBLEM 5 ("v oblasti, kterou Věta 6 potřebuje"). Věta 6 needs W ≥ T ≥ max(W*(t0+κ), 2^{t0+2ψ(t0)+1}) ≥ 2^{21.6}
  (t0 ≥ 2), far beyond the table (W ≤ 20); t41c only imposes the side condition W ≥ len3H + α + 2. And Věta 6 needs
  (i) for every divisor H > 1 of a, i.e. also non-sparse heads unless a is prime. Independent check (regime.py, all
  heads H < 3^7 with 3∤H, side-condition regime, no θ, κ = 0): sparse heads reproduce t41c exactly (RA −0.9069 at
  H=1,K=16,c=1; RP −0.4594 at H=1,β=12,u=82; −0.7004 at H=811), but non-sparse heads show the registered "sharing"
  signature: band minima over δ_st^obs ∈ [0,1),[1,2),[2,3),[3,4),[4,∞):
     RA −1.17, −1.70, −2.32, −2.70, −2.59;  RP −1.00, −1.32, −2.81, −2.70, −2.59
  (e.g. RP: Z = 59·3^8 + 1 = 28·13825, W = 7; δ_st^obs(59) from j ≤ 16, so not an estimation artefact). This is below
  T41's κ = 2.5, above κ = 3. Under the doubled side condition W ≥ 2(α + len3H + 2) the trend disappears (minima
  ≈ −0.8…−1.0) but data end at δ_st^obs < 3. Net: the table says nothing about the region Věta 6 needs; the sentence
  "V oblasti, kterou Věta 6 potřebuje, jsme porušení nenašli" should be qualified (sparse heads only, side-condition
  regime only, W ≤ 20 ≪ T).
- Status labels: Lemma 1–3, Věta 4 `PROVEN` — justified (proofs complete; now independently re-derived and checked).
  Důsledek 5 `PROVEN` relative to R-0356 — justified. Věta 6 `PROVEN` under hypotheses — justified. Důsledek 7 — should
  also name T0039 Věta 1 (manuscript calculus) in its label. Data claims (finite counts in T41/T41b/t41c/paths) carry no
  status label (should be `COMPUTATIONALLY VERIFIED`, single implementation on EXP-0011; trends `OBSERVATION`).
- Novelty wording: "Proč by úspěch byl kvalitativně nový", "Nový je jen důkaz", "Nové je odvození", "Nové je, že (b)…",
  "Žádná ze známých metod … nedává" — all internal comparisons phrased as novelty/negative-knowledge claims; rephrase
  ("silnější než R-0317", "oproti T0037", "žádná z metod, které jsme zkusili").

## F. Other
- Verdict item 5 "Přesná překážka: chybí jen (RA) a (RP)": for X^c one also needs the polynomial share of good members
  (bounded Δ and Δ ≤ μ+γ−2, itself open per T0039) and T0039 Věta 1's manuscript dependence.
- Intro: "od délky nulového úseku zhruba 2ℓ" vs Věta 6's W ≥ 4ℓ+7+…; any linear threshold gives d = 1 — say "lineární v ℓ".
- Reproduction lacks git commit / hardware note; "Oponentura: viz níže." dangles (no section below).
- W*(t) = 2^{t+O(log t)}: write O(log(t+2)).
