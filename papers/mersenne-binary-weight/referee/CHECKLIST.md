# Human-review plan and pre-submission checklist

Nothing below has been done yet unless ticked. Order matters.

## Stage 1 · The project lead understands the proof (1–2 weeks)
- [ ] Read `guide-cs/PRUVODCE.md`; do the exercises; answer the 10 questions in §11 aloud.
- [ ] Run `code/verify_drift.py` and `code/trees.py` yourself.
- [ ] Rewrite the 60-second summary (guide §10) in your own words.

## Stage 2 · Independent human check of the mathematics (before any submission)
- [ ] One mathematician reads §5 (Prop. 3.1) in full. Candidates by topic (from review G, nobody
      contacted): K. Amano; J. Iraids / K. Balodis; then C. Shriver or D. Bevan; for §6
      M. Drmota / L. Spiegelhofer. H. Altman declined on 2026-12-17: do not re-contact.
- [ ] Ask the priority question (DOSSIER §3 Q1) explicitly.
- [ ] Optional: a Czech mathematician (Prof. Křížek replied on 2026-12-18) for general advice;
      check his Zeckendorf pointer (book 2021, Thm 7.1) first.
- [ ] First contact written by the lead personally, short, stating the AI involvement plainly.

## Stage 3 · Text and references
- [ ] Every citation checked against the published source (volume, pages, theorem numbers):
      Iraids 2012 Thm 8/Cor 2; Shmerkin 2019 Thm 1.11, (1.6), Def 1.10; Amano 2022 Thms 3–4, 9;
      Arias de Reyna–van de Lune Props 8, 9, 12; Cordwell (7)–(9); Mauduit–Sárközy Thm 2;
      de la Bretèche–Stoll–Tenenbaum (page range missing in refs.bib); GMR Thms 2.15–2.16.
- [ ] Author list and affiliations decided by the lead.
- [ ] Choose the journal (see `../JOURNALS.md`) and adapt the AI statement to its policy.
      For INTEGERS the wording must be the authors' own: rewrite the text.
- [ ] Archive code with a persistent identifier (e.g. a tagged GitHub release + Zenodo).

## Stage 4 · Optional strengthening
- [ ] Lean formalisation of Lemmas 2.1–2.3 and of the certificate check (the analytic parts are
      much harder).
- [ ] Effective constants (would need a rate in Weyl's theorem).

## Never
- Present the result as peer reviewed, accepted, or "new" before Stage 2.
- Submit text that the journal's policy does not allow.
