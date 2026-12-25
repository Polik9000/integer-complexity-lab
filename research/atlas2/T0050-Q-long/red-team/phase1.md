# T0050 red team — Phase 1 (independent assessment, written before reading the author's note)

Reviewer: independent AI context. Sources read for this phase: the task statement T0050, the T0047 note
(`research/atlas2/T0047-sparse-RA/README.md`), the T0041 note (`research/atlas2/T0041-bridges/README.md`) and
`lean/IntegerComplexity/Atlas2/SubCount.lean` (plus the definitions of `famr`, `blk`, `redList` it uses).
Disclosure: before writing this file I ran `git log --oneline`, whose top line is the author's commit subject
("exponential T is free, linear T suffices for X^c, data fit T ~ 4 delta"). I did not open the author's files. The
analysis below was derived independently, but I cannot claim I never saw that one line.

Notation as in T0041/T0047: δ, δ_st, Δ = δ − δ_st, s = ternary digit sum, ψ, Věta W: log₂ s(n) ≤ δ(n) + ψ(δ(n)).
Throughout, a is prime, so the only divisor H > 1 of a is H = a, and "u ∤ H" means u ∉ {1, a}. Write
D* := δ_st(a) + t₀ = δ_st(a) + Δ(a) + 2 = δ(a) + 2.

## (a) Exponential T for prime heads: yes, and for free. It gives nothing for the count

