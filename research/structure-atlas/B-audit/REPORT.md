# Atlas B2 · Independent audit of EXP-0010

**Verdict — ACCEPT MINOR CORRECTIONS** for the frozen Atlas A release, with
the evidence limits in [AUDITED-RANGES.md](AUDITED-RANGES.md).
20 December 2026 · [Reproduction](REPLAY.md) · [Sources](SOURCES.md) ·
[Corrections and failing examples](CORRECTIONS.md)

**All 400,000,000 costs and all four flags agree byte for byte.** Every
one of the 4,275,220 stored dense roots is valid and the lists through
one million are complete. No verified integer optimum disagreed.
The sparse conclusion is narrower. B independently supports **606 of
672** claimed exact prices, including **282** beyond the wide DP. The
other **66** retain protocol-level support in this audit. **67** further
entries explicitly supply only bounds. Use the [per-key index](sparse-status.csv).

The changes requested concern run metadata, the limits of local validation,
and how to select data. The two last-place differences in rounded real
defects are within A's stated precision. There is no reason to replace the
published cost or flag bytes. Rerunning the most expensive Mersenne searches,
claiming new formal results and changing central statuses are outside this review.

## 1. Identity and independence

| Item | Immutable revision |
|---|---|
| Common baseline | [3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8](https://github.com/Polik9000/integer-complexity-lab/commit/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8) |
| B1 frozen before handoff | [668ec4a171a84759e2afca6ad3adf82d15a5cb82](https://github.com/Polik9000/integer-complexity-lab/commit/668ec4a171a84759e2afca6ad3adf82d15a5cb82) |
| [PR #21](https://github.com/Polik9000/integer-complexity-lab/pull/21) supplied for B2 | [70d0c6226ec4da40e581334ff473f6e300f90d73](https://github.com/Polik9000/integer-complexity-lab/tree/70d0c6226ec4da40e581334ff473f6e300f90d73/research/structure-atlas/A-data) |

The GitHub comparison returned this common ancestor, six commits on A
and four on B1. Work remained on `research/structure-atlas-b-audit`.
B1's [pre-comparison disclosure](PROTOCOL.md) matters. An automatic history
excerpt had exposed some aggregate numbers. No Atlas A files, report, PR
or code were consulted in B1. Those aggregates were never a reference input.
Only [B1](BLIND.md) is the blind calculation. All wider tests are post-handoff.

The [B2 solver](wide_ref.cpp) takes only an endpoint and output directory.
Neither an A cost, any root list, a published exception nor a lower-certificate
claim is a solver input. Its arrays were compared first to A's frozen digests
and subsequently to regenerated files. Executing A's own tools is separately
identified below. The historical certificate panel uses shared *producers*,
with independent checks of their outputs. No branch of Atlas C was needed.

## 2. Mathematics of the dense checks

For $n>1$ an optimal tree has no product by 1. Both children are smaller
than the parent and must be optimal by substitution. Conversely any pair
of optimal children combines into a tree at their summed cost. Thus
$C(1)=1$ and

$$
 C(n)=\min\left\{
 \min_{1\le a\le n/2}\big(C(a)+C(n-a)\big),
 \min_{\substack{ab=n\\2\le a\le b}}\big(C(a)+C(b)\big)
 \right\},
$$

where an empty inner minimum is infinite. We count each unordered
operation/value triple once. Equal operands require two paid copies.
Different parenthesizations of descendants can share the same root.

### A's two additive thresholds

If a sum costs at most $k$, Selfridge on the children gives
$[a(n-a)]^3\le3^k$. This is necessary. For example $1+5$ passes the
product test at $n=6$, $k=5$ but costs 6. The actual child prices decide
tightness. The change in $a(n-a)$ at the next integer is $n-2a-1>0$
while the next point is still in the half-interval.

- A's C cost generator already has a feasible price from the predecessor
  and possibly products. It may stop at the first failure with exponent
  `best-1` because only strict improvement matters. A decreasing best
  preserves that stopping rule. The forward product loop pushes $ab$
  at iteration $b$ with $2\le a\le b$, once, before the target.
- For all ties, `splits` uses exponent $C(n)$ inclusively. The smaller
  exponent loses $2+9$ at 11 since $3^7<18^3\le3^8$. At 10,
  $9^3=3^6$, so $1+9$ survives even the wrong strict threshold. The
  other tight root is $2\cdot5$. Both tests matter.
- A's smallest-prime sieve and prime-power choices enumerate all divisors.
  Restricting to $1<a$ and $a^2\le n$ retains squares once. The second
  Python sweep and `compact.c` instead walk multiples. Since $n-a\ge n/2$,
  an upper cutoff $2\lfloor\sqrt[3]{3^k}\rfloor/n$ covers all admissible
  smaller operands. The Python cubed condition is at least as permissive.
  Rejecting every cheaper split and requiring one equality at every nonleaf
  validates the cost array by strong induction from the seed. This also
  explains why an unverified array passed only to `wide.single` is risky.

### B's independent bound and product computation

Let $E(k)$ be the largest product of positive integer parts of $k$.
An optimizer at $k>1$ has no unit part, since it can be joined to another
part. A part $m\ge5$ improves on splitting into $3,m-3$. A 4 can be
split into two 2s and three 2s improve to two 3s. The residue modulo
3 then fixes the number of 2s in this normalized optimizer.
Consequently $(E(1),\ldots,E(4))=(1,2,3,4)$ and $E(k)=3E(k-3)$ for $k\ge5$.

Every tree with $k$ leaves has value at most $E(k)$. A product joins
the two partitions. For a sum whose child values are both at least 2,
their sum is at most their product. If a child is 1, use
$E(t+1)\ge E(t)+1$, obtained by increasing any part in a maximizing
partition. These arguments give the bound by induction. A product of
sums realizes the extremum. In particular a sum at cost at most $k$
requires $a(n-a)\le E(k)$ by joining the children with multiplication.
This integer test can be stricter than the real-valued bound.

[wide_ref.cpp](wide_ref.cpp) processes destination blocks $[L,H]$ with
$H\le2L-1$ and at most 65,536 keys. Every nontrivial product child is
at most $\lfloor H/2\rfloor<L$. For each $2\le x\le\sqrt H$ visit exactly
$\max(x,\lceil L/x\rceil)\le y\le\lfloor H/x\rfloor$. Retain the minimum
product cost and its multiplicity per destination. Process sums in ascending
target order within the block. The feasible seed counts $1+(n-1)$ once if
competitive. Scan $2\le x\le n/2$ through the inclusive $E$ cutoff.
A strict improvement resets the sum count and a tie increments it.
Product multiplicity survives exactly when its price is the final price.
The earlier recurrence proves both prices and multiplicities by induction.
The four bits follow from the two counts, the unit price and uniqueness.

### Limits and execution order

- In A, $3^{80}<2^{128}$ while the nominal bisection endpoint $2^{43}$
  cannot safely be cubed. It is never tested. The first midpoint is
  $2^{42}$ and the largest possible second is $3\cdot2^{41}$. Its cube
  is $27\cdot2^{123}$, strictly between $3^{80}$ and $2^{128}$.
  It is rejected, so all tested cubes fit. The unused final unsigned
  multiplication by 3 can wrap after the last stored limit. The second
  checker avoids the cube by division. The byte sentinel 255 is safe
  in completed runs. The guarded producer has a maximum finalized price
  of at most 81, so a candidate sum is at most 162. The observed maximum
  was 65. The compact verifier insists on at most 80.
- In B, 32-bit unsigned indices cover $2L$, block offsets, $x^2$ through
  the first failing $x=20001$, and one extra stride. Products for the
  sum cutoff use 64 bits. $E(80)=2\cdot3^{26}$ fits. Powers of 3 and
  the defect cube use 128 bits. The maximum possible product multiplicity
  is below 20,001. B checks both counts before packing unsigned 16-bit
  values through $10^6$. Wide totals are 64-bit, even the crude bound
  $N(N/2+\sqrt N)$ fits. The maximum dense total was 111 at e.g. 786,240.
- No unsynchronized parallel updates occur. A's push and B's sum sweep
  depend on earlier completed rows. A parallel push would need ordering
  and a reduction over all tied pairs. Separate runs used distinct paths
  and were pinned to one logical CPU. No claim concerns an untested
  multi-worker version, the producer's nominal four-billion ceiling or
  arbitrary machine widths.

## 3. What was checked in the tables

[check_database.py](check_database.py) compared all five SQL builds to the
versioned schema, including the two views, integrity and foreign-key checks,
all source and evidence pins, unique canonical decimal keys, endpoints and
all row counts. Dense structure was checked by inclusion plus cardinality.
Every split recomputed its value and both child prices, required $a\le b<n$,
correct operator and tight cost, and was distinct. Counts by operator had to
equal B's independent multiplicities at **that key**. Equality of finite sets
follows. Direct comparison with the frozen B1 sets independently checked the
first 20,000. The 1m breakdown is 411,198 sums and 3,864,022 products.

A prefers products, B1 sums, then both minimize the smaller integer.
All representative edges were checked. Since values strictly descend, the
whole DAG realizes the claimed prices by induction. Literal evaluation of
both choices on 20,000 keys gave 15,070 differing strings and zero value or
cost differences. A fully stored root family describes the possible next
choices. It gives no direct count of syntactic trees.

For every dense number and every mixed row B also checked arithmetic,
digit data, nullability and all five neighbour links. Factorizations require
a strictly increasing prime list and exact product. Above the small sieve,
the proposer of factors of $p-1$ is untrusted. For each prime $q\mid p-1$
we require a possibly different base $a$ with $a^{p-1}=1\bmod p$ and
$\gcd(a^{(p-1)/q}-1,p)=1$. Modulo every prime divisor $r$ of $p$, its
order then carries the full $q$-part of $p-1$. Hence $p-1\mid r-1$ and
$r=p$. Factors of $p-1$ are certified recursively. This also checks the
Cole factors. Unknown large factorizations stay NULL. All 93 mixed keys
above signed 64-bit retain their exact decimal value.

For rigorous rounding, reduce logs to $\log(x/y)$ with $1\le x/y\le2$
by extracting powers of 2. Put $z=(x-y)/(x+y)\le1/3$. Integrating the
geometric series for $2/(1-z^2)$ gives the first 22 terms
$2\sum_{j=0}^{21} z^{2j+1}/(2j+1)$ and a positive remainder bounded by
$2z^{45}/(45(1-z^2))$. Scaling by $10^{22}$ and rounding each term down
costs less than 22 units, with less than one further unit for the tail.
Combine the integer intervals for prime logarithms. For $\log n/\log 3$
use opposite endpoints in numerator and denominator. Every exact-price
interval gave a unique nearest nine-place answer. See [the two exceptions
to exact rounding](CORRECTIONS.md). All displays match A's documented
binary64 procedure.

[check_wide.py](check_wide.py) checked all wide prefix hashes and all
reported aggregate checkpoints. Full recomputation preceded any sample.
Independent trial division and a deliberately loose sum bound
$2\cdot3^{\lceil k/3\rceil}/n$ then checked **636** real point queries
including canonical texts and factors. The deterministic selection includes
the 420 small-defect cases, endpoints, squares, highly composite inputs,
published cases and extremes and distinct flags in 32 disjoint windows.
Of the 389 queries beyond the million, 47 were primes, 158 had defect at
least 5 and the maximum root count was 179. There were 5,768 roots in this
part of the sample. No inference about their frequency is made.

A separate full sieve found exactly one failure of the prime increment
rule among 21,336,326 primes. Prime 353,942,783 has rank 19,003,808, price
63, predecessor price 63 and sole root $6+353942777$ at costs $5+58$.
Its predecessor has eight roots. This reproduces a known counterexample
([I1 §5.2](SOURCES.md)). Neither the example nor the classification of 420
defects below 1 is claimed as new. The 280 smooth controls and the finite
$2^j+1$ test for $1\le j\le28$ also passed.

## 4. Historical and sparse evidence

[The evidence audit](EVIDENCE.md) gives the individual replay scopes,
large-case limits, proof of the cover test and the additional B
certificates. The decisive distinction for C is between a realized upper
tree and a supported lower bound. On a certified parent, all subtrees are
optimal by substitution. On an upper-only parent this argument is unavailable.
A partial list by itself cannot establish that an operation is impossible.

A's README explicitly identifies the $M_{128}$ example as bounds only
and separates archive consistency from lower verification. The CSV and
SQLite records agree on all 67 such rows. An opening description of the
atlas as returning a price for a query should be read subject to those
qualifications. No promotion of an upper bound to an exact price was
found in the released data. Filter on the price fields and root scope
even for rows labelled computationally verified.

**Disposition.** Accept the fixed data with the restrictions in the
[decision matrix](AUDITED-RANGES.md). The first priority before phase C is
to verify immutable snapshots and apply the price and root-scope gates.
Tighten local checks as described in [CORRECTIONS.md](CORRECTIONS.md).
No historical or central status changes are proposed in this branch.
