# Safe integration of PRs #13–#19 and this manuscript PR (#20)

Revision 2, 20 Dec 2026. **Nothing has been merged.** Merging is the project lead's decision;
this file is a plan, and none of its steps has been carried out on the PRs themselves.

## Current stack (checked with the GitHub API on 20 Dec 2026; all open, none merged)

| PR | Head | Base branch | Content |
|---|---|---|---|
| #13 | `536c5dd` research/mersenne-root-certificates | main | EXP-0009 (M68, M69, M67 roots) |
| #14 | `5209806` …-a-literature | #13 | A: quota route, certificate 1.329 |
| #15 | `8bdfa20` …-b-constructions | #13 | B: constructions, finite bound $r\ge883$ |
| #16 | `8554515` …-d-referee | #13 | D1 blind derivation + D2 audit |
| #17 | `62d59f0` …-e-synthesis | #13 | E: synthesis, checker patch (as a file, not applied) |
| #18 | `37443ea` …-f-d1-audit | #13 | F: audit of 166/125 |
| #19 | `9edd72d` …-g-priority-review | #17 | G: priority review |
| #20 | research/sparse-exponents-h-manuscript (head: see the PR) | #19 | manuscript + merges of #14, #15, #16, #18 + checker fix |

## Rehearsal done on the #20 branch
1. Started from #19's head (which contains #13 and #17).
2. Merged #14, #15, #16, #18 with merge commits. The only conflict was `RESEARCH_LOG.md` (F's and G's
   entries for 19 Dec at the same place); resolved by keeping both, F first.
3. Commit `c7d64ecf6ba4e065575720e7f0d81f38ae840feb` applies E's `fix-certificate.patch` to
   `research/sparse-exponents/A-literature/certificate.py` (span test) and adds
   `tests/test_sparse_block_certificate_span.py` (3 of its 4 tests fail on the unpatched checker).
   The canonical certificate is unchanged (SHA-256 `e3e8e0d6…`).
4. Full test suite on the union passes (count in the PR description).

## Recommended order (keep each review visible)

Use **"Create a merge commit"**, not squash or rebase: the research notes cite exact commit SHAs.

0. **Before merging #14**, put the checker fix on #14's branch, so that `main` never holds A's
   checker without the span test:
   ```bash
   git fetch origin research/sparse-exponents-a-literature
   git checkout research/sparse-exponents-a-literature
   git cherry-pick -x c7d64ecf6ba4e065575720e7f0d81f38ae840feb
   git push origin research/sparse-exponents-a-literature
   ```
   Rehearsed in a scratch worktree on 20 Dec 2026: the cherry-pick applies cleanly to `5209806`
   and the 4 span tests pass. It was **not** pushed. Later, when #20 is merged, git sees the same
   change on both sides and merges it without conflict; do not apply the patch a third time.
1. Merge **#13** into main.
2. Retarget **#14, #15, #16, #17, #18** to `main` (Edit → base), wait for CI, merge each.
   Expect the `RESEARCH_LOG.md` conflict on whichever of #18/#19 comes second; keep both entries.
3. Retarget **#19** to `main` (after #17 is merged), CI, merge.
4. Retarget **#20** to `main`; its diff then shrinks to `papers/`, the checker fix (already present
   if step 0 was done), the tests and the log entries. CI, merge.

## Option B: one merge (not recommended)
Retarget only #20 to `main` and merge it; it contains everything. GitHub may then show some PRs as
merged automatically (when a PR's head becomes reachable from its base branch) and leave others
open, depending on their base branches; the exact outcome was not tested. The individual
reviews would be harder to follow.

## Checks after each merge
- `python3 -m pytest -q` on `main` (CI does this).
- After the last merge: `python3 -I papers/mersenne-binary-weight/code/verify_drift.py`,
  `python3 -I papers/mersenne-binary-weight/code/trees.py`,
  `python3 -I research/sparse-exponents/F-d1-audit/verify.py`, and
  `python3 -m pytest -q tests/test_sparse_block_certificate_span.py`.

## After merging
- Update `RESULTS.md`/`RESEARCH_QUESTIONS.md` for RQ-9 only after the lead decides how to label the
  theorem (suggested: `PROVEN` as an implication from a `COMPUTATIONALLY VERIFIED` finite input,
  with the note "AI checks only, no human review yet").
- Do not change the CLAUDE.md status rules for this.
