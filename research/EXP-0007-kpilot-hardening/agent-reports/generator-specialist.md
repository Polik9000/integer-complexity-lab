# EXP-0007 round 1: Python and generator specialist report

Role: audit of `lean-cert/scripts/gen_kpilot.py` and `lean-cert/scripts/sample_k61.py`, the pipeline from certificate to
Lean data. Scratch: `/tmp/claude-0/agents/generator-specialist/`. Nothing in the repository was changed except this file.

**Two generator versions.** When I started, `gen_kpilot.py` was the committed EXP-0006 version (sha256 `e4aeb526…`,
commit `e6ea44d`, called **v1** below). At 07:45 UTC another process replaced it in the working tree with an
uncommitted "hardened" version 2.0.0 (sha256 `1c0a7e5f…`, **v2**), and added `scripts/lint_kpilot.py`
(sha256 `fb716854…`, **lint**) and `MANIFEST.json` files. I audited both: v1 is what produced the committed data, and
v2 is what will be used next. Copies are in `gens/gen_v1.py`, `gens/gen_v2.py` and `gens/lint_v1.py` in my scratch directory.

## 1. Summary

- v1 is a **non-validating** generator (MEASURED, 48 mutations). It ignores the header, the end record and the record
  count. It accepts truncated plain-text input, records after `end`, unknown record types and duplicate JSON keys. It
  silently converts floats, bools and strings (`m = 12.9` becomes 12, `j = 99.5` becomes 99, `j = true` becomes 1), and the
  last duplicate prime record wins. Soundness is not affected (`kcert_sound` holds for every tree), but **the claim
  "the Lean proof checks certificate X" was not supported by v1**. A file that the strict checker rejects can
  produce tables that the kernel accepts.
- v2 rejects all of those inputs (MEASURED, same suite: 0 silent acceptances among the v1 cases). Its legacy output is
  byte-identical to the committed K20/K30/K40 files, including MANIFEST.json and SHA256SUMS. Remaining v2 gaps: no
  bound on `j`, no bound on `m`, and no exponent guard before `q ** e`. These cause a generator hang (MEASURED: 60 s
  timeout on one line) or kernel-cost blow-ups. Other gaps: `nan` budgets and non-canonical paths are accepted, so the
  manifest depends on how the path is spelled.
- Output is deterministic (MEASURED): Python 3.11/3.12/3.13, `PYTHONHASHSEED` 0/1/random/12345/7, and locales
  C/C.utf8/POSIX all give byte-identical output trees. The Python FNV-1a-64 matches the published test vectors, and the
  Lean `fnv1a64` gives identical values on the same vectors and on a committed data file (MEASURED with `#eval`).
- An independent decoder (my own code, Lean-side `unpack 64`/`pairs` semantics) checked the committed K20/K30/K40 tables
  against the certificates: 0 mismatches. Each G table contains the target with `j = claim_gt`, and max m = target
  (MEASURED).
- The stale-data guard only runs when `Data.lean` is re-elaborated. A data-only change under an up-to-date `.olean` is
  not detected by Lake (CONJECTURE, see F-12). Integrity rests on SHA-256 plus lint, not on FNV.
- `lint --regen` takes paths from MANIFEST.json without validating them. I showed that it writes a file outside its
  temporary directory (MEASURED, F-15).
- The EXP-0006 README reproduce block is stale: `--no-guard` for K40 no longer reproduces the committed files (MEASURED).

## 2. Findings

