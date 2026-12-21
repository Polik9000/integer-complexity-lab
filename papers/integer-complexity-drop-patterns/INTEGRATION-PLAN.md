# Atlas G integration record and review plan

G continues [PR 30](https://github.com/Polik9000/integer-complexity-lab/pull/30) on `research/structure-atlas-f2-manuscript`. The original paper is preserved at the F2 revision below. Only this paper directory changes. No other branch, review, formalization, evidence register or earlier paper is edited.

## Fixed inputs

| Stage | Commit | Use in G |
|---|---|---|
| [E](https://github.com/Polik9000/integer-complexity-lab/pull/27) | [6dfb0af8a752e8113a3c94cca9c653ac443e9076](https://github.com/Polik9000/integer-complexity-lab/commit/6dfb0af8a752e8113a3c94cca9c653ac443e9076) | Mathematical baseline, including the revised low block and uniform threshold. |
| [F1](https://github.com/Polik9000/integer-complexity-lab/pull/28) | [7cb9e724e8e45d32d3c8d6db29a5c04af90d56dd](https://github.com/Polik9000/integer-complexity-lab/commit/7cb9e724e8e45d32d3c8d6db29a5c04af90d56dd) | Review of E compared against F2, including the erratum in the review. |
| [F2](https://github.com/Polik9000/integer-complexity-lab/pull/30) | [81d6c29439bb827f5fb1bb4db325c33e237d4bbb](https://github.com/Polik9000/integer-complexity-lab/commit/81d6c29439bb827f5fb1bb4db325c33e237d4bbb) | Starting manuscript. Its independent drafting preceded consultation of F1. |
| [F3](https://github.com/Polik9000/integer-complexity-lab/pull/29) | [3d8bf168b33fd57cdf6f79aa94b84076b9866d49](https://github.com/Polik9000/integer-complexity-lab/commit/3d8bf168b33fd57cdf6f79aa94b84076b9866d49) | Exact Lean sources and checks. |
| F4 | Project lead's account only | Four recommendations examined mathematically. No other text or verdict inferred. |
| [F5](https://github.com/Polik9000/integer-complexity-lab/pull/31) | [9d346cb7d8ec2bba4f0563eb237d692ef7e00340](https://github.com/Polik9000/integer-complexity-lab/commit/9d346cb7d8ec2bba4f0563eb237d692ef7e00340) | Target formulation, derivation, export checks, comparison and trust limits. |

## Decisions

* Retain the analytic argument and its sharper constants wherever sound. Document the two proof routes separately in [PROOF-CHANGES.md](PROOF-CHANGES.md) and [FORMALIZATION.md](FORMALIZATION.md). Maintain one manuscript. The [brief](referee/BRIEF.pdf) is a short introduction to that paper.
* In [REVIEW-RESPONSE.md](REVIEW-RESPONSE.md) distinguish previously addressed points, current changes, limitations and recommendations that concern other branches. Keep the primary focus on the fixed family with the entire stable tail.
* Reproduce from pinned commits in a disposable checkout. A checkout of the paper alone does not include the two Lean inputs. Keep standard repository CI distinct from replay of these commits.
* Keep all claims about machine checking tied to the pinned versions. A change to a theorem, its hypotheses, checker options or the low-block arithmetic warrants a fresh comparison.

## Following a human report

1. Preserve the paper commit, PDF digest and scope actually read. For each objection record the first contested implication, affected hypotheses, evidence and consequences.
2. Reopen both proof routes for a failure in common premises. Assess the single-drop proposition separately for failures confined to the multistep argument. Test suggestions against the actual quantifiers and give a reasoned response.
3. For any revised text, align formulas, cross-references, the formal map, examples and Czech notes. Rebuild and inspect both PDFs. Record any new mismatch with pinned Lean statements rather than silently changing the evidence.
4. Refresh the [priority comparison](PRIORITY.md), especially the announced work on $q3^k+r$. Attribute any overlap. Assess human contributions, understanding and responsibility before a decision on authorship.

No review decision is preselected. Nothing in this plan authorizes external contact, submission, registration of a DOI, public posting elsewhere or a merge.
