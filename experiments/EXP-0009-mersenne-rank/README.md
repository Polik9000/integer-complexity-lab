# EXP-0009 · Mersenne constructions and rank bounds

| Field | Plan |
|---|---|
| Date | 2026-12-18 |
| Questions | RQ-2, RQ-8, RQ-9, H-0003 and H-0004 |
| Cost | cheap, single host, sequential phases, <30 CPU-min, <2 GiB working data / RAM. No run beyond k=69 for exact Mersenne values. |
| Base | 3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8 |
| Experiment | Recompute both prime costs with v2 and strict. Test top-K bounds against full tables and the old generator, then try shorter certificates on M61, M67, M68 and M69. Check pinned roots, negative controls and upper expressions. Explore root alternatives on M67 within budget. Compare direct and transformed Fibonacci expressions and mixed radix exponent constructions. |
| Limits | Only a verified certificate pair can change an exact status. Retain every failure. No large files, external correspondence or third-party PDF. |

## Addendum to the plan, 2026-12-18

Test H-0003 on subproducts of Fermat numbers. A single strict saving in a subset would disprove that hypothesis. Consider the first six subproducts containing the factor 2^64+1 (masks 64 through 69). Budget for this additional non-Mersenne test is up to 5 CPU-min, with a 25 s exploratory probe first. The exact Mersenne search remains capped at exponent 69.

## Recorded protocol and results

| Item | Details |
|---|---|
| Report | [Czech research report, including mathematical arguments and decisions](../../research/2026-12-18-mersenne-rank-cs.md) |
| Targets | [RQ-2, RQ-8, RQ-9, RQ-10](../../RESEARCH_QUESTIONS.md), [H-0003](../../hypotheses/H-0003-iraids-observation2-all-j.md), [H-0004](../../hypotheses/H-0004-rare-tight-exponents.md) |
| Main ranked batch | `de173efc6d707d376466f8e2ffd0e74302354dec`, [run.py](run.py), [leading.py](../../algorithms/leading.py), [check_rank.py](../../certificates/lower/check_rank.py) |
| Constructions | `29d7f443fac0a1256961fa87cfc08943012935a9`, [structures.py](structures.py) |
| First two cover batches and legacy generator | `8ba3c6d01a5958418f040027d7432c966126953b`, [cover.py](cover.py), [check_cover.py](../../certificates/lower/check_cover.py) |
| Quantitative density check | `9e4796a9a20896a6be019ca7018e85a4ced15f1d`, [density.py](density.py) |
| Fermat runs and complete set of 11 upper witnesses | `fb81ddfd3fc95b07ca8d7a21b533a37676a89161`, [upper.py](upper.py). This revision can reproduce all the earlier runs too. |
| Machine | Linux x86-64, Debian 13, AMD EPYC 9V74, 9 logical CPUs available, 10,206,448 KiB RAM. CPython 3.12.16 standard library for the experiment, pytest 9.2.0 for tests, Lean 4.35.0 for the formal bounds. |
| Budget and scheduling | Cheap. About 1,290 CPU s for the numerical batches including both signs of replay. Less than 0.5 GiB high-water RSS per process. Targets within a batch ran sequentially, with some overlap of different single-threaded batches. No paid resources. |

### Method and trust boundary

Use the repository's tree model throughout. In [upper.py](upper.py), reconstruct the two Cole factor expressions by splitting at the known candidate cost, generate M67 through M69 by binary doubling and appending a bit, and form Fermat subproducts by multiplying separately written factors. Each expression is checked by the strict parser. For known controls M40, M50 and M61 use the archived EXP-0008 upper bounds, re-evaluated in [structures.py](structures.py). [The 11 new JSON files](../../certificates/exp0009/) and [Lean witnesses](../../lean/IntegerComplexity/Certificates/Exp0009.lean) prove upper bounds only.

