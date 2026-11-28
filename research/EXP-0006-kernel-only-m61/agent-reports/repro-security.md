# EXP-0006 — Reproducibility and security review (role: repro-security)

Date 2026-11-28. Repository state: `main` = `44b35bf` (clean checkout; nothing edited). Scratch: `SCRATCH/agentwork/repro-security/`.
CPU used for my own experiments: about 35 s (gen_lean_data 26.3 s, leanchecker 3.3 s, skipKernelTC demo 1.3 s, small cert regeneration < 5 s).

## 1. Provenance chain of the k=61 lower-bound data (end to end)

| Step | Artifact | Hash / check | Who checks it | Result (this session) | Status |
|------|----------|--------------|---------------|-----------------------|--------|
| 1 | `algorithms/c/complexity_table.c` built with `gcc -O2` | no hash of the binary or of gcc | nobody | built by coordinator in `WORK/` | — |
| 2 | 10^8 table `table_1e8.bin` | SHA-256 `34dbc4da4f105ff7cc01942a6d7b491efba5bceee44bbad87fb0540e461b38f6` | **automatic** (`sha256sum -c` in `run_tablefree.sh`, `set -e`) | OK (log line, and I re-hashed it: identical) | MEASURED |
| 3 | trivial table `[0,1]` | SHA-256 `b413f47d…8d2` | **automatic** in script, and passed to both checkers which re-hash it | OK | MEASURED |
| 4 | `gen_table_free_cert.py` → `tablefree_k61.jsonl.gz` | gz SHA-256 now `693d9d49bd67d76744e6344d9872d982aaed9e66423af4e4ad38f5762edc1da4` (differs from earlier runs, expected: header `generator.commit` = `44b35bf` and gzip mtime/name) | **none automatic**; body hash only *recorded* in EXP-0004 README §7.3 | 3,068,111 records, 161,681 primes, 234.9 s | MEASURED |
| 4a | body = all bytes after the header line (incl. the `end` record) | SHA-256 `ba70b22d2272b1e469fb255cba154d8fe054819d68d2f311b302d970e82b9f59`, 205,316,419 bytes | manual (I computed it) | **identical to EXP-0004 §7.3** (third independent run producing the same body) | MEASURED |
| 5 | Checkers: `tools/check_lower_strict.py` (pins table SHA) and `certificates/lower/check_lower.py` v2 (`--target --claim-gt --table-sha256`) | output string compared exactly by the script | automatic | `BOTH CHECKERS ACCEPT (table-free)`, 4,079,045 sum checks, 27,764,482 product checks; run wall 493.6 s, 192 MB | MEASURED |
| 6 | `lean-cert/scripts/gen_lean_data.py text … 32` → `chunk_000..031.txt` | concatenated SHA-256 `a562ff007fb281efcd09baf0e427cdf14b7950836eddc704d5d3b8d8b7f56ce2`; per-chunk hashes in `lean-cert/logs/gen_k61.log` | **recorded only** (`logs/sha256.txt`, `gen_k61.log`, README); nothing in Lean or CI checks them | regenerated into `SCRATCH/agentwork/repro-security/k61`: concatenated hash **identical**; 3,068,111 lines, 98,141,241 bytes **identical**; all 32 per-chunk lines (path, record count, bytes, SHA-256) **byte-identical** to `gen_k61.log` after mapping the output directory; on-disk `sha256sum` of each chunk equals the logged value. MEASURE: wall 26.4 s, cpu 26.3 s, peak 2,598 MB | MEASURED |
| 7 | `ICLCert/M61/Data.lean` `include_str` the chunks; `Native.lean` checks via `native_decide` | none | — | not re-run (not my task) | — |

Additional checks:
- `lean-cert/logs/sha256.txt`: all 22 per-file hashes (lakefile, manifest, toolchain, every `.lean` file, scripts) match the working tree at `44b35bf` (MEASURED).
- Committed generated files are reproducible: `ICLCert/Data/K20.lean`, `K24.lean`, `K30.lean` regenerated with `gen_lean_data.py terms` from the committed `data/certs/k{20,24,30}.jsonl.gz` are **byte-identical**; `data/k{20,24,30,40}/chunk_000.txt` regenerated in text mode are **byte-identical** (MEASURED).
- `.lake/packages/*` HEAD revisions equal every `rev` in `lake-manifest.json` (9 packages), all clean worktrees; `lean --version` = 4.35.0 commit `eb6cafb7290e` (MEASURED).

