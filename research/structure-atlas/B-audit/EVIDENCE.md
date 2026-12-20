# Atlas B2 · Certificate audit

[Verdict](REPORT.md) · [Per-key status](sparse-status.csv) · [Source locations](SOURCES.md)

## 1. What the archive establishes

A claims 672 exact costs among 739 nonleaf keys. The dense overlap accounts
for 324 and leaves 348 claims above 400 million. The remaining 67 rows carry
only intervals. B validated all 739 upper bounds. It independently admits
324 + 282 = **606** minima. An unresolved lower bound is not evidence that
the upper price can be improved.

[check_sparse.py](check_sparse.py) and [check_history.py](check_history.py)
checked the following against immutable files.

- All 71 SHA-256 input pins, split 32 on the baseline, 38 on PR #13 and
  one on PR #15. Regenerating A's 100-line history and 128 witnesses from
  these inputs gave byte equality. The source ledger separates catalogue
  reconciliation by A's own code from new B checks.
- The 61 literal witnesses, including repeated targets, were parsed by
  recursive descent with left associative sums and products, multiplication
  first. Each occurrence pays both operands. Every decimal target was
  reconstructed from its tag, including the two general primes and the
  Fermat-product masks. B also read the three historical $M_{61}$ and
  eleven PR #13 upper JSONs and checked their values and leaf counts.
  The historical price 150 is a valid, weaker upper bound alongside 127.
- For a recipe starting at $M_j$, the three transformations use
  $2M_j+1=M_{j+1}$, $M_j(1+2^j)=M_{2j}$, and
  $M_j(1+2^j+2^{2j})=M_{3j}$. B checked each expanded string's SHA-256,
  value and leaf count. For all 67 upper-only cases the lower integer
  $\ell$ satisfies $3^{\ell-1}<n^3\le3^\ell$ and $\ell<U$.
  None contributes an optimal root.
- A mask $m$ selects $F(m)=\prod_{i:\,\mathrm{bit}_i(m)=1}(2^{2^i}+1)$.
  Multiplying the six factors indexed 0 through 5 telescopes to $M_{64}$.
  The literal products cost $2m+\operatorname{popcount}(m)$. For
  $1\le m<63$ the two complementary masks cost $2\cdot63+6=132$
  together. The case $m=63$ uses one tree. All 63 constructions passed.
  Their optimality by this route is conditional on the $M_{64}$ lower bound.
  B's independent price coverage for masks is 1–59 and 64–69.
- The resulting node union, all prices, 714 observed roots, operand costs,
  locators, scope and text keys agree with the sparse CSV, the mixed database
  where present, and the complete DP where overlapping. In 224 of 324 wide
  overlaps the observed list is strictly smaller than the full list.
  For instance the sparse row for 10 records only $2\cdot5$.
  The full table also has $1+9$. The mixed DB correctly gives priority
  to the complete DP row. The additional upper check in
  [supplement.py](supplement.py) submitted 739 temporary canonical JSON
  expressions to the baseline `certificates/verify.py` and required success.

## 2. Positive and negative lower evidence

The 66 ledger entries on 58 targets have 1,274,378 records counting repeats.
All tag/target/price links, the 132 inventory entries, the two timing segments
and the 15-record checkpoint prefix were reconciled. The prefix SHA-256 is
`335471315dbad46313fda9ba19dbef44a7cf2acbcb83f7ed8994fe12c445f337`.
A checked inventory entry alone establishes neither the presence of the raw
proof file here nor the truth of its claim.

| Family | In A | Replayed in B | Extent |
|---|---:|---:|---|
| Committed v2 + strict | 4 | 4 | $M_{20},M_{24},M_{30},M_{40}$, original gzip from main |
| Legacy v2 + strict | 4 | 2 | $p=193707721$ and $q=761838257287$, generated via pinned PR #13 |
| Rank / Cover with earlier body pin | 14 | 9 | $p,q,M_{40}$ and $F(64),\ldots,F(69)$ |
| Rank / Cover without earlier rank body pin | 44 | 20 | $M_{20},\ldots,M_{39}$ |
| Total | 66 | **35** | **29 distinct targets**, 80,490 records including 76,023 lower claims |

