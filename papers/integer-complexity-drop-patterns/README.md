# Prescribing Drop Patterns in Integer Complexity Under Multiplication by Three

**Working manuscript for independent mathematical review · 21 December 2026 · 16 pages**

[Read the paper](manuscript/main.pdf) · [Two-page brief](referee/BRIEF.pdf) · [Referee dossier](referee/DOSSIER.md) · [Český průvodce](guide-cs/PRUVODCE.md)

The draft contains a self-contained analytic proof for ordinary integer complexity. Authorship is undecided. The text is intended for scrutiny, with no claim of external human approval or priority. The mathematics does not require the experimental archive or an earlier project report.

## What is claimed

Write $C(n)$ for the minimum number of ones in an addition and multiplication formula for $n$. Define the saving at step $j$ by

$$
d_j(n)=C(3^{j-1}n)+3-C(3^j n).
$$

Theorem 1.1 characterizes the possible sequences as precisely the finitely supported sequences of nonnegative integers. For each prescription there are **fixed** positive integers $a,b,k_0$ with $3\nmid b$ such that $d_j(a3^k+b)=d_j$ for every $k\ge k_0$ and every $j\ge1$. This includes every zero after the last positive saving. The initial complexity is unrestricted by the prescription.

The last positive index $K$ and sum $\Delta$ have joint range $\{(0,0)\}\cup\mathbb Z_{>0}^2$. Every pair occurs infinitely often on inputs coprime to three. A separate proof in §4 already gives all positive pairs using one strict drop. In the general construction a new initial drop changes each inherited saving by three times its waiting distance. Sections 5–7 derive this rule and compensate for it in reverse order.

The paper addresses the unboundedness part of Altman's published Question 2 and gives coarse upper bounds. It leaves density, prime realizations and efficient witness sizes unresolved. The extent of overlap with the announced work of Altman and Arias de Reyna on $q3^k+r$ is unknown. A previously announced price at $(q,r)=(73,79)$ is credited in §1.1.

## Machine-checked scope

Theorem 1.1 has been formalized in [F3](https://github.com/Polik9000/integer-complexity-lab/tree/3d8bf168b33fd57cdf6f79aa94b84076b9866d49/lean/IntegerComplexity/Atlas) in Lean 4.35.0 using the core library alone. An [independently written target in F5](https://github.com/Polik9000/integer-complexity-lab/blob/9d346cb7d8ec2bba4f0563eb237d692ef7e00340/research/structure-atlas/F5-lean-audit/audit/F5Audit/Target.lean) uses signed differences and its own definition of minimum cost. The proof of that target uses F3. The two developments are on other commits. Section 9 gives a tested procedure for retrieving and checking them without relying on the default branch. The printed quantitative estimates, individual proof steps and priority discussion require separate review.

## Files and reading order

| File | Purpose |
|---|---|
| [main.pdf](manuscript/main.pdf) | Standalone English paper, with the formal verification on p. 15, references and provenance on p. 16. |
| [main.tex](manuscript/main.tex) and [refs.bib](manuscript/refs.bib) | Complete sources. No external figures, private macros or project data. |
| [BRIEF.pdf](referee/BRIEF.pdf) and [BRIEF.tex](referee/BRIEF.tex) | English introduction for a prospective mathematical reviewer. |
| [FORMALIZATION.md](FORMALIZATION.md) | Claim-by-claim comparison with Lean, all 15 differences, trust limits and replay commands for the pinned commits. |
| [REVIEW-RESPONSE.md](REVIEW-RESPONSE.md) | Responses to F1, the reported F4 suggestions and all twelve F5 findings. |
| [DOSSIER.md](referee/DOSSIER.md) | Dependency map, critical implications and finite cross-checks with reproduction instructions. |
| [CHECKLIST.md](referee/CHECKLIST.md) | Blank review sheet for an independent reader. |
| [PROOF-CHANGES.md](PROOF-CHANGES.md) | Section and equation correspondence, changes of scope and proof reconstruction. |
| [PRIORITY.md](PRIORITY.md) | Source versions, prior work, deductions and unresolved overlap. |
| [AI-USE.md](AI-USE.md) | Human direction, AI generation, criticism, drafting and accountability. |
| [PRUVODCE.md](guide-cs/PRUVODCE.md) | Český výklad od ceny výrazu po důkaz celé věty včetně rozboru přenosů. |
| [QUESTIONS.md](guide-cs/QUESTIONS.md) | 26 úloh s řešeními a otázky k ústní obhajobě. |
| [INTEGRATION-PLAN.md](INTEGRATION-PLAN.md) | Immutable inputs, integration decisions and handling of a future human report. |

## Building the paper

Use a TeX Live installation with pdfLaTeX, BibTeX, the AMS packages and amsplain style, Latin Modern and MathPazo fonts, microtype, booktabs, xcolor, geometry, fancyhdr, titlesec, needspace, hyperref and bookmark. Run the following in a clean copy of this directory. The generated auxiliary files need not be tracked.

~~~sh
cd manuscript
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
cd ../referee
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error BRIEF.tex
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error BRIEF.tex
~~~

For the recorded build, pdfTeX 1.40.26 and BibTeX 0.99d were used with TeX Live 2025/dev on Debian. The build used SOURCE_DATE_EPOCH=1797811200 and FORCE_SOURCE_DATE=1. The source fixes the printed date and suppresses automatic PDF date and trailer identifiers. Different font or package versions may change binary output or pagination.

## Checks on this revision

| File | Pages | Bytes | SHA-256 |
|---|---:|---:|---|
| `main.pdf` | 16 | 241437 | `ea6d58ed3fc210e66dd9452cb9fd2fa23f380049c80f38b634b65bf2402fadd0` |
| `BRIEF.pdf` | 2 | 130410 | `e65886db724dab1f0e2b0cae9aa72000a56aac25a58f4f8730ba1df5fde93d60` |

Each PDF was reproduced byte for byte and all 18 A4 pages were rendered for visual inspection. The final LaTeX and BibTeX logs have no unresolved references, warnings or box errors. The paper has 30 consecutively numbered equations, seven bibliography entries, 12 embedded Type 1 font subsets and 16 outline entries. All 95 internal link annotations resolve inside it. The brief has 10 embedded font subsets. The 18 distinct external URI targets in the paper and seven in the brief were inspected. Live access to every publisher's full text is not implied.

The [dossier](referee/DOSSIER.md) records the finite checks and includes two executable Python examples. Both passed. In particular, 11,520 stages were checked against the exact positions in Lemma 7.1. The [Lean record](FORMALIZATION.md) gives the separate build, replay and negative-control results, including the export hashes. The ordinary repository CI and the proof replay have different inputs.

## Status of the integration

This is Atlas G in the existing [PR 30](https://github.com/Polik9000/integer-complexity-lab/pull/30). It continues the [F2 manuscript](https://github.com/Polik9000/integer-complexity-lab/tree/81d6c29439bb827f5fb1bb4db325c33e237d4bbb/papers/integer-complexity-drop-patterns) based on [Atlas E](https://github.com/Polik9000/integer-complexity-lab/tree/6dfb0af8a752e8113a3c94cca9c653ac443e9076/research/structure-atlas/E-synthesis). F2 was drafted independently of F1. G incorporates the completed reviews, with F4 known through the project lead's summary. All changes are confined to this directory. The working manuscript is ready to be read by a human mathematician. Authorship, independent human validation and the comparison with the announced affine work remain open.
