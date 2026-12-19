# Record of AI use for this manuscript

Kept so that any submission can state, honestly and in detail, how the result was obtained.
Journals differ in what they allow (see [JOURNALS.md](JOURNALS.md)).

## Who did what

| Step | Done by | Human involvement |
|---|---|---|
| Choice of research question (rarity of the Balodis equality on weight layers, RQ-9) | AI planning sessions (ChatGPT, Claude) proposed; project lead chose | lead decided priorities |
| Construction, certificate, proof (A, D1) | Claude sessions (Claude Code) | none in the mathematics |
| Audits (D2, E, F), priority search (G) | separate Claude sessions, each in its own branch | lead relayed prompts |
| Manuscript, Czech guide, dossier, verifier `code/verify_drift.py`, `code/trees.py` (H) | Claude Opus 5.5 in Claude Code, 19 Dec 2026 | lead requested; no edits yet |
| Review of the manuscript by a human mathematician | **not done** | – |

Models: Anthropic Claude (Opus 5.x family in Claude Code and Claude Chat); OpenAI ChatGPT for
planning and as a reviewer. Exact model identifiers per session are in the session links of the
commit trailers (`Claude-Session:`) and in the PR descriptions.

## What AI did **not** establish
- Correctness in the sense of a human referee. AI audits shared training and may share blind spots.
- Novelty. A literature search is not a priority check.
- Bibliographic accuracy. Citations were located by AI from the sources; page numbers need checking.

## Draft statement for a journal (adapt to its policy)

> The results, proofs and computer programs in this paper were developed with substantial use of
> AI systems (Anthropic Claude models, including Claude Opus 5.5; OpenAI ChatGPT), which proposed
> the constructions, wrote proofs and code, and audited them in independent sessions. The finite
> computation in Lemma 4.1 was verified by two independently written exact-arithmetic programs,
> available at [archive DOI]. The author(s) have checked every proof and reference and take full
> responsibility for the content.

The last sentence may be used **only** after the human author has actually done this.
