# Atlas B · Independent reference before comparison

**B1 only, 20 December 2026.** The two calculations agree on the entire
interval **1–20,000**, including **71,467** unordered tight roots.
The claims below concern this reference. There is no verdict on an external atlas.

- Branch `research/structure-atlas-b-audit`, verified [main baseline](https://github.com/Polik9000/integer-complexity-lab/commit/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8) `3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8`.
- [Protocol](PROTOCOL.md) frozen at `e5e281388b3cbda5381da3c7d10c535b5a9c2359` before the numerical runs.
  No A base was supplied. Check ancestry and any divergence at the start of B2.
- I did not access the A or C branches, PRs, reports, implementations or data.
  Some aggregate A figures were already visible in an automatic history excerpt.
  This limits the blinding. No such figure served as a target, oracle, test
  fixture, threshold or source of code. The only project inputs were the
  brief and baseline documentation. No production solver was imported.
- [Replay and resource accounting](README.md) · [machine-readable results](expected.json)
  · [source ledger and comparison limits](SOURCES.md).

## 1. What is counted

**PROVEN · direct derivation.** Work with finite ordered full binary trees.
A leaf has value and cost 1. Each internal node evaluates either the sum or
the product of its children and pays the sum of their costs. In particular,
a repeated subtree is paid for twice. The sum of $n$ leaves attains $n$,
so the minimum cost $C(n)$ exists. An optimal subtree must be optimal for
its value, since replacement by a cheaper one preserves the value of every
ancestor. Multiplication by a subtree of value 1 always wastes at least
one leaf and can be removed.

Thus $C(1)=1$ and, for $n\ge2$,

$$
C(n)=\min\left\{
\min_{1\le a\le\lfloor n/2\rfloor} \big(C(a)+C(n-a)\big),
\quad
\min_{\substack{2\le a\le\lfloor\sqrt n\rfloor\\ a\mid n}}
 \big(C(a)+C(n/a)\big)
\right\},
$$

with an empty minimum interpreted as $+\infty$. Each possible last operation
of an optimum occurs in this list after a possible swap. Conversely every
candidate is realized by joining two optimal witnesses. Both inputs are
smaller than $n$. This proves the recurrence by strong induction.

Let $R(n)$ be **all** minimizing triples $(o,a,b)$ from these lists, with
$a\le b$, keeping the operator. Each occurs in some optimal tree by the
same argument. $R(1)=\varnothing$. Write $A(n),M(n)$ for its additive and
multiplicative parts. For $n>1$ the categories are additive only, multiplicative
only and both, according to which parts are nonempty. The leaf is separate.
No additive root means solid, including 1. No product root means
multiplicatively irreducible. These labels concern the last operation only.

For $n\ge2$, **possible** $+1$ means $C(n)=1+C(n-1)$. **Mandatory** $+1$
means $R(n)=\{(+,1,n-1)\}$. Both flags are false at the leaf by convention.
In particular, $n=2$ has one unordered split, even though both operands are 1.

### Root sets, tree counts and depth

**PROVEN.** Let $T(1)=1$. For $n>1$ the number of ordered optimal trees is

$$
T(n)=\sum_{(o,a,b)\in R(n)}(2-\mathbf1_{a=b})T(a)T(b).
$$

For unequal values both orientations are disjoint. With equal operands
the Cartesian square already distinguishes different orders of unequal
subtrees, so doubling it would overcount. Every ordered tree has a unique
ordered root and pair of ordered children. Parenthesizations are distinct.
For instance 8 has one tight root $2\cdot4$, yet it admits different
optimal trees even if the orientation of that root is fixed.

For comparison with A210659, merge adjacent equal operators and minimize
height over all optimal trees. Define $h_p(n)$ as the minimum number of
additional internal levels below a parent of type $p\in\{+,*,\bot\}$.
All leaf heights are zero. For $n>1$,

$$
h_p(n)=\min_{(o,a,b)\in R(n)}
\big(\mathbf1_{p\ne o}+\max(h_o(a),h_o(b))\big).
$$

Equal operators merge and unlike ones add a level. The two child choices are
independent and the maximum is monotone, so both minima can be attained
simultaneously. The external answer is $h_\bot(n)$. Refining any merged node
to binary nodes with the same operator preserves cost, so this covers the
multiway convention as well. At 4 the depth is 1 although a product optimum
has depth 2.

## 2. Three checks with different dependencies

1. **Value order.** [reference.py](reference.py) takes the two minima directly.
   A strict improvement clears the previous roots. An equality appends a root.
   Integer division, exact remainders and integer square roots include the
   endpoints. No sum is skipped. The total number of sum comparisons is
   $\sum_{n=2}^N\lfloor n/2\rfloor=\lfloor N^2/4\rfloor$. There are
   $\sum_{a=2}^{\lfloor\sqrt N\rfloor}(\lfloor N/a\rfloor-a+1)$ actual
   factor pairs, besides unsuccessful trial divisions. The number of
   arithmetic comparisons is quadratic. Counts use Python integers.
2. **Leaf order.** [by_leaves.py](by_leaves.py) starts at one leaf of value 1.
   For budget $k$ it combines every pair of values $x,y$ in layers $i,k-i$
   for all $1\le i<k$, adding the product of their multiplicities to both
   $x+y$ and $xy$. There is no bound on value inside a layer, and even unit
   factors and nonminimal children are allowed. Each ordered tree determines
   exactly one choice of $i$, root operator and two ordered subtrees.
   Induction gives every multiplicity. As a checksum the layer total is
   $2^{k-1}\binom{2k-2}{k-1}/k$ by the binary-tree Catalan count.
   A value's **first** layer gives its minimum, its ordered count and,
   after normalizing root operands, its entire root set. Only root records
   from later layers for that value can be discarded. All multiplicities
   remain available as children. A missing value at budget 33 would fail
   the comparison inside the target interval.
3. **Serialized rows.** [check_rows.py](check_rows.py) imports neither solver.
   It pins the endpoint, starts at 1 and certifies each row from previously
   checked rows. Given a proposed cost $k$, it finds *all* splits of price
   at most $k$ using the proved filter below. It rejects a cheaper split or
   a nonleaf without an attaining split. Only then can it accept the
   root list, category, flags, counts and deterministic expression, all
   recomputed from earlier rows. This induction works even if a proposed
   cost is wrong. It requires a dense stream. A digest alone would only
   identify bytes.

[replay.py](replay.py) compares costs, sets of triples and tree counts for
each $n$ between the first two methods. It generates an explicit tree
for **each** tight root by fixing the top split and using canonical children.
Canonical choice orders sums before products, then the smaller operand
in increasing order. A strict stack parser independently computes value
and leaf count. Alternative tie choices can be equally valid. The third
check requires this particular serialization only for B's own output.

## 3. How a correct minimum can hide missing roots

### The price bound

**PROVEN · elementary proof.** For any tree with $k$ leaves and value $x$,
$x^3\le3^k$. For a leaf the inequality is strict. Multiplication follows
by multiplying child inequalities. For addition of $u\le v$ with $u\ge2$,
$u+v\le uv$. Equality in this step would require $u=v=2$, for which the
child inequalities are strict. If $u=1$ and $v\ge3$, then
$(1+1/v)^3\le64/27<3$, and the unit costs at least one leaf. The remaining
sums 2 and 3 need at least 2 and 3 leaves, respectively. Their cubes are
8 and 27. Equality can therefore arise only for a three-leaf 3 and
products of equality cases. Conversely products of threes attain equality.

Hence any sum of price at most $k$ satisfies

$$
[a(n-a)]^3\le3^{C(a)+C(n-a)}\le3^k.
$$

On $1\le a\le\lfloor n/2\rfloor$ the product increases since the forward
difference is $n-2a-1>0$ whenever the next index still lies in the interval.
Breaking on the first failure is safe. For all ties use $k=C(n)$.
To search **only for a strict improvement** to an incumbent $v$, integer
costs allow $k=v-1$. The filter is necessary. It is insufficient by itself,
since $1+5$ passes at $k=C(6)=5$ but costs 6.

**Further deduction.** Equality at the upper threshold actually cannot
hold for a tight sum. Both children would be equality cases, $3^i,3^j$
with $1\le i\le j$. For $i=j$, twice $3^i$ costs at most $3i+2<6i$.
For $i<j$, factoring out $3^i$ gives cost at most $3j+1<3i+3j$.
Either contradicts tightness. This strict inequality on the *cube* does
not license decreasing the exponent by 1. The checker uses the simpler
inclusive test.

**REFUTED claim.** “The exponent $C(n)-1$ preserves every tight sum.” At 4 the
cost is 4 by the cube bound and four leaves. The tight $2+2$ gives
$27<64<81$. Likewise at 5 the tight $2+3$ has cube 216, above 81.
The smaller threshold always retains a tight $+1$ by the bound on $n-1$,
which makes checking only increment possibilities a weak test.

### A second failure mode

**PROVEN.** Among the cheapest additive splits pick the least smaller
summand $a$. If $a=u+v$ tightly, then $u+(v+b)$ costs at most the same
by subadditivity, so it is another cheapest split with a smaller first
summand. This contradiction proves that the least summand is solid.
For a globally tight sum the regrouped sum is also globally tight.
This proves the value optimization behind [AV](SOURCES.md#search-and-construction)
and explains why it cannot enumerate all ties. At 5 the split $2+3$
disappears if the smaller operand must be solid. The same issue arises
when keeping only prime factors, since $4\cdot4$ is tight at 16.

**PROVEN.** For $n\ge4$, mandatory $+1$ implies $n-1$ is solid. Otherwise
regroup a tight $n-1=a+b$ with $a\le b$ into $(1+a)+b$. Both operands are
at least 2 and the cost cannot increase. At 10 the converse fails even
when $+1$ is possible. A tight factorization likewise allows regrouping
of a tight factor. For example $2\cdot(2\cdot3)$ and $(2\cdot2)\cdot3$
require both product roots of 12. Such consistency checks do not certify
completeness by themselves.

### Witnesses and missing evidence

**PROVEN.** An expression with value $n$ and $k$ leaves establishes only
$C(n)\le k$. Given exact $C(n)$, matching the cost certifies that tree.
A witnessed root certifies a possibility. A witnessed root different from
$+1$ refutes its necessity. No negative existence claim follows solely from
a missing row. For example exact costs at $1,9,10$ certify $1+9$ and leave
the price test for $2\cdot5$ incomplete until its operands are known.
Even knowing both operand costs is insufficient without the parent's
minimum or a separate lower bound.

In the code, `tight` returns `None` when a required exact cost is absent.
`check_observation` compares a claimed subset or a claimed complete set
with the full oracle. For a subset its returned flags describe **only**
the witnesses supplied. Unknown counts and unsupported conclusions stay
null. Independent information such as exact consecutive costs can of course
resolve additional flags. A row outside the reference range raises an error.
Neither coverage nor exactness is inferred from a stored expression.

## 4. Finite results

**COMPUTATIONALLY VERIFIED** by the [fixed run](expected.json). Both columns
are inclusive. The smaller interval is contained in the larger one.

| Quantity | 1–10,000 | 1–20,000 |
|---|---:|---:|
| Unordered sum candidates | 25,000,000 | 100,000,000 |
| Nontrivial factor pairs | 36,884 | 80,659 |
| Leaf / additive only / multiplicative only / both | 1 / 2,055 / 6,329 / 1,615 | 1 / 4,001 / 12,644 / 3,354 |
| Tight sums | 4,129 | 8,269 |
| Tight products | 29,910 | 63,198 |
| All tight roots | 34,039 | 71,467 |
| Explicit trees evaluated, including leaf | 34,040 | 71,468 |
| Ordered optimal trees counted via multiplicities | 3,648,878,810,602 | 45,281,831,446,506 |
| Possible / mandatory increment | 3,670 / 1,775 | 7,355 / 3,451 |
| Primes / possible increment / mandatory increment | 1,229 / 1,229 / 987 | 2,262 / 2,262 / 1,809 |
| Roots lost by using the lower exponent | 19 | 22 |
| Roots lost by requiring a solid smaller summand | 459 | 914 |
| Maximum root count and attaining value | 31 at 7,560 | 39 at 15,120 |
| Maximum cost | 30 | 33 |

All 20,000 rows matched on the three quantities compared across the two
calculations. There were 52,599 distinct values across the first 33 budgets,
the largest 177,147. The additional values are a **sparse** set beyond
the target interval. No dense claim extends to that maximum.

**OBSERVATION.** Within 1–20,000 every number with an additive optimum
admits $+1$. The largest smaller summand in a tight sum is 3. Neither
fact justifies restricting a general solver. The prime rule already has
a published counterexample in [I1](SOURCES.md#published-ranges-and-counterexamples).

### Small reproducible adversarial cases

| $n$ | $C(n)$ | Complete unordered roots | What a weaker check misses |
|---:|---:|---|---|
| 1 | 1 | none | A leaf still has one tree |
| 2 | 2 | $1+1$ | Equal operands give one split |
| 4 | 4 | $1+3,\ 2+2,\ 2\cdot2$ | Same operands can support different operations |
| 5 | 5 | $1+4,\ 2+3$ | A prime with optional increment |
| 6 | 5 | $2\cdot3$ | A valid six-leaf sum is suboptimal |
| 8 | 6 | $2\cdot4$ | One root, twelve ordered trees |
| 9 | 6 | $3\cdot3$ | Two copies of the child are paid for |
| 10 | 7 | $1+9,\ 2\cdot5$ | One optimum hides a different operation |
| 12 | 7 | $2\cdot6,\ 3\cdot4$ | A single product can miss another product |
| 46 | 12 | $1+45$ | Compositeness alone gives no tight product |
| 4,838 | 27 | $2\cdot2419,\ 41\cdot118,\ 59\cdot82$ | Full prime expansion costs 28 |

At 10, $10^3>3^6$ rules out six leaves. The trees below attain seven. The other
sums cost 8, 9, 9 and 10 in order of increasing smaller operand. The only
nontrivial product ties the first sum. The two explicit trees

```text
(1+((1+(1+1))*(1+(1+1))))
((1+1)*(1+(1+(1+(1+1)))))
```

evaluate to 10 with seven leaves each. Their root classes contribute
$2T(1)T(9)=8$ and $2T(2)T(5)=32$ ordered trees.

The negative tests include erasing a product while fixing all dependent
fields, a cost with a valid but beaten witness, corrupt prices, swapped or
duplicate operands, bad unit factors, sparse costs, malformed syntax,
truncated streams, duplicate JSON keys and an integer substituted for a
Boolean. The last two kinds of tests concern the B1 format alone.

**Stop.** Keep this snapshot immutable. Await the user-supplied A head SHA
before any comparison, integration recommendation or audit PR.
