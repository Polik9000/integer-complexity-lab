# EXP-0007 — Generator, loader and linter: security and provenance design

Scope: the untrusted pipeline certificate → `lean-cert/scripts/gen_kpilot.py` → data files + generated Lean →
`ICLCert/KPilot/Load.lean` (`kdata_tree`) → kernel. **None of this is in the soundness trust base.** `kcert_sound` and
`kcertF_sound` hold for every pair of trees (FORMALLY VERIFIED, kernel, three standard axioms), and the target `N`, `B`
are written by hand and pinned (`ICLCert/Audit/Target.lean`). What this layer protects:

1. **Identity/provenance.** Without it, "the Lean theorem checks certificate X" is unsupported (round 1, generator
   specialist F-1..F-4: generator v1 silently accepted truncated input, unknown records, floats and booleans).
2. **Resource architecture.** A missing, duplicated or substituted assembly piece can be silently re-evaluated inside a
   join (EXP-0006 D2; EXP-0007 MEASURED, §4 below). Soundness is unaffected; the per-declaration memory bound is not.
3. **Audit integrity.** Generated Lean is code. A generated module can carry an elaborator hook that rewrites theorems
   (adversarial ADV-1, MEASURED) or an `instance` that changes numerals (EXP-0006 A5''). The grammar linter forbids
   both; the out-of-process `AxiomCheck` with pinned types catches the effect.

## 1. Certificate format and the validation rules (derived from the producer, not assumed)

Sources: `algorithms/certificate_emit.py` (producer), `research/EXP-0004-independent-proof-audit/tools/gen_table_free_cert.py`
(table-free driver), spec `research/2026-11-25-certificate-architecture.md` §4, strict checker `check_lower_strict.py`.

| Rule | Why (source) |
|---|---|
| UTF-8, one JSON object per line, newline-terminated; no blank lines, no CR, no duplicate keys, no floats/NaN/Infinity; integers must be JSON integers (`type(x) is int`, so `true` is rejected) | emitter writes `json.dumps(rec, separators=(",", ":")) + "\n"`; strict checker rejects floats |
| line 1 = header with exactly `{type, version, target, claim_gt, table, generator}`; `version == 1`; `target` a canonical decimal string ≥ 2; `claim_gt` int ≥ 0 | emitter `__init__` |
| `table == {T: 1, sha256: sha256([0,1]), format: "uint8, index v = ‖v‖, v=0 unused"}` | table-free driver; the Lean tables contain **no** base table, so T > 1 certificates cannot be checked by this pipeline (rejected rather than silently mis-checked) |
| prime record: exactly `{type,p,a,q}`; `p ≥ 2^16`; `2 ≤ a < p`; `q` non-empty, strictly increasing, each a known prime (trial division below 2^16, else an **earlier** prime record), each dividing `p − 1`, together factoring it completely; Lucas conditions hold; ≤ 64 q's, each < 2^64 | emitter `_prime` (only `p ≥ SMALL`, `a` from 2 upward, `qs = sorted(factorize(p-1))`, records before use); `unpack 64` in `Core.lean` |
| claim record: exactly `{type,m,j,f}`; `2 ≤ m ≤ target`; `0 ≤ j < 3·bitlen(m)`; `f` non-empty strictly increasing `[p, e]` pairs, `1 ≤ e ≤ bitlen(m)`, `p` known prime earlier, `∏ p^e = m`; ≤ 32 pairs, numbers < 2^64 | emitter `claim`; `j < 3·bitlen(m)` because ‖m‖ ≤ 3·log₂ m < 3·bitlen(m) for m ≥ 2, so a larger j is a false claim (and it bounds `3**j`, generator specialist F-5); `e ≤ bitlen(m)` bounds `q**e` (F-6); `m ≤ target` (F-7) |
| end record: exactly `{type, records}`, last line, `records` = number of prime + claim records (header and end not counted) | emitter `close()` (`count=False` for header and end) |
| the last claim is `(target, claim_gt)` | spec §4: "The last claim must be G(target, claim_gt)" |
| unknown `type`, a second header, anything after `end`, truncated gzip | rejected (spec; truncation guard) |

**Duplicates.** A repeated prime with identical `(a, q)` is counted and ignored; a conflicting one is rejected. A repeated
claim must have the identical factorization (unique factorization: two different valid ones cannot exist), and the
**largest j is kept**. *Why this is sound:* the Lean side trusts no table entry; every entry is re-checked
(`kcert_sound`), so dropping a smaller duplicate cannot add an unchecked fact. *Why it is complete:* in the streaming
checker, a claim for `m` was accepted using `LB(v)` for parts `v < m` at that point in the file; the table stores, for every
`v`, the largest `j` anywhere in the file, so `lbK G m v ≥` the streaming `LB(v)`, and every rule is monotone in `lb`.
`--checker fast` additionally raises `j` to `jcube(m) = max{j : 3^j < m^3}` when smaller (a claim the cube rule proves;
`claimChkF` checks it with one comparison); this makes a table hit at least `λ(m)`, which `lbF` relies on for
completeness (not for soundness).

