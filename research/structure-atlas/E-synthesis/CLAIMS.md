# Local evidence ledger

The identifiers follow [C at the audited revision](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/CLAIMS.md). **PROVEN** means supported here by a written mathematical proof, subject to human review. **COMPUTATIONALLY VERIFIED** means computationally verified within the stated boundaries. A proved implication with an unproved premise is labeled **PROVEN** for the implication only. No entry claims formal verification. Originality is a separate assessment in [PRIORITY](PRIORITY.md). Nothing here changes central project statuses.

## Mathematical results

| ID | Status | Conclusion and placement |
|---|---|---|
| C0 | LITERATURE | AZ, W, R, A18 and SS supply background. The ordinary eventual 73 price was already announced. The example 353,942,783 was known, see [Iraids et al., pp. 18–19](https://arxiv.org/pdf/1203.6462#page=18). |
| C1 | PROVEN | [Proof §2](PROOF.md). Explicit weight and stabilization bounds for both grammars, including 1. Use for uniformity. |
| C2 | PROVEN | Proof §3. Eventual exact prices and all optimal root labels for fixed positive $a,b$ in both grammars. Only the price at $b=0$. Retain the ordinary version as a lemma. |
| C3 | PROVEN | [Additional §1](ADDITIONAL.md). Simultaneous $\Omega(\log\log n)$ along a subsequence. Optional appendix with PNT. |
| C4 | PROVEN | Additional §§2–3. Unbounded cheaper multiples for each fixed $d\ge2$ and an explicit adjacent lower bound. Secondary context. |
| C5 | PROVEN | Additional §4. Solid $t$ exactly characterizes unique additive roots with smaller operand $t$ at infinitely many composite targets greater than $2t$. Separate application. |
| C6 | PROVEN | Additional §5. Ordinary and increment-only offsets 19 and 20 eventually for every outer shift at $73\cdot3^k+79$. Unique ordinary root at shift zero. Stable cost gap unbounded on other families. Separate investigation of priority needed. |
| C7 | PROVEN (implication only) | Consequence $H\ne K$ under the compact-set identification in AR24 §4.2. These letters there denote sets. |
| C8 | PROVEN + COMPUTATIONALLY VERIFIED | Additional §6 gives the stable prime coefficient criterion. [Corrections](CORRECTIONS.md) and [boundary cases](BOUNDARIES.md) justify the $230\cdot3^j$ family using exact small prices and a stability result. Its minimality is finite. |
| C9 | PROVEN (implication only) | Additional §6. Consequences of optimality of the full Fermat mask including first-tripling equality when bit zero is unused. No converse or general solution of H-0003. |
| C17 | **PROVEN** | **Principal result.** Proof §§1–8. Exact full sequence for every sufficiently large index in one affine family prime to 3, including the empty support. Positive pairs already follow in §5. |
| C18 | PROVEN | Additional §2. Exact adjacent differences fill all integers at least $-1$ infinitely often. Prefer D3's proof. |
| C20 | PROVEN | Proof §9. Infinitely many witnesses with at least any fixed number of distinct prime factors. Short corollary. |

## Computations, counterexamples and scope

The underlying runs, comparison procedures and input restrictions are in [REPRODUCE](REPRODUCE.md) and [INPUTS](INPUTS.md). Replaying a calculation on the same price bytes does not create independent evidence for every byte.

| ID | Status | Exact scope |
|---|---|---|
| C10 | COMPUTATIONALLY VERIFIED | All 4,275,220 unordered optimal root operations to one million. Costs and four flags through 400 million. Six targets with an optimal sum but no optimal increment were re-enumerated, one forcing addition of 6 with no alternative product. 606 B-admitted sparse minima, 65 masks and 242 cuts using admitted keys. |
| C11 | COMPUTATIONALLY VERIFIED | Dense held-out panel gives 370/640 complete matches, including 62/64 at small offset. Integer lower certificate improves the plain logarithmic ceiling at 372,301 of 999,999 inputs, newly exact at 344. |
| C12 | OBSERVATION | Matched ternary association and residue-based prediction advantages apply to the scored panels only. Among 22,706 test keys of unequal extremal lengths, 22,182 have a closure failure. Neither implication is universal. |
| C13 | REFUTED | Initial universal readings 1–6 and 8 have respective witnesses 4, 126,483,083, 245, 299, 230, $34^2$, 513. A finite plateau can end late. At 4 the eventual roots already fail as a rule for every exponent. See [C's table](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/COUNTEREXAMPLES.md) with the correction below. |
| D1 I1 | REFUTED + COMPUTATIONALLY VERIFIED | One product does not imply gcd closure. The first such failure is 3,772. The complete scan adds 1,113 failures, giving 78,679 overall. [Criterion, denominators, code and patch](CORRECTIONS.md). |
| C14 | UNVERIFIED | A prescribed sole event is settled. Density, sharp cutoffs for the 73 example, its stability at $k=21$, and general H-0003 are unresolved here. |
| C15 | UNVERIFIED | Content of Q, 133 other sparse minima and full root populations beyond a million. No extrapolation. |
| C16 | COMPUTATIONALLY VERIFIED | 27 simultaneous lower witnesses $K,\Delta\ge3$ among 9,876,542 eligible seeds above 1 prime to 3 with at least three observed transitions. These are lower bounds from prefixes. |
| C19 | CONJECTURE | Every prescribed entire pattern occurs on infinitely many prime inputs. One pattern with only finitely many prime witnesses would refute this. C21 only supplies evidence about prefixes. |
| C21 | COMPUTATIONALLY VERIFIED | Among 30 observed prefixes ending positively, 29 occur at primes and 27 at composites. The prefix $(0,4)$ has no prime witness in this range. Horizons differ. |
| C22 | REFUTED | (4) without sufficient size control already fails at $a=79,t=53,h=1$. [Boundary cases](BOUNDARIES.md) include infinite families refuting other uniform versions. |

## What changed in this synthesis?

* The full theorem is stated in the fixed-family form actually proved by the construction. The induction uses one low-block convention and three adjustments of weights $0,2,4$. The proof makes the simultaneous eventual identity for every column explicit.
* D2's shorter product separation and valuation estimate and D1's sufficient thresholds have been incorporated. [Dependencies](DEPENDENCIES.md) compares them with C and D3.
* [The upper-bound analysis](ALTMAN-QUESTION.md) separates earlier effective methods, closed estimates and unresolved sharpness. The assertion of a new result is confined to a candidate after the [priority assessment](PRIORITY.md).
* Additional §5 includes a shorter proof of unbounded restricted stable gap from the same elementary lemmas. Like the simplified digit induction it warrants human scrutiny independently of the earlier reviews. The original route is recorded alongside it.
* The only necessary correction to the covered historical conclusions identified here is the closure inference and the coverage of the associated counts. Describing the ordinary 73 price as new, taking thresholds uniformly in moving coefficients, or treating prefixes as certified tails would introduce separate false claims.
