# Red-team H notes: papers/atlas2/main.md + PREHLED.md (HEAD 4bc1430)

## Phase 1: label/row comparison with RESULTS.md (HEAD = e47cc99 content)
main.md claims (l.4) to include e47cc99, but four rows are quoted in their PRE-e47cc99 form:
- R-0313 (main 544): says "row is not marked as superseded in RESULTS.md" -- false since e47cc99 ("Partly superseded: w((0,1)) = 3019 by R-0332 ...").
- R-0314 (main 635-636): label qualifier omitted: "numerical value C_avg ≈ 3.236 as read, its closed form was garbled in extraction and not re-checked".
- R-0316 (main 647): "(least such n)" -- RESULTS now "least such n visible within the table horizon; certified least n with K = k in R-0332". Overclaim.
- R-0336 (main 566, Appendix 841): label omits "tampered copies and negative controls were run at covering levels ≤ 40 in T0015/T0018, not separately at levels 41–43". Overclaim; B-6 requires rejected tampered copy. Also main 515-516 / 553 generic "tampered copies rejected".

## PREHLED first pass
- 29-32 "víc to v obecnosti nejde" overclaims: lower bound 2^{Λ-1}, threshold 2^{Λ/e}=2^{9.33Λ}; only exponential nature is necessary.
- 33-35 R-0307 under "dokázané" without K–O Thm 2 condition (promised at l.19-20).
- 35-36 "řádově nejlepší možný": only exp(Θ((lnlnX)^2)) form; constants 0.077 vs 1.524.
- 58/61-62 R-0336 "podvržené kopie odmítnuty" not at levels 41-43.
- 70-71 H-0005 "podíl nestabilních čísel v blocích dál roste" -- is share of VISIBLE drops (lower bounds), finite trend b≤29; "dál" suggests extrapolation.
- 72-73 H-0006/7 stated as facts.
- 78-79, 89 H-0010 -> base 2 only via T0017 sketch.
- 80 R-0330 "neplatí ani pro malá čísla" -- asymptotic lemma, data k≤20 only, OBSERVATION.
- 84-85 "Dnešní metody to ... nemohou" -- only methods we know of.
- 22-23 "aspoň exp(0,077 ...)" needs "for large X".

## Phase 2: evidence checks (notes, logs, Lean, bibliography)
Numbers spot-checked OK (>40): Table 5.3 all 23 T0018 entries (w, C_*, level) vs logs/t2_fixed.log; 4 R-0336 entries vs
EXP-0013/batch43.log (54208439/54/41, 36727331/53/42, 2671367/46/43, 1902899/45/43); 98999 lvl 43, 103319 lvl 42; prefix
lower bounds 12/22/31/111 vs T0004; T0001 share table rows H=1,2,3; 42.8%/0.003%; 557,107; 65,182,821; 27,178,088;
2,279,679; 2.392; 1,118/9,600; 81/135, 41/661, 34/2,227; 5,130; 136; Atlas2 = 964 lines (145+324+279+194+22);
constants e/(2ln2)=0.07734, e/ln2=0.1547, 1/e=9.327, beta=1.5244, delta(107)=3.2398, 1+12e-eps_8≈2.25, 77.0 (R-0309, h=G=1).
Lean: Target.lean block, dip, dip_corollary, F_lower, dipA statements match the .lean files verbatim. toolchain v4.35.0.

Mismatches:
- log3 values (main 478, 483; copied from T0003 §6): 217697 -> 11.188 (doc 11.18), 166571 -> 10.944 (doc 10.93),
  4721323 -> 13.988 (doc 13.97). typo.
- main 516 "45 false claims" -- logs/negctl.log has 40 items, 40 REJECT, covering levels 23–30 only (+1 in delta3.log,
  +1 in smoke34.log). T0018 README:18 itself says 45 -> unsupported by its cited log.
- Tampered copies (T0015 check_A/B/C.log) only for n=1787 at level 34. No tampered copy / negative control at level 40
  (249779 in R-0332; 7 patterns of R-0335) nor 41–43 (R-0336). RESULTS' own caveat "≤ 40" is generous.
- Batch mode (R-0335/0336): batch_cert.py builds coverings in-process; reference SHA only for S_34, S_40; no JSON cert
  parsed by check_cert.py. main 512-514 describes only the T0015 JSON route.
