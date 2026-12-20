# Manuscript H · Integer complexity of Mersenne numbers with exponents of prescribed binary weight

**Draft, revision 2 (20 Dec 2026). Not peer reviewed, not submitted, not published. Novelty
`UNVERIFIED`.** Written with substantial AI assistance ([AI-USE.md](AI-USE.md)).

## Revision

* Revision 1: commit `84f51d136e502f2efa60099ff1bc3a503fc63273` (19 Dec 2026).
* Revision 2: answers the internal review of revision 1; see [REVIEW-RESPONSE.md](REVIEW-RESPONSE.md).
  Code and manuscript of revision 2 first appear in commit
  `62b6dd778803c4d7975b61169640532ac2317a4f`; the following documentation commit does not change
  `code/` or any mathematical statement (it adjusts wording, the bibliography and the
  documents). The final head of PR #20 is given in the PR description.

| File | What |
|---|---|
| [manuscript/main.tex](manuscript/main.tex), [main.pdf](manuscript/main.pdf), [refs.bib](manuscript/refs.bib) | English LaTeX manuscript (11 pages) |
| [code/](code/README.md) | Reproduction package: certificate verifier, tree checks (standard library only) |
| [guide-cs/PRUVODCE.md](guide-cs/PRUVODCE.md) | Czech guide to the whole proof for the project lead, with exercises |
| [referee/DOSSIER.md](referee/DOSSIER.md) | Short dossier for one external human referee |
| [referee/CHECKLIST.md](referee/CHECKLIST.md) | Human-review plan and pre-submission checklist |
| [REVIEW-RESPONSE.md](REVIEW-RESPONSE.md) | Every point of the internal review, how it was resolved, what remains |
| [JOURNALS.md](JOURNALS.md) | Candidate journals and their AI policies |
| [INTEGRATION-PLAN.md](INTEGRATION-PLAN.md) | Safe merge order for PRs #13–#19 and this PR |

## Main result and evidence status

Theorem 1.1: for $k$ uniform among $n$-bit integers of weight $h$ with $\eta\le h/n\le1-\eta$,
$\Pr(\mathsf C(2^k-1)-2k\ge\tfrac{166}{125}n-4)\le C_\eta e^{-\gamma_\eta n}$ (constants not
computed). Equality in the Balodis bound is therefore exponentially rare when
$\max(\eta,41/125)\le h/n\le1-\eta$; for $h/n<41/125$ the theorem says nothing about equality.

* Lemma 4.1 (finite certificate): `COMPUTATIONALLY VERIFIED`, accepted by two separately written
  exact checkers (`code/verify_drift.py` and F's `research/sparse-exponents/F-d1-audit/verify.py`)
  on the same vector (same digest). Both programs were written by AI.
* Theorem 1.1 and Corollaries 1.2–1.3: proved in the manuscript as implications from Lemma 4.1.
  Checked by AI only: the cycle route of §5 was audited directly by F and rewritten by H; D2 and E
  checked the parts shared with A. **No human check**, so the repository label stays below
  `PROVEN` in the sense of CLAUDE.md until a human has checked it. Not `FORMALLY VERIFIED`.
* Proposition 3.2 (digits): not new; follows from Shmerkin (2019), Thm 1.11 (`LITERATURE`;
  the derivation is recorded in G's SOURCES §3).
* Novelty of Proposition 3.1 / Theorem 1.1: `UNVERIFIED` (G found no earlier result).

## Proof path chosen (and why)
D1's route as audited by F: cycles + Chebyshev for the fixed block (§5), exponential tilt +
conditional Fourier bound for the digits (§6). It needs no Markov-chain mixing and no martingale
inequality. The quota route of A (Remark 5.3) works too but uses **the same** finite certificate:
the two routes are separate analytic arguments, not independent computational evidence.

## Build
```bash
cd manuscript && latexmk -pdf main.tex      # TeX Live 2023+, amsart
```
