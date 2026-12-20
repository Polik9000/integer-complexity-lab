# Atlas B2 · Corrections and negative controls

The frozen [A revision](https://github.com/Polik9000/integer-complexity-lab/tree/70d0c6226ec4da40e581334ff473f6e300f90d73/research/structure-atlas/A-data)
passed all checks against the release. All changes below were made to
temporary copies or in-memory inputs. No A file, historic source or global
status register was changed.

## Minimum before analytical use

Use the exact commit and check the generated files against its release
manifest **before querying them**. Pin the run name, endpoint, kind, seed,
results and data digests. The [B preflight](preflight.py) does this, rejects
duplicate JSON keys and requests a closed SQLite snapshot. The [decision
matrix](AUDITED-RANGES.md) supplies the remaining scope restrictions.
No price or root-list rebuild with modified code is called for.

For A, place this step ahead of the query examples. Have `atlas.py check`
compare the local `N`, `archive` and `seed` to the database and build
parameters. For an independent check of a regenerated DB, also compare
the definitions of tables and views to a fresh in-memory schema. See
`schema` in [check_database.py](check_database.py). A correctly pinned
`release.py` already detects the file-level substitutions below.
These are minor corrections to validation and guidance.

## Reproduced failures of local checks

[mutations.py](mutations.py) keeps the layers separate. It expects these
permissive behaviours specifically at A's SHA. On a corrected version,
change the indicated expectations to require rejection.

| Mutation | Observed outcome | Impact and narrow correction |
|---|---|---|
| In a copy of `p1`, increase only `run.json.N` from 10,000 to 10,001 | `atlas.check(..., expected=local)` succeeds, `release.inspect` rejects | The reported endpoint can disagree with the actual domain. Compare to file length, metadata and the externally intended range. |
| Replace `c_exact` in view `atlas` by `c_exact+1 AS c_exact` | Intact digest rejects. After refreshing only the local database digest, `check` accepts. Query 10 says 8 while the expression costs 7 and both stored bounds are 7. Both schema comparison and the fixed release reject. | The logical verifier scans base tables. Check views, or admit only the pinned file. |
| In `checkcompact` set `C(4)=5` and renew the local cost digest | Query 12 still has the right price and flag 2. It returns only $2\cdot6$, silently losing $3\cdot4$. | A price error below the requested index can cost a tie without changing the flag. Validate the entire input once. |
| Set `C(6)=6`, flag 5 and renew local digests | Query 6 returns a valid six-leaf expression and three sums. It misses the cheaper $2\cdot3$ of cost 5. | The point query reconstructs equalities at the supplied price. Full `counts`, `compact.c` and release checks reject both compact mutations. |
| Zero the body digest of the nonarchived rank record `m21` | `archive.check_lower` alone accepts. `load_checked` with the frozen manifest rejects the edited ledger. A changed legacy `q` body fails even the direct history comparison. | Keep the external manifest pin. A valid-looking hash or a rejection string cannot substitute for replay. |
| In a synthetic upper JSON set `n=2.5`, `ones=2.5` and `expression="1+1"` | The baseline `certificates/verify.py` coerces both fields with `int` and accepts. A's strict `core.parse` rejects the fractional pins. | Validate canonical positive decimal text for `n` and a positive JSON integer for `ones`, excluding Boolean, fractional and duplicate fields. No such input was needed for any reported price. |

The wide and view examples require replacing the local data **and** updating
the corresponding checksum. With only a changed data byte, the local integrity
check itself fails. An unvalidated directory can also be read by the SQL
query command without running `check`. A's README already distinguishes
local checks from release identity. A closed file copied from a frozen
snapshot avoids uncertainty about concurrent writers.

## Rejections and proof boundaries

- In the dense test at 11 we removed $2+9$, kept $1+10$ and edited the flags
  and count consistently. The missing root was still detected. Offset
  child prices, a wrong alternative, a noncanonical decimal operand and an
  endpoint neighbour beyond the domain were also rejected.
- In the mixed database, changing unknown addition at 1,048,575 to false,
  marking a lone unit witness at 1,048,577 mandatory and relabelling the
  $M_{128}$ upper bound as exact all failed.
- B's checker rejected a composite factor, a duplicate budget, a trailing
  record and a missing footer on copies of the committed $M_{20}$ evidence.
  It also rejected all 35 strengthened panel claims. The separate additional
  certificates had 187/187 rejections with target budget, final record and
  external pin raised together.
- The 32 lines starting with `rejected` in the mutation log include
  reactions by different validators to the same change. They do not
  represent 32 independent data sets. The historical corpus and certificate
  panel are reported separately.

## Numeric presentation and provenance

1. **Displayed defects.** At 517,634 the stored value is 4.071882747 and the
   mathematically nearest nine-place value is 4.071882746. At 813,086 the
   respective values are 4.838776780 and 4.838776779. A explicitly disclaims
   the final digit. Keep that warning and use integer comparisons for tests.
   If a correctly rounded column is later required, [the interval
   implementation](check_database.py) gives a verifiable rule.
2. **Legacy checksum name.** The original C code initializes its 64-bit
   XOR/multiply recurrence with `1469598103934665603`. [RFC 9923, §5,
   Table 2](https://www.rfc-editor.org/rfc/rfc9923.html#section-5)
   specifies `14695981039346656037` for FNV-1a. Over bytes 1–10,000
   these give `ca0955af104cbfb2` and `c09273c0f26a8924`. Document the
   historical basis alongside the old label. Keep SHA-256 over bytes 0–N
   for identity. Neither the recurrence nor the provenances of costs change.
3. **History.** Retain R-0204 as the label of the base snapshot. Its note
   about missing R-0201 evidence is stale after the 40–54 backfill. The
   EXP-0008 solver-only rows at 68 and 69 and the later PR #13 records are
   different evidence. Do not copy their labels across versions. In any
   follow-up, express the unit-factor lemma as removal of a one-leaf cost
   from the particular tree. The value $e$ and the optimum $C(e)$ are unchanged.
   These editorial points are already discussed in A's report.