- main 617/791 "least n with Δ=4 (level 44)": T0018 needK.py: level 44 raises lower bound at most to 1,081,079; needs ≥ S_48.
- main 259-260 "No threshold free of Λ works": one computation (k=14) refutes only specific Λ-free thresholds (T0003:
  "vyvrací např. práh 2log3(ab)+8"); the manuscript's own D=C(a)+C(b) threshold is Λ-free and valid. Heading 3.2
  "logarithmic terms are necessary": only log3 b coefficient ≥2 PROVEN; log3 a term OBSERVATION (m≤7) in T0003.
- R-0329 (main 271-273): FORMALLY VERIFIED covers dip + dip_corollary only; (L1)-for-a=1 refutation, "no threshold
  c1(...)+c0(...)" and f(Λ)≥2^{Λ−1}−O(Λ) hand-proved only (T0014 Věta 3 prose). Inconsistent with R-0333 treatment (297-298).
- main 753-755 "product part needs exponential width in general (R-0329, R-0333)": not in those rows; T0014 note-level inference.
- main 785 H-0010 => base 2: T0017 "Důsledek H-0010 (náčrt, CONJECTURE)". main 324 correct; 785 drops "sketch".
- main 866-869 Appendix B stale vs e47cc99: BIBLIOGRAPHY now has AltmanWO2015 ◐ (§2,§4,Thm 4.10+proof) and
  AltmanTCS2016 ◐ (Prop 2.13-2.14, 3.23, 4.1, Cor 4.7, Thm 4.8); A45 row adds §6/Lemma 6.1/Alg 7-8 (main 851 omits).
  Conversely AZ2012 Thm 4.4 (condition of R-0332) is not recorded as read (only Thm 1.6, 5.1). AAdR v6 Cor 5.4/5.5
  (main 168) not recorded as read (taken from manuscript §1.1).
- main 230-232 "exponential in the size of the previous coefficient" vs T0003 "polynomiální ve velikosti" (k_i≈a^{17.7}).
- main 29 "loop reviewer (Claude in a separate chat project)": not documented in sources I may read; CLAUDE.md §2 says
  reviewer = ChatGPT. Unverified; cite record.
- main 577 "least such [3∤n with K=4] by the T0004 lower bound" -- note-only, not marked (minor).

## Phase 3: final list -> see report (SubagentHandback). Severity order: overclaims 1-11, imprecisions 12-22.

## FINAL LIST (full)
O1 main 566, 841; 515-516, 548, 555; PREHLED 58+61-62 — R-0336 label drops RESULTS caveat "tampered copies and negative
   controls were run at covering levels ≤ 40 ..., not separately at levels 41–43"; PREHLED says "podvržené kopie odmítnuty"
   for all. Logs: tampered copies only n=1787 @ level 34; negctl @ 23–30. OVERCLAIM.
   Fix: quote RESULTS caveat; in 5.3 add "Tampered copies exist only for n=1787 at level 34 (T0015); the negative controls
   of T0018 ran at levels 23–30; none at levels 40–43 (249779; seven R-0335 patterns; all of R-0336)." PREHLED: "(… podvržené
   kopie odmítnuty jen na úrovni 34; pro úrovně 40–43, tj. i pro 166 571 jako nejmenší Δ=3, kontrola podvrhem chybí)".
O2 main 647 — R-0316 "(least such n)"; RESULTS: "least such n visible within the table horizon; …". Contradicts main 619-621.
   Fix: quote RESULTS text.
O3 main 256, 259-260 — "The logarithmic terms are necessary"; "No threshold free of Λ works". Evidence: T0003 shows only
   coefficient ≥2 on log3 b (PROVEN); log3 a term OBSERVATION; C(3^14+17)=46 refutes e.g. 2log3(ab)+8, not every Λ-free
   threshold (manuscript D=C(a)+C(b) threshold is Λ-free and valid). Fix heading "The log3 b term is necessary"; text
   "No threshold logarithmic in a,b alone works (e.g. 2log3(ab)+8 fails: C(3^14+17)=46<47)".