For each exact budget 1 through 144, retain the largest 16,384 **distinct** attainable integers or the whole set if shorter. Each discarded operand has at least that many strictly larger replacements under either operation. Thus only retained children are needed for retained results. Padding by multiplication by one includes all smaller budgets. Absence below the cut of a full row is **inconclusive**. The producer flattens top-level products and stores first appearances. The first checker builds rows independently with the ordinary binary recurrence, dropping only results below a threshold with 16,384 certified larger products. The second checker accepts arbitrary descending candidate rows only after verifying that their union with a hidden lower interval contains the seed and is closed under every budget split. Extra entries can only weaken the resulting lower bound. See §6 of the report for the arguments and boundary cases.

Given a known witness of cost $v$, seek to rule out cost $v-1$. Use an exact seed through 1000, Selfridge's integer sum cutoff, complete divisor pairs and recursive budget tests. Keep only the strongest strict claim per integer, in increasing order. Untrusted generator factorizations are checked by reconstructing the product, verifying all prime factors and enumerating divisors. Only the trivial table `00 01` is pinned (SHA-256 `b413f47d13ee2fe6c845b2ee141af81de858df4ec549a58b7970bb96645bc8d2`). A second pass on M67 rules out nonunit additive splits at **140**, one above the lower certificate's root budget. Factor costs are pinned separately. Both checkers require the promised target and budget. Negative controls increase the last claim, header **and external pin** by one, so rejection requires an actual open split. Neither checker is formally verified. The second uses its own parsing, arithmetic and closure checks, with the candidate rows supplied by the untrusted generator.

The legacy comparison holds the seed cutoff fixed and runs the unmodified ICL `ExactSearch` at $v$ with the original emitter. It writes repeated claims and the full seed as claims. Both v2 and the independent EXP-0004 strict checker replay these files. Size changes combine rank bounds, different initial budgets, claim coalescing and seed compression. They are **not** a controlled measurement of rank pruning alone. The older v2 cannot in general justify a certificate shortened by the rank bound.

### Reproduce from the repository root

Use a fresh output directory. Commands below work from the final branch and do not write benchmark data into the checkout. The ranked batch takes about 16 minutes on the recorded host. For a small smoke test use just `p q m40` as target tags for both `run.py` and `cover.py` and omit the full comparison.

```bash
set -eu
e=experiments/EXP-0009-mersenne-rank
w=$(mktemp -d)
echo "$w"
python3 "$e/upper.py" "$w/upper"
diff -r certificates/exp0009 "$w/upper"
python3 certificates/verify.py
python3 "$e/run.py" "$w" rank p q m40 m50 m61 m67 m68 m69
python3 "$e/run.py" "$w" old p q m40 m50
python3 "$e/cover.py" "$w" p q m40 m50 m61 m67 m68 > "$w/cover-a.jsonl"
python3 "$e/cover.py" "$w" m69 > "$w/cover-b.jsonl"
python3 "$e/structures.py" "$w/structures.json"
python3 "$e/density.py" > "$w/density.json"
python3 "$e/run.py" "$w/f" rank f64 f65 f66 f67 f68 f69
cp "$w/f/rank.jsonl" "$w/fermat.jsonl"
python3 "$e/cover.py" "$w/f" f64 f65 f66 f67 f68 f69 > "$w/cover-f.jsonl"
```

Single-file replay is also available. This CLI reconstructs its ranks on each invocation.

```bash
python3 -I certificates/lower/check_rank.py "$w/m69-rank.jsonl.gz" \
  --target 590295810358705651711 --claim-gt 143
```

#### Compare the deterministic evidence

The JSONL fields `body_sha256` cover all uncompressed lines after the header, including the end record and final newline, following EXP-0008. The gzip byte counts below are the observed lengths. Filename, timestamp and revision in metadata can affect the exact compressed size. The row digest covers the ascending Python lists, one per line including row zero. The following comparison also hashes the regenerated certificate bodies directly.