Provenance defects found (none affects soundness, see §2):
1. `gen_lean_data.py` docstring promises `--target N --claim J` validation; the code does not implement it (it only prints header target/claim). MEASURED (code read). Harmless for soundness because the statement is hand-written in `Native.lean`, but the documentation is false.
2. The certificate header says `generator.code = "algorithms/exact_single.py"`, but the driver is `research/EXP-0004-independent-proof-audit/tools/gen_table_free_cert.py` (which imports `exact_single`). `generator.commit` is `git rev-parse --short HEAD`, which does not record a dirty tree. Metadata only. MEASURED.
3. The chunk hash `a562ff00…` and body hash `ba70b22d…` are never checked automatically: a reader of the Lean build cannot tell from the build which data was used. MEASURED.
4. gcc version and the compiled table binary are not recorded/hashed; only the table output is (sufficient, since the table is hint-only — see §2).
5. Committed `.gz` files under `lean-cert/data/certs/` carry gzip mtime and original file name (`k20.jsonl`); no personal data, but they are not byte-reproducible. The EXP-0005 corpus gz files have mtime 0 (good). MEASURED.
6. CI (`.github/workflows/ci.yml`, job `lean-cert`) *prints* `#print axioms` but does not fail on an unexpected axiom; it uses the Mathlib binary cache (`use-mathlib-cache: true`) and does not replay with `leanchecker`. MEASURED (file read).

## 2. What is in the trust base of a kernel-only theorem

Target statement: `theorem lowerBound : IntegerComplexity.LowerBound (2^61 - 1) 127`, with `LowerBound n k := ∀ e : Expr, e.eval = n → k ≤ e.ones` (`IntegerComplexity/Basic.lean`).

**In the trust base (soundness depends on them):**
- The Lean 4.35.0 kernel (C++), i.e. the `lean` binary actually used, and the three axioms. If the build is replayed with an independent checker, the trust shifts to "the kernel OR the replay checker is right" (see below).
- The *meaning* of the statement: `Expr`, `Expr.eval`, `Expr.ones`, `LowerBound`, and the literals `2^61 - 1`, `127` — i.e. `IntegerComplexity/Basic.lean` plus the hand-written theorem line. A reviewer must read these.
- Every **imported .olean that is not re-checked**. Lean does not re-typecheck imported declarations when loading `.olean` files (UNVERIFIED from memory, but consistent with `LeanChecker.lean` existing precisely to replay them; `replayFromImports` loads oleans and calls `Kernel.Environment.replay`). Therefore **the Mathlib binary cache (`lake exe cache get` / `use-mathlib-cache: true`) is in the trust base** unless the oleans are rebuilt from source or replayed with `leanchecker`. Same for the `ICLCertCore`/data oleans of any build we did not watch.
- **The elaboration process of every module in the import closure, unless replayed.** MEASURED in this session (`SCRATCH/agentwork/repro-security/skiptc/src/Bad.lean`, core `import Lean` only): a module containing
  `set_option debug.skipKernelTC true in run_cmd liftCoreM <| addDecl (.thmDecl {name := `bad, type := False, value := True.intro})`
  then `theorem bad' : False := bad` **compiles with rc 0, writes an .olean, and `#print axioms bad'` says "does not depend on any axioms"**. `leanchecker -v Bad` on that olean **rejects** it (`True` expected to have type `False`, rc 1). Consequence: `#print axioms` is *not* a sufficient audit when generated (or any) modules can run metaprograms or set options; a kernel replay is.

**Not in the trust base (only needed for reproduction / completeness):**
gcc, `complexity_table.c`, the 10^8 table, `gen_table_free_cert.py`, `exact_single.py`, CPython, gzip, both Python checkers, `gen_lean_data.py`, `ICLCert.parse`, the chunk data and all hashes of it. Reason: `checkCert_sound` is proved for all `N B chunks` (`Sound.lean:318`), so any data either makes the kernel evaluation return `true` (and then the hand-written statement holds) or the proof fails. PROVEN-by-the-design (the soundness theorem is kernel-checked: `#print axioms ICLCert.checkCert_sound` = propext, Classical.choice, Quot.sound, `logs/build_axioms.log`).

