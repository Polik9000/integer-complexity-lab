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