| ID | Severity | Claim | Label | Location | Suggested fix |
|----|----------|-------|-------|----------|---------------|
| F-1 | audit-integrity | v1 ignores header, `end`, `records` and unknown types. Truncated plain `.jsonl`, wrong target, wrong count, a garbage header and a missing header are all accepted, and the output tables are identical to the baseline. | MEASURED (§3 table) | v1 `load()` lines 38–56 | Fixed in v2 (`validate()`). Keep a regression test (see F-17). |
| F-2 | audit-integrity | v1 accepts records after `end` and a second gzip member. A later `{"type":"claim","m":12,"j":99,…}` **changes the table** (a new j for m=12). | MEASURED | v1 line 41 | v2 rejects records after end, including those in a second gzip member. |
| F-3 | audit-integrity | v1 coerces types silently. `m: 12.9` becomes 12, `j: 99.5` becomes 99 (`"%d" % 99.5`), `j: true` becomes 1, and `m: "1_2"` becomes 12 (Python `int()` accepts `_`). Float primes, bool exponents and string primes are also accepted. These are the F1-class inputs that the spec v2 rules ban. | MEASURED | v1 lines 45–52 | Fixed in v2 (`type(x) is int`, `parse_float` raises). |
| F-4 | audit-integrity | v1 lets the last duplicate prime record win. Bad first + good second gives tables that Lean accepts, but the certificate is invalid under the strict checker. Duplicate JSON keys: the last one wins. | MEASURED | v1 line 52 | Fixed in v2 (conflicting duplicate rejected, duplicate keys rejected). |
| F-5 | resource-architecture | v2 has no upper bound on `j`. `j = 10^7` for m = 12 is accepted (the strict checker rejects it with "j exceeds 3*bitlen(m)"). In the kernel, `decide (3^j < m^3)` and the `sumsFrom` guard compute `3^j`. j ≈ 10^10 is a ~2 GB literal, so one line of input causes a kernel/memory DoS. In the cost layout, `claim_cost` also computes `3**j`. | MEASURED (generator accepted); kernel cost CONJECTURE | v2 `validate()` claim branch | Reject `j > 3*m.bit_length()`, as `check_lower.py` line 189 does. |
| F-6 | resource-architecture | v2 has no exponent guard before `prod *= q ** e`. `f = [[2,10**12],[3,1]]` hangs the generator (killed by a 60 s timeout). | MEASURED | v2 `validate()` | Reject `(q.bit_length()-1)*e >= m.bit_length()` before the power, and reject a partial product > m (check_lower.py lines 203–208). |
| F-7 | resource-architecture | v2 does not require `m <= target`. `m = 2^70` (above the k20 target) is accepted into G. No genuine claim exceeds the target: for k = 20/30/40, max m = target (MEASURED). Large m also makes `jcube(m)` (fast checker, O(j²) big-int work) and `claim_cost` divisor enumeration unbounded. | MEASURED | v2 | Reject `m > target`, and cap the divisor count at 2^20 (the check_lower.py rule). |
| F-8 | provenance | v2 accepts `./data/certs/k30.jsonl.gz` and records the spelling as given, so the same input gives a different MANIFEST.json. The same applies to `--layout=cost` versus `--layout cost`, because `arguments` stores raw argv. | MEASURED | v2 `parse_args` | Require `os.path.normpath(cert) == cert`, and record a canonical argument vector rebuilt from the parsed values. |
| F-9 | resource-architecture | v2 accepts `--leaf-ms nan`. All checks `<= 0` are false, so every claim goes into one leaf, the very failure the cost layout exists to avoid. `inf` behaves the same way. | MEASURED (`KN` run: 1 G leaf) | v2 `parse_args` | `math.isfinite(x) and x > 0`. |
| F-10 | provenance | The README reproduce block (`research/EXP-0006-kernel-only-m61/README.md:115`) and the v1 docstring say that K40 is reproduced with `--no-guard`. The committed K40 `Data.lean` carries guard values (commit `26586de`). With `--no-guard`, `Data.lean` differs. Without it, all files are byte-identical. | MEASURED | README §6, v1 docstring | Update the README to the v2 command line, and drop `--no-guard` (v2 already did). |
| F-11 | provenance | `tools/INPUTS.sha256` pins the v1 generator hash `e4aeb526…`. The working tree now has v2, so `sha256sum -c` FAILS on that line. The pinned input `.gz` files themselves still match. | MEASURED | `research/EXP-0006-kernel-only-m61/tools/INPUTS.sha256` | Make the per-dataset MANIFEST.json the provenance record, and keep INPUTS.sha256 historical (say so in its header). |
| F-12 | audit-integrity | The stale-data guard runs only when `Data.lean` is elaborated. Lake's trace for `Data.lean` covers its source and its imports, not files it reads. A change only to `data/kp/*/G_*.txt` therefore leaves the old `.olean` (the old tree) in use, and no error appears in an incremental build. The guard helps only because a genuine regeneration also changes `Data.lean`. FNV-1a-64 is not collision-resistant (64-bit, birthday ≈ 2^32), so the guard is not an integrity check. | SOURCE-READ (Load.lean:12–16) + CONJECTURE for the incremental case (not built, by rule) | `Load.lean` | Make the order explicit: (1) `lint NAME` (SHA-256 of every file) before every audit build, (2) audit builds from a clean `.lake/build` for the generated modules, (3) keep FNV only as a stale-data guard. |
| F-13 | provenance | v1 SHA256SUMS covered only the `.txt` data. It missed the Lean modules, the input, the generator, the arguments, the toolchain, and the stale files that a run with fewer chunks leaves behind. After a K30 run with 4 chunks following a run with 16, 13 stale `G_*.txt` files and `M_0001..3.lean` remained, and the new SHA256SUMS (5 lines) still passed `sha256sum -c`. | MEASURED (`stale/` dir) | v1 lines 88, 150 | v2 fixes coverage and deletes stale generated files (MEASURED: `prepare_dir`), and lint rejects extra files. See §6 for what is still missing. |
| F-14 | provenance | In v2, MANIFEST.json does not bind: (a) the trusted Lean sources the theorem depends on (`Core/Sound/Load/Fast/FastSound.lean`, `ICLCertCore.lean`, `IntegerComplexity/*`, `lakefile.toml`); (b) the hand-written statement `K*.lean` and `Audit/Target.lean`; (c) the strict-checker verdict on the same input; (d) the repository commit. `toolchain` records the *generation* environment, not the build. | SOURCE-READ (v2 lines ~455–480) | v2 manifest | See the schema in §6. |
| F-15 | audit-integrity | `lint --regen` trusts `manifest.input.path`. With `"x/../../esc.gz"`, it copied a file to `<TMPDIR>/../esc.gz`, outside its temporary directory. With an absolute path, it crashed with `SameFileError` (a traceback, not `LINT FAIL`). The lint runs on files from a PR, which are untrusted input. | MEASURED | lint `regen()` | Validate the manifest paths (relative, `normpath` equal, no `..`, under `data/certs/`) before use, and catch all exceptions into `LINT FAIL`. |
| F-16 | cosmetic | The lint regexes use `\d`, which matches Unicode digits. It is safe only because a separate non-ASCII scan exists. The deny-list `\bin\b` would flag a certificate named `in.jsonl.gz`. | SOURCE-READ | lint | Use `re.ASCII`. Make the deny-list advisory only, as the docstring already implies. |
| F-17 | audit-integrity | No CI step regenerates the K20 data or runs the lint. CI builds `ICLCert.CI` (which includes K20) but does not check that the K20 files are a function of `k20.jsonl.gz`. Compare the `lean/` certificates, which have a `git diff --exit-code` step. | SOURCE-READ (`.github/workflows/ci.yml`) | CI | Add: `cd lean-cert && sha256sum -c data/kp/K20/SHA256SUMS && python3 -I scripts/lint_kpilot.py K20 --regen --statement ICLCert/KPilot/K20.lean && git diff --exit-code`. Also add a mutation test (the §3 suite) to `tests/`. |
| F-18 | provenance | `sample_k61.py` does no validation (the same class of problems as v1) and uses `random.Random(seed).sample`. CPython guarantees reproducibility only for `random()` and seeding, not for `sample()`. Python's version is not recorded. It is timing-only, but its output feeds the cost model that v2's cost layout uses. | SOURCE-READ | `sample_k61.py:41–48` | Select by `sha256(seed‖m)` rank, and reuse v2 `validate()`. Record the input content sha, the seed, the script sha and the Python version in `bands.json`. |
| F-19 | cosmetic | The Lean loader accepts more than the generator writes: `1_0` (Lean 4.35 `String.toNat?` accepts `_` separators), leading zeros, several spaces, trailing spaces and blank lines. It rejects `\r`. Sortedness and duplicate keys are not checked; the result fails closed only through BST lookups. | MEASURED (`parseLine` `#eval`) + SOURCE-READ (`Init/Data/String/Slice.lean:976–1020`, `Load.lean:38–65`) | `Load.lean` | Lint already enforces the canonical grammar. Optionally, make `parseLine` require `[0-9]+` without leading zeros and reject non-increasing keys, so the loader agrees with lint. |
| F-20 | cosmetic | v1 crashes with an uncaught traceback on a blank line, a BOM, a JSON array line, a gzip truncation, an empty input (`range() arg 3 must not be zero` in `split_even`) or `per = 0` (ZeroDivisionError). `pack` uses `assert`. Under `python -O`, p = 2^64+13 is silently packed as digits `[13, 2]`, i.e. the claim's factorisation becomes 13². | MEASURED | v1 | Fixed in v2 (Reject, exit 2, explicit range check). |
| F-21 | cosmetic | v2 accepts some inputs that the strict checker also accepts but whose bytes are not canonical: tab or space whitespace, `type` escapes, trailing NUL bytes after the gzip member, and multi-member gzip. `content_sha256` binds the bytes, so this is harmless. | MEASURED | v2 `read_lines` | Optional: require `json.dumps(r, separators=(",",":")) == line` (the producer's exact form). This gives a unique encoding. |
| F-22 | resource-architecture | v2 holds `raw`, `body`, `txt` and `lines` in memory at the same time. Peak RSS was 27 MB on k40 (25,935 records). Linear extrapolation to k61 (3.07 M records) gives roughly 2–3 GB. | MEASURED (k40) + CONJECTURE (k61) | v2 `read_lines` | Stream the input: hash while decompressing, and parse line by line. |

## 3. Counterexamples and commands

Harness: `tools/mutate.py` (run against v1) and `tools/mutate2.py GEN OUTDIR` (run against any generator) in
`/tmp/claude-0/agents/generator-specialist/`. Each mutation copies `k20.jsonl.gz`, edits it, recompresses it, and runs the
generator in its own directory as `python3 -I GEN c.jsonl.gz T 4 1 8` (the input is a relative path, and `lean-toolchain`
and `lake-manifest.json` are copied in for v2). The harness prints the exit code, a hash of the produced `.txt` tables and
the last stderr line. The baseline table hash is `3959993e1138`.

| Mutation (on k20) | v1 | v2 |
|---|---|---|
| no header / garbage header / target "999" | exit 0, tables = baseline | rejected |
| no `end`, `end.records` = 7, half the records removed (gz) | exit 0 (half: different tables) | rejected |
| plain `.jsonl` without end | exit 0 | rejected |
| `{"type":"claim","m":12,"j":99,"f":[[2,2],[3,1]]}` after `end` (same member, or a second gzip member) | exit 0, **tables changed** | rejected |
| `{"type":"comment"}` line | exit 0 | rejected |
| `"m":12.9` / `"m":"1_2"` / `"j":99.5` / `"j":true` | exit 0; 12 / 12 / 99 / 1 | rejected |
| `[[2.0,2],[3,1]]`, `[[2,2],[3,true]]`, `[["2",2],[3,1]]` | exit 0, tables = baseline | rejected |
| `[[2,2],[3,1],[5,0]]` | exit 0; packed value differs, but Lean decodes `[(2,2),(3,1)]` because `pairs` drops an odd tail | rejected |
| `{"m":13,"m":12,…}` (duplicate key) | exit 0 (last wins) | rejected |
| duplicate prime record: bad `a=1` first, good second | exit 0, tables = baseline (Lean would accept) | rejected |
| blank line, BOM, `[1,2]` line, truncated gzip, empty file | traceback | rejected, exit 2 |
| `"j":10000000` for m = 12 | exit 0 | **exit 0** (F-5) |
| `"f":[[2,1000000000000],[3,1]]` | not run | **hangs (killed at 60 s)** (F-6) |
| `"m":1180591620717411303424` (= 2^70 > target), `"f":[[2,70]]`, `"j":0` | exit 0 | **exit 0** (F-7) |
| CRLF, missing final newline | exit 0 | rejected (stricter than check_lower.py, which accepts both) |

The strict checker on the same v2 mutation set: `certificates/lower/check_lower.py` and v2 disagree on the input only for
`j_huge` (checker rejects, generator accepts) and for CRLF / no final newline (generator stricter).

The three committed certificates pass the strict checker:
`python3 -I certificates/lower/check_lower.py lean-cert/data/certs/k{20,30,40}.jsonl.gz triv.bin --target 2^k-1 --claim-gt
{41,62,81} --table-sha256 b413f47d…` returns `ACCEPTED` for each (MEASURED).

The lint path escape (F-15):
```
cd /tmp/claude-0/agents/generator-specialist/rv2     # a copy of lean-cert outputs; v2 as scripts/gen_kpilot.py
mkdir -p x ../tt; echo PAYLOAD > ../esc.gz
# MANIFEST.json with input.path = "x/../../esc.gz"
TMPDIR=$PWD/../tt python3 -I ../gens/lint_v1.py K20 --regen
ls ../tt      # -> esc.gz (PAYLOAD), written outside the TemporaryDirectory ../tt/tmpXXXX
```

The v1 stale-file case (F-13): `python3 -I gen_v1 k30 K30 16 2 5`, then `… K30 4 1 50` in the same directory. This left
18 `.txt` files and `M_0000..3.lean`, while SHA256SUMS listed 5 files and `sha256sum -c` passed.

Determinism (MEASURED). I ran K40 (`64 4 9 24 59`) and K20 in fresh directories under (python3.11, seed 0, C),
(3.12, 1, C.utf8), (3.13, random, POSIX), (3.13, 12345, C.utf8) and (/usr/local 3.13, 7, C). The SHA-256 of the sorted
per-file listing was `78cbe735…38bfb` in all five runs. v1 and v2 legacy output equal the committed K20/K30/K40 files
(`diff -r` is empty, MANIFEST.json and SHA256SUMS included for v2).

FNV test vectors (MEASURED, Python `fnv1a64` from the generator): `""` → `0xcbf29ce484222325`, `"a"` →
`0xaf63dc4c8601ec8c` and `"foobar"` → `0x85944171f73967e8`. These are the published FNV-1a-64 values. `bytes(0..255)` →
4774620800949106213, `b"\xff"*1000` → 16570818846497497565, and `data/kp/K20/P_0000.txt` → (2025, 5366926082844813744),
which equals the value in the committed `Data.lean`. Lean side (SOURCE-READ, `Load.lean:44–45`): `b.foldl (fun h c => (h ^^^ c.toUInt64) * 1099511628211) 14695981039346656037`
over `UInt64`. It uses the same offset basis (< 2^64, so it is represented exactly), the same prime, xor before multiply,
and wrap-around mod 2^64. The comparison `(fnv1a64 bytes).toNat != h` is against the decimal literal that Python writes.
These are equal. **Lean `#eval` (MEASURED,** `lake env lean /tmp/claude-0/agents/generator-specialist/lean/T.lean`,
importing the built `ICLCert.KPilot.Load`): the five vectors give 14695981039346656037, 12638187200555641996,
9625390261332436968, 4774620800949106213 and 16570818846497497565, and `data/kp/K20/P_0000.txt` gives (2025,
5366926082844813744). These are identical to the Python values. In the same run, `parseLine` gave `"1_0 2 3"` → `some (10,2,3)`,
`"1 2 3\r"` → none, `"+1 2 3"` → none, `"007 2 3"` → `some (7,2,3)`, `"1  2   3"` → `some (1,2,3)`, an Arabic-Indic digit
→ none, and `"1_000".toNat?` → `some 1000`. An `#eval` of a loaded tree then hit a Lean compiler panic
("unknown join point", in `#eval` code generation, unrelated to the kernel). The output was cut there, so the
`kdata_tree` error cases were not observed.

## 4. Checked, no problem found

- **Records semantics** (SOURCE-READ `certificate_emit.py:23–32,55` + MEASURED). `records` counts prime and claim
  records and excludes header and end: k20 has 1295 claims + 7 primes = 1302 = `end.records`. The same holds for
  k30 (6542) and k40 (25933).
- **Producer format.** Header keys are `{type, version, target(str), claim_gt, table{T, sha256, format}, generator{code, commit}}`.
  Primes are written only for p ≥ 2^16, with `q = sorted(distinct primes of p−1)` and the smallest witness a ≥ 2, before
  first use. Claim `f` is `sorted(factorize(m).items())`. The last claim is (target, claim_gt), and `end` comes last.
  v2's rules match this, and are stricter than the spec only where the producer never deviates (T = 1 only, `generator`
  required, p < 2^16 prime records rejected, a conflicting duplicate prime rejected even when both witnesses are valid).
  These are acceptable over-restrictions.
