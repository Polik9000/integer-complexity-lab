# Finite checks

**COMPUTATIONAL** for counts, **OBSERVATION** for interpretations. All ranges inclusive. [Registration](HYPOTHESES-BEFORE-TEST.md) preceded every upper query. The 1m data are the pure SQLite run. The two byte arrays are the 400m run. Every population statement below excludes the leaf (cost 1, all flags false). Some test denominators include smaller children and the separate wide discovery range contains the dense hold-out, which was scored first. These panels are not independent replications of each other.

## Offset predictions

One record per $(a,b,k)$, $a\in\{1,2,5,7,13,73\}$, $1\le b\le80$, $k\ge1$, $b<3^k$. For the root check a hit requires the price and every operation with its smaller operand, without extras. The fixed bases are $C_*(1)=0$ and $C_*(a)=C(a)$ for the others by Altman 8.2. For the finite baselines add $3k+C_*(a)$ to either $C(b)$ or $s_3(b)$, the latter by ternary Horner expansion with k digits. At finite k these are upper constructions, as is the offset recurrence here because the bases are stable, and the total exponent removed is less than k. Each cut minimizes over a subset of constructions. Extra ties and strictly cheaper trees can occur early.

| Largest argument | Triples | Distinct n | Sum price hits | Ternary price hits | Recursion price hits | Full price and roots |
|---|---:|---:|---:|---:|---:|---:|
| 2–200,000 | 3,096 | 3,012 | 89 | 1,011 | 1,567 | 981 |
| 200,001–1,000,000 | 640 | 640 | 15 | 337 | 495 | 370 |
| 1,000,001–10,000,000 | 1,040 | 1,040 | 23 | 594 | 886 | outside panel |
| 10,000,001–400,000,000 | 1,680 | 1,680 | 39 | 1,119 | 1,536 | outside panel |

The registered small-b slice improved from 239/396 to 62/64 joint hits. All 64 prices matched. Of the 576 other held-out triples, 308 matched jointly. Across all 640, the total excesses of the three constructions were 4,684, 580 and 211 ones. In the top interval they were 11,862, 1,089 and 206. Changing the mix of coefficients and exponents can change the rates. [Price counts](data/baselines.jsonl) • [lower roots](data/dense-train.json) • [upper roots](data/dense-test.json)

A second grid uses $a=1$ or prime $5\le p\le97$ and respectively $1\le b\le80$ or $1\le b<p$, again $3^k>b$. For the pure and prime flag tests the entire price plus the four bits must match. In the 73 row all k≥1 are included at offset 79. For the cliff use $n=p(3^k+1)$ for every k≥1 and test the predicted difference. For the delays take $b=\lceil p/3^h\rceil$, $3^{h-1}b<p$, $3^h b<2p$, $3^k>b$. Require the predicted normalized price at every step before h. The stricter rows also require a saving at least $s_3(b)-1-C(3^h b-p)$ and include positive predictions only. Assignment uses the last endpoint. The lower wide grid includes discovery and dense test cases.

| Check | 2–10,000,000 | 10,000,001–400,000,000 |
|---|---:|---:|
| Pure price | 478/916 | 277/320 |
| Pure price and flags | 380/916 | 229/320 |
| Prime price | 2,960/8,340 | 2,658/3,628 |
| Prime price and flags | 2,254/8,340 | 2,268/3,628 |
| Cliff difference | 88/250 | 59/79 |
| Pre-drop prices at h=1 | 86/185 | 65/79 |
| Pre-drop prices at h=2 | 109/181 | 71/79 |
| Pre-drop prices at h=3 | 91/135 | 65/66 |
| Positive prediction and observed gain at h=1 | 3/53 | 13/26 |
| Same at h=2 | 0/7 | 2/4 |
| Same at h=3 | no eligible case | no eligible case |
| 73 ordinary price | 0/10 | 0/4 |

[Lower grid](data/grid-low.json) • [upper grid](data/grid-high.json) • [earlier calibration](data/calibration.json). Each grid includes failures by k and weight. Upper pure prices matched all 196 cases of weight at most four, but only 81 of 124 others. This subdivision is exploratory. For prime coefficients even weight one had one failure in 295. Do not select an onset from these observations. The eventual results in A–D depend on proofs.

## All tight roots and graph structure