On any violation the generator writes **nothing** and exits 2 (`REJECTED line N: …`). Output directories are only
written if they contain nothing but files the generator itself produces (stale generated files are removed).

Tests: `tests/test_kpilot_generator.py` — 40 rejecting mutations of the committed k=20 certificate (header, types,
ranges, factorizations, Pratt, duplicates, end record, truncation, raw-JSON tricks, option/path checks, review findings
F-5..F-9), plus positive tests (byte-identical regeneration of K20; duplicate handling).

## 2. Provenance manifest and its integrity model

`data/kp/<NAME>/MANIFEST.json` (schema `icl-kpilot-manifest/1`), deterministic (sorted keys, no timestamps, relative paths;
byte-identical across Python 3.11–3.13, hash seeds and locales — generator specialist, MEASURED):

- `generator`: path, version (`2.0.0`), SHA-256 of `gen_kpilot.py`;
- `arguments`: the exact argument vector; `layout` (layout, checker, chunk/slice/budget parameters);
- `input`: path, SHA-256 of the file bytes, size, SHA-256 of the decompressed content, header target/claim_gt/generator,
  record statistics (prime, claim, duplicate counts);
- `statement`: `N`, `B` (= claim_gt + 1) that the hand-written statement must prove;
- `tables`: claims, primes (Pratt / small), leaves, modules, estimated kernel ms;
- `toolchain`: `lean-toolchain` text and SHA-256, `lake-manifest.json` SHA-256, Mathlib revision;
- `files`: every generated data file and every generated Lean file with SHA-256 and size.

`SHA256SUMS` lists every file of the manifest **plus `MANIFEST.json` itself** (`sha256sum -c` from `lean-cert/`).
**Integrity model.** SHA-256 is the authoritative content identity. The chain is: git commit → `SHA256SUMS` (committed) →
`MANIFEST.json` and every generated file. The hand-written trusted sources (definitions, soundness proofs, loader,
statements, pinned targets, lakefile, toolchain pins, audit scripts) are pinned separately in `lean-cert/TRUSTED.sha256`,
checked by CI and by the audit script; a change to any of them must update the pin in the same commit, so it is visible
in review. These files protect against *accidental* drift and make a change visible; they do not protect against someone
who can push to the branch and edit the pins (that needs branch protection / review, a repository-settings decision for
the lead). **Not recorded** (by design, to keep the manifest deterministic): repository commit, host, time — the audit
log records them.

**FNV-1a-64 stale-data guard** (in every `kdata_tree` line): byte count + FNV of the data file, checked when the data
module is elaborated. It is a *stale-build* guard, not a security mechanism: FNV is not collision-resistant, and Lake does
not re-elaborate `Data.lean` when only a data file changes (adversarial ADV-5 and generator specialist F-12, MEASURED), so
the guard fires only on a rebuild of the data module. The audit therefore always (i) checks SHA-256 and (ii) starts from
a clean build. EXP-0007 made the guard **mandatory** in the loader.

## 3. Loader hardening (`ICLCert/KPilot/Load.lean`)

Meta code: it decides which tree a constant denotes (soundness holds for every tree) but could in principle bypass the
kernel, which is why the audit replays with `leanchecker` and an external checker. EXP-0007 changes (none needed for
soundness; they narrow what a generated module can make the loader do):

- the size + FNV guard is mandatory (ADV-6);
- the path must be `data/kp/<NAME>/{G,P}_dddd.txt` with an alphanumeric `NAME` (ADV-6: any path was readable);
- each line must be exactly `k a b`, single spaces, canonical decimal (generator specialist F-19: `String.toNat?`
  accepted `1_0`, `007`); keys must strictly increase;
- the unused `kdata_list` command was removed.

Unchanged: the constructed term (raw literals, balanced BST) is the same, so kernel work is identical.

## 4. Generated-module linter (`scripts/lint_kpilot.py`)

Layers:
1. **Provenance**: manifest schema; the two output directories hold exactly the manifest's files + `MANIFEST.json` +
   `SHA256SUMS` (no extras, no symlinks, no subdirectories); SHA-256 and sizes; `SHA256SUMS` is exactly the listing.