**Claim A (my reconstruction; I'd call it PROVEN, elementary given Věta W and Lemma 2).** For prime a, (Q)(a; t₀, T)
holds for every T ≥ T_W(a) := 2^{D* + 2ψ(D*) + 1} = 2^{δ(a) + O(log(δ(a)+2))}.

*(Q⁺).* Z = a·3^β + L = x·y, 2 ≤ x ≤ y, x = 3^r u, u ∉ {1, a}, W = β − α ≥ 2(α + len₃a + 2).
- u ≤ x ≤ √Z < 3^{(β + len₃a)/2} = 3^{(W + α + len₃a)/2} ≤ 3^W, u ≥ 2, 3 ∤ u, and h₀ = a mod u ≠ 0 because u ∤ a.
- Lemma 2 (b) from T0041, applied to Z = u·(3^r y): s(u)·s(y) ≥ 2W − 2⌈log₃u⌉ ≥ 2W − (W + α + len₃a + 1)
  = W − α − len₃a − 1 > W/2. The last step uses the side condition W ≥ 2(α + len₃a + 2).
- s(x) = s(u). Věta W on x and on y, and ψ increasing, give log₂(W/2) < S + 2ψ(S) with S = δ(x) + δ(y).
- If S ≤ D*, then W < 2^{D* + 2ψ(D*) + 1} = T_W. So for W ≥ T_W we get S > D* = δ_st(a) + t₀.

*(Q⁻).* Z = a·3^K − c = x·y. Here Lemma 2⁻ is not even needed:
- Z has a block of 2s on [len₃c, K), so s(Z) ≥ 2W_c. Also s(xy) ≤ s(x)s(y): xy is a sum of shifted copies of y,
  and s is subadditive and shift-invariant.
- Hence log₂(2W_c) ≤ S + 2ψ(S), and S ≤ D* forces W_c ≤ 2^{D* + 2ψ(D*) − 1} < T_W.
- This holds for *every* factorisation. It needs neither the 3-free-part condition nor the side condition.

So item 2 of the task, read literally ("try a proof for W ≥ 2^{O(δ)}"), is already settled. T0047's paragraph "Omezené r"
says the same thing in one sentence. Numerically log₂ T_W ≈ 21.6, 24.0, 26.1, 28.1, 29.9, 31.7 for δ(a) = 0, …, 5,
since 2^{2ψ(D)} = 4(D+2)^4(14.5 + 2.53 log₂(D+2))^2.

**What it gives via Věta 6′.** With (ii), (L1*) holds at every k ≥ 5ℓ + 7 + ⌈2(δ(a)+2)/3⌉ + T_W(a). The other
hypothesis of Věta 6′, T ≥ 2^{t₀ + 2ψ(t₀) + 1}, holds automatically because D* ≥ t₀. That is nothing new:
- Důsledek 5 of T0041 already gives C(N) ≥ 3k + F(a, b) for k ≥ 3ℓ + 4 + 2^{δ(N) + 2ψ(δ(N))} with δ(N) < δ(a) + 2;
- Důsledek 5 needs no primality and has a smaller linear part.
- So the prime-head route with exponential T is strictly weaker than an existing PROVEN result.

**What it gives via `l1star_count_sub`: nothing directly.**
- In the block family of `redList`/`goodBlk` the parameters are tied together: n exponents, r = famr = n + 1,
  ℓ = G(3+2n) + 1. So r ≍ ℓ/(2G).
- Horner gives δ(a) ≤ r + 2. Věta W gives δ(a) ≥ log₂(r + 3) − ψ(δ(a)), because s(a) = r + 3.
- P(ℓ, r) must bound the threshold uniformly over members with given (ℓ, r), so P(ℓ, r) ≈ 5ℓ + O(r) + 2^{r + O(log r)}.
- hP2 (P + ℓ + 1 ≤ A(ℓ+r)^d for all ℓ, r ≥ 1) then fails for every fixed d. The lemma does not apply.
- Redoing the count by hand: the members for parameter n have N < 3^{k+ℓ+1} with k = 2^{n+O(log n)}. With a
  polynomial share of good members this gives #U(X) ≥ (log X)^{1−o(1)}: only polylogarithmic.
- That is **weaker** than the known unconditional exp(c(log log X)²) (R-0351).
- The task's guess "maybe only exp(c(log X)^{1/d})" belongs to *polynomial* T of degree d, not to T = 2^{O(δ)}.
- Restricting `good` to bounded δ(a) does not help. δ(a) ≥ log₂(r+3) − ψ, so bounded δ forces bounded n.

Side remark (also for any prime-head theorem): `good` must contain ≥ 2^n/q(n) members of the block, and here they must
also be prime. A polynomial density of primes among such sparse ternary numbers is heuristically plausible (≈ 1/ℓ), but
proving it is far out of reach. So a prime-head count theorem carries this as an extra hypothesis, on top of (ii) and
the bounded-Δ share.

## (b) Growth of T versus the count (block family, (ℓ, r) = (G(3+2n)+1, n+1))

Věta 6′ (iii) gives P(ℓ, r) = 5ℓ + 7 + ⌈2(r+4)/3⌉ + T̄(ℓ, r), where T̄(ℓ, r) ≥ max(T(a), 2^{t₀ + 2ψ(t₀) + 1}) for every
good member with these parameters. (Q) is monotone in T: a larger T only shrinks the regime, so T may be rounded up.

| T(a) bounded by | P(ℓ,r) | d in `l1star_count_sub` | #U(X) (given (ii) and a 2^n/q(n) share of `good`) |
|---|---|---|---|
| constant T(c₀) (good: Δ(a) ≤ c₀) | linear | 1 | X^c, c < log₃2/(A(5G+2)) |
| A₁ℓ + B₁, A₁r + B₁ or A₁δ(a) + B₁ | linear (δ(a) ≤ r+2 ≤ ℓ) | 1 | X^c |
| polynomial of degree e in ℓ, r or δ(a) | degree e | e | exp(c (log X)^{1/e}) |
| quasi-polynomial 2^{O(log² δ)} | not polynomial | none | between exp(c(log X)^{1/e}) and polylog; not via the lemma |
| 2^{O(δ(a))} (e.g. T_W) | exponential in r | none | (log X)^{O(1)} by hand, worse than R-0351 |

Remarks:
- Linear in δ(a) is as good as constant for the count, because δ(a) ≤ r + 2 and r ≍ ℓ in this family.
- Even with T(a) linear, Věta 6′ still forces T ≥ 2^{t₀ + 2ψ(t₀) + 1} with t₀ = Δ(a) + 2. So `good` must keep
  Δ(a) ≤ c₀, or at least Δ(a) ≤ log₂ℓ + O(1) for d = O(1). The X^c conclusion therefore still needs the bounded-Δ
  share (open, T0041 Důsledek 7) and (ii).
- The constant A then contains 2^{c₀ + 2 + 2ψ(c₀+2) + 1} ≥ 2^{21.6}, so c ≲ 10^{-8}.

## (c) An elementary *relative* lower bound for the minus side

**Claim C (PROVEN, one line).** For every H ≥ 1, K, 1 ≤ c < H·3^K, and every factorisation (indeed every expression)
of Z = H·3^K − c:
C(x) + C(y) ≥ C(Z) ≥ C(H·3^K) − C(c) ≥ 3K + C_*(H) − C(c),
hence δ(x) + δ(y) ≥ δ(Z) > δ_st(H) − C(c).

*Proof.* H·3^K = Z + c, so C(H·3^K) ≤ C(Z) + C(c), and C(H·3^K) = 3K + L_K(H) ≥ 3K + C_*(H). Finally
3 log₃(H3^K/Z) > 0. ∎

- For prime a this reads C(x) + C(y) ≥ 3K + C(a) − Δ(a) − C(c). The target of (Q⁻) is 3K + C(a) + 2.
- So any (Q⁻)-violating factorisation has δ(x) + δ(y) in the window (δ_st(a) − C(c), δ_st(a) + t₀], of width
  C(c) + Δ(a) + 2. For c = 1 the width is Δ(a) + 3.
- This is "relative additivity with reserve −C(c)" and no log₂W gain. On its own it never proves (Q⁻), because it
  always falls short by ≥ Δ(a) + 3.
- In Věta 6′, the (S) node has c ≤ 2·3^{D/3}, and the path of Věta 1 can increase c further. So C(c) can be ≍ δ(a),
  and the window is then not narrow.
- I see no way to *add* this to the Věta W bound (one gives δ_st(H) − C(c), the other log₂W − 2ψ). Only the max of
  the two is available.
- There is no analogue on the plus side: H·3^β = Z − L needs a subtraction.

## (d) Expected growth of the longest violating block with δ

- **Proven cap (Claim A):** for prime a, every violation of (Q⁺)/(Q⁻) has W < T_W(a) = 2^{δ(a) + O(log δ(a))}.
- **Sharing can reach the cap for structured heads.** The a_m family (T0040/T0041) violates (RA) for dense composite
  heads with W_c ≍ 3m while δ_st(A_m) ≈ log₂m. That is W exponential in δ_st, up to polylogarithmic factors.
- The mechanism: a long periodic block (digits of h₀/u) is cheap, ≈ log₂(W/ord_u 3) in defect, like repunits. A
  violation needs the *same* structure to also pay for the head. For heads whose ternary structure matches u
  ((3^m ± 1)/u-type, periodic or dense heads) this can persist for W up to ≈ 2^{δ}.
- For sparse, "random" heads, e.g. the family heads, I expect violations to come from local effects at the head/block
  boundary with small u (2, 4, 5, 8). Then the longest violating W would be bounded, or grow at most linearly, in δ.
  This is an expectation, not a claim.
- **The table cannot decide this. Censoring dominates.** Numbers ≤ 4·10⁹ < 3^{20.2} have ≤ 21 trits.
  - (Q⁺) side condition: W ≥ 2(α + len₃a + 2) with α ≥ 1 and len₃a + α + W ≤ 21 force len₃a + α ≤ 5, i.e.
    len₃a ≤ 4 (a < 81). Then W ≤ 21 − len₃a − α ≤ 19.
  - (Q⁻) side condition: W_c ≥ len₃a + len₃c + 2 and len₃a + len₃c + W_c ≤ 21 force len₃a + len₃c ≤ 9. Then
    W_c ≤ 19.
  - Heads with larger δ are on average longer, so their observable W range shrinks as δ grows.
  - Věta 6′ itself needs T ≥ 2^{t₀ + 2ψ(t₀) + 1} ≥ 2^{21.6}. The regime that matters is about six orders of magnitude
    beyond the table.
- Consequently, a T(δ) fitted to table data is at best a **lower envelope inside a censored window**. A "linear T"
  pre-registered test would very likely pass on such data whatever the asymptotics are: the maximal W reachable for a
  head of a given δ is itself roughly linear (or even decreasing) in δ. Such a pass should be labelled OBSERVATION and
  must not be read as evidence for linear T asymptotically.
- Larger W needs targeted upper bounds plus *exact* lower bounds beyond the table. An upper bound alone on C(x) + C(y)
  can only certify a violation, never non-violation.

## Expectations for Phase 2 (stated now, to compare later)

1. The exponential-T statement for prime heads should be presented as known or trivial (T0047 "Omezené r"; Důsledek 5).
   Its only new content would be the explicit constant and the remark that (Q⁻) needs no 3-free condition.
2. The count statement should be: exponential T ⇒ `l1star_count_sub` not applicable, polylog by hand, nothing new.
   Linear T (in ℓ, r or δ) ⇒ d = 1 ⇒ X^c, conditional on (Q) with that T, on (ii), on a polynomial share of good
   members with bounded Δ, and (for prime heads) on that share being prime.
3. Any data-based T(δ) should come with explicit censoring caveats, labelled OBSERVATION. Violations found with
   upper-bound expressions are real violations only if the cost side is exact (table) or certified. Counts of
   "0 violations" from upper bounds alone are not COMPUTATIONALLY VERIFIED non-violations.
