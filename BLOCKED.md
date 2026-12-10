# BLOCKED.md — decisions that need the project lead

Branch `claude/exp-0008-mersenne-k62plus-fcs7gl` (EXP-0008). Newest at the bottom. Work continues around every item.

| # | Date | Item | Needs the lead because | State |
|---|------|------|------------------------|-------|
| B-1 | 2026-12-10 | **Premise mismatch: PR #8 is already merged.** The prompt says PR #8 (EXP-0007) is open and must not be based on. `gh api .../pulls/8` returns `closed`, `merged: true`; `origin/main` tip is `21162a6` "Merge pull request #8". | "Do not base on #8" cannot be honoured literally: it is part of `main`. I branched from the current `origin/main`, as instructed, and touch nothing of EXP-0007. | Info only; no action blocked. |
| B-2 | 2026-12-10 | **Branch name.** The prompt names `exp/EXP-0008-mersenne-k62plus`; this session may push only to `claude/exp-0008-mersenne-k62plus-fcs7gl`. | Session push restriction. The remote branch already existed and equalled `main`. | Using the `claude/...` branch. |
| B-3 | 2026-12-10 | **Scaling-measurement scope** (see the EXP-0008 README §Plan): see README for whether the gen+check measurements for k = 55..61 were reduced to save CPU. | Budget decision inside the approved 6 CPU-h. | See README. |
| B-4 | 2026-12-10 | **`git push` is refused (HTTP 403): "Claude doesn't have GitHub access to Polik9000/integer-complexity-lab"**, although `gh api` reads work. | Fix needs the lead: reconnect GitHub at claude.ai/connect-github and make sure the Claude GitHub App is installed on the repository. | Work continues in local commits on the branch; push retried after each k; the PR (step 6) cannot be opened until this is fixed. |
