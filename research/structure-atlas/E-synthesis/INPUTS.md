# Evidence boundary and immutable inputs

All paths below are under `research/structure-atlas/` at the linked Git objects. All six PRs were separate from the common base [3a50dea](https://github.com/Polik9000/integer-complexity-lab/commit/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8) on inspection. The synthesis is based on that main revision. It does not import the other branches.

| PR | Directory at the reviewed revision | Git commit | Use |
|---|---|---|---|
| [#21](https://github.com/Polik9000/integer-complexity-lab/pull/21) | [A-data](https://github.com/Polik9000/integer-complexity-lab/tree/70d0c6226ec4da40e581334ff473f6e300f90d73/research/structure-atlas/A-data) | `70d0c6226ec4da40e581334ff473f6e300f90d73` | Audited release and original builders |
| [#21](https://github.com/Polik9000/integer-complexity-lab/pull/21) | [A-data](https://github.com/Polik9000/integer-complexity-lab/tree/be62968b4f8f72be71a4f5ee2d9fd34628e4d4ab/research/structure-atlas/A-data) | `be62968b4f8f72be71a4f5ee2d9fd34628e4d4ab` | Later validation and documentation, not the audit target |
| [#22](https://github.com/Polik9000/integer-complexity-lab/pull/22) | [B-audit](https://github.com/Polik9000/integer-complexity-lab/tree/c847aec7416d14e6d1ba49b5699003cedb3f62a4/research/structure-atlas/B-audit) | `c847aec7416d14e6d1ba49b5699003cedb3f62a4` | Admissions, independent checks and negative controls |
| [#23](https://github.com/Polik9000/integer-complexity-lab/pull/23) | [C-patterns](https://github.com/Polik9000/integer-complexity-lab/tree/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns) | `48f5a47259b9461bbab543cc8df6df4474949af7` | Statements, proofs, observations, original code and correction target |
| [#25](https://github.com/Polik9000/integer-complexity-lab/pull/25) | [D1-proof-audit](https://github.com/Polik9000/integer-complexity-lab/tree/341dba200f205173b58237f4d283787fe52e4a29/research/structure-atlas/D1-proof-audit) | `341dba200f205173b58237f4d283787fe52e4a29` | Reconstruction, thresholds, stability checks and divisor objection |
| [#24](https://github.com/Polik9000/integer-complexity-lab/pull/24) | [D2-adversarial](https://github.com/Polik9000/integer-complexity-lab/tree/cafce77bd9bbd53f113382dae5c5787a876f637f/research/structure-atlas/D2-adversarial) | `cafce77bd9bbd53f113382dae5c5787a876f637f` | Alternative separation proof, attacks, regressions and counterexamples |
| [#26](https://github.com/Polik9000/integer-complexity-lab/pull/26) | [D3-priority](https://github.com/Polik9000/integer-complexity-lab/tree/14f494b13ad7597f17dce659a85aeb3f89c2d93d/research/structure-atlas/D3-priority) | `14f494b13ad7597f17dce659a85aeb3f89c2d93d` | Priority assessment, primary-source leads and unresolved coverage |

## What changed in A

**COMPUTATIONALLY VERIFIED** by object resolution, ancestry, path comparison and hashing. The audited A commit is the parent of `8e440e6`, followed by `be62968`. The latter two touch 16 paths in total relative to the audit target. The A JSON, JSONL and CSV files, SQL schema, compact C builder, core arithmetic and algorithms are unchanged. In both trees the SHA-256 digests are

| File | SHA-256 |
|---|---|
| MANIFEST.json | `73dba8f1e84ccd843c425e55f65933cd68d667c31302ff3f34d33c5fb9e75bbb` |
| inputs.json | `f40383a641b2e3b5b8650e115d6f9e4381542709b60f880962bcd5127337d96b` |

The revision checks run parameters against the release, schema and views, whole input hashes before local reconstruction, canonical ledger digests and integer types in certificate claims. It also documents defects rounded for display, the historical checksum seed and the difference between archive witnesses and complete lists. These address B's examples of locally consistent corruptions. A's own post-audit replay covered 3 of 9 runs, 7 of 22 generated files. Identity of stored fingerprints alone does not establish a fresh rebuild of all nine. B's preflight must use the original tree. The later tools have a separate set of pins.

## Scope retained from B

* The pure dense range includes all unordered optimal root operations through 1,000,000. The 400,000,000 range is for costs and four flags. For a root list beyond the dense range one must re-enumerate the individual target or limit the assertion to observed witnesses.
* Of 739 sparse keys above one, only 606 have a B minimum. Another 66 have A claims without independent B confirmation of the minimum and 67 are intervals. Partial root lists do not exclude alternatives. B replayed 35 of 66 historical pairs. No claim here upgrades the rest.
* The two last-place display discrepancies at 517,634 and 813,086 do not enter any decision. Use integer inequalities. The original short checksum is a legacy variant. Use SHA-256 for identity.
* None of these databases, lower certificates, finite experiments or previous referee verdicts is an input to the mathematical proof of the trajectory theorem. The E correction is a separate finite computation. Historical status registers and manuscripts stay unchanged.