| Population | N | Add only | Product only | Both | Possible unit | Forced unit |
|---|---:|---:|---:|---:|---:|---:|
| Dense discovery | 199,999 | 38,161 | 126,886 | 34,952 | 73,113 | 33,316 |
| Dense test | 800,000 | 148,303 | 506,600 | 145,097 | 293,400 | 129,628 |
| Composite discovery | 182,015 | 20,177 | 126,886 | 34,952 | 55,129 | 18,804 |
| Composite test | 739,486 | 87,789 | 506,600 | 145,097 | 232,886 | 80,936 |
| Test defect <1 | 36 | 1 | 35 | 0 | 1 | 1 |
| Test defect [1,3) | 20,264 | 1,007 | 19,186 | 71 | 1,078 | 996 |
| Test defect [3,5) | 509,130 | 72,296 | 392,095 | 44,739 | 117,035 | 69,448 |
| Test defect ≥5 | 270,570 | 74,999 | 95,284 | 100,287 | 175,286 | 59,183 |

Defect bands use $3^{C(n)}\ge 3^j n^3$ for the lower endpoint j. Solid means no tight sum. Multiplicative irreducibility means no nontrivial tight product. On the nonleaf population these correspond to product only and add only. The latter is not a primality test. For instance 46 admits only $1+45$ and its only nontrivial cut costs 13 against 12. The two dense files also give exact groups by binary length, smallest prime and total factor multiplicity (last bucket ≥4). On the test interval the product-only rates include 52,257/164,805 at multiplicity 2 and 330,821/374,711 at multiplicity ≥4.

The two intervals contain 81,934 and 329,264 additive pairs, 723,568 and 3,140,454 multiplicative pairs. These sum to 4,275,220. Among the 3,140,454 test product roots the smaller child is at most 3 in 624,476, over 100 in 739,852, of defect below 1 in 2,068,806, and a positive power of three in 386,790. Exactly 206 are symmetric. Only 25 test additive roots have smaller operand above 3, all at 4. The maximum number of roots in the million is 111 at 786,240. The maximum length of a path of consecutive products is 18 at 524,288, and that of additions is 4, first at 5. Heights maximize over every tight child edge. They differ from minimum merged depth.

| Graph diagnostic | Discovery | Test |
|---|---:|---:|
| gcd hole given ≥2 product roots | 12,204/108,015 | 65,362/441,027 |
| Same with unequal extremal factor lengths | 3,574/3,666 | 22,182/22,706 |
| Same with equal lengths | 8,630/104,349 | 43,180/418,321 |
| Strict tripling saving unexplained by all product children, given strict saving and a product | 348/1,072 | 1,838/5,533 |
| Same with solid input | 50/312 | 305/1,762 |
| Saving from a solid to a solid square | 97/253 | 172/312 |

The registered 90% comparison holds. Part of the contrast may reflect many more available cuts. No structural equivalence follows. In the tripling test, “unexplained” means each child of each product has zero one-step saving, so the optimizing route must change. The graph analysis assigns triples and squares by target. [Witnesses and counterexamples](COUNTEREXAMPLES.md)

## Wide populations and local behavior

[Lower scan](data/wide-low.txt) • [upper scan](data/wide-high.txt) • [lower selections](data/selected-low.json) • [upper selections](data/selected-high.json). The only costs compared are exact at both endpoints. For p prime report strict $C(pn)<C(p)+C(n)$ for $n\ge2$, and the analogous square test. Maxima are savings in ones.

| Transform | Lower hits / N | Upper hits / N | Maximum over both |
|---|---:|---:|---:|
| 2 | 444,750/4,999,999 | 18,537,481/195,000,000 | 6 |
| 3 | 114,321/3,333,332 | 5,375,351/130,000,000 | 4 |
| 5 | 607,002/1,999,999 | 24,860,591/78,000,000 | 6 |
| 7 | 410,571/1,428,570 | 17,204,389/55,714,286 | 6 |
| 11 | 587,495/909,089 | 23,644,930/35,454,546 | 7 |
| 13 | 274,787/769,229 | 11,609,336/30,000,000 | 6 |
| Square | 2,083/3,161 | 12,809/16,838 | 7 |

