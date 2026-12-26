# Red team I — phase 2 (after reading T0021 README, scripts, DipsPrime.lean, RESULTS R-0338..R-0340)

- DipsPrime.lean: `lake env lean` exit 0, no warnings; `lake build --no-build` up to date; axioms of dipG/F_prime/dipG_upper
  = propext, Classical.choice, Quot.sound (scratch copy DipsPrime_axioms.lean). Statements = (A),(B),(C) exactly; only extra
  hypotheses are positivity of a,D,R,B,M. The "+1" comes from dipR_cost (dipR m 0 = 1 costs 1): conservative for every q.
- instance24.py output matches phase 1; prints c1*84.11 while README/RESULTS say Λ0 ≤ 83.1 / 84.1 (rounding slip; headline
  still true thanks to 3.4e15 < k_45 = 3.448e15).
- cert_a24.json = same chain as my own mypock.py; pock_check.py sound (duplicates harmless since (n−1)%F checked).
- Tvrzení 3 proof in README checked step by step: correct. My proof gives ℓ ≤ 2g+j.
- check_prop3.py: "solutions with B < 3^y: 0" ⇒ "no violations" is vacuous.
- hits_classify.py (replica of hitmargin enumeration without cost table): 104 hits, **0 with B < 3^y**. RESULTS R-0340
  "found 104 family members with such an identity" is false as phrased; also "t ≤ 81" overstates (only t ∈ {3,5,7,9,27,81}).
- Věta 7 (T0011 §3) assumes c0 ≥ 2, c1 ≥ 1 and uses ℓ_r = ⌈c1(2r+5)+c0(ℓ_{r−1}+2)⌉ ≥ 347 for r=72, g=97 ⇒ member (ℓ=98) not
  used. Claim holds.
- H-0011: k = 393, 785, … ≥ 2ℓ+2r+2 = 342 with F = C_*+s(b) ⇒ refuted. Pre-registered criterion asked for a certificate
  accepted by certificates/verify.py — none stored; only algorithms/expression.py was used.
- Records: RESEARCH_LOG.md not updated in commit 127db32; EXP-0014 Results "(pending)" while README §4 says "viz níže" and
  nothing follows; T0011 README T0016-appendix still says the T0007-family (L1) "zůstává otevřená".