**Precise answer: does a wrong hash or a malicious generator threaten soundness?**
- If generated files are **pure data** (string literals or term definitions of `List Rec`, no commands other than `def`, no options, no attributes, no macros/elab/run_cmd/`#eval`, no `axiom`, no `instance`/notation), and the statement lives in a hand-written module: a wrong hash or a malicious generator threatens **only completeness** (and wastes compute). CONJECTURE-strength for "pure data cannot affect soundness" — it follows from the kernel checking the final theorem and from `checkCert_sound` being universally quantified, but it relies on the data module not changing the meaning of names used by the statement (it cannot redefine existing constants; a new `instance` or `notation` could in principle change how the statement *elaborates* — hence the whitelist).
- If generated files are **arbitrary Lean** (as in any architecture with many generated declarations/modules: A and B), a malicious or buggy generator **does threaten soundness** at the elaboration level: it can use `debug.skipKernelTC`, `run_cmd`, `addDecl`, `@[implemented_by]`, `@[extern]`, `native_decide`, `axiom`, `sorry`, or `macro_rules` that change what `decide`/`rfl` mean in later modules. Some show up in `#print axioms` (`sorryAx`, custom axioms, `native_decide`'s `ax`, `Lean.ofReduceBool`); `skipKernelTC` does **not** (MEASURED above). Mitigation is mandatory: a syntactic whitelist on generated files **and** an independent kernel replay (`leanchecker`) of the final module's whole environment.
- Hashes are therefore a **reproducibility/identity** tool (which data was proved; can a third party rebuild it), never a soundness tool. Recording them is required by CLAUDE.md §4/§6; checking them automatically only protects against silent drift (e.g. CI testing different data than the release).

## 3. Proposed policy for a kernel-only architecture with many generated modules

**3.1 Separation of hand-written and generated code**
- One hand-written, reviewed module `ICLCert/M61/Kernel.lean` containing exactly the headline: `theorem M61.lowerBound_kernel : IntegerComplexity.LowerBound (2^61 - 1) 127 := …` built from the last checkpoint lemma plus `checkCert_sound`-style glue. The statement text is pinned: CI greps for the exact line and fails if it changes without a matching `RESULTS.md` change.
- Generated modules live under `ICLCert/M61/Gen/` and are produced only by `scripts/gen_*.py`. Each starts with a fixed header comment `-- GENERATED by <script> <script-sha256> from <input-body-sha256>; do not edit`.
- A **whitelist linter** (Python, strict, `-I`) checks every generated file token-by-token against a tiny grammar: `import ICLCert…` lines, `namespace/end`, `def NAME : T := <literal term>` and `theorem NAME : <checkpoint-statement template> := by decide +kernel` (or whatever the chosen kernel tactic is), with only an allow-listed `set_option maxRecDepth/maxHeartbeats` form. Forbidden anywhere: `set_option debug`, `axiom`, `sorry`, `native_decide`, `ofReduceBool`, `implemented_by`, `extern`, `unsafe`, `partial` (unless whitelisted), `macro`, `syntax`, `elab`, `notation`, `instance`, `attribute`, `run_cmd`, `run_tac`, `#eval`, `open … in` beyond a fixed list, `include_str` to paths outside `data/`. The linter is in the review scope (it is cheap to read).

**3.2 What to commit and what to hash**
- Commit: generators, the linter, the hand-written statement module, `lakefile.toml`, `lake-manifest.json`, `lean-toolchain`, a `MANIFEST.sha256` with one line per generated file and per data file, plus the input certificate body hash and the concatenated hash.
- Do **not** commit the ~100 MB data or tens/hundreds of generated modules if they exceed a sane size (repo bloat), *unless* their total compressed size is small (< ~20 MB). If not committed: publish them as a release asset (needs the lead's approval, CLAUDE.md §10) and keep the manifest committed. Prefer committing a single deterministic `.tar` (sorted, `--mtime=0 --owner=0 --group=0 --numeric-owner`) hash rather than relying on gzip bytes.
- Hash the **certificate body** (bytes after the header line), not the gz file: the gz differs by mtime, name, and the header's commit field (MEASURED three times). Better: make the generator stop putting volatile fields into the stream or emit `gzip -n`/mtime 0, so the whole file is reproducible.
- Record and hash the generator output deterministically: no timestamps, absolute paths, dict-order dependence, or machine-dependent chunk sizes in generated files; chunk boundaries are a pure function of (record list, chunk parameter). `gen_lean_data.py` already satisfies this (MEASURED byte-identical across runs for k20/24/30/40/61).

**3.3 CI checks (in order; cheap first)**
1. `cmp` of definition copies (exists).
2. Regenerate *small* generated files (k20, k24, mutants) and `git diff --exit-code` (as the `lean/` job already does for upper-bound certificates). For k61, regenerate the manifest only if the data are available (manual or a scheduled job with approval for the compute).
3. Run the whitelist linter on every generated file; `sha256sum -c MANIFEST.sha256`.
4. Build the kernel target(s) that fit CI resources.
5. **Fail** (not just print) on axioms: a small Lean script or log grep asserting `#print axioms` of the headline equals exactly `[propext, Classical.choice, Quot.sound]` (or a subset).
6. **`lake env leanchecker <HeadlineModule>`** (the toolchain ships `leanchecker`, `leanchecker-paranoid`, `lean4lean`, `nanoda_bin`, `leanexport` in `ELAN_HOME/toolchains/leanprover--lean4---v4.35.0/bin/` — MEASURED by listing; `lake env leanchecker -v ICLCert.Sound` ran here in 3.4 s, 2.8 GB, rc 0). Note: without `--fresh`, `leanchecker M` replays only the constants *new in M* against imported environments (MEASURED by reading `LeanChecker.lean`: `replayFromImports` replays `parts[...].constants` of that module). So run it over **every** module in the closure (`leanchecker` with no args checks the package's modules per the manifest — UNVERIFIED, from the source's `getCurrentModule`), or `--fresh` on the headline module for a full replay including Mathlib (cost unknown — CONJECTURE: large; measure before committing to it). For the release (not every PR), add one independent checker (`nanoda_bin` or `lean4lean` via `leanexport`) as a second kernel; then soundness needs both kernels to be wrong in the same way.
7. Mathlib cache: PR CI may use the binary cache for speed; the **release check** must either build Mathlib from source at the manifest rev or run `leanchecker` over the Mathlib modules actually imported (the import closure of `ICLCert/Sound.lean`: `Mathlib.NumberTheory.LucasPrimality` and dependencies), so no unchecked olean is in the trust base. Record which one was done next to the result. Minimise Mathlib imports in the kernel path (core-only checkpoint modules; Mathlib only in `Sound.lean`) to shrink this cost.

**3.4 Evidence status rule**
The headline may be labelled `FORMALLY VERIFIED` only when: kernel build passes with no `native_decide`/`sorry`/custom axiom, axiom list asserted, generated files passed the linter, and `leanchecker` replay of the full import closure (or Mathlib built from source + replay of our modules) passed, with logs and hashes committed. Otherwise use "kernel-checked, oleans from cache" and say so.

**Weaknesses of this proposal (explicit):**
- `leanchecker` reuses the same C++ kernel code as `lean` (UNVERIFIED from memory; it calls `Kernel.Environment.replay`, which is the same kernel). It defends against elaborator-level bypasses (MEASURED) and corrupted oleans, not against a kernel bug. Only `nanoda`/`lean4lean` give kernel diversity, and their performance on ~30 M kernel reductions is unmeasured.
- Full `--fresh` replay may cost as much as the original kernel run (tens of CPU-hours for the planned architecture) — it doubles the expensive computation; needs its own plan (CLAUDE.md rule 11).
- The whitelist linter is new trusted-for-review code; it must be kept small and tested with adversarial files (e.g. the `Bad.lean` above must be rejected).
- Release assets are public; publishing needs the lead's approval.

## 4. CLAUDE.md rule 9 scan (lean-cert, EXP-0004, EXP-0005, certificates/lower — tracked files)

Grepped all tracked text files for home/user paths (`/home/`, `/Users/`, `/root`, `/tmp/`, Windows paths), e-mail addresses, GitHub/OpenAI-style tokens, `api_key`, `password`, private-key headers; decompressed and grepped all tracked `.gz`; read gzip headers.
- No credentials, tokens, e-mail addresses or personal data found. MEASURED.
- Only path hit: `research/EXP-0004-independent-proof-audit/README.md:126` uses `/tmp/exp4` as an example work directory — generic, no user name. Acceptable.
- Logs already replace the work directory by `WORK/` (`gen_k61.log`). Good.
- gzip headers of `lean-cert/data/certs/k{20,24,30,40}.jsonl.gz` hold an mtime and the bare file name `kNN.jsonl` — not personal data, but non-reproducible bytes (suggest `gzip -n`).
- Untracked `.lake/packages/*/.git/logs/HEAD` contain a bot identity `Claude <noreply@anthropic.com>` — not tracked, ignored by `.gitignore` (`lean-cert/.lake/`). Fine.
No rule-9 violation found.

## MEASURE lines relied on
- `MEASURE cmd='bash research/EXP-0004-independent-proof-audit/tools/run_tablefree.sh WORK' rc=0 wall=493.6s user=491.4s sys=0.9s maxrss=192MB` (coordinator's run; log `WORK/tablefree.log`)
- `MEASURE status=ok rc=0 wall=26.4s cpu=26.3s peak_tree_rss=2598MB cmd='python3 -I scripts/gen_lean_data.py text WORK/tablefree_k61.jsonl.gz SCRATCH/agentwork/repro-security/k61 32'`
- `MEASURE status=ok rc=0 wall=3.4s cpu=3.3s peak_tree_rss=2847MB cmd='lake env leanchecker -v ICLCert.Sound'`
- `MEASURE status=ok rc=0 wall=0.8s cpu=0.7s peak_tree_rss=1546MB cmd='lean -o …/skiptc/out/Bad.olean …/skiptc/src/Bad.lean'` (output: `'bad'' does not depend on any axioms`)
- `MEASURE status=ok rc=1 wall=0.8s cpu=0.6s peak_tree_rss=1348MB cmd='leanchecker -v Bad'` (output: `True` … expected to have type `False`)

## Round 2

Scope: primary pilot (`lean-cert/ICLCert/KPilot/*`, `scripts/gen_kpilot.py`, `scripts/sample_k61.py`, `data/kp/*`, uncommitted
`.gitignore` and `ICLCert/CI.lean` diffs) and the adversarial reviewer's §3 checklist. CPU used in round 2: about 10 s.
Scratch: `SCRATCH/agentwork/repro-security/laketrack/` (a core-only Lake project).

### R2.1 Lake does not track files read at elaboration time — neither `IO.FS.readFile` nor `include_str` (MEASURED)
Experiment (Lake + Lean 4.35.0, core only): module `T.A` uses a copy of the `kdata_tree` pattern (`IO.FS.readFile "data/a.txt"`
in a `command_elab`, then `addDecl`) and proves `a = 6`; module `T.B` has `include_str "../data/b.txt"` and proves `b = "6\n"`.
1. `lake build` → all built, rc 0.
2. Change both data files to `7`, `lake build` again → **"Build completed successfully", nothing rebuilt** (0.2 s). The oleans now
   claim `a = 6` / `b = "6\n"` while the files on disk say 7.
3. `rm -rf .lake/build && lake build` → both `T.A` and `T.B` **fail** (`decide` proved the proposition is false). 
4. Running `lean T/A.lean` from another working directory → `no such file or directory … data/a.txt`: `readFile` resolves against
   the **process cwd** (Lake happens to use the package root); `include_str` resolves against the source file.
This settles the adversarial reviewer's g2 (UNVERIFIED there) and applies to the *existing* `ICLCert/M61/Data.lean` too.
Not a soundness issue (each olean was kernel-checked against the data it read), but a provenance one: after any regeneration
the build output may silently describe *old* data, and `SHA256SUMS` then describes files that were not the ones checked.
It is already happening in the working tree: `.lake/build/lib/lean/ICLCert/KPilot/Gen/K30/Data.olean` is dated 22:43 while
`data/kp/K30/G_0000.txt` and `Gen/K30/Data.lean` were rewritten at 23:20 (MEASURED by `ls`; whether the content changed I
cannot tell — that is exactly the problem).

### R2.2 Other findings on the pilot
- **Soundness**: I agree with the primary that the loader is not trusted for soundness *as written*: `Load.lean` only parses
  numbers and calls `addDecl` (kernel-checked unless `debug.skipKernelTC` is set — config/CLI review covers that). Generated
  `Gen/*` files contain only `kdata_tree`, `noncomputable def … := .split …`, `theorem … := by decide +kernel` and `allB_split`
  /`all_of_take_drop` terms; grep over `ICLCert/KPilot` (excluding `Load.lean`) for `sorry|axiom|native_decide|set_option debug|
  run_cmd|#eval|instance|macro|elab|implemented_by|extern|unsafe` found nothing (MEASURED). Statements `K20/K30/K40.lean`
  are hand-written. But the docstring claim "`#print axioms` on the final theorem would show any" is false in general
  (round 1 `Bad.lean`; adversarial A1/A2/A7) — fix the wording.
- **`kdata_tree` reads any path** written in a generated file (absolute, `..`, outside the repo). Harmless for soundness;
  for reproducibility the whitelist must constrain it: `^kdata_tree ICLCert\.KPilot\.[A-Z0-9]+\.[GP]c[0-9]{4} "data/kp/[A-Z0-9]+/[GP]_[0-9]{4}\.txt"$`.
- **Hashes**: `data/kp/K{20,30,40}/SHA256SUMS` match the files now (MEASURED, `sha256sum -c`). But they cover only the data
  text files: not the input certificate, not the generator command line/parameters (GCHUNKS, PCHUNKS, per-module, SLICE,
  SLICEFROM are nowhere recorded), not the generated `.lean` modules, not the generator's own hash. `gen_kpilot.py` also does
  not validate header/end records (unlike `gen_lean_data.py`): a truncated certificate silently gives a smaller table
  (completeness only). `data/kp/S61/` has no SHA256SUMS and `bands.json` does not record the seed (MEASURED: 0 hits).
- **Rule 9**: no `/tmp`, `/home`, `/root`, e-mail or token in `ICLCert/KPilot`, `data/kp`, `gen_kpilot.py`, `sample_k61.py`
  (MEASURED). Generated headers use only the basename of the input. `S61` data and modules are git-ignored by the pending
  `.gitignore` diff — correct, keep them out. Lake `.trace` files contain absolute paths (`ELAN_HOME/...`) but `.lake/`
  is ignored; never paste Lake trace/`-v` output into committed logs without replacing paths by `WORK/`/`TOOLCHAIN/`.
- `sample_k61.py` / `Gen/S61`: not a proof step, labelled so in the source; fine as a timing record if the README gives the
  exact command, seed, input body hash `ba70b22d…` and says "timing only". It is reproducible (seeded `random.Random`,
  deterministic iteration — CONJECTURE, I did not rerun it).
- CI (`ICLCert/CI.lean` diff) builds `KPilot.K20`; this relies on Lake's cwd being `lean-cert/` (true for
  `lake-package-directory: lean-cert`) and on a cold cache (true in CI), so CI is not affected by R2.1, but local builds are.

### R2.3 What I require before committing the pilot
1. `experiments/EXP-0006-*/README.md` with the exact `gen_kpilot.py` command lines (all 5–7 args) per K, the SHA-256 of the
   input `data/certs/k*.jsonl.gz`, the `sample_k61.py` command with seed, and MEASURE lines.
2. Stale-build guard (pick one; the first is cheapest):
   (a) the generator writes each data file's SHA-256 **and** byte count into the generated `.lean`
   (`kdata_tree NAME "path" (bytes := 18920)` with the loader checking the byte count, and the SHA-256 in a comment or a
   string the loader compares against a Lean-side hash if one is added). Then regenerating data changes the `.lean` source,
   which Lake does track, and a hand-edited data file fails the loader's check;
   (b) document "always `rm -rf .lake/build/lib/lean/ICLCert/KPilot` before a recorded run".
   Also make the loader resolve the path relative to the source file (as `include_str` does), not the cwd.
3. `SHA256SUMS` extended (or a `MANIFEST.sha256`): input cert, generator script hash, argv, every generated `.lean`, every data file.
4. CI step: regenerate K20 (and K30 if time allows) into a temp dir and `diff -r` against the committed `Gen/K20`/`data/kp/K20`
   (the generator is deterministic — I verified this for `gen_lean_data.py`; not yet for `gen_kpilot.py`, UNVERIFIED);
   `sha256sum -c`; whitelist linter over `Gen/**/*.lean`; fail on any axiom other than the three.
5. Fix the "`#print axioms` would show any" sentence in `Load.lean`.

### R2.4 What I require before a k=61 run
- A plan in `experiments/` and the lead's go-ahead (CLAUDE.md rule 11): ~18 CPU-h build **plus** the replay budget below; disk:
  data olean ≈ 550 MB (brief), text data size and any `leanexport` ndjson size must be estimated first (could be several GB).
- Data and generated modules not committed (size); committed: generator, linter, hand-written statement, manifest with hashes,
  and the derivation `tablefree body ba70b22d… → gen_kpilot argv → data/module hashes`.
- Fresh clone, `git status --porcelain` empty, `rm -rf .lake/build` (R2.1!), plain lakefile, no `-D`, log the exact command.
- A k=40 rehearsal of the *entire* audit pipeline (build + replay + statement check), with costs measured, to extrapolate.

### R2.5 Challenge to the adversarial §3 checklist at k=61 cost
Cost classes (heavy = proportional to the ~18 CPU-h of `decide +kernel` work; brief: the k=20 pilot took 16 s to build and
32.6 s under `leanchecker`, so a replay is ≥ the build):
| Step | Cost | Verdict |
|------|------|---------|
| 1 provenance, 2 config/grep/whitelist, 4 statement pin, 8 record | seconds | **essential** |
| 3 clean build | heavy (= the proof) | **essential**; and R2.1 makes "clean" non-optional |
| 7 structural statement/axiom walk | cheap if run on oleans (`lean --run AxAudit`); if it needs a full `leanexport` of the k=61 closure, cost = export size | **essential**, run on oleans; do not export the whole closure just for this |
| 5 `leanchecker` on light modules (Core/Sound/Load/Basic/Audit + Mathlib closure modules) | light (Mathlib closure cost UNVERIFIED, measure) | **essential** — it is what removes the Mathlib binary cache and A1/A2/A7 from the trust base cheaply |
| 5/6 replay of the **heavy** `Gen` modules | heavy, ×1 per checker | **exactly one is essential**, not four. Choose an *independent* kernel (nanoda or con-leche) for it if its k=40 cost is ≤ ~2–3× the build; it then covers A1/A2/A7 **and** a Lean-kernel bug. Only if that is too slow, use `leanchecker` (same C++ kernel: covers bypasses, not kernel bugs) |
| further heavy replays (`leanchecker-paranoid`, `leanchecker --from-export`, second external checker, `--fresh`) | heavy each | **redundant** at k=61; optional later, e.g. by an outside reviewer |
| 9 negative controls | cheap at k=20/30 | essential **at small k only**; a k=61 negative control in the same pipeline adds another heavy run for no new information (the mutation-rejection property does not depend on k; the native k=61 negative test already exists) |
Disagreement with the adversarial reviewer: their step 6 runs three checkers on the full `final.ndjson` plus step 5 —
that is 4–5× the proof cost (~70–90 CPU-h) and an export whose size is unmeasured. Their own table shows every bypass
(A1, A2, A7) is caught by **any one** kernel replay, and A3/A4/A6 by a whitelist axiom walk (cheap). One heavy independent
replay + cheap light replay + cheap structural walk covers every attack in their table. Remaining exposure after that:
a bug shared by Lean's kernel and the chosen external checker (accepted), and the GMP `Nat` extension (in all checkers).
Agreement: steps 1–4, 7, 8 as written; "build success alone proves nothing"; whitelist not blacklist.

MEASURE lines (round 2):
- `MEASURE status=ok rc=0 wall=2.4s cpu=2.4s … cmd='lake build'` (laketrack, first build)
- `MEASURE status=ok rc=0 wall=0.2s cpu=0.0s … cmd='lake build'` (after changing both data files: nothing rebuilt)
- `MEASURE status=ok rc=1 wall=1.6s cpu=1.6s … cmd='lake build'` (after `rm -rf .lake/build`: T.A and T.B fail)
