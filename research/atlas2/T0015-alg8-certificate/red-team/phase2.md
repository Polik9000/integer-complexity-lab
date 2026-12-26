# Phase 2 — build.py / ldp.py against the rules

Code locations (T0015-alg8-certificate): build.py normalise() L171-237 (R1 L179-187, R2 L189-206, R3 L209, R4 L212-214,
R5 L218-236), truncate() L52-81, level() L240-279 (sharper 2.9(2) at L269), prune() L286-311 (D1 L300-303),
dominance() L314-351 (D2). ldp.py: t_cost L69 (TCS Prop 3.23(2)), nf_of_tree/nf_tree L131-143, defect_lt_kalpha L279.

Findings: every rule implemented as stated; no soundness error found.
- R1: t_cost = Prop 3.23(2) tree cost (valid expression cost); nf_tree has the same polynomial (checked algebra of nf_lin).
  assert tc == C is really "tc <= C", which holds by construction (C >= tree cost by induction over mul/lin/trunc/R5).
- R2: exact; beyond table R2' uses factorisation upper bounds; extra final filter delta_C < k alpha is also sound
  (if C > ||K|| the pair is useless anyway). Docstring omits that filter (harmless).
- R3 (not in rule list): delta_{f,C}(0..0) >= k alpha => drop; sound by Prop 2.14.
- R4: only root label 3|K checked; condition ||K|| - cost(K/3 as non-leaf label) >= 3 gives tree cost(G) <= C-3. Sound
  (a subset of the cases of the stated rule). Docstring "removes rule (5)" imprecise: rule-(5) constants 3,6,9 go
  through R2 (3 kept as a leader, 6 and 9 dropped).
- R5: root children that are leaves; G = (K(w+c)/3, other children), t_cost(G) <= C-3; new tree w->3w, C+3. Sound.
  Loop termination not proven (would hang, not mislead).
- T: exact Thm 4.8 with Cor 4.7's K (all leaves at K+1, others 0), strict for constants, <= for deg>=1. All exact
  integer comparisons. Terminates by Prop 4.6.
- D1: NF equal => polynomial equal up to renaming (easy direction). Keep min C.
- D2: iterated leaf substitutions of every g in S (not only kept ones) — fine: at least one substitution, so deg f < deg g,
  relation acyclic, coverage transitive. Direction f[1] >= D2 correct. maxF1 cut-off valid (t_eval1 monotone).
- Sharper 2.9(2): defect_lt_kalpha(C+||b||, 2 F1, k+1) is exactly delta_{f,C}(0)+||b|| < (k+1)alpha+3log3 2.
- Solids: all solids b with ||b|| <= floor(bmax-1e-12), not restricted to leaders; float margin >= 0.0019 for k<=199.

Experiments (own scanner scan.c, own polynomial expansion cov.py, effreps.c compiled in scratch):
- K=16, X=1e8: variants full, noD2, notrunc, noleaf, none: 0 missing leaders at every level.
- K=34, full table (n < 4e9): full, noD2, noleaf: 0 missing at every level k<=34 (524,523 leaders at k=34).
  S_34 efficiently represents 530,262 numbers, all with delta < 34 alpha; the 5,739 extras are all non-leaders.
- Per-candidate test (candtest.py) k1=2..22, up to 300 sampled real candidates per level, X=1e7: normalise+truncate+
  normalise never loses a represented leader (R5 fired 61 times); final S covers the sample's union.
