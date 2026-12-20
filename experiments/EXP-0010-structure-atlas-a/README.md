# EXP-0010 · Structure Atlas A

2026-12-20 · [RQ-2, RQ-8, RQ-9](../../RESEARCH_QUESTIONS.md) and general integers.
Base `3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8`. The lead authorized
90 CPU minutes, one core, 2 GiB RAM. Medium ceiling, local sequential
work only. PR #13 uses EXP-0009. No paid runs, M128 search or Lean rebuild.

Can the existing dense DP support *all* optimal unordered root splits?
Can we expose sparse witnesses with independently checked provenance?

1. Audit the source trees. For the sparse pilot, check the four committed
   lower certificates against pinned targets with both checkers. Regenerate
   the small old comparison and ranked proofs from the isolated PR #13
   snapshot. Compare body hashes and require rejection after raising the
   root together with its external pin. Use the independent cover checker.
   Extend the cheap replay to the remaining M20..69 only within budget.
   Save progress per target. No reliance on solver agreement for exactness.
2. Run two unpruned 10,000 pilots, then 100,000 and one million with
   independent checks on root coverage and factors. Include negative tests.
   If cheap, reproduce the historical byte tables and selected counts
   without materializing large relational outputs. Keep at most a small
   example in Git. Record actual costs, versions and hashes.
3. No hypothesis or status edits. The [research directory](../../research/structure-atlas/A-data/)
   holds the commands, report, scope limits, data and manifest for this experiment.

First command from the repo root, with a read-only checkout of
`536c5ddab793c271b338a2e0a3aad023664e9319` in `$P13` and fresh work space:

```bash
A=research/structure-atlas/A-data
python3 "$A/replay.py" "$P13" "$WORK/proofs"
```

## Outcome · 2026-12-20

The [commands](../../research/structure-atlas/A-data/README.md),
[measured runs](../../research/structure-atlas/A-data/MANIFEST.json),
[coverage and resource accounting](../../research/structure-atlas/A-data/COVERAGE.md),
[report](../../research/structure-atlas/A-data/REPORT.md) and
[proof of enumeration](../../research/structure-atlas/A-data/SCHEMA.md)
are part of this experiment record. No new general conjecture was proposed.

| Part | Code revision or result |
|---|---|
| Replay driver and input pins | `766e4c9b33a6d27616c1ebf3331bc426383a335f` |
| Dense generation | `1291dc979c69ba24f76752288ff674ad8e2de7e6` |
| Compact pass and audit | `faa91aa86d409db6c4bee04da61f0752ea20f468` |
| Prime check, sparse index, stronger overlap and missing-root checks | `40a1069ab649f3967e8bf3f5f09b0f99a4579734` |
| Environment | Debian 13, Xeon Platinum 8370C, one core, 2 GiB ceiling, CPython 3.12.16, SQLite 3.55.0, GCC 14.2.0. |
| Reference | All costs and unordered root sets through 10,000 by unpruned DP. Two pilots, identical SQLite and byte files. |
| Full structure | 4,275,220 root splits through 1,000,000. Build and check used 278.508 CPU s. |
| Wide layer | Through 400,000,000 in 251.269 CPU s including recurrence and flag checks. The cost bytes match EXP-0001. No wide per-number split lists on disk. |
| Sparse | Pinned upper and lower evidence, checked optimal subtrees and explicitly separate upper-only recipes. See the per-target [ledger](../../research/structure-atlas/A-data/lower.jsonl). |

The finite results are `COMPUTATIONALLY VERIFIED`. The efficiency of one
representation does not imply a bound for unrestricted large inputs.
Historical Lean statuses remain scoped to their original proofs.
No full Lean rebuild, new M128 search or change to the status register.
