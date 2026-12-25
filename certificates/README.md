# certificates/

Upper-bound certificates for integer complexity. A certificate is a JSON file whose `expression`
uses only `1 + * ( )`, evaluates to `n`, and contains exactly `ones` ones. It proves ‖n‖ ≤ ones.
It is **not** evidence about lower bounds or optimality.

```bash
python3 certificates/verify.py            # verify all
python3 certificates/verify.py FILE.json  # verify one
```

Format and workflow: `.claude/skills/complexity-certificate/SKILL.md`. Headline certificates are
also kernel-checked in Lean (`lean/IntegerComplexity/Certificates/`).

| File | n | ones | Provenance |
|------|---|------|-----------|
| `m61/M61-UB127-ICL-PEEL.json` | 2^61−1 | 127 | This repository, EXP-0001 |
| `m61/M61-UB127-BOARD-PR4.json` | 2^61−1 | 127 | Third party: board PR #4 (open), Apache-2.0 |
| `m61/M61-UB150-BOARD-BASELINE.json` | 2^61−1 | 150 | Third party: board baseline, Apache-2.0 |
| `atlas2/ATLAS2-T0001-3P6x38249.json` | 3^6·38249 | 51 | This repository, loop T0001 / EXP-0011 (late drop, step 6) |
| `atlas2/ATLAS2-T0001-3P7x249779.json` | 3^7·249779 | 60 | This repository, loop T0001 / EXP-0011 (late drop, step 7) |
| `atlas2/ATLAS2-T0001-3P8x217697.json` | 3^8·217697 | 63 | This repository, loop T0001 / EXP-0011 (late drop, step 8) |
| `atlas2/ATLAS2-T0003-3x536522243.json` | 3·536522243 | 62 | This repository, loop T0003 (least n with d_1 ≥ 5) |
| `atlas2/ATLAS2-T0004-3P1x683.json` | 3·683 | 23 | This repository, loop T0004 (w((2)) = 683) |
| `atlas2/ATLAS2-T0004-3P1x166571.json` | 3·166571 | 39 | This repository, loop T0004 (w((3)) = 166571) |
| `atlas2/ATLAS2-T0004-3P2x3641.json` | 3^2·3641 | 31 | This repository, loop T0004 (w((0,1)) ≤ 3641) |
| `atlas2/ATLAS2-T0056-H0013-l3-r1-k5.json` | 38·3^5 + 13 | 28 | This repository, loop T0056 (refutes H-0013, r = 1) |
| `atlas2/ATLAS2-T0056-H0013-l5-r1-k7.json` | 254·3^7 + 85 | 40 | This repository, loop T0056 (refutes H-0013, r = 1) |
| `atlas2/ATLAS2-T0056-H0013-l5-l1-4-k9.json` | 335·3^9 + 112 | 48 | This repository, loop T0056 (refutes H-0013, r = 2) |
| `atlas2/ATLAS2-T0056-H0013-l6-l1-3-k9.json` | 767·3^9 + 256 | 51 | This repository, loop T0056 (refutes H-0013, r = 2) |
| `atlas2/ATLAS2-T0056-H0013-l6-l1-3-k11.json` | 767·3^11 + 256 | 57 | This repository, loop T0056 (refutes H-0013, r = 2) |
| `atlas2/ATLAS2-T0059-N4-122.json` | 2^15·(3^10+1)·(3^20+1) | 122 | This repository, loop T0059 (upper bound of R-0405; exact value `CONJECTURE` per B-6) |

## Lower-bound certificates (`lower/`)

`lower/check_lower.py` checks certificates of the form ‖n‖ > j (spec:
[`research/2026-11-25-certificate-architecture.md`](../research/2026-11-25-certificate-architecture.md)).
It uses the standard library only and imports nothing from `algorithms/`. It needs the base table file, and you must state the
statement you expect it to prove (version 2, after the EXP-0004 audit):

```bash
python3 -I certificates/lower/check_lower.py CERT.jsonl.gz TABLE.bin \
    --target 2305843009213693951 --claim-gt 126 --table-sha256 <SHA-256 of TABLE.bin>
```

The verdict line is `ACCEPTED: ||target|| > claim_gt  (table sha256 …)`. Anything else, or exit code ≠ 0, means rejected.
Hardening record: [`experiments/EXP-0005-checker-hardening/`](../experiments/EXP-0005-checker-hardening/).

| Certificate | Claim | Size | SHA-256 (gzip) | How to get it |
|-------------|-------|------|----------------|---------------|
| M61-LB126-cert-v1 | ‖2^61−1‖ > 126 | 13.17 MB gzip, 1,121,887 records | `4f286d15…46135752` | Not committed (size). Regenerate with `experiments/EXP-0003-independent-verification/run_cert.sh` (~5 min). |

Together with `m61/M61-UB127-*.json`, this gives ‖2^61−1‖ = 127, `COMPUTATIONALLY VERIFIED` with a checkable
certificate. It is not `PROVEN` (see RESULTS R-0007).
