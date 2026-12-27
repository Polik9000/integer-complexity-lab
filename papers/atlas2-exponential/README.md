# Exponential growth of the stabilization length in integer complexity

**Atlas II · Working manuscript for mathematical review · 27 December 2026**

How many triplings can occur before the last saving? The input size is
unrestricted. Fix the stable defect at most $D$, and take the largest
first index at which $C(3^j m)-3j$ reaches its minimum. For real $D\ge9$,

$$
3^{\lfloor D/3\rfloor-1}\le K_{\max}(D)\le4096(D+2)^2\,2^D .
$$

The maximum exists and the upper bound holds for every real $D\ge0$.
There are arbitrarily large witnesses to the lower bound for each fixed
$D\ge9$. The gap between the exponential bases remains open.

| File | Contents |
| --- | --- |
| [main.pdf](main.pdf) · [main.tex](main.tex) | English paper, 16 pages. Theorems 1.1 and 1.2 give the precise statements. Sections 2–3 prove the upper bound and attainment. Sections 4–8 give the construction and lower bound. |
| [brief.pdf](brief.pdf) · [brief.tex](brief.tex) | Two-page technical brief with examples, proof outline and verification status. |
| [pruvodce.html](pruvodce.html) | Czech guide with an exact complexity calculator for six trajectories, a graph of both bounds, adjustable factors, two ternary experiments and a quiz. |
| [REVIEW.md](REVIEW.md) | Pinned inputs, corrections and open review questions. |

**Český průvodce** funguje i bez připojení. Stáhni soubor
`pruvodce.html` a otevři ho v prohlížeči se zapnutým JavaScriptem.
Když vedle něj uložíš oba soubory PDF pod původními názvy, půjdou otevřít
i odkazy na konci průvodce. U čísla 3 019 přidej druhý krok a porovnej ho
s prvním. Potom přesuň hranici z 11,9 na 12. Graf ukazuje dokázané meze.

## Proof and review status

The paper is self-contained. No numerical table, formal artifact or
unpublished claim is needed for either proof. Section 1.2 distinguishes
the result from earlier work. Appendix A maps the proof to Lean.
Appendix B records exact revisions, reproduction commands, comparisons
with earlier bounds, the scope of the priority search and AI contributions.

The paper branch starts at the corrected [PR 32](https://github.com/Polik9000/integer-complexity-lab/pull/32)
revision `55a658676d225ed96fc865cfdc28e9222249f496`. The paper considers
[PR 33](https://github.com/Polik9000/integer-complexity-lab/pull/33)
and the subsequent formalization review in
[PR 35](https://github.com/Polik9000/integer-complexity-lab/pull/35).
The formal proof lives on the separate
[PR 34](https://github.com/Polik9000/integer-complexity-lab/pull/34)
line. This directory leaves the research, formal sources and result
registers unchanged. Human review of this version and assessment of
priority are pending. The project label leaves individual authorship open.

## Build and test the paper

Each TeX file contains its own references. Use pdfLaTeX with Latin Modern,
AMS fonts and mathematics, mathtools, geometry, microtype, booktabs, array,
tabularx, xcolor, titlesec, fancyhdr, url and hyperref. The test target
also requires GNU Make, Poppler command line tools, Python 3.9+ and
Node.js 18+ with Czech locale support. No package installation by npm
or pip is needed. From the repository root run

```sh
cd papers/atlas2-exponential
make check
make render
```

- `make check` forces three pdfLaTeX passes on each file with shell escape
  disabled. It checks final logs, embedded fonts, page counts, text
  extraction and links within the guide.
- [check.py](check.py) recomputes the comparison table, the example
  bounds, 468 small parameter tuples, 504 cases testing the last cost
  and all positive subtrahends through nine ternary digits. It computes
  integer complexity through 30,000 using an integer lower bound for
  pruning. It writes the reference table under `build/`.
- [check-guide.cjs](check-guide.cjs) executes the inline JavaScript in
  Node with in-memory controls. It compares all 30,000 results of the
  full recurrence with the Python computation and exercises six trajectories,
  511 budgets, 528 parameter choices, nine switches for the terminal cost,
  729 complements and the quiz. These tests cover event logic and outputs.
  Visual rendering in a browser was unavailable during preparation.
- `make render` writes 120 dpi images of all pages to `build/pages/`
  for inspection. `make clean` removes the build directory and keeps the
  two review PDFs. `make -B all` rebuilds just the PDFs.

The preparation run used pdfTeX 1.40.26, Poppler 26.05.0, Python 3.12
and Node.js 24. Two builds on the same toolchain produced identical PDFs.
Font and TeX versions can change the bytes on another machine.

## Reproduce the separate formal checks

Use a full Git clone with `origin` pointing to this repository. Run from
its root on Linux with Bash 4+, Elan and Lean 4.35.0, using two unused
sibling directories. The two worktrees keep the relative Lake dependencies
of each input intact. Network access or an existing package cache is needed.
Keep both Lake manifests pinned.

```bash
set -e
git fetch origin refs/pull/34/head refs/pull/35/head
git worktree add --detach ../icl34 afaa260b3f3eb2186c1112396678a887c81560f2
git worktree add --detach ../icl35 0b5d2a4b02cf9607dd9519c8d072597f1d8e0172
export LEAN_NUM_THREADS=2
(
  cd ../icl34/lean-real
  lake exe cache get Mathlib.Analysis.SpecialFunctions.Log.Base Mathlib.Algebra.Order.Archimedean.Real.Basic
)
(cd ../icl34 && bash lean-real/scripts/check.sh)
(cd ../icl34/lean && lake env leanchecker -v --fresh IntegerComplexity)
(
  cd ../icl35/research/atlas2-formalization-audit/lean-audit
  lake exe cache get
  bash scripts/check.sh
)
```

The paper preparation checked sources, target statements, records and
the two frozen file hashes in the audit. Lean was unavailable for a fresh
local build. The counts for axiom checks and kernel replay are attributed
to the [verification record](https://github.com/Polik9000/integer-complexity-lab/blob/afaa260b3f3eb2186c1112396678a887c81560f2/research/atlas2-exponential-lean/VERIFICATION.md)
and [formalization audit](https://github.com/Polik9000/integer-complexity-lab/blob/0b5d2a4b02cf9607dd9519c8d072597f1d8e0172/research/atlas2-formalization-audit/POSUDEK.md).
The above commands run the two core check scripts. The audit describes
its additional export and alternative checker experiments separately.