Through 400 million the 3-free seeds $2\le n\le\lfloor400000000/3\rfloor$ give 88,888,888 finite chains. The first strict step occurs as late as 6 for 14 seeds, starting at 38,249. A total of 8,228 chains have distinct first and last observed drops. At 236,519 they occur at 1 and 6. The smaller scan uses its own 10-million horizon and overlaps these chains. Every maximal chain of length at least one ends above 10 million in the larger scan. Right censoring is severe. [Chains](data/stress.json)

In the upper interval, the longest runs of add only, product only, both, forced unit and possible unit are respectively 4, 21, 4, 1 and 5, from 390,000,000 positions. First starts are in the scan. Across the 389,999,999 internal adjacent pairs the largest $C(n-1)-C(n)$ is 7, attained 187 times. In the lower interval 4 of 9,999,998 internal pairs attain 7, first at 2,041,200. The omitted crossing pair has difference −1. The first jump of size 7 across the two intervals reaches $2^4 3^6 5^2 7$ at 2,041,200. The four prime powers cost 8, 18, 10 and 6, totaling 42 versus the verified predecessor price 49. Among 389,999,998 upper interior positions there are 76,929,049 strict minima and 68,675,769 strict maxima.

Complete windows of radius 4 around powers with positive exponents are in [lower](data/near-low.json) and [upper](data/near-high.json). Among respectively 26,17,11,10,7 windows for bases 2,3,5,7,10 across the two intervals, a strict fall into the center occurs in 23,16,1,0,2. All 152 lower and 82 upper mixed powers $2^i3^j$ with positive i,j have zero saving against the two powers. These are selected known-family controls.

There are exactly six keys with a tight sum but no unit among 147,015,957 sum-admitting keys. Complete individual enumeration gives a single additive label 6 in each. The five with product ties are 126,483,083, 212,400,458, 229,762,259, 373,603,732 and 379,448,999. The remaining one is 353,942,783. Hence strong induction gives $I(n)=C(n)$ through 353,942,782. Each prior n>1 admits a tight increment or product using smaller such values. At the exception I costs exactly 64 by the predecessor, versus 63. This justifies the ordinary restricted comparisons for all 14 terms of the 73 family, whose largest is 349,156,816. Subsequent ordinary prices may depend on earlier exceptions. We do not extrapolate the equality.

## Digit and valuation controls

Pair n with n+210 when $n\ge100000$, $n\bmod420<210$, both in the same interval and with equal binary and ternary lengths. Keep equal digit sum in the *other* base and a strict change in the tested weight. Residues control divisibility by 2,3,5,7. Use high weight minus low weight, independently of numerical order. Pairs are disjoint within each interval. Table entries give exact sum of cost differences over the pair count. The displayed decimal ratio is rounded to six places.

| Base | Lower | Upper | Upper per pair |
|---|---:|---:|---:|
| 2 | 228,634/1,187,766 | 8,483,119/46,797,807 | 0.181272 |
| 3 | 197,895/629,931 | 7,032,593/24,815,939 | 0.283390 |

For mean real defect in each cell the absolute change from this calculation is at most $3\log_3(1+210/n_{\min})<0.006$ below and $<0.00006$ above. Thus the ranking is robust without computing any floating-point defect. Normalizing instead by total digit distance gives upper ratios 0.078023 and 0.090655. Within each of the four orientation × coprime-to-210 groups per base the unnormalized upper cost contrasts are positive, and each ternary contrast exceeds its binary counterpart. The groups differ in digit distance and residual factor structure. This does not isolate a causal base effect.

[Valuation analysis](data/strata.json), post-test, compares $v_p=1$ and $v_p\ge2$ at fixed bit length and total prime multiplicity, weighting each overlapping stratum by its smaller group size. The four outputs are forced-unit rates then product-only rates in group order, truncated to parts per million using exact fractions. For p=3 in the dense test, 44 common strata include 155,756 and 88,887 observations with total common weight 80,471. Product-only rates are 940,287 and 949,335 ppm. For p=2 the 28 strata include 168,054 and 199,226 with total weight 103,856 and rates 875,359 and 823,134 ppm. Higher valuation need not move the association in the same direction. Distributions of the remaining factors still differ.

## Forced-increment prediction

