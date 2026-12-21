# Reproducing the finite work

**COMPUTATIONALLY VERIFIED.** These are regression and falsification checks. None certifies an onset for the infinite families in [PROOF](PROOF.md). The object identifiers are in [INPUTS](INPUTS.md). Run from the repository root at this PR's head with Python 3.12. All generated datasets can be kept outside the repository.

## Self-contained checks

```bash
set -eu
E=research/structure-atlas/E-synthesis
T=$(mktemp -d)
python3 -m unittest discover -s "$E/checks" -v
python3 "$E/checks/verify_closure.py" "$T/out"
diff -r "$E/evidence" "$T/out"
```

The five tests include unpruned small prices, the finite part of D1's small-stability argument, exact integer inequalities for the constants in that reduction and theorem B, the integer digit certificate through 32,769, negative controls on optimal products and onsets, ordinary price records for all $4^7=16,384$ words of length seven over 0–3 and a separate sparse ternary implementation of the simplified construction. The latter covers 83 nonempty lists at three choices of $m$ each, including a wait of 13, adjacent events and six successive insertions. There were 681 insertion stages, 227 of each adjustment, with 377 stages having even $a,t$. Integer positions, carries, divisibility, the size inequalities of §6, weights and all record times in the finite models are tested. The chosen exponents are only digit tests. Prices of the auxiliary stable remainders are model inputs in that test.

The million scan writes [single.csv](evidence/single.csv) and [closure.json](evidence/closure.json). Its cost bytes including index zero have SHA-256 `8b01d94156e7ffb802e42b058e449a2b2126b2cf4285fa144f7b123738036f58`. The CSV digest is `35f0c26aea78d2ec0fbbcd601bc94a39def2d1d57b6af0e2e98130f337019cfc`. See [CORRECTIONS](CORRECTIONS.md) for proof of completeness.

## Patch on a fresh copy

The following uses only object reads from historical revisions. If the review objects are missing fetch the corresponding PR heads first. The audited A revision is an ancestor of the corrected PR 21 head. Keep the same shell for the optional full replay.

```bash
ROOT=$PWD
E="$ROOT/research/structure-atlas/E-synthesis"
P=research/structure-atlas
T=$(mktemp -d)
C=48f5a47259b9461bbab543cc8df6df4474949af7
D2=cafce77bd9bbd53f113382dae5c5787a876f637f
mkdir "$T/original" "$T/patched" "$T/d2"
git archive "$C" "$P/C-patterns" | tar -xf - -C "$T/original"
cp -R "$T/original/." "$T/patched/"
git archive "$D2" "$P/D2-adversarial" | tar -xf - -C "$T/d2"
(cd "$T/patched" && git apply --check "$E/atlas-c.patch" && git apply "$E/atlas-c.patch")
for version in original patched; do
  (cd "$T/$version/$P/C-patterns" && python3 -m unittest discover -s tests -v)
done
```

Expect 8 tests on the original and 9 on the patch. Default `mktemp` outside any Git checkout is assumed, so `git apply` targets that temporary directory.

## End-to-end replay, including the independent adversarial programs

Requires Bash, GCC/G++, NumPy and the SQLite version used to create the release for byte identity. D2's driver reconstructs the original A and B sources, recreates the dense and wide data, checks B's preflight before and after the programs and compares five text outputs. Leave these snapshots closed and read-only. The full sequence uses approximately 1.1 GB of data on disk.

```bash
set -euo pipefail
bash "$T/d2/$P/D2-adversarial/replay.sh" "$ROOT" "$T/full"
export W="$T/full" A="$T/full/A/$P/A-data" B="$T/full/B/$P/B-audit"
python3 "$T/original/$P/C-patterns/verify_gate.py"
for version in original patched; do
  (
    cd "$T/$version/$P/C-patterns"
    python3 manifest.py > "$T/$version.json"
    cmp MANIFEST.json "$T/$version.json"
    python3 validate.py
    bash replay.sh
  )
done
python3 "$E/checks/verify_closure.py" "$T/checked" --db "$W/1m/atlas.sqlite" \
  --patched "$T/patched/$P/C-patterns/data"
diff -r "$E/evidence" "$T/checked"
python3 "$B/preflight.py" "$A" "$W/1m" "$W/400m"
```