- **Table semantics** (MEASURED, my own decoder `tools/xcheck.py`). For K20/K30/K40: the G key set = the set of distinct
  claim m. Each entry equals (max j, f) under Lean's `pairs (unpack 64 fac)`. The P key set = Pratt primes ∪ small
  primes used as factors or q's, with (a, q) as recorded. There are no duplicate keys across leaves.
- **Ordering.** Tables come from `sorted(dict.items())` over int keys. `small` is a set, but it only feeds `setdefault`
  and is then sorted, so hash order has no effect (confirmed by the seed sweep). Leaf pivots are the first key of the
  right chunk, which is correct for `find?` with `Nat.blt key p`.
- **`split_even`.** k is clamped to [1, len]. The chunk count can be smaller than requested (10 items and k = 6 give 5
  chunks). v2 rejects k < 1. The empty-table crash is unreachable in v2, because a valid certificate has ≥ 1 claim.
- **File writing.** v1 text mode with no `newline=` was safe on Linux (the guard values equal the file bytes, MEASURED by
  reproduction). v2 writes bytes in binary mode, builds everything in memory before writing, and checks the NAME
  regex. `prepare_dir` deletes stale generated files and refuses unknown entries (MEASURED: `notes.txt` gives REJECTED).
- **Code injection through the certificate basename** into the `/-! … -/` comment is impossible: a basename cannot contain
  `/`, so neither `-/` nor `/-` can appear. In v1, NAME was unchecked (an operator argument). v2 restricts it to
  `[A-Z][A-Za-z0-9]{0,15}`.
