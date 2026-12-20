# Atlas B2 · Inputs for phase C

20 December 2026 · [Report](REPORT.md) · [Replay](REPLAY.md) · [Per-key decisions](sparse-status.csv)

**Use the pure million-row database for root statistics. Use the 400-million
arrays for costs and the four flags.** For sparse exact costs use only the
606 nonempty `independent_exact` entries in the linked file, after joining on
the canonical decimal string and checking price equality. These are finite
computational checks. No global or formal status changes follow.

Applies to [Atlas A, PR #21 at 70d0c62](https://github.com/Polik9000/integer-complexity-lab/tree/70d0c6226ec4da40e581334ff473f6e300f90d73/research/structure-atlas/A-data).
All endpoints are inclusive. Run [preflight.py](preflight.py) against the
frozen release before opening the named output directories. Keep snapshots
closed and immutable between checking and use.

## Decision matrix

PASS means the **stated scope** was checked. PARTIAL limits use to the indicated
subset or weaker statement. FAIL marks an invalid use or a reproducible failure.
BLOCKED marks missing direct evidence or work ruled out by the brief. No
disagreement between verified integer optima was found.

| Object | A claim / coverage | B evidence and conflicts | Decision for C |
|---|---|---|---|
| Unpruned prices, unordered roots, flags | First 10,000 | Frozen B1 vs A's million-run prefix through **20,000**, all 71,467 roots. Zero differences. Both texts evaluated for each key. | PASS |
| Every price `C(n)` | 1–400,000,000 | New segmented DP. Byte equality with regenerated A at 10,000, 10⁷, 10⁸, 4·10⁸, also all dense prefixes. No disagreement. | PASS |
| Bit 1, any tight sum | Same | Full recomputation. 147,015,951 have a unit sum, but the count of **all** keys permitting addition is 147,015,957. | PASS |
| Bit 2, any tight product | Same | Full recomputation, 328,255,231 keys. | PASS |
| Bit 4, some optimal `+1` | Same | Full recomputation, 147,015,951. | PASS |
| Bit 8, mandatory `+1` | Same | Full recomputation, 62,899,509. A single observed witness does not suffice. | PASS |
| All individual tight roots, counts, categories | 1–1,000,000, including leaf | All 4,275,220 stored tuples checked for validity, uniqueness and equality of both cardinalities per key. Zero omissions. | PASS |
| Canonical expression DAG | 1–1,000,000 | Every edge, operand, cost and tie-break checked. 20,000 B1/A full text pairs checked independently, 15,070 different texts at equal value and price. | PASS for DAG, PARTIAL for text expansion |
| Individual lists above 10⁶ | A reconstructs on demand through 4·10⁸ | 389 selected queries above 10⁶, 5,768 roots, no differences. General enumeration justified on validated costs. No stored population of individual lists here. | PARTIAL. Reconstruct for each proposed key and label the selection. |
| Wide aggregate root counts | 1–400,000,000 | 165,552,810 additive and 1,769,233,715 multiplicative pairs. Each pair counts once. | PASS |
| Factorizations, valuations, digits, neighbours and views | Pure SQLite through 10⁶, also pilot + archive | All rows, all nine base tables, both view definitions and view summaries. 93 keys above signed 64-bit in combined. Conditional costs retain their dependencies. | PASS for fields within the price scope below |
| Approximate real defect | Nine displayed decimals, last digit qualified | All exact-price displays match A's binary64 rule. Two last-place differences from exact rounding in 1m. | PASS for display, FAIL for exact ordering or threshold decisions from stored decimals |
| Prime check | Through 353,942,783 | Independent sieve through 400,000,000, 21,336,326 primes. One exception, at the same prime. | PASS, known example |
| Historical table fingerprints | 10⁸ and 4·10⁸ | Regenerated, both hashes matched. EXP-0003 README abbreviates the first. Its full hash also occurs in corpus headers. No rerun of He's historical solver. | PASS for bytes, PARTIAL for external independence |
| External data | A005245 first 1,318 pairs, Iraids Table 3 exponents 1–39 | Matched A's prefix fingerprint, B1 raw A005245 terms 1–79, LFS fingerprints, Rutgers lengths 1–8,000 and all 39 paper entries. See [sources](SOURCES.md). | PASS for those checks. BLOCKED for raw full b-files and published 10¹² table |
| Sparse tree witnesses | 739 keys above 1 | Parsed 61 literals, 67 recipes, 63 complement constructions. Reconstructed all 714 displayed roots. Checked a realizable upper expression for **every** key. | PASS for upper bounds |
| Sparse exact prices | 672 above 1, including 348 beyond 4·10⁸ | 606 independently supported including 282 beyond 4·10⁸. For the other 66 B has checked provenance and upper bounds only. | PARTIAL. Use only the admitted keys for independent minima. |
| A lower proof histories | 66 positive/negative pairs on 58 targets | All ledger pins and links checked. Replayed 35 pairs on 29 targets. 31 pairs lack a full B replay. Additional B proofs do not count as A replays. | PARTIAL |
| Sparse `PARTIAL` | 671 keys | Roots supported by optimal substitution conditional on parent price. Among 324 overlaps with wide DP, 224 lists are strict subsets. | PASS for positive witnesses at admitted prices, FAIL for inferring completeness or absence |
| Sparse `ALL` at `M67` | One asserted unique additive root | Arithmetic, witness and 123 logged lower scores checked. Underlying large stream outside B replay. | BLOCKED for independent exact or all-root use |
| Sparse `UNKNOWN` | 67 keys | All 67 expressions and lower inequalities checked. Exact price, features depending on price and root conclusions absent. | PASS for intervals. FAIL as minima. |
| Hash integrity | 24 manifest files and 22 rebuilt files in 9 runs | All match. Local metadata and a local hash alone admit the mutations in [corrections](CORRECTIONS.md). | PASS at pin, FAIL for trusting locally renewed checksums alone |

## Sparse admission

[sparse-status.csv](sparse-status.csv) is an audit overlay. It deliberately omits
a numeric price when B lacks an independent minimum. The input archive is
[sparse.csv at A](https://github.com/Polik9000/integer-complexity-lab/blob/70d0c6226ec4da40e581334ff473f6e300f90d73/research/structure-atlas/A-data/sparse.csv).
Read `n` as text. Both files have 739 distinct keys in the same numeric order.

| B basis | Keys | Meaning |
|---|---:|---|
| `DP` | 324 | In the independently verified wide table. For structure, use the dense row or regenerate the full list from the wide table. |
| `panel/tag` | 19 | Direct lower replays above the wide limit. Ten further panel targets are already in DP. |
| `parent/n` | 76 | The named larger parent has an independently confirmed price and a witness containing this exact child. Follow the links to the source. |
| `B-certificate` | 187 | Separate bounded lower proofs, each with a rejected raised claim, plus a checked upper tree. |
| `protocol` | 66 | All 29 `M41` through `M69` and 37 other keys. A's logged evidence remains available. B has no independent lower conclusion here. |
| `bounds` | 67 | Only intervals. No optimality claim in A. |

Thus the mask products $F(m)$ for $1\le m\le59$ and $64\le m\le69$ have
admitted prices. Masks 60–63 remain outside this selection. The index selects factors by its binary digits. For $M_k=2^k-1$, B admits $1\le k\le40$
using the DP, the panel and the leaf. The 67 recipe exponents are 70–128
and 200, 257, 511, 512, 997, 1024, 2026, 4095.

## Reproducible selection rules

- For contiguous work keep `evidence_id='dp'` and an explicit upper endpoint.
  In the combined file DP ends at 10,000. Twelve DP rows have a known
  triple outside this pilot. Require both endpoints inside your interval.
- For a pure 1m database the following query returns all 333,333 defined
  triples, including the case $n=1$. Exactly 9,802 have a negative gap.

```sql
SELECT n, c_exact, c_triple, triple_gap
FROM atlas
WHERE evidence_id='dp' AND root_scope IN ('ALL','LEAF')
  AND c_exact IS NOT NULL AND c_triple IS NOT NULL
  AND (length(n)<6 OR (length(n)=6 AND n<='333333'))
ORDER BY length(n), n COLLATE BINARY;
```

- In sparse work require the two independent price entries for a neighbour
  comparison. Recompute the gap from those costs. Use exact integer comparisons
  for defects, e.g. $3^{C(n)-1}<n^3$ for $\delta(n)<1$.
- Keep NULL as unknown. In a partial list a displayed non-unit alternative
  disproves mandatory `+1`, while a displayed unit root alone leaves necessity
  open. Exclude unknown root types and missing counts from binary denominators.
- Do not use proof status alone as a price filter. The same computational label
  can describe an interval. Keep the sparse sample separate from population
  statistics, and give any protocol-dependent sensitivity analysis its own label.