For the later A validation changes, use a separate extraction with pytest available.

```bash
mkdir "$T/revised"
git archive be62968b4f8f72be71a4f5ee2d9fd34628e4d4ab | tar -xf - -C "$T/revised"
(cd "$T/revised" && python3 -m pytest -q tests/test_atlas_corrections.py tests/test_structure_atlas.py)
```

## Run record, 21 December 2026

Linux x86-64, AMD EPYC 9V45, single-process calculations, CPython 3.12.16, SQLite 3.55.0, NumPy 2.3.5, GCC/G++ 14.2.0, pytest 9.2.0. CPU figures are individual measured components. No new historical solver or Lean runs are part of this evidence.

| Component | Result |
|---|---|
| Revised A | 83 focused tests passed, about 11 s. A warning came from pytest's AnyIO plugin. |
| Original A via D2 | Dense 63.49 and wide 56.99 CPU s including checks. Both run directories passed B. The dense database SHA-256 is `ef94b0d92bb12d2f9a7462a3dbd12327f86c44b018fb8f01f6036d9671be8950`. |
| D2 | All five outputs identical. 12,942 small optimal roots through 4,096, 4,887,970 certified product projections out of 61,863,682, 133,333,333 transitions, 442,476 offset states and the historical planning tests reproduced. Only 12 of 3,513 certified comparisons of (4) strictly beat the cap. None of those 3,513 tests involved a nontrivial common factor. |
| C original and patch | Both manifests reproduced. All 18 analysis files matched their respective snapshots, about 84 and 72 CPU s for the two full replays. Only the two dense panels gained new events. Old events and other fields were unchanged. All five integrity mutations in the original gate test were rejected. |
| E | Five tests in about 1–2 s, including the final extended integer checks. The first independent million scan with all database tuples took about 37 CPU s. Repeated with the patched panels and the same database, with identical evidence. The separate root test suite passed 222 tests in about 16 s under pytest, with the same plugin warning. |

The full-run digests verify file identity. They do not prove the mathematical theorems. Conversely a missing optional historical object does not prevent the self-contained computation.

## Independent checks embedded in the reviews

I also replayed the five Python examples embedded in D1 and D3 after inspecting them. They use the original C directory and the environment of the full replay. For manual reproduction extract the tagged Python blocks from the following pinned Markdown files and run each separately with `python3 -` (assertions enabled) from `$T/original/$P/C-patterns`. The commands below extract them for inspection without executing them.

```bash
D1=341dba200f205173b58237f4d283787fe52e4a29
D3=14f494b13ad7597f17dce659a85aeb3f89c2d93d
mkdir "$T/snippets"
for f in CLAIMS PROOF-RECONSTRUCTION ISSUES; do
  git show "$D1:$P/D1-proof-audit/$f.md" > "$T/snippets/$f.md"
done
git show "$D3:$P/D3-priority/SEARCH-LOG.md" > "$T/snippets/SEARCH-LOG.md"
python3 - "$T/snippets" <<'PY'
from pathlib import Path
import re, sys
p = Path(sys.argv[1])
for path in p.glob("*.md"):
    for i, block in enumerate(re.findall(r"^```python\n(.*?)^```", path.read_text(), re.M | re.S)):
        path.with_suffix(f".{i}.py").write_text(block)
assert len(list(p.glob("*.py"))) == 5
PY
```

| Source | Reproduced results |
|---|---|
| D1 CLAIMS, two examples | 27 joint lower witnesses, 60 prefix rows and 30 distinct patterns with counts 29 and 27 by primality group. 370/640 and 62/64 joint matches, six exceptional additions and one forced, 372,301 improvements and 344 new exact hits. Among 407 candidate triples the reported exception is $(79,53,1,2,6,4)$. |
| D1 PROOF-RECONSTRUCTION | 107 small inputs and 184 tripling equalities, prices for the 230 family and seven quotients at 73. |
| D1 ISSUES | Original two-panel strata and all five product costs at 3,772. |
| D3 SEARCH-LOG | Small full recurrence through 32,769, including the prices for 107, 3,641, 683 and the 512/513 tie. |

All are cross-checks of the stated finite premises. The infinite deductions from those premises are written separately in [BOUNDARIES](BOUNDARIES.md) and [PRIORITY](PRIORITY.md).