- The lint passes on the committed K20/K30/K40 with `--statement` and with `--regen` (MEASURED). It detects an
  appended duplicate completion theorem (MEASURED).

## 5. Open questions

1. The `kdata_tree` loader edge cases on real files (unsorted keys, a tab, CRLF and a BOM, and a guard with a wrong FNV value)
   were not observed, because the run was cut off after an unrelated `#eval` compiler panic. Expected results from
   SOURCE-READ: unsorted accepted (tree built, lookups wrong); tab → "bad line"; `\r` → "bad line"; BOM → "bad line";
   wrong FNV → "stale or modified data file". `parseLine` and FNV were MEASURED (§3). Scratch file:
   `/tmp/claude-0/agents/generator-specialist/lean/T.lean`. Rerun it without the `#eval …toL` lines.
2. F-12 (incremental build with a data-only change reusing the stale `.olean`) is not measured here, because I was not
   allowed to run `lake build` in the repository. A scratch Lake package with one `kdata_tree` would settle it in about
   1 CPU-min.
3. Should the generator also run the full strict check (sums and products), so that "every record of X is valid" and
   "Lean checked tables(X)" are the same statement? Currently claims superseded by a larger j for the same m (65 in k20)
   are never checked by Lean. This is sound, but the audit wording must say "the kernel checked the derived tables;
   `check_lower.py` checked the full record stream" and record both verdicts in the manifest.

