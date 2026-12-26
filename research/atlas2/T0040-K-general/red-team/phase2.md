# Red team U, phase 2 (after reading README; README changed on disk mid-review: m<=1400 search added)

Agreement with phase 1: Věta 1, Důsledek 2, Věta 3 (a),(b), Lemma P, Důsledek 4 (math) all agree with my
independent derivations. README's Λ_j = δ(a)+C(x_j) is valid (mine δ(a)+s(A) is smaller; both constant in k).
README's Lemma P proof (α∈F_p => ω|p-1; else β=α^p, γ^{p+1}=α^{1-p^2}=1) is correct.

## Errors / fixes
1. Věta 3(c), proof slip at m=5: a_m > 2·3^{3m-1}(3^m-3) gives 3log3 a_5 > 60 - 1.141133, NOT > 60 - 1.141.
   Claim itself true (actual 3log3 a_5 - 60 = -1.1298). Fix: "m>=6" in the proof plus direct check at m=5, or
   use 1.142 (then 3.142 / 5.15 unchanged since 5.142 < 5.15). No downstream effect (C2 uses exact log; Důsl. 4 uses m>=6).
2. Důsledek 4 wording: "K(n) > 3·2^{(δ_st(n)-5.15)/2} for infinitely many n" already follows from ONE prime a_m
   (all large k), e.g. a_5, so it is unconditional as written. Intended: "... for n with δ_st(n) -> infinity"
   (equivalently K(n) unbounded). Same for "no poly bound": needs the unbounded version.
3. Verdikt bod 1 "polynomiální mez … podle bodů 3–4 dát nemůže": conditional on H-0014; say so. Rozbor
   "převádí se na otázku …": a sufficient condition, not a reduction (other constructions could refute poly; failure
   of this one gives no poly bound).
4. Label precision: Věta 1/Důsledek 2 use only the QUALITATIVE affine recurrence for fixed (a, 3^jA), j<h.
   That is manuscript Prop. affine and Lean `column` (Atlas/Affine.lean, no sorry), and Lemma 4 is Lean
   `Path.gap_lower`. "relative to R-0308" overstates the dependency; the explicit κ is never used. Suggest:
   relabel the dependency, and a short Lean file (column + gap_lower + Nat.Prime 2305391057 + the 64-one
   expression + C(3^n+1) <= 3n+1) would make the refutation FORMALLY VERIFIED.
5. H-0014 is cited but no hypotheses/H-0014-*.md exists in the worktree (create it, with refutation criteria).
6. Data honesty: check_small test (i) and trend.py's "L_h-3k se ustálí na <= C(a)+2" are an identity, not an
   observation. The rise of the K>=h fraction with k is confounded (large k only for small a). The README's
   "jen zřídka" and "nedokazují ani nevyvracejí" are honest. scan_runs.py / scan_gamma.py claims ("γ_C = 0
   usually") have no committed output .txt.
7. Docstrings (family_am.py, scan_prime.py): 12 prime MR bases (<=37) are deterministic below ψ12 ≈ 3.18e23, not
   3.3e24 (ψ13, bases <= 41) [from memory]. No effect.
8. (b) proof needs m >= 3 (E defined for n >= 2); m=2 holds by table (C(a_2)=C(3401)=26).

## Extra independent evidence (scratch scripts)
- myprime.py: second Lucas implementation (matrix powers), other (P,Q), proves m=5,7,18,155,295; MR64 agrees.
- fermat600.py: base-2/3 PRP among m<=600 exactly {5,7,18,155,295}. fermat1400.py: base-3 scan 601..1400: no PRP (confirms README m<=1400).
- smallh.py: all h=2..20, a<=4e9: the only certifiable H-0008 violation via Věta 1 is a_5 (margin 1.740).
- f3.py: identity, s(A)=2m, cost = 12m+2+E(m-1) (m=3..300, own builder + repo strict parser), side condition.
- tamper/: 3 tampered certificates rejected by verify.py; 5 T0040 certificates accepted.

## Label verdicts
- H-0008 REFUTED: justified (could be upgraded in dependency, see 4).
- Outcome A: justified.
- Důsledek 4 (conditional): correct after wording fix 2.
- Heuristic: fine as labelled heuristic; no covering-congruence obstruction possible since a_295 is prime.