```bash
python3 - "$w" "$e" <<'PY'
import gzip, hashlib, json, sys
from pathlib import Path
w, e = map(Path, sys.argv[1:])
def rows(p):
    return [json.loads(line) for line in p.read_text().splitlines()]
def stable(x):
    if isinstance(x, list):
        return [stable(i) for i in x]
    if isinstance(x, dict):
        return {k: stable(v) for k, v in x.items()
                if k not in {'commit','cpu_s','wall_s','rss_kib','main_cpu_s',
                             'search_s','bytes','ratio_approx'}}
    return x
for name in ['rank','old','fermat','cover-a','cover-b','cover-f']:
    a, b = [rows(d/(name+'.jsonl')) for d in (w,e)]
    assert stable(a) == stable(b), name
    for row in b:
        if 'body_sha256' not in row:
            continue
        base = w/'f' if name == 'fermat' else w
        path = base / (row['tag']+'-'+row['phase']+'.jsonl.gz')
        with gzip.open(path,'rb') as f:
            next(f)
            assert hashlib.sha256(f.read()).hexdigest() == row['body_sha256'], path
for name in ['structures.json','density.json']:
    assert stable(json.loads((w/name).read_text())) == stable(json.loads((e/name).read_text()))
print("All deterministic fields and 18 certificate body digests match.")
PY
```

`density.py` reads the committed reverse histogram from `structures.json`. The comparison above also checks the newly regenerated reverse histogram. `density.py` uses a fresh forward propagation and rational arithmetic.

### Results

Raw measurements and body SHA-256 values are in [rank.jsonl](rank.jsonl), [old.jsonl](old.jsonl) and [fermat.jsonl](fermat.jsonl). The separate coverage replays are [cover-a.jsonl](cover-a.jsonl), [cover-b.jsonl](cover-b.jsonl) and [cover-f.jsonl](cover-f.jsonl). The two ranked batches reproduce the same 1,935,517 row entries over 1,822,157 distinct integers. Building the main producer took 3.553 CPU s, the binary replay table 9.150 s. Exact comparison of first appearances and cuts raised main process high-water RSS to 436,468 KiB. Coverage setup including untrusted row generation took 13.685, 13.091 and 13.129 CPU s respectively, at up to 238,548 KiB. These costs are shared across each batch, **excluded** from per-target generation and checking times. Memory is process high-water RSS so later rows include earlier allocations.

The main rank phase used 951.29 CPU s plus 0.33 s child CPU (953.26 s elapsed). The legacy phase used 17.99 s plus 43.93 s child CPU (62.11 s elapsed, 27,040 KiB parent peak). The Fermat phase used 58.13 s plus 0.30 s child CPU (58.49 s elapsed, 436,080 KiB peak). Coverage phases together used about 189.3 CPU s. The remaining numerical work is in the constructions table.

**Ranked search.** Tags p and q refer to 193707721 and 761838257287. Tags m refer to Mersenne exponents, f to Fermat subset bit masks (§8). Calls count expanded subproblems and exclude immediate bound or cache returns. Unique counts distinct expanded integers. Visits count candidate splits before any further pruning. Records include prime proofs. All lengths are gzip bytes. Times are CPU seconds for generation, acceptance and rejection.