## 6. Proposals

### 6.1 Validation rules a generator must enforce (derived from the producer, spec §4/§5 v2 and check_lower.py)

- **Transport.** gzip, decided by the magic bytes and not by the file name. Any `EOFError`, `BadGzipFile` or CRC error →
  reject. Trailing NUL bytes: reject (v2 accepts them; harmless). Multi-member gzip: allow (the content is validated).
  UTF-8 strict, no BOM, `\n` line ends only, no CR, final newline present, no blank line, nothing after `end`.
- **JSON.** One object per line. Integers only: `parse_float` and `parse_constant` raise, and `type(x) is int` excludes
  bool. More than 4300 digits → reject (the Python default limit; a genuine value has ≤ 20 digits). Duplicate keys →
  reject. Exactly the spec keys per type. Optionally the canonical compact encoding.
- **Header** (line 1 only). `version == 1` (an int). `target` matches `[1-9][0-9]*`, and the value is ≥ 2 and equals the
  expected N given on the command line, never taken from the header alone. `claim_gt` is an int ≥ 0 and equals the
  expected value. `table == {T: 1, sha256: sha256(b"\x00\x01"), format: "uint8, index v = ||v||, v=0 unused"}`.
  `generator` is `{code: str, commit: str}`.
- **Prime.** `p ≥ 2^16` (the producer writes no small records), `2 ≤ a < p`, q non-empty and strictly increasing, each q
  prime (q < 2^16 by trial division, or an earlier record), q's fully factor p − 1, the Lucas conditions hold,
  `len(q) ≤ 64`, every q < 2^64 and p < 2^64 (64-bit packing; p itself is a key and is not packed). A repeated p is
  allowed only if identical.
- **Claim.** `m ≥ 2`, `m ≤ target`, `0 ≤ j ≤ 3·bitlen(m)`. `f` is non-empty with ≤ 32 pairs. p is strictly increasing,
  each p a known prime < 2^64. `1 ≤ e ≤ bitlen(m)`. `(bitlen(p)−1)·e < bitlen(m)` is checked before the power. The
  partial product is ≤ m and the final product = m. Divisor count ≤ 2^20. A repeated m must have the identical f; keep
  the max j.
- **End.** Exactly `{type, records}`, where records = number of prime + claim lines. The last claim is (target, claim_gt).
  The end record is required.
- **Arguments.** Chunk counts are ints ≥ 1. Budgets are finite and > 0. CERT is a normalised relative path. NAME is checked
  against a regex. The output directories contain only generated files.

### 6.2 Provenance manifest (deterministic) and integrity model

Schema `icl-kpilot-manifest/2`, written as `json.dumps(sort_keys=True, indent=1)` with no timestamps, no absolute paths
and no host names:
```
{ schema, dataset,
  input:      {path (normalised), sha256 (compressed), content_sha256 (decompressed), bytes, header (verbatim),
               record_counts {prime, claim, duplicate_claim, superseded}, strict_check: {tool: "certificates/lower/check_lower.py",
               tool_sha256, verdict: "ACCEPTED: ||N|| > J", table_sha256}},
  generator:  {path, version, sha256, python_min: "3.11", canonical_args: {...parsed values...}},
  statement:  {N, B, statement_file: "ICLCert/KPilot/K20.lean", statement_sha256, target_def: "ICLCert.Audit.TargetK20",
               target_file_sha256},
  trust_base: [{path, sha256}] for Core, Sound, Load, Fast, FastSound, ICLCertCore, IntegerComplexity/{Basic,PoC/*},
              Audit/Target.lean, lakefile.toml, lean-toolchain, lake-manifest.json (+ mathlib rev),
  tables:     {claims, primes, pratt_primes, small_primes, G_leaves, P_leaves, modules, per-leaf [{path, entries,
               first_key, last_key, bytes, sha256, fnv1a64}]},
  files:      [{path, sha256, bytes}]  (every generated file except MANIFEST.json and SHA256SUMS) }
```
Integrity model. Nothing inside the directory can protect the manifest, because a hash list cannot vouch for itself.
The chain is:
(1) The git commit (and, for headline results, a tag signed by the project lead) protects MANIFEST.json, SHA256SUMS and
    every file.
