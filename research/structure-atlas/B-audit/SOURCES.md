# Atlas B · Source ledger before comparison

Checked 20 December 2026. All section and theorem numbers below refer to
the linked version. $C$ denotes leaf cost in the $1,+,\times$ basis.
Exponents of integers are nonnegative unless specified otherwise.

- **LITERATURE** marks a statement located in a paper, including a reported
  computation. Reading it does not reproduce its proof or calculations.
- **COMPUTATIONALLY VERIFIED** is reserved for the explicit B1 checks
  in [replay.py](replay.py), [expected.json](expected.json) and the tests.
- **UNVERIFIED** marks missing material, live availability or claims beyond
  the evidence checked here. A definition or conjecture in a database
  remains a definition or conjecture.
- **PROVEN** below refers to deductions explained here or in [BLIND.md](BLIND.md).
  The review makes no priority claim for the recurrence, pruning bounds,
  root classification, counts or counterexamples.

## Published ranges and counterexamples

**I1 · LITERATURE.** J. Iraids, K. Balodis, J. Čerņenoks, M. Opmanis,
R. Opmanis and K. Podnieks, [Integer complexity, experimental and analytical
results](https://arxiv.org/pdf/1203.6462v1), 2012.

| Location | Statement and scope |
|---|---|
| Theorems 1–2 | For $n>1$, $3\log_3 n\le C(n)\le3\log_2 n$. Lower equality exactly at $3^j$, $j\ge1$. This says nothing about uniqueness of binary parentheses. |
| §2.2, Definitions 3–4, Theorem 5 | Rank minimizes height after merging equal neighboring operators among shortest trees. Rank 2 implies $n=2^a3^b5^c$ with $c<6$. The converse for such $n>5$ is Hypothesis 5. |
| §3.1, Corollary 2 attributed to Balodis | $C(2^m-1)\le2m+\lfloor\log_2m\rfloor+s_2(m)-3$ for $m>1$, with $s_2$ binary weight of the **exponent**. This is an upper bound. Table 3 gives measurements through exponent 39. |
| §4, closing paragraphs | The authors report $C$ and rank through $1.5\cdot10^9$, then $C$ through $10^{12}$. No all-root dataset follows from either range. |
| §5.2 | The smallest reported prime exception, credited to M. Fuller, is $p=353942783$, with $C(p)=63$ and $1+C(p-1)=64$. At $2q=10278600694$ with $q=5139300347$ prime, they report $C(2q)=72$ while $2+C(q)=1+C(2q-1)=73$. |
| §5.3, Hypothesis 13 | For positive exponents $i$ other than 3 and 9 the proposed $C(2^i+1)=2i+1$ is experimental in this source. |

**COMPUTATIONALLY VERIFIED · restricted reproduction of §5.2.**
`published_witnesses` checks both prime parameters by trial division and
evaluates both printed constructions after expansion to literal trees.
The first has the shape $6+(1+4\cdot9)(2+3^4(1+2\cdot3^{10}))$.
The second is $6+(1+2\cdot9(1+16))(1+3^{14}(1+6))$.
The resulting **upper** bounds are 63 and 72. B1 does not recompute the
lower bounds, predecessor costs or the claimed minimality of the exceptions.
The false universal prime rule is already documented by the primary paper.
The statement that a certain summand is *needed* to attain the optimum
must also be separated from a statement about *every* tying split.

**Range assessment.** Among the primary reports checked here, $10^{12}$
is the largest contiguous range identified for unrestricted $C$. He,
Appendix A, describes the same benchmark. The search covered the OEIS
cross-references, the Latvian project, algorithm papers, arXiv literature
search and later references through Konyagin–Oganesyan. This is a bounded
literature finding, with no certification of a world record or a downloadable
current copy.

- The [Latvian project wiki](https://expmath.lumii.lv/wiki/index.php/Integer_Complexity),
  introduction, numerical data and discussion of best expressions,
  advertises interactive results and the two exceptions. Its Programs
  section also mentions a subtraction variant. Indexed text was available.
  Direct retrieval of the [calculator](https://expmath.lumii.lv/wiki/index.php/Special:Complexity)
  did not yield a verified live query. The [project chronology](https://podnieks.id.lv/stud/expmath/em.htm),
  5 November 2010 and 29 March 2011, describes a 1 TB cost file with
  one byte per integer, a cost/rank table through 100,000 and lookup
  of one shortest expression. These are historical descriptions.
  **UNVERIFIED** for present endpoints, file version, license and live
  behavior. No Latvian bulk file or calculator output was used.
- [A005245](https://oeis.org/A005245) links a calculator for $n<10^{12}$.
  The inclusive bound above is the paper's computational claim, independent
  of the interface. A conjecture from the wiki is never used as a filter.
- **LITERATURE.** J. Arias de Reyna, [Arithmetical self-similar compact
  sets](https://math.colgate.edu/~integers/y21/y21.pdf), *Integers* 24
  (2024), A21, §4.2, pp. 13–14 and Remark 2, distinguishes the restricted
  basis allowing only increment and multiplication. For
  $N=73(3^{21}+1)+6=763605783898$ the paper reports $C(N)=82$ against 83
  for increment and the nontrivial product. Remark 2 reports
  $C(3^kN)=82+3k$ for $0\le k\le54$ via personal communication.
  This finite test does not prove stability. The list on p. 13 skips 8
  between 6 and 9. Use the definition and A195101, which include 8.
  The journal version is used for the numerical statements.

## Extracted data and file identity

The [OEIS Foundation Git export](https://github.com/oeis/oeisdata/tree/44796b6a021f8a455bdb1e726f06fd8086ba366f)
was read at `44796b6a021f8a455bdb1e726f06fd8086ba366f`.
The [export README](https://github.com/oeis/oeisdata/blob/44796b6a021f8a455bdb1e726f06fd8086ba366f/README.md)
specifies CC BY-SA 4.0, internal-format sequence entries and Git LFS
for supporting files. The following comparisons use external terms
read from `%S`, `%T` and `%U`, with the offset checked against `%O`.
The sequence definitions come from `%N` and the indicated fields.
The Git export pins these live links. Authors and extensions are in
`%A` and `%E`. No mirror of the OEIS entries is distributed here.

**COMPUTATIONALLY VERIFIED.** Every term in the right column agreed
in a direct numerical comparison before the offline replay.

| Sequence, entry revision | Quantity compared | Directly read and compared |
|---|---|---:|
| [A005245](https://oeis.org/A005245/list) #240 | $C(n)$ | $n=1,\ldots,79$ |
| [A195101](https://oeis.org/A195101) #32 | Increasing list of solid integers, no tight sum. Includes the vacuous case 1. | terms 1–64 through value 111 |
| [A210659](https://oeis.org/A210659) #31, comments and example | Minimum merged depth among minimum-cost trees | $n=1,\ldots,87$ |
| [A213923](https://oeis.org/A213923) #36, formula | Minimum postfix token length $2C(n)-1$ | $n=1,\ldots,78$ |
| [A005520](https://oeis.org/A005520) #116 | Smallest number of cost $k$ | $k=1,\ldots,33$ |
| [A005421](https://oeis.org/A005421) #45 | Number of distinct values with cost $k$ | $k=1,\ldots,33$ |
| [A244743](https://oeis.org/A244743) #19 | First $n$ such that $C(n-1)-C(n)=k$ | $k=0,\ldots,5$ |
| [S. B. Ekhad, Rutgers webbook](https://sites.math.rutgers.edu/~zeilberg/tokhniot/oArithFormulas1) | First minimal-length vector using addition and multiplication | $n=1,\ldots,8000$ |

For A005421 the total is taken over **all** first appearances in each
complete leaf layer, including values above 20,000. For A005520 the
first occurrence of each listed cost is within the dense interval.
The webbook vector was read across overlapping text windows, from the
first opening bracket after its minimal-length heading through the
closing bracket, with no missing lines in the vector. All 8,000 entries
were odd. A binary tree with $k$ leaves has $k-1$ internal operators by
induction, proving the conversion. The expression listing itself was
not exhaustively parsed. [sources.json](sources.json) records normalized
digests from these external inputs for the full comparison. The input form
is specified in [sources.py](sources.py) and [README.md](README.md).

### A different check using Git LFS metadata

For four b-files the Git export returned **pointers only**. Direct web
requests did not supply their raw bodies. The independently obtained
metadata below commit to the entire files. For the first 10,000 terms of
each predicted sequence, we generated ASCII rows of decimal index, a
single space, decimal value and LF, starting at index 1. The published
size minus these bytes gives the number of extra LF bytes tried at the end.
The pointers and the predicted files agreed in size and SHA-256 in all
four cases. This is a fingerprint check on reconstructed bytes. It does
not count as 40,000 downloaded terms, separate source implementations
or independent verification of all tied roots.

| Pointer at the pinned export | File scope | Bytes | Extra LF | LFS SHA-256 |
|---|---|---:|---:|---|
| [Hasler b005245](https://github.com/oeis/oeisdata/blob/44796b6a021f8a455bdb1e726f06fd8086ba366f/files/A005/b005245.txt) | costs 1–10,000 | 78,877 | 6 | `85c2a85b9cc8e2d390f85357bd439e3b6d0e12705fe2d9fae41ea6d54625f0ab` |
| [Arias de Reyna b195101](https://github.com/oeis/oeisdata/blob/44796b6a021f8a455bdb1e726f06fd8086ba366f/files/A195/b195101.txt) | first 10,000 solids through 15,837 | 101,881 | 0 | `ad8ee10e670e6a87c3a42804757ecd1793aa8244aa9f54345005425a531494cb` |
| [Iraids b210659](https://github.com/oeis/oeisdata/blob/44796b6a021f8a455bdb1e726f06fd8086ba366f/files/A210/b210659.txt) | merged depths 1–10,000 | 68,895 | 0 | `e29f4bf9589f9074dfad7897002497493130e9e7439c8bfdfb004758dc333d95` |
| [Heinz b213923](https://github.com/oeis/oeisdata/blob/44796b6a021f8a455bdb1e726f06fd8086ba366f/files/A213/b213923.txt) | postfix lengths 1–10,000 | 78,910 | 22 | `9aa30dfac9776cfdf85ec7642f7f714566731c918bcf2ff14d91351548ec3f2b` |

### Related entries and distinctions

These are database definitions and examples, with no claim that their
full lists were independently reproduced.

- [A189123](https://oeis.org/A189123) #9, name and initial term. Some sum
  beats the increment, first listed at 21,080,618. A product could do better.
- [A189124](https://oeis.org/A189124) #15, name and initial terms. The
  minimum beats the increment and every product, starting at 353,942,783.
  Restricting to primes yields [A189125](https://oeis.org/A189125) #12,
  name and comments. A tie with the increment belongs to neither strict test.
- [A214833](https://oeis.org/A214833) #74, recurrence and examples, counts
  all ordered formulas excluding multiplication by 1. It gives 52 at 6.
  Our 6 has four optimal ordered trees and one unordered root.
  [A380464](https://oeis.org/A380464) #28, first example, records
  $C(1499)=25>C(2998)=24$. The two values agree with B1 rows 1499
  and 2998. No claim about all multiples is inferred from this check.

## Factorization, stability and defects

**AZ · LITERATURE.** H. Altman and J. Zelinsky,
[Numbers with integer complexity close to the lower bound](https://arxiv.org/pdf/1207.4841v1).

- Definitions 1.4, 2.3 and 2.7. The real defect is
  $\delta(n)=C(n)-3\log_3n$. Stability means $C(3^kn)=C(n)+3k$
  for **every** $k\ge0$. A leader has $3\nmid n$ or
  $C(n)<3+C(n/3)$ when $3\mid n$.
- Definitions 3.1, 3.2 and 3.5, Propositions 3.3–3.9. Solid means strict
  inequality against every additive split. A good factorization attains
  equality in the product cost. A multiplicatively irreducible number has
  no nontrivial one. Good factors may be regrouped. Every integer admits
  a factorization into multiplicatively irreducible factors. Leadership
  and stability pass to nonempty subproducts of a good factorization.
  The examples 46 and 4,838 after Definition 3.5 and Proposition 3.6
  agree with the B1 roots. Irreducible factorization need not be unique.
- Theorem 1.6 classifies $\delta<1$. After allowing a factor $3^k$, the
  cores are $2^a$ for $0\le a\le9$, $5\cdot2^a$ for $0\le a\le3$,
  $7\cdot2^a$ for $0\le a\le2$, 19, 13 and $3^j+1$ for $j\ge1$.
  Exclude the integer 1, which has defect exactly 1. Theorem 1.7 gives
  $C(2^a3^k)=2a+3k$ for $a\le21$, $a+k>0$.

**Terminology.** I found no single definition of “primitive” shared by
the inspected sources. Record the predicate explicitly. For example,
removing all factors of 3 gives a 3-free integer. That is a different
test from leadership, multiplicative irreducibility or stability.
The number 3 is a leader by $C(3)=3<3+C(1)$ and is divisible by 3.
By AZ and I1 it is stable. A solid integer greater than 1 has a tight
product by the recurrence. The only integer with neither operation is 1.

**A · LITERATURE.** H. Altman, [Integer complexity, algorithms and
computational results](https://arxiv.org/pdf/1606.03635v2), Definitions
1.1–1.4, Theorems 1.5, 1.6, 3.23 and 8.2, `2.1 and 8.

- The least stabilization index $K(n)$ and stable complexity
  $C(3^{K(n)}n)-3K(n)$ are computable. For fixed real $s\ge0$, bounded
  defect $\delta(n)<s$ is represented by a finite collection of low-defect
  multilinear polynomials evaluated on powers of 3 and multiplied by a
  power of 3. See Definitions 3.21–3.22 for the precise covering conditions.
  This parametrizes numbers and efficient representations without listing
  every optimal root.
- Theorem 1.6 extends the two-prime equality to $a\le48$ and arbitrary
  $k\ge0$, $a+k>0$. The computation in §8 uses stability of $2^{48}$.
  Theorem 8.2 identifies 107 as the smallest unstable integer above 1.
  B1 directly gives $C(107)=16$ and $C(321)=18$, refuting a universal
  increment of three upon tripling.

**AA · LITERATURE.** H. Altman and J. Arias de Reyna,
[Integer complexity, stability and self-similarity](https://arxiv.org/pdf/2111.00671v6).
Theorems 1.9 and 1.11 identify the closure of the numerical defect set
with the defects of arbitrary expressions, equivalently numerical
defects plus nonnegative integers. Theorem 1.13 states eventual stability
for every $n$. By Theorem 1.18, stable $a$ gives
$C((a3^k+1)3^\ell)=C(a)+3k+3\ell+1$ for every sufficiently large $k$
and all $\ell\ge0$. For stable $ab$ with $C(ab)=C(a)+C(b)$ the analogous
formula for $b(a3^k+1)3^\ell$ adds $C(b)$. Thresholds are computable.
The example following (1.19) uses $C(1094)=C(2188)=22$, both rechecked.
Indeed $2(1094\cdot3^k+1)=2188\cdot3^k+2$ costs at most $24+3k$,
so dropping the hypotheses can invalidate the predicted $25+3k$.

**Further LITERATURE.** Altman, [Integer complexity and well-ordering](https://arxiv.org/pdf/1310.2894v2),
Theorem 1.3, gives the defect set order type $\omega^\omega$, and
$\omega^k$ below any positive integer $k$. His [integer defect paper](https://arxiv.org/pdf/1804.07446v4),
Definitions 1.2–1.3 and Theorem 3.12, uses $D(n)=C(n)-L(n)$ with
$L(n)=\max\{k\ge1:E(k)\le n\}$ and $E(k)$ the largest value attainable
with at most $k$ ones. In general rounding the real defect up does not
give this statistic. B1 needs no floating-point defect comparisons.

## Search and construction

**AV · LITERATURE.** J. Arias de Reyna and J. van de Lune,
[Algorithms for determining integer complexity](https://arxiv.org/pdf/1404.2183v2),
Proposition 5, `2.8 and 3.1. For $n\ge2$ an additive minimum is attained
within their `kMax` range. The least minimizing smaller summand is solid.
They also report Fuller's calculation through $10^{11}$. Neither pruning
conclusion authorizes discarding ties. In [How many 1's are needed revisited](https://arxiv.org/pdf/1404.1850v1),
§4.2, the same authors report first drops $C(n-1)-C(n)=0,\ldots,8$
and no larger drop through 905,000,000. Unboundedness is Conjecture 1.
For the excess of the sum of prime-power costs over $C(n)$, the first
positive case reported is 46. This differs from a sum over individual
prime factors with multiplicity.

**I2 · LITERATURE.** J. Čerņenoks, J. Iraids, M. Opmanis, R. Opmanis and
K. Podnieks, [Experimental and analytical results II](https://arxiv.org/pdf/1409.0446v1).

- §2.1, Proposition 1 and Theorem 1. For primes $p,q$ and positive $m$,
  $s_q(p^m)\ge C(p^m)-mq\log_qp$, where $s_q$ is the base-$q$ digit
  sum. For prime $p\ne3$, if $C(p^m)/\log_3(p^m)\ge3+\epsilon$ with
  $\epsilon>0$, then $s_3(p^m)\ge m\epsilon\log_3 p$.
- §2.2, Definition 4. For prime $p$ and $m>1$, compression at $m$ means
  that every partition into smaller positive exponents pays strictly more
  than $C(p^m)$. **PROVEN deduction.** It suffices to test binary product
  splits since every divisor of $p^m$ is a power of $p$, and grouping
  factors cannot increase the optimal price. Compare $C(5^6)=29<30$
  at B1 row 15,625 and I1 §2.2.
- Section 4 studies constructions by increment and division by members
  of a fixed finite nonempty prime set. These are restricted witnesses.
  The table through $2\cdot10^{11}$ mentioned for §3 allows subtraction.

**GZ · LITERATURE.** E. K. Gnang and D. Zeilberger,
[Zeroless arithmetic](https://arxiv.org/pdf/1303.0885v2), pp. 4–6,
subsections on addition and multiplication, finding a shortest formula
and the book of minimal formulas. Their recursion separates root operations
when counting ordered formulas without unit products. They also give
random generation and shortest-postfix DP. The [authors' companion page](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimhtml/arif.html)
links [ArithFormulas](https://sites.math.rutgers.edu/~zeilberg/tokhniot/ArithFormulas)
and the two webbooks. The package header dates it to February–March 2013.
The first webbook supplies total formula counts through 40 and shortest
lengths through 8,000. The second permits exponentiation. No explicit
data reuse license was established. No Maple code was run.

**C · LITERATURE.** K. Cordwell et al., [On algorithms to calculate
integer complexity](https://math.colgate.edu/~integers/t12/t12.pdf),
*Integers* 19 (2019), A12, §2.1, (2), Theorem 1 and pp. 4–5.
Let $D(b,r)$ be the least integer bounding $C(bn+r)-C(n)$ for all
positive $n$. They report $D(b,r)=C(b)+1$ when $b=2^i3^j<10^{12}$,
$i+j>0$, $r\mid b$ and $2\le r<b$. The lower bound uses a computer
check. The same section reports a running-time bound
$O(N^{1.222911236})$ using base $2^{13}3^8$. These are uniform-cost
and algorithm bounds. They need not characterize an optimum at each $n$.

**M · LITERATURE.** K. Amano, [Integer complexity and mixed binary-ternary
representation](https://drops.dagstuhl.de/storage/00lipics/lipics-vol248-isaac2022/LIPIcs.ISAAC.2022.29/LIPIcs.ISAAC.2022.29.pdf),
ISAAC 2022, `2–3, (5), Theorems 4 and 9. The reported exhaustive
range through $2^{42}$ concerns $f(n)\ge C(n)$, initialized at $n$
for $1\le n\le5$, then minimizing
$f(\lfloor n/d\rfloor)+d+(n\bmod d)$ over $d\in\{2,3\}$. Theorems
4 and 9 bound unrestricted $C(n)/\log_3n$ by 3.556 on a set of natural
density one and 3.4713 on a set of logarithmic density one, respectively.
The Appendix A list for $f$ and the 27,720-entry witness mentioned on
p. 29:12 have different meanings from an unrestricted value table.

**H · LITERATURE.** Q. He, [Improved algorithms for integer complexity](https://arxiv.org/pdf/2308.10301v2),
Theorems 6 and 8, Appendix A and §A.1. All costs through $N$ can be
computed in $O(N\,\mathrm{polylog}\,N)$ time. The paper gives a separate
single-target $O(n^{0.6154})$ time and space bound. The experiments
report no exception to $C(2^i)=2i$ for $1\le i\le126$, to
$C(2^i3^j5^k)=2i+3j+5k$ for $1<2^i3^j5^k\le10^{36}$ and $k\le5$,
or to the stated $2^i+1$ rule for $1\le i\le121$, $i\notin\{3,9\}$.
These are sparse tests. The unrestricted formulas remain **CONJECTURE**
outside established results in this review.

**KO · LITERATURE.** S. Konyagin and K. Oganesyan,
[Upper and lower estimates for integer complexity](https://arxiv.org/pdf/2603.20876v2),
April 2026 preprint, Theorems 1–2, (2) and Corollary 1. For $n\ge3$,
$C(n)\le C_{\rm avg}\ln n+O((\ln n)^{2/3}(\ln\ln n)^{4/3})$
with their (2) constant approximately 3.236. They obtain
$C(n)>3.06\log_3n$ for almost all $n$, and bound the limsup of
$C(n)/\ln n$ between 2.785 and 3.237. These asymptotic statements
do not decide any individual candidate root.

## External implementations and licensing

Only metadata, headers or documentation were inspected. No third-party
solver is part of the oracle. The article statements above are independent
of what can currently be retrieved.

| Artifact and inspected version | Evidence and limitations |
|---|---|
| [Altman implementation](https://github.com/hjaltman/hjaltman.github.io/blob/9cf6f5e07c0238bc2ed87f7dc898c52aa0d0dc57/lowdefect.tar.gz), linked from the [author's page](https://hjaltman.github.io/) | Retrieved 18,318-byte archive at `9cf6f5e07c0238bc2ed87f7dc898c52aa0d0dc57`, SHA-256 `485b3cb220bac66f6303ee006461e55de8865899be02e36158153e14eb62ef36`. README and eight Haskell files, including `lowdefect.hs` and `stabinfo.hs`. No license statement found in the archive. |
| [Cordwell et al., ICCode](https://github.com/kcordwel/Integer-Complexity/tree/a7c09db024aef9109941238bee1471a2cac9fb42/ICCode) | `a7c09db024aef9109941238bee1471a2cac9fb42`. README and `ICCode/calculate_complexities.c` header acknowledge earlier code including Fuller. License unconfirmed. |
| [He, README and single-target implementation](https://github.com/hqztrue/integer_complexity/tree/742e8c5a8716f7102ed4569b4a4c6ff1b4256eb4) | `742e8c5a8716f7102ed4569b4a4c6ff1b4256eb4`. README describes 64-bit and 128-bit implementations, formula output and an optional subtraction variant. The License section says GNU GPL without a version. No assumption about bundled dependencies. The 2026 Horner manuscript link lacked an arXiv identifier and was not used. |
| [Amano project](https://gitlab.com/KazAmano/integer-complexity) | Landing page confirmed project 37127235. Witness contents, commit and reuse license **UNVERIFIED**. |
| [Wang paper](https://doi.org/10.1016/j.jnt.2012.08.003) | Listed in Amano, reference 18. Full text unavailable in this run. No numerical claim depends on it. The prime exception above was read directly in I1. |

Absence of an identified license here means permission for redistribution
has not been established by this review. The stored checks use independent
code, citations and fingerprints.

## B2 addendum after the handoff

The ledger above is retained from [the B1 freeze](https://github.com/Polik9000/integer-complexity-lab/blob/668ec4a171a84759e2afca6ad3adf82d15a5cb82/research/structure-atlas/B-audit/SOURCES.md).
The following inputs were used only for the comparison and audit.

| Primary source and location | Use and limits |
|---|---|
| [A at the assigned SHA](https://github.com/Polik9000/integer-complexity-lab/tree/70d0c6226ec4da40e581334ff473f6e300f90d73/research/structure-atlas/A-data) · `REPORT.md`, `COVERAGE.md`, `SCHEMA.md`, `README.md`, `MANIFEST.json` and [test cases](https://github.com/Polik9000/integer-complexity-lab/blob/70d0c6226ec4da40e581334ff473f6e300f90d73/tests/test_structure_atlas.py) | Defines the claims tested. The manifest binds 24 files, including test code. Nine runs specify 22 data files. Timings and external reports have different evidentiary status from regenerated bytes. |
| [Input revisions and hashes](https://github.com/Polik9000/integer-complexity-lab/blob/70d0c6226ec4da40e581334ff473f6e300f90d73/research/structure-atlas/A-data/inputs.json) and [proof ledger](https://github.com/Polik9000/integer-complexity-lab/blob/70d0c6226ec4da40e581334ff473f6e300f90d73/research/structure-atlas/A-data/lower.jsonl) | All 71 input files matched. Read `proof-files.jsonl` with `lower.jsonl` in order. Raw SHA includes header. Body SHA starts on line 2. B verified the actual decompressed positive and negative bytes of the 35 selected pairs. |
| [Baseline rules §4](https://github.com/Polik9000/integer-complexity-lab/blob/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8/CLAUDE.md) and [status register](https://github.com/Polik9000/integer-complexity-lab/blob/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8/RESULTS.md) · R-0007…12, R-0101, R-0200…05, R-0207 | B-6 requires a verifier-accepted upper tree and a pinned lower certificate with negative control for a pruned exact result. Historical Lean statements keep their original assumptions. The base still labels R-0204 conjectural. |
| [Baseline proof, Lemma 2](https://github.com/Polik9000/integer-complexity-lab/blob/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8/research/proof-exact-search.md) and [C implementation](https://github.com/Polik9000/integer-complexity-lab/blob/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8/algorithms/c/complexity_table.c) | B verified A's erratum about the cost of a particular product by 1. Inspected thresholds and machine widths. The DP proof is given afresh in [REPORT.md](REPORT.md). |
| [EXP-0001](https://github.com/Polik9000/integer-complexity-lab/blob/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8/experiments/EXP-0001-m61-benchmark-reproduction/README.md), [EXP-0003](https://github.com/Polik9000/integer-complexity-lab/blob/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8/experiments/EXP-0003-independent-verification/README.md) and [EXP-0004](https://github.com/Polik9000/integer-complexity-lab/blob/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8/research/EXP-0004-independent-proof-audit/README.md) · table cross-check and lower certificate tables | Full historical 400M digest, abbreviated 100M digest and M61 archive/body identities. Only the contiguous tables were regenerated here. The full 100M digest is also in the EXP-0005 corpus, whose deliberately bad claims are excluded as price evidence. |
| [EXP-0005](https://github.com/Polik9000/integer-complexity-lab/tree/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8/experiments/EXP-0005-checker-hardening), [Lean data and generators](https://github.com/Polik9000/integer-complexity-lab/tree/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8/lean-cert), [EXP-0008](https://github.com/Polik9000/integer-complexity-lab/tree/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8/experiments/EXP-0008-mersenne-k62plus) | Rechecked corpus, generated input identities, target pins, upper expressions and historical verdict records. Large historical claims and theorem builds retain their original scope. |
| [PR #13, EXP-0009](https://github.com/Polik9000/integer-complexity-lab/tree/536c5ddab793c271b338a2e0a3aad023664e9319/experiments/EXP-0009-mersenne-rank), [checker](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/certificates/lower/check_cover.py) and [candidate rows](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/algorithms/leading.py) | `old`, `rank`, `fermat` and `cover-*` supply historical target, count, verdict and identity checks. B's separate cover inclusion test needs no top-rank theorem. [EVIDENCE.md](EVIDENCE.md) identifies every replayed target. |
| [PR #15, early.json](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/early.json) | Twenty upper witnesses for exponents 20–39. Each needs its own lower check. No transfer of status or novelty claim. |
| [I1, §5.2 and Table 3 on PDF page 20](https://arxiv.org/pdf/1203.6462v1#page=20) | Rechecked the attribution to Fuller and the published excess column at exponents 1–39. SHA-256 of `k SPACE (C(M_k)-2k) LF` in increasing order is `0d7c2b49897074bb4ceb8ee4d5d9dfe23a15b0a69b30705b06c783c240310a49`. [reconcile.py](reconcile.py) computes the same digest from B's supported prices. The paper's finite table implies no extrapolation. |
| [OEIS A005245 b-file](https://oeis.org/A005245/b005245.txt) | Direct full body unavailable. The normalized 1,318 lines reconstructed from B1 give A's prefix SHA-256 `b15d37d687d9faed96fa5e01b08e28fb781ded3ebdb013f86ab1cfbc9a0308d0`. For independent external data see the B1 term and LFS distinctions above. |
| [RFC 9923 §2 and §5, Tables 1–2](https://www.rfc-editor.org/rfc/rfc9923.html#section-5) | 64-bit FNV-1a uses XOR, multiplication modulo $2^{64}$ by 1,099,511,628,211 and offset basis 14,695,981,039,346,656,037. Used only for the legacy checksum naming check, independent of the mathematical computation. |