| Tag | v | Calls | Unique | Sum visits | Product visits | Records | Bytes | Gen | Rank + | Rank − | Cover + | Cover − |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p | 58 | 21 | 21 | 74 | 476 | 22 | 592 | 0.0024 | 0.0051 | 0.0042 | 0.1107 | 0.1295 |
| q | 84 | 569 | 449 | 2,189 | 5,833 | 546 | 6,496 | 0.0657 | 0.0539 | 0.0523 | 0.1416 | 0.0953 |
| m40 | 82 | 86 | 82 | 266 | 6,421 | 102 | 1,666 | 0.0197 | 0.0589 | 0.0551 | 0.1437 | 0.1388 |
| m50 | 103 | 1,464 | 1,208 | 4,805 | 85,493 | 1,531 | 19,189 | 0.3035 | 0.8064 | 0.6581 | 0.2670 | 0.2706 |
| m61 | 127 | 83,553 | 62,174 | 307,489 | 2,720,532 | 78,652 | 1,100,092 | 11.8729 | 24.2501 | 24.8503 | 4.7082 | 5.4907 |
| m67 | 140 | 196,554 | 134,408 | 707,916 | 19,450,946 | 173,209 | 2,571,252 | 77.1820 | 130.2207 | 137.5511 | 27.3689 | 28.8927 |
| m68 | 141 | 113,606 | 78,870 | 398,180 | 12,380,897 | 102,525 | 1,511,815 | 36.1718 | 92.1734 | 86.6064 | 17.9210 | 18.1681 |
| m69 | 144 | 202,026 | 135,044 | 726,716 | 17,780,223 | 174,549 | 2,626,186 | 73.2000 | 121.4211 | 118.0483 | 19.0703 | 20.7451 |
| f64 | 129 | 290 | 252 | 834 | 146,515 | 325 | 5,191 | 0.5588 | 2.0574 | 2.0752 | 0.2782 | 0.2675 |
| f65 | 132 | 437 | 349 | 1,290 | 202,985 | 466 | 7,106 | 0.5986 | 2.1040 | 2.4569 | 0.3487 | 0.3582 |
| f66 | 134 | 667 | 542 | 2,060 | 261,588 | 742 | 10,370 | 0.8287 | 3.5093 | 2.9142 | 0.4339 | 0.4615 |
| f67 | 137 | 903 | 697 | 2,828 | 337,780 | 964 | 13,548 | 1.0555 | 3.4892 | 4.3955 | 0.6737 | 0.6212 |
| f68 | 138 | 1,359 | 1,095 | 4,373 | 257,049 | 1,521 | 22,256 | 1.1819 | 3.5427 | 3.2533 | 0.5099 | 0.5560 |
| f69 | 141 | 1,683 | 1,261 | 5,547 | 325,432 | 1,754 | 25,788 | 1.2375 | 4.0749 | 4.1576 | 0.5799 | 0.6444 |

The M67 line includes the alternative-root search. The initial bound alone took 64.940 CPU s and expanded 183,369 calls on 126,234 integers. The 123 nonunit sums at 140 have minimum checked lower score 141 in both replays. The rank-only floors for M61, M67, M68 and M69 were 118, 130, 132 and 134. Exactness still required the remaining claims.

**Legacy comparison on this host.** Times include complete certificate generation or the indicated standalone replay. The legacy call counter has the same expansion convention, with a different initial budget.

| Tag | v | Calls | Records | Bytes | Gen | v2 + | v2 − | Strict + | Strict − |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p | 58 | 1,352 | 2,397 | 18,308 | 0.0707 | 0.1000 | 0.0854 | 0.0797 | 0.0671 |
| q | 84 | 32,485 | 34,747 | 316,924 | 2.0983 | 1.4679 | 1.1329 | 1.0833 | 1.0276 |
| m40 | 82 | 23,811 | 25,933 | 238,892 | 2.2240 | 1.7312 | 1.7014 | 1.7007 | 1.7108 |
| m50 | 103 | 141,178 | 149,925 | 1,432,310 | 13.1787 | 8.1120 | 7.8949 | 7.9736 | 7.9360 |

**Other finite computations.** [structures.json](structures.json) contains the indices and costs, exponent scans, digit histograms and residue tables. [density.json](density.json) records the exact forward check. The latter was a separate process.

| Part | Scope | CPU s | Wall s | Peak KiB |
|---|---|---:|---:|---:|
| cole | Two trial-division scans and 65 Lucas–Lehmer steps | 0.0830 | 0.0831 | 12,160 |
| fibonacci | 3,130 term candidates and 68 target lists | 0.9114 | 0.9124 | 12,672 |
| exponent | Two recurrences through 262,144, both expanded on 135 targets | 3.6763 | 3.6808 | 21,396 |
| blocks | Four bases, 5,242,840 states in the largest run | 1.4119 | 1.4130 | 44,484 |
| modular | Six moduli, budgets 1–144 | 17.1327 | 17.1542 | 44,484 |
| density | 1,769,472 digit costs, three rational inequalities | 1.2825 | 1.2867 | 17,068 |

