# BLOCKED.md — decisions that need the project lead

Branch `claude/exp-0008-mersenne-k62plus-fcs7gl` (EXP-0008). Newest at the bottom. Work continues around every item.

| # | Date | Item | Needs the lead because | State |
|---|------|------|------------------------|-------|
| B-1 | 2026-12-10 | **Premise mismatch: PR #8 is already merged.** The prompt says PR #8 (EXP-0007) is open and must not be based on. `gh api .../pulls/8` returns `closed`, `merged: true`; `origin/main` tip is `21162a6` "Merge pull request #8". | "Do not base on #8" cannot be honoured literally: it is part of `main`. I branched from the current `origin/main`, as instructed, and touch nothing of EXP-0007. | Info only; no action blocked. |
| B-2 | 2026-12-10 | **Branch name.** The prompt names `exp/EXP-0008-mersenne-k62plus`; this session may push only to `claude/exp-0008-mersenne-k62plus-fcs7gl`. | Session push restriction. The remote branch already existed and equalled `main`. | Using the `claude/...` branch. |
| B-3 | 2026-12-10 | Scaling-measurement scope: was it reduced? | — | RESOLVED: no reduction; all of k = 55..61 were measured with every tool (cheaper than feared). |
| B-4 | 2026-12-10 | **`git push` is refused (HTTP 403): "Claude doesn't have GitHub access to Polik9000/integer-complexity-lab"**, although `gh api` reads work. | Fix needs the lead: reconnect GitHub at claude.ai/connect-github and make sure the Claude GitHub App is installed on the repository. | RESOLVED 2026-12-10: the lead reconnected GitHub; branch pushed. |
| B-5 | 2026-12-14 | **Next step needs the lead:** (a) go on beyond k = 69? One certified k costs ≈ 87 CPU-min at k = 68 and ≈ 9 CPU-h at k = 75 (extrapolated), which is outside the approved 6 CPU-h; (b) certificates larger than 50 MB (k ≥ 66) are not committed, a release asset would publish them (rule 10); (c) reading Iraids et al. 2012 Observation 2 and the definition of H from the source. | Budget, publication and literature check. | (c) RESOLVED 2026-12-14: source read (`research/lit-Iraids2012.md`, R-0207). (a), (b) open. |
| B-6 | 2026-12-14 | **Label inconsistency:** R-0201 gives k = 40..61 `COMPUTATIONALLY VERIFIED` on two implementations without a lower-bound certificate, while EXP-0008 labels the same kind of evidence at k = 68, 69 `CONJECTURE` (R-0204). | Which rule should apply is a label policy for the lead; R-0201 was not changed (out of scope). | RESOLVED 2026-12-14: the lead delegated the choice; rule adopted in CLAUDE.md §4 and option (B) run: k = 40..54 certified (13.7 CPU-min), R-0201 consistent. |

Not touched, as instructed: PR #8 content, `lean/`, `lean-cert/`, k = 61 in Lean, branch protection, repository settings; nobody was contacted.