For those 35 positive proofs B matched both the body hash and the complete
uncompressed hash including header, along with counts, target, assertion
and seed. All **35** corresponding negative streams also matched their
uncompressed hashes and failed verification. The modification raises
the target budget by one in the header, last claim **and external pin**.
B required an unexcluded split at the target. Failure on a mismatched pin
alone would not test the proposed mathematical improvement.

[check_lower_b.py](check_lower_b.py) invoked the baseline checkers for
the committed panel, PR #13's legacy checkers for the general primes and
its Cover checker for all selected ranked pairs. It also checked the actual
declarations independently. [cover_bounds.py](cover_bounds.py) then
rechecked all 29 ranked pairs using B's own validation of the candidate
cover. They contain 7,607 records. The same candidate generator is shared
with PR #13. Its output is untrusted.

**Induction invariant.** A verified declaration $(m,j)$ gives $C(m)>j$.
The initial lower bounds come from the single leaf, the inverse of $E$
from [the report](REPORT.md), and, only where indicated, a validated cover.
Use the maximum of these bounds and prior verified declarations. Lucas
order witnesses certify prime dependencies on smaller primes. Trial division
is used below 65,536. A strictly increasing prime factorization with
positive exponents and product $m$ generates every divisor. Require the
sum of child lower bounds to exceed $j$ on every proper product split
and for every $1\le x\le\min(\lfloor m/2\rfloor,\lfloor 2E(j)/m\rfloor)$.
Outside this range $x(m-x)>E(j)$ in the half-interval. This excludes every
tree with at most $j$ leaves. Only then insert the declaration. This
induction on accepted records also works for the unsorted legacy format.
Ranked statements additionally require increasing values. B pins the
footer, count and final assertion and rejects trailing data.

**Why the cover is a lower bound.** For budget $k$ use a set $S_k$
consisting of a hidden interval $[1,h_k]$ and a finite explicit row.
The seed is $\{1\}$. In the 144 rows of width at most 16,384, take
$h_k=0$ for short rows and one less than the minimum explicit value for
full rows. B sorts the proposed values, checks distinctness, positivity
and increasing interval coverage, and checks inclusion of *both* sums
and products from $S_i,S_{k-i}$ into $S_k$ for every split of $k$.
Hidden operands are handled using both orders of the two maxima. For
explicit pairs B uses binary searches for the first output above $h_k$
and tests membership of each such output. A tree with exactly $k$ leaves
must therefore land in $S_k$. Multiplication by unit leaves pads a
shorter expression if needed. The first possible membership, or 145 if
absent, is a lower bound. The 1,822,157 distinct explicit values need
not all be attainable. Extra values can weaken the certificate but cannot
make the bound too strong. A fixture explicitly tests this distinction.

## 3. Additional checks beyond the historical panel

Start with the overlapping wide prices and the 29 paired targets. Ten
targets already overlap. If a parent price is independently confirmed,
every displayed split at that price with verified child trees forces both
children to be optimal. Replacing a single occurrence by a cheaper tree
would contradict the parent. Descending substitution gives 76 further
prices. Thus the first stage supports 324 + 19 + 76 = 419 keys.

Of the other 253 candidate minima, 29 are $M_k$ with $41\le k\le69$.
B made **no large Mersenne search**. For the other 224 keys,
[supplement.py](supplement.py) tried to construct additional finite
lower proofs with a cap of 16,384 distinct expanded values per target.
No Mersenne dependency beyond the independent DP is expanded. The producer
uses the tight $E$ interval, may strengthen a smaller factor and may fail.
It cannot promote an entry by success alone.

