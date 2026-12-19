# Manuscript H · Integer complexity of Mersenne numbers with exponents of prescribed binary weight

**Draft, 19 Dec 2026. Not peer reviewed, not submitted, not published. Novelty `UNVERIFIED`.**
Written with substantial AI assistance ([AI-USE.md](AI-USE.md)).

| File | What |
|---|---|
| [manuscript/main.tex](manuscript/main.tex), [main.pdf](manuscript/main.pdf), [refs.bib](manuscript/refs.bib) | English LaTeX manuscript (10 pages) |
| [code/](code/README.md) | Self-contained reproduction package: certificate verifier, tree checks |
| [guide-cs/PRUVODCE.md](guide-cs/PRUVODCE.md) | Czech guide to the whole proof for the project lead, with exercises |
| [referee/DOSSIER.md](referee/DOSSIER.md) | Short dossier for one external human referee |
| [referee/CHECKLIST.md](referee/CHECKLIST.md) | Human-review plan and pre-submission checklist |
| [JOURNALS.md](JOURNALS.md) | Candidate journals and their AI policies (checked 19 Dec 2026) |
| [INTEGRATION-PLAN.md](INTEGRATION-PLAN.md) | Safe merge order for PRs #13–#19 and this PR |

## Main result and evidence status

Theorem 1.1: for $k$ uniform among $n$-bit integers of weight $h$ with $\eta\le h/n\le1-\eta$,
$\Pr(\mathsf C(2^k-1)-2k\ge\tfrac{166}{125}n-4)\le C_\eta e^{-\gamma_\eta n}$.

* Lemma 4.1 (finite certificate): `COMPUTATIONALLY VERIFIED` (two independent exact checkers: this
  `code/verify_drift.py` and F's `research/sparse-exponents/F-d1-audit/verify.py`; same vector digest).
* Theorem 1.1 and Corollaries 1.2–1.3: `PROVEN` as implications from Lemma 4.1, by AI audits only
  (D2, E, F, H). **No human check.** Not `FORMALLY VERIFIED`.
* Proposition 3.2 (digits): not new; follows from Shmerkin (2019), Thm 1.11 (`LITERATURE`,
  derivation checked by D2/E/G).
* Novelty of Proposition 3.1 / Theorem 1.1: `UNVERIFIED` (review G found no earlier result).

## Proof path chosen (and why)
D1's route as audited by F: cycles + Chebyshev for the fixed block (§5), exponential tilt +
conditional Fourier bound for the digits (§6). It needs no Markov-chain mixing and no martingale
inequality. The quota route of A (Remark 5.3) works too but uses **the same** finite certificate:
the two routes are independent analytic arguments, not independent computational evidence.

## Build
```bash
cd manuscript && latexmk -pdf main.tex      # TeX Live 2023+, amsart
```
