# Safe integration of PRs #13–#19 and this manuscript PR

Written 19 Dec 2026. **Nothing has been merged.** Merging is the lead's decision.

## Current stack (verified with the GitHub API on 19 Dec 2026)

| PR | Head | Base | Content |
|---|---|---|---|
| #13 | `536c5dd` research/mersenne-root-certificates | main | EXP-0009 (M68, M69, M67 roots) |
| #14 | `5209806` …-a-literature | #13 | A: quota route, certificate 1.329 |
| #15 | `8bdfa20` …-b-constructions | #13 | B: finite bound $r\ge883$ |
| #16 | `8554515` …-d-referee | #13 | D1 blind proof + D2 audit |
| #17 | `62d59f0` …-e-synthesis | #13 | E: synthesis, verifier patch |
| #18 | `37443ea` …-f-d1-audit | #13 | F: audit of 166/125 |
| #19 | `9edd72d` …-g-priority-review | #17 | G: priority review |
| H | this PR, research/sparse-exponents-h-manuscript | #19 | manuscript + merges of #14, #15, #16, #18 + verifier fix |

## Rehearsal done on the H branch
1. Started from #19's head (which contains #13 and #17).
2. Merged #14, #15, #16, #18 with merge commits. The only conflict was `RESEARCH_LOG.md` (F's and G's
   entries for 19 Dec at the same place); resolved by keeping both, F first.
3. Applied E's `fix-certificate.patch` to `research/sparse-exponents/A-literature/certificate.py`
   and added `tests/test_sparse_block_certificate_span.py` (fails on the unpatched checker, passes
   after). Canonical certificate unchanged (SHA-256 `e3e8e0d6…`).
4. Full test suite on the union: all tests pass (see the PR description for the count).

So the union of all seven PRs is consistent, and the A checker is actually fixed on this branch.

## Recommended order (option A: keep each review visible)

Use **"Create a merge commit"**, not squash: the research notes cite exact commit SHAs, and squash
merges would detach them from `main`'s history.

1. Merge **#13** into main.
2. For each of **#14, #15, #16, #17, #18**: edit the PR, change base to `main`, wait for CI, merge.
   Expect the `RESEARCH_LOG.md` conflict on whichever of #18/#19 comes second; keep both entries.
3. **#19**: change base to `main`, CI, merge.
4. **H** (this PR): change base to `main`; its diff then shrinks to `papers/`, the checker fix, the
   regression test and the log entry. CI, merge.

Between steps 2 and 4, `main` contains A's checker without the span test. The canonical certificate
is valid (D2), so no result is affected; only a hand-edited CSV could be wrongly accepted. If you
prefer to close that window, cherry-pick commit "Enforce the potential span in A's certificate
checker" onto #14 before merging it.

## Option B: one merge
Retarget only H to `main` and merge it; it contains everything. Then close #13–#19 with a comment
"merged via #H". Faster, but the individual PRs will show as closed, not merged. Not recommended.

## After merging
- Update `RESULTS.md`/`RESEARCH_QUESTIONS.md` for RQ-9 only after the lead decides how to label the
  theorem (suggested: `PROVEN` as an implication from a `COMPUTATIONALLY VERIFIED` finite input,
  with a note "no human review yet").
- Do not change CLAUDE.md status rules for this.