The verifier starts afresh on the serialized, value-sorted declarations.
It pins the target from the sparse row, verifies every child bound using
only DP, the validated cover, independently admitted first-stage prices
and earlier declarations of that proof. It checks every factor via prime
order conditions and a product identity, enumerates all divisors, and
checks the wider summand interval above. Factor proposal and divisor
code are shared between the two B passes. The caches are cleared before
checking. No other new target's proof is a premise. The final declaration
must give $C(n)>U-1$, and the verifier must reject the corresponding
strengthened proof with budget $U$. The upper JSON supplies $C(n)\le U$.

There were **187** successful pairs with 202,207 positive declarations
in total, the largest containing 16,059. Seven need only the root.
All **187** raised versions failed. The generated JSONL has SHA-256
`e56d12fd6326b08ef195dde50a58c0dc115d8f45f82148b0f9bda4567cc414f3`.
The 37 other non-Mersenne cases remain outside the independent selection.
A failed attempt or a cap gives no disproof. Rebuild the file with
[run_b2.sh](run_b2.sh). These additional proofs are **B evidence** and
do not increase the count of historical streams replayed.

## 4. Expensive and historical cases

- **$M_{69}$.** A's second segment reaches this target at 534.431
  cumulative CPU seconds including segment setup. The PR #13 and A
  records agree on $n=590295810358705651711$, budget 143,
  174,549 records, 135,044 claims, body SHA-256
  `543d8aea0425cc4a88f8733256213493d2723a7f96490b567be274c20489935e`,
  and rejection at the unit sum on raising the budget. B checked actual
  144-leaf trees and the ledger and source links. It did **not** regenerate
  that lower stream or its negative. Similarly the 141-leaf upper bound
  at $M_{68}$ was checked. The base EXP-0008 entries alone are solver-only.
- **$M_{67}$.** The two prime factors were certified and their prices
  58 and 84 replayed, so every proper product costs 142. B evaluated the
  140-leaf tree with root $1+(M_{67}-1)$, checked
  $[124(n-124)]^3\le3^{140}<[125(n-125)]^3$ and reconciled 123 logged
  scores with minimum 141. This is a minimum of lower estimates. The
  non-unit exclusion needs the **140** budget. The main lower assertion
  at 139 alone does not exclude other optima. The log establishes what
  A reported. Without replay of the 173,209-record stream B does not
  independently certify `ALL`, mandatory `+1` or the predecessor corollary.
- **$M_{61}$.** B reconciled the EXP-0003 gzip identifier, EXP-0004
  body hash and 3,068,111 records against the later catalogue, and the
  PR #13 rank protocol with 78,652 records. Earlier gzip, raw file and
  body hashes concern different bytes. No exact search, regenerated lower
  stream or Lean build for this target was performed.
- **EXP-0005 through EXP-0007.** All 39 historical corpus inputs were
  exercised. 35 rejections, four acceptances and the same four accepted
  with fixed parameters in both checkers. Three concern $C(2097151)>43$,
  one $C(3^{20})>1$. The last is deliberately weak. The 2,001 seed
  bytes match DP. The 522 regenerated Lean input files matched the Git
  blob IDs of the base tree and the aggregate SHA-256 in A. No theorem
  was rebuilt. The earlier kernel checks, `native_decide` and formal soundness
  results stay at their documented scope.

Under baseline [CLAUDE.md §4](https://github.com/Polik9000/integer-complexity-lab/blob/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8/CLAUDE.md),
solver agreement alone cannot establish a pruned exact result. The paired
upper witness, fixed lower assertion and negative control in A's design
meet the stated evidence pattern. The paired subset above was exercised
directly. The remaining protocols support A's own provenance label only
within that release. A lower checker and a correct finite run carry
`COMPUTATIONALLY VERIFIED` at most in this audit. Symbols in the database
do not create exact rows. No general theorem about stability, prime
increments, powers of two or masks follows from the sample.