2. **Data**: canonical `k a b` lines; strictly increasing keys within and across leaves; counts equal the manifest.
3. **Grammar (allow-list, not deny-list)**: every statement of `Data.lean`, `M_*.lean` and `Assembly.lean` must match
   exactly one rule of a fixed grammar for its layout (imports, the `GENERATED` comment, `open ICLCert.K`, `kdata_tree`,
   `.split` routing definitions, the root definitions, piece theorems with `by decide +kernel`, slice theorems and chains,
   joins, root theorems, and only `set_option maxRecDepth 100000` / `set_option maxHeartbeats 400` where generated).
   Identifiers are built from `ICLCert.KPilot.<NAME>` and fixed suffixes, so look-alikes (e.g. Cyrillic letters) fail;
   non-ASCII characters other than `⟨⟩` (cost layout) are rejected. A deny-list scan (`axiom`, `sorry`, `native_decide`,
   `implemented_by`, `extern`, `unsafe`, `instance`, `notation`, `macro`, `elab`, `syntax`, `run_cmd`, `#eval`,
   `attribute`, `initialize`, `open … in`, `debug.`, `Lean.`, any other `set_option`, …) runs in addition.
4. **Structure (assembly completeness)**: guard values equal the real files; each table's routing tree uses every leaf
   and every routing node exactly once, in key order, with pivot = first key of the right subtree; every leaf has exactly
   one completion theorem with the right check function; slice chains are `s0..s(k−1)` once each, in order, with
   `k = ⌈entries/slice⌉`, the manifest's slice size, `take` on all but the last; `Assembly.lean` imports every chunk
   module once and has exactly one join per routing node whose pivot, children and piece arguments equal that node's.
5. **`--regen`**: re-runs the generator with the manifest's arguments in a temporary directory (after validating that the
   manifest's input path is `data/certs/<file>`, fixing generator specialist F-15) and byte-compares every file.
6. **`--statement FILE`**: the hand-written statement has the expected 5-statement shape, uses `kcert_sound` /
   `kcertF_sound` on this dataset's root pieces, and proves exactly the manifest's `(N, B)`.

Tests (all with the manifest re-hashed after the mutation, so the grammar/structure layer must catch it): skipped,
duplicated, swapped and substituted pieces; wrong pivot (join or data); a leaf used twice; root pointing at a subtree; wrong
check function; path escape and other-table path; removed guard; `axiom`, `sorry`, `native_decide`, `instance`,
`set_option debug.skipKernelTC`, extra `import Lean`, `run_cmd`, comment-smuggled axiom, homoglyph name, `open … Evil`,
`macro`; a skipped slice, changed slice size, changed `take`; an extra file; unhashed and re-hashed data changes; a
consistent forgery that only `--regen` detects; the cost layout; the statement check.

**What the linter protects and what it does not.** It protects the *resource architecture* and *provenance*. It is
**not** part of the soundness argument, and it does not replace the kernel replay (`leanchecker`, catches skipped kernel
checks such as `-Ddebug.skipKernelTC`, ADV-2), the external checkers on an export, or the out-of-process pinned-target and
axiom check (catches statement rewrites, ADV-1).

## 5. Lean-side assembly guard (cost layout)

Measured on K20 (`tools/neg/Asm*.lean`, duplicated piece in the join for `GT0`; MEASURED, this session):

| Statement form | Options | Outcome |
|---|---|---|
| `allB … = true` (legacy) | defaults | elaborator error `maximum recursion depth` after 13.5 s |
| `allB … = true` | `maxRecDepth 100000` (as in sliced legacy modules) | heartbeat timeout after 26 s |
| `allB … = true` | `maxRecDepth 100000`, `maxHeartbeats 0` | **killed by the 7 GB memory cap after 85 s** (re-evaluation of the omitted subtree) |
| `Checked f t` (structure) | defaults or `maxRecDepth 100000` | immediate `Application type mismatch` (3 s total, same as the correct join) |
| correct join, either form | defaults | 3.1–3.6 s for the whole file |

The adversarial reviewer measured the *omitted*-piece variant (silently accepted: 5.34 s in the join vs < 20 ms honest)
and the Lean specialist measured that the kernel honours `maxHeartbeats` (substituted join at cap 1: "(kernel)
deterministic timeout"; correct join passes at 50). The cost layout therefore uses (a) `Checked` pieces, so a wrong piece is
a type error, not an evaluation, and (b) `set_option maxHeartbeats 400` in `Assembly.lean`, so hidden evaluation inside a
join becomes an error. The linter remains the primary guard.

## 6. Residual risks (open)

- Branch protection / code-owner review for `TRUSTED.sha256`, `lakefile.toml`, workflows: repository-settings decision for the lead (not changed).
- A shadow `.olean` earlier on `LEAN_PATH` under `lake env` (ADV-4, MEASURED) can fool `lake env lean` audits; mitigated by
  the clean build in a fresh checkout, `AxiomCheck`'s module/import checks on the pinned target, and the external
  checker (which reads only the export); not fully closed for in-process `lake env` tools.
- The generator holds the whole input in memory (≈ 2–3 GB at k = 61, CONJECTURE, F-22): acceptable on 15 GB; streaming not implemented.
