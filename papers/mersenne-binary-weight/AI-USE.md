# Record of AI use for this manuscript

Kept so that any submission can state, honestly and in detail, how the result was obtained.
Journals differ in what they allow (see [JOURNALS.md](JOURNALS.md)). Revision 3, 20 Dec 2026.

Only what is documented is stated here. Where the source of a statement is the project lead's
account rather than a file in the repository, this is said.

## Who did what

| Stage | Tool (source of this information) | What it produced | Kind of work |
|---|---|---|---|
| A (PR #14) | ChatGPT with Astra (lead's account) | quota/mixing route for the fixed block, digit estimate, finite certificate and checker, constant 1.329; already the qualitative conclusion on the target layer | research + programs |
| B (PR #15) | ChatGPT with Astra (lead's account) | constructions: equality on fewer than 4 % of $S_r$ for $r\ge1000$ ($25E_r<\#S_r$) | research + programs |
| D1 (PR #16) | ChatGPT with Astra; first phase of the D conversation (lead's account) | blind derivation: cycle route and certificate at 166/125 | research + programs |
| D2 (PR #16) | same conversation, second phase | audit of A and B; found the missing span test in A's checker; refined B's threshold to 883 (rechecked by E) | check |
| E (PR #17) | ChatGPT with Astra (lead's account) | synthesis of A + D2 at 1.3289; kept D1 separate as **unaudited**; checker patch; paper draft | check + writing |
| F (PR #18) | ChatGPT with Astra (lead's account) | audit of D1 at 166/125, for the cycle route and for A's quota route; independent verifier `F-d1-audit/verify.py` | check + program |
| G (PR #19) | ChatGPT with Astra (lead's account) | literature and priority review; derivation of the digit estimate from Shmerkin Thm 1.11 | literature |
| H (PR #20, rev. 1, 19 Dec) | Claude Opus 5.5 in Claude Code (session link in commit trailers) | this manuscript, second verifier `code/verify_drift.py`, `code/trees.py`, integration of the checker fix, Czech guide, dossier | writing + program + check |
| Internal review of rev. 1 | ChatGPT (lead's account; file not in the repository) | list of corrections | check |
| H rev. 2 (20 Dec) | Claude Opus 5.5 in Claude Code | this revision; see [REVIEW-RESPONSE.md](REVIEW-RESPONSE.md) | writing + program + check |
| Internal review of rev. 2 | ChatGPT (lead's account; file not in the repository) | follow-up list of corrections | check |
| H rev. 3 (20 Dec) | Claude Opus 5.5 in Claude Code | this revision; see REVIEW-RESPONSE.md §7 | writing + program + check |
| Human mathematical review | **not done** | – | – |

Exact model versions for the ChatGPT conversations are not recorded in the repository. According
to the project lead, they chose the research question, relayed prompts between stages and decided
what to keep; Git does not record these steps. No human has checked the proofs.

Which parts were checked by whom:

* The cycle route of §5 (from D1) was audited directly only by F, and rewritten by H.
* D2 and E checked the parts shared with A (trees, digit estimate, A's certificate at 1.329/1.3289).
* The finite certificate at 166/125 is accepted by two separately written exact checkers (F's
  `verify.py` and H's `verify_drift.py`). Both were written by AI; they are not independent of
  the specification they were written from.

## What AI did **not** establish
- Correctness in the sense of a human referee. AI checks may share blind spots.
- Novelty. A literature search is not a priority check (status `UNVERIFIED`).
- Bibliographic accuracy beyond the entries checked against publisher or Crossref records in
  revisions 2 and 3 (see REVIEW-RESPONSE.md, section 3 "Literatura a originalita").

## Draft disclosure for a journal (adapt to its policy; not to be used as is)

> The results, proofs and computer programs in this paper were developed with substantial use of
> AI systems: OpenAI ChatGPT (with Astra) for the research stages, and Anthropic Claude Opus 5.5
> (in Claude Code) for the manuscript and a second verification program. The finite computation
> in Lemma 4.1 is checked by two separately written exact-arithmetic programs, available in the
> repository.

A sentence saying that the author(s) checked every proof and reference may be added **only after
the human author has actually done this.** Some journals (e.g. INTEGERS) do not accept
AI-written text at all; see JOURNALS.md.