(2) Lint checks the files against the manifest, the structure against the grammar, and the statement against the
    manifest.
(3) `--regen` re-derives every byte from the input and the generator, so the manifest is reproducible and not merely
    asserted.
(4) The input is bound by `content_sha256`, and by the strict checker's verdict recomputed in CI for k ≤ 40. For k61 the
    certificate is not committed: record its content hash and the producer command (`run_tablefree.sh`), and re-derive
    it before the headline build.
(5) The kernel replay (`leanchecker`/`nanoda`) protects the meaning. The theorem is restated against `Audit/Target.lean`,
    so a wrong manifest can at worst cause a failure or a mislabelled provenance, never a false theorem.
FNV in `kdata_tree` is only a stale-data guard and is not part of the integrity chain.

### 6.3 Structural linter for generated modules

The best design is **regenerate-and-compare** with no trust in the manifest's paths: parse MANIFEST.json under a strict
schema, validate every path, run the pinned generator in a fresh temporary directory, and byte-compare every file
(the current lint already does this, apart from F-15). A grammar check is the second, independent layer, and it should
be a real tokenizer rather than line regexes:

- Split each file into Lean commands with a tokenizer (comments, strings, identifiers, numerals, punctuation) instead
  of the "two-space continuation" heuristic. Reject any comment other than the single generated doc comment, any
  `/-` nesting, and any character outside ASCII, except `⟨⟩` in the cost layout.
- Accept only these grammars, with full-token match and every identifier resolved against the expected set:
  - Data: `import ICLCert.KPilot.Load` [+ `Fast`]; the doc comment with the manifest basename; `open ICLCert.K`; `kdata_tree NS.Xc#### "data/kp/NAME/X_####.txt" BYTES FNV`
    (BYTES and FNV recomputed from the file); `noncomputable def NS.XT[01]* : KTree := .split PIVOT L R`
    (PIVOT = the first key of the right subtree, computed from the files); `noncomputable def NS.X : KTree := ROOT`.
  - M_####: the exact import and open lines; `theorem NS.Xc####_all : NS.Xc####.allB F = true := by decide +kernel`, where F is one of the two fixed strings; the slice forms, with take/drop
    numbers recomputed from leaf sizes and the manifest; the cost form `theorem … _ok : Checked F NS.Xc#### := ⟨by decide +kernel⟩`.
  - Assembly: imports exactly the soundness module and `M_0000..M_n`; one join per routing node, whose arguments are
    exactly that node's children; one root theorem per table.
- **Must reject:** `axiom`, `sorry`/`admit`, `native_decide`, `implemented_by`/`extern`/`@[…]`/`attribute`, `instance`
  (including `OfNat` overrides, which the adversarial review showed rebind numerals), `notation`/`macro`/`syntax`/`elab`
  or any command-defining construct, `set_option` other than the generated `maxRecDepth 100000` (in particular
  `debug.skipKernelTC` and `maxHeartbeats`), `open … in`, `local`/`scoped`, `#eval`/`run_cmd`/`run_elab`/`#exit`, any
  extra `import`, `namespace`/`section`/`end`, `def`s other than the routing nodes, `theorem`s whose name or type does not
  match a leaf or node, the `kdata_tree (ofnat)` variant, paths outside `data/kp/NAME/`, a duplicate or missing
  declaration, Unicode identifier lookalikes, and any trailing content.
- Also check the hand-written statement module, `K*.lean`: its only content is `kcert_sound NS.P_all NS.G_all (by decide +kernel)`,
  N and B match the manifest, and its result is restated against `Audit/Target.lean`. Lint should also verify that
  `Audit/Target.lean` matches its pinned SHA-256.

## Round 2

Scope: the committed `gen_kpilot.py` 2.0.0 (`c7c857e`), `lint_kpilot.py`, the hardened `Load.lean`, `TRUSTED.sha256`,
`audit_pilot.sh` (working tree, which differs from the commit), the CI python job, the untracked K30F/K40F cost-layout
output, and the adversarial report's ADV-6/8/9. Scratch: `/tmp/claude-0/agents/generator-specialist/r2/`
(`lintmut.py`, `dos/`). No Lean was run in round 2.

### R2.1 Round-1 fixes verified

Diff between the round-1 working-tree v2 and the committed 2.0.0, plus reruns:

