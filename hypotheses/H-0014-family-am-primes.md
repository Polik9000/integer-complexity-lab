# H-0014: infinitely many primes in the family a_m, hence no polynomial bound for K in δ_st

- **Status:** (a) `CONJECTURE`. Consequence (b) now `PROVEN` via R-0399 and R-0358. Original registration (registered 2026-12-24, loop task T0040).
- **Related:** H-0008 (refuted by T0040), R-0358 (K ≤ 2^(δ_st + O(log δ_st))), T0040 Věta 1 and Věta 3.
- **Statement.** (a) For a_m = 1 + 4(3^m+1)(1 + ((3^m−3)/2)(3^(2m−1)+1)) = (2·3^m − 4)·3^(3m−1) − 1, there are infinitely many m
  with a_m prime. (b) Consequence (T0040 Důsledek 4, PROVEN relative to R-0308 and T0030 Lemma 4): K(n) > 3·2^((δ_st(n) − 5.15)/2)
  for infinitely many n, so no bound K ≤ poly(δ_st) holds and the exponential form of R-0358 is right up to the constant in the
  exponent.
- **Evidence.** For 2 ≤ m ≤ 1400 (the range of Theorem 3, a₁ = 17 is also prime), a_m is prime exactly for m = 5, 7, 18, 155, 295 (every other m fails the base-2 Fermat test; the
  five primes are proved by the elementary N+1 test, Lemma P of T0040). Heuristic: a_m is odd and prime to 3, so it is "prime
  with probability" about 3/ln a_m ≈ 0.68/m (other local factors ignored), a divergent series as for Mersenne numbers; the
  expected counts 4.7 for 2 ≤ m ≤ 600 and 0.6 for 601 ≤ m ≤ 1400 match the observed 5 and 0.
- **What would refute it.** A proof that a_m is composite for all m ≥ m₀ (for example an algebraic factorization or a covering
  set of congruences). No finite computation refutes (a); (b) would also follow from other families, so refuting (a) does not
  refute "no polynomial bound".
- **History:** 2026-12-24 created (Claude Code, loop worker).
- **Context update (2026-12-24, T0044, R-0372).** Without any primes, K ≥ (δ_st − 2)²/8 holds on an infinite family (Lean
  `quad_family`). H-0014 is still the only route in the repository to a superpolynomial (exponential) lower bound; T0044
  proposes product-of-seed heads as a possible unconditional route (heuristic only).
- **Context update (2026-12-25, T0046, R-0376).** Product-of-seed heads give unconditionally K ≥ (9/512)(δ_st − 2)³ on an
  infinite family (Lean `cubic_family`, `not_quadratic`: no bound K ≤ c·δ_st²). H-0014 remains the only route in the
  repository to an exponential lower bound; an unconditional superpolynomial bound via r seed factors is proposed in T0046
  (not proven).
- **Addendum (2026-12-25, T0046 red team).** The hypothesis 3q1+1 ≤ q2 weakens to 2q1+1 ≤ q2 (`cubic_t2`): K ≥ (δ_st − 2)³/54.
- **Context update (2026-12-25, T0049-self, R-0398, R-0399).** The consequence in (b), no bound K ≤ poly(δ_st), now holds without
  (a): r seed factors with spread levels give K ≥ 3^r with δ_st ≤ 3r + 3, so K_max(D) ≥ 3^(⌊D/3⌋−1) for D ≥ 9 (`PROVEN` relative to
  the hand proof of Věta Z / Důsledek N\*, AI red team; `cubic_family` formally verifies the choice (3,1,3) for 9 ≤ D < 12, subject to 2q₁+1 ≤ q₂ ≤ 2q₁n−1). Its base 3^(1/3) ≈ 1.442 is larger than the
  base 2^(1/2) of (b). Part (a), infinitely many prime a_m, remains a `CONJECTURE` and is no longer needed for "K not polynomial".
