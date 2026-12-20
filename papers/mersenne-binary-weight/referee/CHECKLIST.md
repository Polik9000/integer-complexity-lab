# Human-review plan and pre-submission checklist

Nothing below has been done yet unless ticked. Order matters. Revision 2, 20 Dec 2026.

## Stage 1 · The project lead understands the proof (1–2 weeks)
- [ ] Read `guide-cs/PRUVODCE.md`; do the exercises; answer the questions in §11 aloud.
- [ ] Run `code/verify_drift.py` and `code/trees.py` yourself.
- [ ] Rewrite the 60-second summary (guide §10) in your own words.

## Stage 2 · Independent human check of the mathematics (before any submission)
- [ ] One mathematician reads §5 (Prop. 3.1) in full, and one (possibly the same) reads all of
      §6 (Prop. 3.2), including the uniformity in the parameter $\varrho$ and how it feeds into §3. Candidate areas: integer complexity of
      Mersenne numbers and Balodis-type bounds; for §6, digit distribution of integers with
      fixed binary weight. Names are kept outside this public file.
- [ ] Ask the questions of DOSSIER §3 explicitly, the priority question first.
- [ ] First contact written by the lead personally, short, stating the AI involvement plainly.

## Stage 3 · Text and references
- [ ] Every citation checked by a human against the published source (theorem numbers):
      Iraids 2012 Thm 8/Cor 2/Table 3; Shmerkin 2019 Thm 1.11, (1.6), Def 1.10; Amano 2022;
      Arias de Reyna–van de Lune Props 8, 9, 12; Cordwell (7)–(9); Mauduit–Sárközy Thm 2;
      de la Bretèche–Stoll–Tenenbaum 2019; GMR Thms 2.15–2.16; Konyagin–Oganesyan (preprint);
      Guy 1986 passage on Selfridge; page range of Altman–Zelinsky 2012.
- [ ] Author list and affiliations decided by the lead.
- [ ] Choose the journal (see `../JOURNALS.md`) and adapt the AI statement to its policy.
      For INTEGERS the wording must be the authors' own: rewrite the text.
- [ ] Archive code with a persistent identifier (e.g. a tagged GitHub release + Zenodo).

## Stage 4 · Optional strengthening
- [ ] Lean formalisation of Lemmas 2.1–2.3 and of the certificate check (the analytic parts are
      much harder).
- [ ] Computed constants (would need a rate in Weyl's theorem).

## Never
- Present the result as peer reviewed, accepted, or "new" before Stage 2.
- Submit text that the journal's policy does not allow.