| Round-1 | Status | Evidence |
|---|---|---|
| F-5 (no bound on j) | **fixed** for the `3^j` literal: `j >= 3*bitlen(m)` rejected | SOURCE-READ `gen_kpilot.py:230-234`. But see R2-G1. |
| F-6 (`q**e` hang) | **fixed**: `e > bitlen(m)` is rejected before the power, and m ≤ target is checked first. Worst case: q < 2^64, e ≤ 61 at k61 | SOURCE-READ `:242` |
| F-7 (m > target) | **fixed** | SOURCE-READ `:230` |
| F-8 (non-canonical CERT path) | **fixed**: `CERT_RE` plus `normpath` equality | SOURCE-READ `:537` |
| F-9 (`nan` budget) | **fixed**: `math.isfinite` | SOURCE-READ `:534` |
| F-15 (lint `--regen` path escape) | **fixed**: input path and arguments validated before any copy | SOURCE-READ lint `:500-503` |
| F-12 / ADV-5 (stale `.olean`) | **resolved for audits**: `audit_pilot.sh` step 2 does `rm -rf .lake/build`, and CI starts from a fresh checkout. Incremental developer builds remain unguarded, which is acceptable. | SOURCE-READ |
| F-17 (CI regen) | **partly fixed**: CI runs `TRUSTED.sha256`, SHA256SUMS and `lint --regen --statement` for K20/K30/K40 only (see R2-C2) | SOURCE-READ `ci.yml:21-29` |

All five datasets pass `lint --regen --statement` (K20, K30, K40, K30F, K40F) (MEASURED, run from `lean-cert/`).

### R2.2 New findings

| ID | Severity | Claim | Label | Location | Suggested fix |
|----|----------|-------|-------|----------|---------------|
| R2-G1 | resource-architecture | The `3·bitlen` rule still lets `claim_cost` run a Selfridge sum loop of about 2^(0.585·b) iterations for one claim with b-bit m and j = 3b−1. `claim_cost` runs in **both** layouts (`cost[c]` is always computed). One extra line `{"m":2^36,"j":110,"f":[[2,36]]}` in k40 added about 1.3 s and raised `est_kernel_s` from 894 to 16342. Extrapolated to b = 61: about 5·10^10 iterations, roughly 4–5 h of generator time from one input line. The kernel is not affected: such a claim is false, so `sumsFrom` fails at x = 1. | MEASURED (b = 34, 37: 1.1 s and 1.9 s total); CONJECTURE (b = 61 extrapolation) | `gen_kpilot.py` `claim_cost` | Compute the loop length in closed form: x_max is the largest x with x(m−x) ≤ ⌊∛(3^j)⌋, found with an integer cube root and an integer square root. Or cap the count, e.g. reject a claim whose sum range exceeds 2^20. Honest data stays far below that (check_lower_strict `max_sum_loop`). |
| R2-L1 | resource-architecture | Without `--regen`, the lint does not check the **module partition**. Moving every `Checked` piece of K40F into `M_0000` and leaving `M_0001..15` empty, or moving one piece between modules, then re-hashing the manifest gives `lint K40F: OK`. The per-module cost bound is the whole point of the cost layout. At k61 the input certificate is not committed, so `--regen` cannot run in CI and this structural layer is the only check. | MEASURED (`r2/lintmut.py`: `repartition_all_into_M0000`, `move_one_piece_between_modules`) | lint `lint_module` / `check_structure` | Leaves and modules are a deterministic function of the data files (`split_cost` over entries; `claim_cost` depends only on (m, j, fac)). Have lint recompute the leaf boundaries and the module assignment from the data and the manifest's `leaf_ms`/`module_ms`, and require equality. For the count layout, recompute `split_even`. |
| R2-L2 | provenance | Without `--regen`, the data files are not bound to the certificate. Lowering one j in `K40F/G_0100.txt`, then updating its `kdata_tree` guard and re-hashing the manifest, gives `lint OK`. This is expected (only regeneration binds the data to the input), but it matters for k61, where CI cannot regenerate. | MEASURED (`lower_a_j_in_data`) | integrity model | For k61, the manifest's `input.content_sha256` must be re-derived off-repo by a recorded regen run. Record that run (machine, commit, log hash) in the audit log, and say plainly that CI lint alone does not establish it. |
| R2-L3 | cosmetic | A malformed manifest crashes the lint with a traceback (`KeyError: 'tables'`) instead of `LINT FAIL`. It still fails closed (rc = 1). | MEASURED (`manifest_missing_key`) | lint `load_manifest` | Validate the manifest against a schema first, and catch exceptions into `fail()`. |
| R2-L4 | cosmetic | The statement-module doc comment check accepts `/-! x /- y -/`. Lean block comments nest, so in Lean the comment stays open. It fails closed (unterminated comment), but the grammar is wrong. | MEASURED (lint OK); Lean behaviour SOURCE-READ / CONJECTURE | lint `check_statement` | Reject `/-` inside the comment as well as `-/`. |
| R2-A1 | audit-integrity | `audit_pilot.sh` takes the "pinned" target values N and B **from the manifest of the dataset under audit** (`N=$(… MANIFEST.json …)`) and passes `Target$NAME=$N/$B` to AxiomCheck. The pin is therefore circular: a commit that changes both `Audit/Target.lean` and the manifest passes step 4. Only `TRUSTED.sha256` stands in the way (see R2-T1). | SOURCE-READ `audit_pilot.sh:18-19,58` | `audit_pilot.sh` | Hard-code the expected (N, B) per dataset in the audit script or the CI file (e.g. `K40 → 1099511627775/82`). Better, derive them from `RESULTS.md`'s headline row, and fail if the manifest disagrees. |
| R2-A2 | audit-integrity | `audit_pilot.sh` cannot audit the F datasets. `K=${NAME#K}` gives `40F`, so the script looks for `kp40F_lb` (the theorem is `kp40f_lb`, from `K40F.lean`), and `PinNeg.lean` contains `2 ^ 40F - 1`. That is a parse error, which the script records as "statement swap rejected": a **negative control that passes for the wrong reason**. More generally, every negative control counts *any* failure as a rejection (`&& bad || ok`). | SOURCE-READ `audit_pilot.sh:15,88-90` + `K40F.lean` | `audit_pilot.sh` | Take K (and the theorem name) from the manifest/statement grammar, not from NAME. Require each negative control to fail with its *expected* message (grep the exact error: `type mismatch`, `decide` failure, `stale or modified data file`, the AxiomCheck FAIL line), and treat any other failure as FAIL. |
| R2-T1 | audit-integrity | `TRUSTED.sha256` is in the same tree as the files it pins and is checked by CI from the PR's own checkout. A PR that edits `Load.lean`, `lint_kpilot.py` or `gen_kpilot.py` and updates `TRUSTED.sha256` in the same commit passes. Lint and `--regen` also run the PR's own generator and linter. The file gives change visibility, not integrity. | SOURCE-READ `ci.yml:24` | integrity model | Protect `TRUSTED.sha256`, `lean-cert/scripts/`, `ICLCert/KPilot/{Core,Sound,Load,Fast,FastSound}.lean` and `Audit/Target.lean` with CODEOWNERS (review by the lead required). Add a CI step that fails when `TRUSTED.sha256` differs from the base branch unless a label is set. For headline results, rely on the lead's signed tag (round-1 §6.2). |
| R2-T2 | provenance | `sha256sum -c TRUSTED.sha256` **fails on the current working tree**: `scripts/audit_pilot.sh` was edited after `43d5c6f` (leanchecker one process per module, `--jobs=1`) without re-pinning. Step 0 of `audit_pilot.sh` would also report "tracked files modified". | MEASURED | `TRUSTED.sha256`, `audit_pilot.sh` | Re-pin when the edit is committed. Add K30F/K40F (`K*.lean`, generated output) when they are committed. |
| R2-C1 | provenance | `TRUSTED.sha256` does not pin the tools the audit relies on: `research/EXP-0007-kpilot-hardening/tools/runlimited.py`, `build_measured.sh`, `ICLCert.lean`, and the `ICLCert/Test/Kernel20.lean` that `CI.lean` imports. | SOURCE-READ | `TRUSTED.sha256` | Add them, or move the audit tools under `lean-cert/scripts/`. |
| R2-C2 | provenance | The CI python job lints only `K20 K30 K40`, a hard-coded list. Once K30F/K40F are committed they would not be checked. `git diff --exit-code` ignores untracked files, so a step that writes new files in the tree would also go unnoticed (today the regen runs in a temporary directory, so nothing is missed). | SOURCE-READ `ci.yml:25-29` | CI | Loop over `data/kp/*/MANIFEST.json`. Add `test -z "$(git status --porcelain)"` after the step. |
| R2-D1 | cosmetic | The loader still skips empty lines and accepts a file without a final newline. Lint rejects both, so the loader and lint grammars differ slightly. The loader's `pathOK` does not tie the path's `<NAME>` to the constant's namespace (lint does), and it follows symlinks. Lint rejects a symlinked `data/kp/NAME` but not a symlinked `data/` or `data/kp/`. | SOURCE-READ `Load.lean:59-66,83-86`; lint `check_files` | `Load.lean`, lint | Reject empty lines except the final one. Check that the `data` and `data/kp` path components are real directories (lint). |

