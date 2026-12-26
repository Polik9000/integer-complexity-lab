# Red team U, phase 1 (written before reading T0040 README)

Sources read: T0003 README (Věta A, Lemma 2.2', Lemma C), T0030 README (Lemma 4), H-0008, RESULTS rows,
manuscript commit 3276432 (eq. (gamma): min over empty set = +inf; lem:path), Lean Atlas/Affine.lean
(`column`, `affine`), Atlas2/Runs.lean (`Path.gap_lower`), all T0040 scripts and .txt outputs (not README).

## V1 (shift construction) — CORRECT
- 3^h N = a(3^{k+h}+1)+1 => L_h <= 3k + C(a) + 2 for every k >= 0 (pure identity; no threshold).
- j<h: 3^j N = a 3^{k+j} + 3^j A, 1 <= 3^j A = (a+1)/3^{h-j} < a. Λ: Horner C(N) <= C(a)+3k+s(A) for k >= L(A), so
  δ(3^jN) <= δ(N) < δ(a)+s(A) =: Λ, a constant. Finitely many j, each with fixed (a, 3^jA), so k >= max_j κ(Λ,a,3^jA)
  works. Theorem A: L_j = 3k + F(a,3^jA).
- Only the QUALITATIVE affine recurrence is needed (fixed a,b, eventually C(a3^k+b)=3k+F(a,b)): manuscript
  Prop. affine, and Lean `column`/`affine` (no sorry). Explicit κ (R-0308) is not needed.
- Lemma 4: 1 <= x < a any; 3 | a gives γ=0 (3·(a/3)), harmless; here 3 ∤ a anyway. Prime a: γ=+inf by the
  manuscript's convention (eq. gamma) and the Lean `Gap a H` holds vacuously for all H, so F(a,x) >= C_*(a)+s(x).
  s(3^jA) = s(A).
- K: L nonincreasing; L_h < L_j for all j<h => first minimiser >= h. N unstable. δ_st(N) <= L_h - 3log3 N <
  C(a)+2-3log3 a (strict since A>0). Any upper bound c >= C(a) can replace C(a), with Δ replaced by c - ceil(3log3 a).

## C2 (a = 482·3^14 - 1) — CORRECT
- 482·3^14 - 1 = 2305391057. Prime: trial division (own C, deterministic), MR, and own matrix-Lucas N+1 proof
  with (P,Q) = (5,7), (5,11) (scratch myprime.py).
- verify.py on certificate: OK, 64 ones. Exact table: C(a) = 64.
- 3log3 a = 58.8702; δ(a) <= 5.1298; C_*(a) >= 59 => Δ(a) <= 5; Δ+2 = 7 < 10 = s(482) (122212_3); γ = inf.
- K >= 14, δ_st < 7.1298, 2δ_st-2 < 12.26 < 14. Violation.
- R-0344: then δ_st(N) ∈ [4.61, 7.13): consistent. R-0358: 2^{7.13+O(log)} >> 14: consistent.
  R-0321: N > a·3^k > 4e9: outside the tested range. No tension.
- Note a = a_5 of the family (m=5, h=3m-1=14, A=2·3^5-4=482).

## F3 (family a_m) — CORRECT, one wording issue
- 3a_m = 2t^4 - 4t^3 - 3 (t=3^m), a_m+1 = 3^{3m-1}(2·3^m-4), 3 ∤ 2·3^m-4, s = 2m: checked m=2..300 by code
  and by hand (2·3^m-4 = 1 2..2 1 2 in base 3).
- Cost: own builder and repo `--expr` both give exactly 12m+2+E(m-1) ones for m>=3, values checked with repo
  strict parser, m=2..300 (own) and 5,7,18,155,295 (repo). [E needs the n=2 base case R_2=4 at cost 4.]
- 3log3 a_m - 12m increases to -3+3log3 2 = -1.1072; at m=5 it is -1.1298 (margin 0.011 over -1.141).
- Side condition Δ+2 < 2m holds for all m>=4 (fails m=3, irrelevant).
- Corollary: δ_st < 5.141+E(m-1) <= 5.141 + 2log2(m-1), K >= 3m-1 > 3·2^{(δ_st-5.15)/2}. Correct.
  WORDING: "infinitely often" is already implied by ONE prime a_m (all large k give distinct N with bounded δ_st),
  e.g. a_5. The hypothesis "infinitely many a_m prime" is needed only for "with δ_st -> infinity" (equivalently
  K unbounded along such N). State it that way. Also with m-1 = 2^r one gets exponent 1 (K > 3·2^{δ_st-5.15}),
  matching R-0358's 2^{δ_st+O(log)} — but that needs infinitely many prime a_{2^r+1}.

## P4 (Lemma P) — CORRECT (classical Morrison/BLS N+1 test with F = 3^h)
Proof: p | N prime, p ∤ 2QD. ω = rank of apparition; p | U_n <=> ω | n (needs p ∤ Q). ω | N+1, ω ∤ (N+1)/3 =>
3^h | ω | p - (D/p) => p >= 3^h - 1. Composite N has p <= sqrt N < 3^h - 1. Contradiction. x^n = U_n x - Q U_{n-1}
mod (x^2-Px+Q), so the x-coefficient is U_n. 3 ∤ A not even needed.
Code lucas_prove.py: multiplication, powering, Jacobi correct; extra Jacobi(D,N) = -1 filter harmless (it makes
"U != 0 => composite" valid). Rerun: m=5,7,18,155,295 all PRIME (proved), 0.25 s. Independent: own matrix
Lucas code with other (P,Q) proves all five; MR(64) agrees; a_7 also by trial division. Own MR scan m<=300:
primes exactly {5,7,18,155,295}, matches family_am.txt and search_am.txt.

## D5 (scripts)
- scan_prime.py: logic right (Δ <= floor δ because C_* >= ceil(3log3 a), a prime => γ=inf, violation iff
  h >= 2δ(a)+2). Only violation for a <= 4e9: a_5, margin 1.740.
- Docstring error (scan_prime.py, family_am.py): MR with the 12 prime bases <= 37 is deterministic below
  ψ12 ≈ 3.18e23, not 3.3e24 (that is ψ13, bases <= 41) [from memory]. No consequence: no a_m lies in
  (3.18e23, 3.3e24) (a_12 ≈ 5.3e22, a_13 ≈ 4.3e24), and all claimed primes are Lucas-proved.
- check_small.py: test (i) L_h <= C(a)+3k+2 is a tautology (identity), 100% carries no information. Test (ii)
  K>=h holds in only 2.1%/0.8%/0.4%/0.5% (h=2..5). Binned by k (own smallk.py): fraction rises with k
  (h=2: 0.4% at k=1 to 69% at k=10, 100% at k>=12 on 5 pairs) but large k means small a (selection bias).
  The predicted lower bound L_j >= 3k+ceil(3log3 a)+s(A) almost never holds at k<=7. Honest reading: the data
  neither confirms nor refutes Věta 1 at accessible sizes; it is purely asymptotic.
- trend.py: correct; a=233: L_0-3k reaches 22 at k=13 vs predicted >= C_*(a)+6 (=24 if a stable): not reached.

## Labels (prediction)
H-0008 REFUTED is justified. Dependencies: qualitative affine recurrence + Lemma 4 (prime case = manuscript
lem:path) + primality + certificate. Since Lean already has `column` and `Path.gap_lower`, the refutation could
be FORMALLY VERIFIED with little work; "relative to R-0308" overstates the dependency (explicit κ unused).
