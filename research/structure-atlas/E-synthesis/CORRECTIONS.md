# Corrected divisor-closure test

**REFUTED** — the inference in row 5 of C's counterexamples that complementary pairs are automatic. **PROVEN** — the criterion below. **COMPUTATIONALLY VERIFIED** — the counts, exact prices and minimum witnesses in the stated intervals. See [inputs](INPUTS.md) and [the patch](atlas-c.patch) against C at `48f5a47259b9461bbab543cc8df6df4474949af7`. The patch can be applied independently. It has not been applied to the historical branch.

## Criterion and witness

Let $T(n)$ contain $1,n$ and both operands of every unordered optimal product $xy=n$ with $1<x\le y$. The involution $d\mapsto n/d$ takes gcd to lcm of the images. With no product root the endpoints suffice. With exactly one root all pairs except possibly $x,y$ are comparable. As $\gcd(x,y)\le x$, closure is equivalent to

$$
\gcd(x,y)\in\{1,x\},
$$

including a square. Thus coprimality or $x\mid y$ suffices and is necessary in this disjunction. Optimal additive roots play no role.

| Product for 3,772 | Sum of costs |
|---|---:|
| $2\cdot1886$ | 26 |
| $4\cdot943$ | 26 |
| $23\cdot164$ | 26 |
| $41\cdot92$ | 26 |
| $46\cdot82$ | 25 |

All sums are more expensive by exhaustive enumeration. Hence $C(3772)=25$ and $T=\{1,46,82,3772\}$ misses 2 and 1886. At 4 the single square cut gives a closed set even though additions also tie.

## Counts after the correction

All fractions count failures among eligible **numbers**. Both endpoints are included. The leaf is excluded. Rows below the total are subgroups.

| Tight products or condition | 2–200,000 | 200,001–1,000,000 |
|---|---:|---:|
| None | 0 / 38,161 | 0 / 148,303 |
| One | 183 / 53,823 | 930 / 210,670 |
| At least two | 12,204 / 108,015 | 65,362 / 441,027 |
| **All** | **12,387 / 199,999** | **66,292 / 800,000** |
| One, no optimal sum | 140 / 34,235 | 744 / 133,747 |
| At least two, no optimal sum | 9,819 / 92,651 | 51,441 / 372,853 |
| All, no optimal sum | 9,959 / 126,886 | 52,185 / 506,600 |
| At least two, equal extremal lengths | 8,630 / 104,349 | 43,180 / 418,321 |
| All, equal extremal lengths | 8,813 / 196,333 | 44,110 / 777,294 |
| Unequal extremal lengths, either domain | 3,574 / 3,666 | 22,182 / 22,706 |

The unrestricted total is **78,679 / 999,999**. The multi-product count of 77,566 stays intact. The added 1,113 failures among 264,493 single-product numbers are listed individually in [single.csv](evidence/single.csv), including the missing gcd and lcm and a flag for no optimal sum. [closure.json](evidence/closure.json) includes first occurrences and complete aggregate records. Empty strata have no event key. The first failures in the single-product strata are 3,772 and 200,572. The overall minimum stays 230.

For extremal lengths, a terminal factor counts as one and a product adds lengths. If the only cut is $xy$ with $x\le y$, regrouping any complete optimal factorization shows each terminal factor is $x$ or $y$. In length at least three, $y$ cannot occur since the remaining product would be $x$ but at least $x^2$. Thus all factors then equal $x$ and their count is unique. Also $y$ is then tightly decomposable by regrouping all but one factor, excluding a complete length-two alternative. This explains the unchanged unequal-length denominators. In particular 92 and 524 spread cases without failure remain. The registered comparison above 90% in the test interval survives. No equivalence is inferred.

At $230\cdot3^j$ the cuts with 2 and 5 stay tight while 10 costs one too much. Indeed $C(230)=17=2+15=5+12$, $C(10)+C(23)=7+11=18$, and 230 and 23 are stable by Altman, Theorem 9(1–2), using $3\cdot107^3<230^3$. The comparison does not require minimality. C's conditional mask implication uses actual tight divisors, never a gcd assumed tight. The affine proof and the trajectory proof exclude or price **each** split separately. They do not use closure, the statistics, or the database.

## Implementation and audit trail

* The historical filter `len(m) >= 2` is retained as the domain of the four original event names. Suffixes `Zero`, `Single`, `All` provide separate counts. The patch changes nine files including tests, documentation, both dense outputs and their C manifest. The A manifest remains fixed.
* [The independent program](checks/verify_closure.py) takes no price input. It sieves all candidate products by their smaller factor and evaluates the recurrence in increasing order. For sums it enumerates every split through 4,096. Thereafter it stops only at $(x(n-x))^3>3^{\mathrm{best}}$, using monotonicity on the smaller half and the logarithmic lower bound on both children. Equality is retained. Every root has optimal children by replacement. Hence induction proves completeness.
* Gcd and lcm are scanned separately over every unordered pair in $T$, including complements. The program checks duality and the singleton criterion per key, the full price digest, 411,198 sum roots and 3,864,022 product roots. With `--db` it checks all stored tuples against the recomputation. Canonical keys, the pinned primary key, validity, optimality and equal total cardinality imply set equality. With `--patched` every relevant counter and first witness is compared to patched C. Removing just the new event keys from the regenerated panels restored the two original parsed objects exactly. No other analysis output changed.
* A diagnostic run that found the error cannot become a new held-out prediction. These additions are retrospective. See [reproduction](REPRODUCE.md) for running the independent checker and the full patch.
