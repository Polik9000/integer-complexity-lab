# Prescribing Drop Patterns in Integer Complexity Under Multiplication by Three

**Working manuscript for independent mathematical review · 21 December 2026 · 13 pages**

[Read the paper](manuscript/main.pdf) · [Referee dossier](referee/DOSSIER.md) · [Český průvodce](guide-cs/PRUVODCE.md)

The draft contains a self-contained analytic proof for ordinary integer complexity. Authorship is undecided. The text is intended for scrutiny, with no claim of external human approval or priority. The mathematics does not require the experimental archive or an earlier project report.

## What is claimed

Write $C(n)$ for the minimum number of ones in an addition and multiplication formula for $n$. Define the saving at step $j$ by

$$
d_j(n)=C(3^{j-1}n)+3-C(3^j n).
$$

Theorem 1.1 characterizes the possible sequences as precisely the finitely supported sequences of nonnegative integers. For each prescription there are **fixed** positive integers $a,b,k_0$ with $3\nmid b$ such that $d_j(a3^k+b)=d_j$ for every $k\ge k_0$ and every $j\ge1$. This includes every zero after the last positive saving. The initial complexity is unrestricted by the prescription.

The last positive index $K$ and sum $\Delta$ have joint range $\{(0,0)\}\cup\mathbb Z_{>0}^2$. Every pair occurs infinitely often on inputs coprime to three. A separate proof in §4 already gives all positive pairs using one strict drop. In the general construction a new initial drop changes each inherited saving by three times its waiting distance. Sections 5–7 derive this rule and compensate for it in reverse order.

The paper addresses the unboundedness part of Altman's published Question 2 and gives coarse upper bounds. It leaves density, prime realizations and efficient witness sizes unresolved. The extent of overlap with the announced work of Altman and Arias de Reyna on $q3^k+r$ is unknown. A previously announced price at $(q,r)=(73,79)$ is credited in §1.1.

## Files and reading order

| File | Purpose |
|---|---|
| [main.pdf](manuscript/main.pdf) | Standalone English paper, with references and provenance on p. 13. |
| [main.tex](manuscript/main.tex) and [refs.bib](manuscript/refs.bib) | Complete sources. No external figures, private macros or project data. |
| [DOSSIER.md](referee/DOSSIER.md) | Dependency map, critical implications and finite cross-checks with reproduction instructions. |
| [CHECKLIST.md](referee/CHECKLIST.md) | Blank review sheet for an independent reader. |
| [PROOF-CHANGES.md](PROOF-CHANGES.md) | Section and equation correspondence, changes of scope and proof reconstruction. |
| [PRIORITY.md](PRIORITY.md) | Source versions, prior work, deductions and unresolved overlap. |
| [AI-USE.md](AI-USE.md) | Human direction, AI generation, criticism, drafting and accountability. |
| [PRUVODCE.md](guide-cs/PRUVODCE.md) | Český výklad od ceny výrazu po důkaz celé věty včetně rozboru přenosů. |
| [QUESTIONS.md](guide-cs/QUESTIONS.md) | Osmnáct úloh s řešeními a otázky k ústní obhajobě. |
| [INTEGRATION-PLAN.md](INTEGRATION-PLAN.md) | How to compare later reviews without assuming their outcome. |

## Building the paper

Use a TeX Live installation with pdfLaTeX, BibTeX, the AMS packages and amsplain style, Latin Modern and MathPazo fonts, microtype, booktabs, xcolor, geometry, fancyhdr, titlesec, needspace, hyperref and bookmark. Run the following in a clean copy of this directory. The generated auxiliary files need not be tracked.

~~~sh
cd manuscript
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
~~~

For the recorded build, pdfTeX 1.40.26 and BibTeX 0.99d were used with TeX Live 2025/dev on Debian. The build used SOURCE_DATE_EPOCH=1797811200 and FORCE_SOURCE_DATE=1. The source fixes the printed date and suppresses automatic PDF date and trailer identifiers. Different font or package versions may change binary output or pagination.

**PDF SHA-256**

~~~text
f03b161b099764e8b1a2789d19d2505d1544e05371f60d91b8574eb90b0dc586
~~~

Two clean builds in that environment agreed byte for byte. The checked PDF is 219,846 bytes, A4, with 30 numbered equations, seven bibliography entries, 12 embedded Type 1 font subsets and 14 outline entries. The final LaTeX and BibTeX logs have no unresolved references, warnings or box errors. All pages were rendered for visual inspection. All 81 internal link annotations resolve inside the document. Fourteen distinct external URI targets were inspected. Live access to every publisher's full text is not implied.

## Baseline and review status

The proof baseline is [Atlas E, PR 27](https://github.com/Polik9000/integer-complexity-lab/pull/27) at [6dfb0af8a752e8113a3c94cca9c653ac443e9076](https://github.com/Polik9000/integer-complexity-lab/tree/6dfb0af8a752e8113a3c94cca9c653ac443e9076/research/structure-atlas/E-synthesis). The F2 branch contains only the proposed paper and its supporting documents. The parallel F1 output was not consulted. The technical checks and finite examples are distinct from verification of the general proof. Independent human mathematical review and a renewed priority comparison remain necessary before considering submission.