O4 main 271-273 (+Appendix 834) — R-0329 "PROVEN + FORMALLY VERIFIED (dip, dip_corollary)" covers whole row; Lean only
   dip inequality and dip_corollary. Fix: append "; the threshold consequences, the a=1 (L1) refutation and
   f(Λ)≥2^{Λ−1}−O(Λ) are not formalized" (as done for R-0333).
O5 PREHLED 30 — "víc to v obecnosti nejde". Lower bound 2^{Λ−1}, threshold 2^{Λ/e}, 1/e≈9.33 (main 323-324).
   Fix: "exponenciální růst je v obecnosti nutný; základ neznáme (dolní mez ≈2^Λ, náš práh ≈2^{9,3Λ})".
O6 PREHLED 78-79, 89; main 785 — H-0010 ⇒ base 2 / "uzavřela by otázku": only T0017 sketch (CONJECTURE).
   Fix: "podle neověřeného náčrtu v T0017 by …".
O7 PREHLED 70 — H-0005 "podíl nestabilních čísel v blocích dál roste": H-0005 = share with a VISIBLE drop at step ≤H,
   finite, b≤29 (H=1). Fix: "podíl čísel s viditelným zlevněním (do H kroků) rostl v blocích 2^12…2^29; jsou to dolní meze
   a konečný trend, ne tvrzení o hustotě".
O8 PREHLED 80 — R-0330 "neplatí ani pro malá čísla"; the lemma is for large k; data k≤20, OBSERVATION. Fix:
   "v datech (k≤20) doslovná součinová část selhává u 1 118 z 9 600 dvojic; o velkých k to nic neříká".
O9 PREHLED 17-37 — conditions promised (l.19-20) but omitted: R-0307 (K–O Thm 2, LITERATURE, proof unchecked), R-0306
   (LITERATURE covering theorem), R-0308/R-0319/R-0323 (unreviewed manuscript lemmas 2.1, 2.2, 3.1).
O10 main 617, 791 — "least n with Δ=4 (level 44)"; T0018 needK: ≥S_48 needed. Fix: "(590 399 alone needs level 44;
   a full decision needs at least level 48, T0018 needK.py)".
O11 main 754-755 — "product part needs exponential width in general (R-0329, R-0333)" not in rows. Fix: "the dips go
   through products (d=3^m−1∤b), which suggests (T0014, note only) that …".
I12 main 544 (+541-543) — "row is not marked as superseded" false since e47cc99; R-0313 "only lower bounds" for other
   patterns superseded by R-0335/0336. Fix: quote RESULTS "(Partly superseded: …)".
I13 main 636, 819 — R-0314 qualifier omitted ("numerical value C_avg≈3.236 as read, closed form garbled, not re-checked").
I14 main 866-869, 851-852 — Appendix B stale (AltmanWO2015, AltmanTCS2016 now ◐ with locations; A45 §6 read); but AZ2012
   Thm 4.4 (R-0332 condition) not recorded as read; AAdR Cor 5.4/5.5 (main 168) not read (via manuscript §1.1).
I15 main 516 — "45 false claims": cited negctl.log has 40 (levels 23–30). Fix "40 … (levels 23–30)".
I16 main 512-514 — checker description is T0015 check_cert.py; R-0335/0336 used batch_cert.py (in-process coverings,
   reference SHA only for S_34, S_40). Add a sentence.
I17 PREHLED 36 — "řádově nejlepší možný": only exp(Θ((lnlnX)^2)); constants 0.077 vs 1.524.
I18 PREHLED 84-85 — "Dnešní metody … nemohou" → "metody, které známe, …" (main 343).
I19 PREHLED 72-73 — H-0006/7 stated as facts → "pracovní hypotéza (OBSERVATION), podložená daty do 4·10^9".
I20 PREHLED 42-43 — "Otevřená zůstává jen úzká verze": R-0326 also needs (L2_G) (open; refuted for (c0,c1)=(2,1)).
I21 main 231 — "exponential in the size of the previous coefficient" vs T0003 "polynomiální" (k_i≈a_{i−1}^{17.7}).
I22 main 29 — loop reviewer identity ("Claude in a separate chat project") not documented in permitted sources; CLAUDE.md §2
   names ChatGPT as reviewer. Cite the record.
T23 main 478, 483 — log3: 11.18→11.19, 10.93→10.94, 13.97→13.99 (from T0003 §6). PREHLED 23 add "pro dost velká X".
