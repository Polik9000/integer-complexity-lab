# H-0008: the stabilization length is at most linear in the stable defect

- **Status:** REFUTED (2026-12-24, loop task T0040, R-0365), relative to the affine recurrence (Theorem A, R-0308) and T0030
  Lemma 4. Refuted again the same day unconditionally and `FORMALLY VERIFIED` (loop task T0044, R-0373, Lean `not_H0008`). Registered as CONJECTURE 2026-12-23T22:31Z, before the held-out test below. The record is kept.
- **Related:** loop tasks T0006, T0013; R-0314 (proven K(n) ≤ n^{3.27+o(1)}).
- **Statement.** (a) For every **unstable** n > 1: K(n) ≤ 2·δ_st(n) − 2. (b) Equivalent local form (R-0320): every terminal w > 3
  with 3 ∣ w (no tight product) satisfies ν₃(w) ≤ 2·δ(w) − 2.
  The original scope missed 3 ∣ w (w = 2 already fails). The exclusions n = 1 and w = 3 are essential.
  The corrected pair is still refuted by R-0373. Hypothetical consequence of (a): K(n) = O(log n), against the proven n^{3.27}.
- **Evidence (training, looked at before registration):** in C(1..4·10⁸), terminal w divisible by 3 have ν₃(w) ≤ 6;
  the maxima per defect band (`research/atlas2/T0013-terminal-valuation/termval.c`) are 1, 2, 3, 5, 6 for δ in
  [2,2.5), [2.5,3), [3,3.5), [3.5,4), [4,4.5), attained by 321, 32769, 111105, 885249 = 3⁵·3643, 27883521 = 3⁶·38249;
  the tightest case is 885249 (ν₃ = 5, 2δ − 2 ≈ 5.21; first written as "≈ 5.06", a slip corrected after the test, which did not depend on it). Also K(217697) ≥ 8 with δ_obs = 5.45.
- **Registered held-out tests (on the verified table C(1..4·10⁹), EXP-0011):**
  T1. For every n ≤ 4·10⁹/3, n ≠ 1, with an observed drop: K_obs(n) ≤ 2·(L_J(n) − 3 log₃ n) − 2, where J = J(n)
      (implied by (a), since K ≥ K_obs and δ_st ≤ L_J − 3 log₃ n). Any violation refutes (a).
  T2. For every terminal w ≤ 4·10⁹ divisible by 3: ν₃(w) ≤ 2δ(w) − 2. A violation refutes (b) (not (a)).
- **What would refute it:** a violation of T1 or T2, or a proof of an n with K(n) > 2δ_st(n) − 2.
- **Test results (2026-12-23, after registration):** T1: 65,182,821 numbers, 0 violations, smallest slack 0.213 (n = 3643).
  T2: 27,178,088 terminal factors ≤ 4·10⁹, 0 violations, smallest slack 0.213 (885249), max ν₃ = 8 at 3⁸·217697 (slack 0.87).
  Forms (a) and (b) are equivalent (T0013, Důsledek 2, PROVEN). Status stays `CONJECTURE`.
- **History:** 2026-12-23 created (Claude Code, loop worker).
  Same day, own check: (a) as first registered ("for every n ≠ 1") is **REFUTED** literally by every stable n with
  δ_st(n) < 1, e.g. n = 2 (K = 0, 2δ_st − 2 < 0). The intended statement is for unstable n, which is what T1 tested;
  restated above. (b) is unchanged.
- **Partial proof (2026-12-24, T0024, R-0344).** H-0008 holds for every n with δ_st(n) < 43δ(2) ≈ 4.61 (conditional on the
  covering S_43); in this range K(n) ≤ 7. The statement for larger δ_st stays `CONJECTURE`.
- **Refutation (2026-12-24, T0040, R-0365).** For prime a = 482·3^14 − 1 = 2305391057 with ‖a‖ ≤ 64 (certificate
  `certificates/atlas2/ATLAS2-T0040-482x3P14m1.json`) and s(482) = 10, the numbers N = a·3^k + 482 with k large have
  K(N) ≥ 14 and δ_st(N) < 7.13, while (a) demands K(N) ≤ 2δ_st(N) − 2 < 12.26; (b) falls with (a) (R-0320). Mechanism:
  3^14·N = a(3^(k+14)+1) + 1, and for j < 14 every path from (a, 3^j·482) costs at least C_*(a) + 10 (Lemma 4, a prime).
  The family a_m of T0040 gives up to K ≥ 884 with δ_st < 16.11 (R-0366). The counterexamples are far beyond the tested range
  (R-0321), so the held-out tests are not contradicted. R-0344 (the statement for δ_st < 4.61) stays valid. Whether K is
  bounded by any polynomial in δ_st is open; H-0014 would say no.
- **Formal, unconditional refutation (2026-12-24, T0044, R-0372/R-0373).** An infinite family without primes: for n, q ≥ 1
  there are N with K(N) ≥ qn and δ_st(N) ≤ 2q+n+2 (head a = 3^ℓ + 3^(qn) + 2(1+3^n+…+3^((q−1)n)) with a large gap from the
  seed lemma, wrap 3^(qn)·b = ((3^n−1)/2)·a + 1). Lean `not_H0008` proves the negation of the integer form
  ∀ n ≠ 1 unstable: 3^(K(n)+2)·n^6 ≤ 3^(2C_*(n)) (q = n = 7: K ≥ 49, δ_st ≤ 23), relying only on the formal affine recursion
  (`trajectory`) and the formal seed lemma. With n = 2q also K ≥ (δ_st − 2)²/8, so no linear bound K ≤ c·δ_st holds.
- **The T0040 counterexample machine-checked (2026-12-24, T0045, R-0375).** Lean `not_H0008'` refutes the same integer form
  via a = 482·3^14 − 1: T0040 Věta 1 in general (`shift_family`), primality by kernel trial division, C(a) ≤ 64 from the
  certificate, K(N) ≥ 14 and δ_st(N) < 7.13 (`a482_family`).