Fit three majority tables on all 9,999,999 training keys. Predict false at ties. The target is bit 8. Inputs are constant, residue mod 210, then that residue crossed with three bins each for $2s_2-L_2-1$ and $s_3-L_3$ (lengths L, bins below −2, −2 to 2, above 2). The rule uses only n. No child prices, labels or defects are features. Bin choices were fixed in code before the wide scan after dense exploration. Confusion rows in the scans are TN, FP, FN, TP.

| Model | Training accuracy | Upper correct / 390,000,000 | Upper accuracy |
|---|---:|---:|---:|
| Constant | 84.0213% | 328,698,361 | 84.2816% |
| Residue | 87.8596% | 341,345,540 | 87.5245% |
| Residue and digits | 87.9475% | 341,476,254 | 87.5580% |

The residual accuracy gain is only 130,714 keys, about 0.034 percentage points. The last rule still misses 28,880,933 of 61,301,639 forced increments. Accuracy cannot certify a root. The registration covers one model contrast and two digit contrasts by base. The digit extension, four valuation comparisons, five power bases, six prime transforms, one square transform, graph subgroups and many correlated grid cells are descriptive or exploratory. No multiple-testing correction or sampling uncertainty is inferred from these exhaustive, strongly dependent finite enumerations.

## Joint lower bounds from finite trajectories

**Additional discovery after the held-out test.** Altman §2.4 reports no simultaneous witness of $K(n)\ge3$ and $\Delta(n)\ge3$ in the cited search through $3^{15}$. I therefore computed one extra joint histogram ([source](joint.cpp), [table](data/joint.txt)). Group each 3-free seed above one by the last **observed** drop index J (0 for none) and total saving S through the 400-million horizon. Each row gives J, S, count, least seed and the full normalized price prefix for that seed. Both J and S are lower bounds on their infinite analogues.

Among the 88,888,888 seeds with at least one transition, 9,876,542 have at least three. In this latter eligible set, 26 have $(J,S)=(3,3)$ and one has $(4,3)$. No other cells have both coordinates at least three. The first detected seed is 1,150,763 with normalized prices 46,44,44,43,43,43. At 1,377,359 the sequence is 46,44,44,44,43,43. Their decisive endpoints exceed the older horizon. This does not contradict the earlier search. It does not show global minimality for the infinite inequalities. A smaller seed could have an unobserved later drop. No additional target solver was used.

## Prime inputs and finite prefixes

**COMPUTATIONAL, additional exploration on 21 December 2026.** [E and the question about prime inputs](https://github.com/Polik9000/integer-complexity-lab/commit/986213cf5f26547a5b5e5577bf083acfd6c19208) precede this scan. The same 88,888,888 trajectories had already been used for the joint table. This is a new grouping of exposed data.

The [table](data/prime-prefix.csv) uses the **string** of successive savings, one digit per step including leading zeros. Each strictly positive drop contributes a row count for its prefix. A seed with several drops contributes to several prefixes. Each length j has its own denominator, the inputs $2\le n\le\lfloor400000000/3^j\rfloor$ with $3\nmid n$ in the given stratum. A sieve splits the sample into primes and composites. [The driver](prefixes.py) checks every least witness by trial division and direct price lookup, checks denominators across both strata and recovers the [joint histogram](data/joint.txt) from last observed drops.

| Stratum | At least one observable step | At least one observed drop | Distinct positive-ending prefixes | Prefixes seen with two more flat steps |
|---|---:|---:|---:|---:|
| Prime | 7,556,347 | 845,185 | 29 | 19 |
| Composite | 81,332,541 | 4,636,259 | 27 | 15 |

The union has 30 prefixes. Only 04 appears exclusively among composites, at 40,324,589 (one of 26,943,047 eligible composites and zero of 2,686,582 eligible primes). The third tripling is out of range. The three prefixes 0011, 012 and 2001 occur here only at primes, with 1, 2 and 1 hits respectively. For 201 the prime count is 4 out of 959,551, with just one still observable two steps later, at 1,150,763. None of these comparisons implies a distribution law.

For each pattern and stratum, hits counts observed prefixes and least is zero when absent. Of these hits, with_two counts those with two further steps observable, and flat_two those with both additional drops zero. The last_observed field counts those whose prefix terminates at the last detected positive drop, even if the table ends immediately there. No field certifies that a tail is forever constant. Multiple pattern lengths, overlapping seeds and the finite horizon prevent interpreting 29/30 as a success probability for the prime conjecture.
