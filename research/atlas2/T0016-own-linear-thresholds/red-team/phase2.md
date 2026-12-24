# Phase 2: comparison with T0016 README.md + dips_a.py (wt/loop @ faf2cfb)

Lemma 2 = my (A); Věta 1 = my (B); Důsledek = my (C). Same proof skeleton. Lean DipsA.lean (163 lines) elaborates
with lean 4.35.0 (exit 0, no output, LEAN_PATH=.lake/build/lib/lean); #print axioms F_lower, dipA:
[propext, Classical.choice, Quot.sound]. Path.weight uses a multiplier V (neater than my decomposition); s<=C is
Lean `sC` (Atlas/Digits.lean), so the README's "Lemma 2.1 rukopisu" can cite Lean.

Errors / imprecisions:
1. Důsledek exponent lacks a floor. Proven: onset > j + m*2^{floor((2m-s(a))/sigma)-p-2} >= 2^{s(b)/sigma(a)-3}.
   README: onset > m*2^{(2m-s(a))/sigma-p-2}. Counter-instance of the stated bound being unsupported: a=5, p=4:
   q_max=3, failing k=129, README bound ~203.
2. dips_a.py docstring claims a check of F >= C_* + s(b)/sigma "against the table's late values": not implemented
   (and impossible from finite-k values). Comment "j >= K(a) checked from the table": not checked in code
   (harmless: K(a)=0 for all a<60, 3∤a, by table min).
3. "18 cases with a<60, p<=3": all 18 are a in {2,4}, m=8 (p=2 admits no q for any a>=2, 3∤a; sigma>=3 admits none
   at p=3). Reproduced: "table cases 18 all consistent: True".
4. "dips exactly at predicted k=9 and 17 ... table gives at most 8 up to k=19": for (2,6554) C-3k = 8,7,5,6,7,7,6,7,
   7,8,6,8,8 for k=7..19 (all below F); also a local min at k=13; at k<=6 values are 10..27. Exact F(2,6554)=9,
   F(4,6548)=12 (DP), (A) gives 9 and 11.
5. "Další postup" bullet 1 is stale: says a prime-a bound "would suffice to refute (L1) for a>=2 for explicit
   instances" -- already done by Věta 1 (a=2).
6. Status: Lemma 2 can be PROVEN + FORMALLY VERIFIED. The (L1) refutation itself is not formalized (quantifiers over
   c0,c1, threshold growth, 3∤b) -- only Věta 1/Lemma 2 are; commit message "R-0333 now also FORMALLY VERIFIED"
   should be read as "Věta 1 FV; refutation PROVEN/REFUTED on paper". (RESULTS.md not read per instructions.)

Bod 3 spot checks: r=1 l=9 k=8: 31 vs 33 OK; r=3 l=9 k=11: 33 vs 35 OK ((3,6),(4,7)); r=2 l=6 (3): 26 first at
k=14 OK. "Most dips not tight products / tight sums with small x" not checked.
Unchecked: T0011's exact (L1) wording and "Věta 7 z T0011 needs nothing more"; T0014 cost lemmas used only via Lean.