### R2.3 Load.lean parser and generator output

The hardened `parseLine` uses single spaces only and `canonNat?` (ASCII digits, no leading zero, `"0"` allowed). It
accepts exactly the generator's `"%d %d %d"` lines, rejects `1_0`, `007`, tabs, repeated spaces and CR, and requires
strictly increasing keys (SOURCE-READ `Load.lean:41-49,69-71`). That matches lint's data regex
`(0|[1-9]\d*) (0|[1-9]\d*) (0|[1-9]\d*)`. The only remaining differences are R2-D1. The round-1 F-19 is resolved.
ADV-6 is resolved by `pathOK` plus the mandatory guard: absolute paths, `..` and other directories are rejected
(SOURCE-READ). The residual cwd/symlink dependence is meta-code trust and is covered by the replay.

### R2.4 Disagreements

- **Adversarial ADV-8** classed v1's missing validation as "provenance (completeness only)". I disagree: it is
  audit-integrity. A certificate that the strict checker rejects (bad first duplicate prime record, records after `end`,
  `m: 12.9`) produced tables the kernel accepts (my F-1–F-4). Soundness is unaffected, but "kernel-checked certificate X"
  was false. Its suggested fix also allows `^[0-9]+$` strings for integers, which contradicts the spec v2 rule (JSON
  integers only). The committed 2.0.0 correctly rejects strings. **Resolved in code; the severity wording is still
  disputed.**
- **ADV-9:** confirmed fixed by `NAME_RE = [A-Z][A-Za-z0-9]{0,15}` (SOURCE-READ). This rule is wider than ADV-9's
  `^K[0-9]{1,3}$` and needs `F` suffixes, which is fine. **Resolved.**
- **ADV-6:** resolved (R2.3).
- **Math auditor**, on my F-5 ("closed by the 3·bitlen rule"): it agrees for the `3^j` literal and the kernel, but not
  for the generator. The rule still admits a 2^(0.585b) cost-estimator loop (R2-G1). **Open** until `claim_cost` is closed-form.
- **Primary:** the lint docstring says it "protects the resource architecture". Without `--regen` it does not protect
  the module partition (R2-L1), and at k61 `--regen` is unavailable in CI. **Open.**
- **Primary:** the audit script's target pin is circular (R2-A1), and its negative controls accept any failure
  (R2-A2). **Open.**