For the larger historical comparison, the [EXP-0008 data](../EXP-0008-mersenne-k62plus/results.jsonl) record 3,068,111 records and 31,187,686 bytes on M61, and 6,957,631 records and 76,850,127 bytes on M67. These older workloads were **not** timed again on this host. Neither old nor new compressed byte counts include implementation code. Rank tables are recomputed by the verifier, so high-water memory and verification time matter as much as the byte count.

### Tests and formal scope

```bash
python3 -m pytest -q
python3 lean/scripts/gen_certificates.py
git diff --exit-code lean/IntegerComplexity/Certificates
(
  cd lean
  lake build
  lake env lean scripts/CheckAxioms.lean
  lake env leanchecker IntegerComplexity.Bounds.M67Short
  lake env leanchecker IntegerComplexity.Certificates.Exp0009
)
```

Tests compare both rank recurrences to full sets through budget 19, coverage to full sets through 18, residue maxima through 17, the budgeted solver to tables through 30,000 on fixed and seeded samples and to Iraids' table. Controls include missing output records, changed targets, invalid prime proofs, nonintegral factors, altered coverage rows and raised claims. Construction tests cover all six orders for base 96, small cross-checks of forward and backward digit recurrences, both numerical sequence expansions through 10,000 and Fermat product masks against the distributive expansion.

**New lines of `#print axioms`** from [CheckAxioms.lean](../../lean/scripts/CheckAxioms.lean), Lean 4.35.0.

```text
'IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_m67_ub140' does not depend on any axioms
'IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_m68_ub141' does not depend on any axioms
'IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_m69_ub144' does not depend on any axioms
'IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_p_ub58' does not depend on any axioms
'IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_q_ub84' does not depend on any axioms
'IntegerComplexity.M67Short.lower' depends on axioms: [propext, Quot.sound]
'IntegerComplexity.M67Short.predecessor' depends on axioms: [propext, Quot.sound]
'IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_f64_ub129' does not depend on any axioms
'IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_f65_ub132' does not depend on any axioms
'IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_f66_ub134' does not depend on any axioms
'IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_f67_ub137' does not depend on any axioms
'IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_f68_ub138' does not depend on any axioms
'IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_f69_ub141' does not depend on any axioms
```

### Conclusions

- `COMPUTATIONALLY VERIFIED` — Both checkers accepted every pinned ranked certificate (14/14) and rejected the corresponding false roots (14/14). Legacy v2 and strict did the same on four controls. Thus the two prime costs are 58 and 84. Each optimal M67 expression ends in a unit addition up to order, its predecessor costs 139 and is additively irreducible. M68 and M69 cost 141 and 144. The six Fermat subproducts cost 129, 132, 134, 137, 138 and 141. The direct 24-term Zeckendorf sum needs at least 1,488 ones. See the report for the arguments linking these finite checks.
- `FORMALLY VERIFIED` — The eleven witness bounds and the short bounds for M67 and its predecessor are covered in [Exp0009.lean](../../lean/IntegerComplexity/Certificates/Exp0009.lean) and [M67Short.lean](../../lean/IntegerComplexity/Bounds/M67Short.lean).
- `OBSERVATION` — M67 compressed to about 1/30 of the historical file size. Large rank setup costs can dominate small targets. Modulus 134 gave the same lower bound as 9 on M67.
- `CONJECTURE` pending independent review — The proposed repunit limit and density arguments in §7. The measured histograms and exact moment inequalities have finite computational evidence.

**Not shown.** No formal equality for M67, M68 or M69, no new exact Mersenne values above exponent 69, no claim of external review, no resolution of H-0003 and no estimate of the full cost of certifying the cover in Lean. Searches over expression grammars produce upper bounds only. No rejection of arbitrary algebraic uses of Zeckendorf expansions follows.

**Follow-ups.** Review the base 96 argument first. Compare a verified cover at M40 to the existing kernel proof, accounting for setup. For H-0003, any single undercut of the cost on a mask between 70 and 127 refutes the next full case.
