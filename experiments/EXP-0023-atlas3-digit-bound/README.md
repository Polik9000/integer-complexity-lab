# EXP-0023 · Ternary digit bound and extremal expressions

| Field | Record |
|---|---|
| Date and question | 2026-12-27 · [H-0010](../../hypotheses/H-0010-weight-exponent-one.md), [RQ-14](../../RESEARCH_QUESTIONS.md) |
| Code | [c53f05b](https://github.com/Polik9000/integer-complexity-lab/commit/c53f05bcec01a78db0a6b5a9785c6de98f3ee7c2), with arithmetic checks for the two large costs added in [ea08453](https://github.com/Polik9000/integer-complexity-lab/commit/ea08453265b583d5472e9fb51d81d1b349eae530) |
| Scope | Cheap. Single thread per program. Under 2 GB memory and disk, well under 30 CPU minutes per run. EXP-0022 is in use on the concurrent density branch. |
| Environment | Debian 13, Linux x86-64, Intel Xeon Platinum 8573C, 9 logical processors available, 9.7 GiB reported memory. GCC 14.2.0, Python 3.12.16, pytest 9.2.0. |
| Design | Exploratory after reading the Atlas II constants. No preregistration or claim of a blind search. No existing cost table or covering used. |

## Replay

From the repository root on the recorded code revision or the final PR. Comparing the regenerated CSVs also checks ordering and multiplicities.

```bash
python3 -m pytest -q
python3 certificates/verify.py
cd experiments/EXP-0023-atlas3-digit-bound
work=$(mktemp -d)
python3 check_bounds.py --csv "$work/short.csv"
cmp short.csv "$work/short.csv"
g++ -std=c++17 -O3 -Wall -Wextra scan.cpp -o "$work/scan"
"$work/scan" 100000000 "$work/prices.bin" "$work/cells.csv"
cmp cells.csv "$work/cells.csv"
python3 cross.py "$work/prices.bin" --prefix 10000
python3 structured.py
python3 records.py
sha256sum cells.csv short.csv "$work/prices.bin"
```

Wall times are from two replays of `ea08453`, first using a Git archive, then a fresh checkout. The price table and both CSVs were byte-identical across runs. Compilation took 0.96 s and 1.28 s respectively. The [full CI](https://github.com/Polik9000/integer-complexity-lab/actions/runs/52094837082) passed on this code. Its Lean jobs check the existing projects only.

| Program | Archive | Fresh checkout | Outcome, `COMPUTATIONALLY VERIFIED` |
|---|---:|---:|---|
| [check_bounds.py](check_bounds.py) | 0.18 s | 0.18 s | All rational bounds passed. Counts of relaxed products 1, 2, 8, 10, 30, 155. |
| [scan.cpp](scan.cpp) | 12.33 s | 13.17 s | 100,000,000 prices, 828,760,784 product pairs, 1,015,260,882 sum pairs. |
| [cross.py](cross.py) | 6.84 s | 13.90 s | All 206 multisets, first 10,000 prices without pruning, frequencies by price and 910 cell bounds passed. |
| [structured.py](structured.py) | 18.69 s | 47.42 s | 4,887,035 shift products, 150,000 nested expressions and 348 forced overlaps passed. |
| [records.py](records.py) | 0.06 s | 0.21 s | Both pinned expressions, ternary sums and cube inequalities passed. Six mutations rejected. |

| Output | Bytes | SHA-256 |
|---|---:|---|
| [short.csv](short.csv) | 3,320 | `510a5185ea890291b0842ae317f293d1fc89205f9463090e5d09ccc280e8707e` |
| [cells.csv](cells.csv) | 15,867 | `a6cb6eeb928f2aad4ad4a0a8d7d1dfa2bb09a37d77277ebfd4ee9e57083485ad` |
| `prices.bin`, not committed | 100,000,001 | `34dbc4da4f105ff7cc01942a6d7b491efba5bceee44bbad87fb0540e461b38f6` |

## Methods and raw results

**Small cases.** The proof of the universal inequality needs only the tables displayed in [PROOF.md](../../research/atlas3-digit-bound/PROOF.md). The optional [small-cap theorem](../../research/atlas3-digit-bound/SMALL.md) has two different implementations. One uses recursive products and rational bounds on $p$. The other explicitly enumerates up to four entries from 5 through 55 and up to fourteen twos, using a dyadic logarithm bound. The empty product is a row of price zero. The six maxima start at powers of two of exponents 0, 1, 3, 7, 9 and 11. The two programs were written in the same research session, so their agreement is not an independent referee report.

**Dense integers.** In the forward dynamic program every pair $2\le i\le j$ with $ij\le N$ updates the product when $C(j)$ is finalized. At $n$ start from the best product and $C(n-1)+1$. For any cheaper sum $i+(n-i)$ with $i\le n-i$, its smaller term costs at most
$$
b-1-\lceil3\log_3\lceil n/2\rceil\rceil ,
$$
where $b$ is the initial best. By the elementary bound $3^{C(i)}\ge i^3$ this gives an inclusive integer cutoff for $i$. The cap table uses 128-bit cube comparisons, with $3^{79}<2^{128}$. Prices use a byte, with zero padding at index 0. The output grouping by price and digit sum is exact for maximizing the score because it increases strictly with $n$ inside each cell. The independent program proves the comparison of the largest member of each cell with $2^{15}$ by the dyadic method below. It checks frequencies aggregated by price and recomputes the maxima's digit sums. The cell extraction itself belongs to the C++ program.

The maximum is exactly $c_2$ at 32768, 98304, 294912, 884736, 2654208, 7962624, 23887872, 71663616. There were 626,102 multiples of 3 above 3 without an optimal product root. The first is 321. The largest valuation among them is 6, first at 27,883,521. This valuation is not a measurement of $K$. A third comparison in [the tests](../../tests/test_atlas3_digit_bound.py) uses the repository table only on the first 100,000 entries. The independent unpruned comparison uses all sums up to 10,000. The remaining range is a single implementation.

**Parametric search.** The first stream includes every multiset of zero to five shifts from 1 through 40 on the four starting pairs $(1,0),(80,13),(2048,22),(32768,30)$ except the empty expression. These are $4\binom{45}{5}-1$ expressions, with repetitions of the same value possible. The second stream uses Python `Random(9000)`, one to five leaves, one to seven rounds, products and steps $a3^t+b$ with $0\le t\le50$, and the explicit costs in the source. Price/digit grouping gave 28,086 and 37,957 cells. Relative to $N_5$ at price 243, the only equal pair in these streams was $(82024788684617382726280562119678361600,243)$ in the first. All other pairs were strictly below it. The comparison with $N_5$ is a target **for these streams only**. Larger records exist outside them. The third stream forces the first overlap at a duplicated or neighboring block of $X_r$ for $0\le r\le10$ and appends zero, one or two further factors. Even replacing $p$ by 2 in the suffix gain gave strict loss in all 348 trials.

For an exact comparison of weights with values $x,y$, prices $c,b$, let $A/B=3^c y^3/(3^b x^3)$. For an integer $q>0$ take $h=\lceil\log_2(s(x)^q)\rceil-\lfloor\log_2(s(y)^q)\rfloor$ by bit lengths. The test $3^h B^q<A^q$ proves strict weight comparison. The programs try a finite schedule of $q$ and fail on an unresolved case. Equality at a shifted reference value is handled separately. There is no floating-point tolerance.

**Upper versus exact.** The parametric streams use expression costs only. Those weights are lower bounds on the weights at optimal costs. Exact costs of the main family follow analytically. The pinned checks in [FAMILIES.md](../../research/atlas3-digit-bound/FAMILIES.md) assume the universal digit theorem for the lower direction. Changing the value, cost or expression in either input is detected. The tests also remove a multiset and a proposed maximum, corrupt the price at 321 and try to improve the reference cost by one.

**Limits and follow-up.** No finite scan here establishes the unbounded theorem. Priority, formal proof and the optimal growth base for $K_{\max}$ are outside this experiment. A useful separate verification would formalize the two descent steps and the first-carry argument.
