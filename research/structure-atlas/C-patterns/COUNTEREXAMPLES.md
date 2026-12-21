# Boundary tests and negative results

**REFUTED by finite computation** for the universal statements in rows 1–6 and 8 below. Numbering refers to [FIRST](FIRST.md). Costs and all-root claims use only the two preflighted runs. [Dense counts](data/dense-train.json), [upper dense counts](data/dense-test.json), [individual root checks](data/stress.json), [upper selections](data/selected-high.json). The event counters store counts, denominators and the first input in each scanned interval. Minimality is by increasing integer enumeration over the indicated domain, including the discovery prefix.

| Idea | First witness and check | Domain searched for the minimum |
|---|---|---|
| 1. No three tight unit steps ending at n>3 | 4. Costs at 1 through 4 are 1,2,3,4. The last increment is optional. This tests *possible* increments as written in the prediction. | 4 through one million |
| 2. A tight sum with no increment always allows 2 or 3 | 126,483,083 at cost 59. Only sum adds 6. Also has the tight product with smaller factor 9,091. For the stronger requirement that every root add a nonunit, the first is Fuller's 353,942,783. | 2 through 400 million by flags, then every exceptional root re-enumerated |
| 3. No product tie at $3^a+2$ | $a=5$, 245 at cost 17. Smaller summands 1,2 and factors 5,7. Both $5\cdot49$ and $7\cdot35$ tie. | $2\le a\le18$, dense and individual wide checks |
| 4. Every strict tripling saving at a product-admitting input comes from some child | 299 at cost 19. Sole product $13\cdot23$. Costs at 39 and 69 are 11 and 14, exactly three more than 8 and 11. Yet 897 costs 21 by a forced increment. First solid input is 2,987. | $2\le n\le333333$, all product children, $3n\le10^6$ |
| 5. Divisor lattice | 230 at cost 17. The factors 2 and 5 tie, 10 costs one too much as a cut. Equivalently 115 and 46 tie, 23 fails. | 2 through one million, all cuts, complementary pairs and singleton cases automatic |
| 6. No square saving between two solids | $34^2=1156$ at cost 21 versus 22. Neither endpoint admits a sum. At 289 a tight increment lets $4\cdot289$ beat the two copies. | $2\le n\le1000$ with $n^2\le10^6$ |
| 8. Every optimal root product at $2^a+1$ isolates $2^b+1$, $b\mid a$, $b<a$ | $a=9$, 513. The split $19\cdot27$ costs $9+9=18$. Neither factor is 3 or 9. There are also smaller factors 3 and 9 at other roots. | $1\le a\le19$ in the complete database |

Prediction 7 is about a comparison of means. Its positive pooled sign does not imply a universal rule, and minimum counterexample terminology does not apply. See [measurements](MEASUREMENTS.md). The first strict failure of an increment **at a sum optimum even when a cheaper product exists** is a different predicate (A189123). The known example 21,080,618 admits only product roots at its actual optimum.

## Tests of premature extrapolation

- The finite proxy for Theorem A first misses roots at $(a,b,k)=(1,1,1)$, namely 4. It has two additions and a product. In the upper dense panel the first joint mismatch by n is 255,890 at $(13,11,9)$. In the b≤8 slice it is 478,960 at $(73,7,8)$. The price 40 is right, but the predicted single sum misses nine product roots. First means least n in the registered grids, not across arbitrary a,b.
- In the prime grid for delayed savings, $p=23,h=1,k=2$ gives $n=215$. A predicted drop of 2 does not occur. Both normalized values are 17. This is the least target in the eligible positive-gain grid, using $b<3^k$. An early match does not imply permanent agreement, see [the later single-drop check](TRANSFER.md).
- Every $k=1,\ldots,14$ in the atlas fails the 73-family asymptotic price at that k. First at $k=1$, $N=298$ costs 18 against 22. Largest tested k gives 59 against 61. This family cannot serve as positive finite confirmation for the stable separation theorem. The published k=20 alternative also cautions against an early uniqueness claim.
- The converse of the strong association between length spread and closure failure already fails at 230. For a forward exception, the discovery data give 92 keys with a spread but no hole, and the upper data give 524. The registered comparison is a proportion. Neither direction was used as a theorem.

No failure was repaired and counted as a new independent test. Post-test refinements have their own status. In particular no data-dependent choice of an onset is used in the proofs.

## The size condition in the insertion formula is essential

**COMPUTATIONAL with published stable bases, post-test, 21 December.** [Theorem E (4)](PATTERNS.md) takes a sufficiently large relative to fixed t and digit weights. Dropping that qualification already fails for a prime coefficient. Set $a=79,t=53,h=1,b=44$. The offsets $F(a,3^j b)-C(a)$ for $j=0,1,2$ are $6,6,4$. An unrestricted reading of (4) predicts $6,6,6$.

In fact $9\cdot44=396=79\cdot5+1$. The last step can subtract 1, divide by 79, and pay $s(5)=3$ on what remains. This gives at most four units over $C(79)$. In the notation of the proof $u=1,w=1,y=5,z=2$. This is precisely the alternative ruled out only for sufficiently large a. The counterexample concerns the **eventual offset** at the fixed small coefficient, without claiming an onset in k.

[Regression](tests/test_patterns.py), test_insertion_threshold, evaluates the full offset recurrence with independent unpruned prices through 2,000. The base $C_*(a)=C(a)$ for primes $5\le a<107$ and stability of $2\le t<a$ use [Altman 8.2](SOURCES.md). Scan $2\le t<a$, $1\le h\le4$ with $(a+t)/3^h$ integral and coprime to 3, at every $j\ge0$ with $3^j b\le640$. Of 407 tuples, the one above is the only mismatch. Only three of the matches have a predicted change within the panel, all with $t=2,h=1$ and $a=67,73,103$. This is a stress test chosen after seeing the formula. Its high fraction of constant matches provides little evidence for the general claim.
