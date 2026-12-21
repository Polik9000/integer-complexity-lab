# Provenance and use of generative AI

**Working manuscript for mathematical review. No authorship has been assigned.**

The project lead initiated and directed the project, specified the research programme, organized separate exploratory and critical stages, selected the synthesis for this manuscript, and set its scope and review requirements. This describes human direction. It does not attribute a lemma, a proof, independent verification or approval of the text to a person.

## How the mathematics and text arose

The project lead reports that A, B, C, D1, D2, D3 and E each took place in a separate ChatGPT conversation with Astra. The same attribution applies to F2, F3 and G. Stage names describe the work recorded by the project. They convey no technical model version or attribution of a proof to a human.

| Stage | Role of AI-assisted work |
|---|---|
| [A](https://github.com/Polik9000/integer-complexity-lab/pull/21) | Software, data generation, measurements and subsequent corrections to validation tools. |
| [B](https://github.com/Polik9000/integer-complexity-lab/pull/22) | Separate checks of admissible numerical evidence and its limits. |
| [C](https://github.com/Polik9000/integer-complexity-lab/pull/23) | Exploration, formulation of conjectures, generation of mathematical constructions and proof arguments, including the drop-pattern construction. |
| [D1](https://github.com/Polik9000/integer-complexity-lab/pull/25) | Reconstruction, estimates for sufficient thresholds, identification of a separate error concerning divisors. |
| [D2](https://github.com/Polik9000/integer-complexity-lab/pull/24) | Adversarial tests, counterexamples to stronger claims and an alternative argument separating products. |
| [D3](https://github.com/Polik9000/integer-complexity-lab/pull/26) | Literature research, comparisons with earlier theorems, analysis of possible overlap. |
| [E](https://github.com/Polik9000/integer-complexity-lab/tree/6dfb0af8a752e8113a3c94cca9c653ac443e9076/research/structure-atlas/E-synthesis) | Synthesis, mathematical reconstruction and changes to the ternary construction, including the uniform low block. |
| [F1](https://github.com/Polik9000/integer-complexity-lab/tree/7cb9e724e8e45d32d3c8d6db29a5c04af90d56dd/research/structure-atlas/F1-independent-audit) | Claude carried out a separate mathematical review of E. Its first pass read the proof in isolation. Its second pass compared earlier material and reported 13 findings about E and one erratum to the review itself. |
| [F2](https://github.com/Polik9000/integer-complexity-lab/tree/81d6c29439bb827f5fb1bb4db325c33e237d4bbb/papers/integer-complexity-drop-patterns) | ChatGPT with Astra reconstructed the analytic proof from E, consulted primary sources and wrote the first English manuscript, LaTeX, bibliography, Czech explanations and reviewer documents. F2 did not consult F1. |
| [F3](https://github.com/Polik9000/integer-complexity-lab/tree/3d8bf168b33fd57cdf6f79aa94b84076b9866d49/lean/IntegerComplexity/Atlas) | ChatGPT with Astra developed and tested the Lean proofs, including variations on the auxiliary bounds, separation and digit induction. |
| F4 | The project lead reports that Gemini provided a supplementary mathematical review and revised its original objections to a final assessment of “ACCEPT MINOR CORRECTIONS”. G received the lead's summary of four recommendations. No full review text or immutable F4 record was supplied for this integration. |
| [F5](https://github.com/Polik9000/integer-complexity-lab/tree/9d346cb7d8ec2bba4f0563eb237d692ef7e00340/research/structure-atlas/F5-lean-audit) | Claude audited F3 separately, defined a target in a second syntax, derived it from F3, checked proof exports and tested sensitivity to altered statements and proofs. |
| G | ChatGPT with Astra compared the preceding records with the manuscript and Lean declarations, revised the proofs and explanations, prepared the formalization map and review response, and carried out reproduction and typesetting checks. |

## Boundaries of the evidence

F1 concerns E. The initial data informed the research process. No table of computed complexities, program output, AI verdict or inaccessible paper is an assumption of the analytic proof. E changed the digit construction scrutinized in D1 and D2. G records the current choices in the [proof comparison](PROOF-CHANGES.md) and [review response](REVIEW-RESPONSE.md).

The separate F5 statement was elaborated with only Lean's default initialization. Its proof uses F3. Machine checking derives its force from the checked declarations and their dependencies, independently of any AI assessment. The [formalization map](FORMALIZATION.md) separates these declarations from the sharper estimates and other arguments supplied in prose. Neither the accuracy of the translation into mathematics nor the originality of a result can be certified by the type checker.

## Responsibility

Separate AI sessions can repeat the same error. Human mathematical review is pending. A Git identity records a repository operation and cannot establish mathematical authorship. No AI system is a scientific author. There is no claim of external human verification, acceptance, endorsement or submission.

Before any decision to submit, a human taking responsibility would need to understand and verify the proof and references, document the actual contributions and limitations, decide explicitly on authorship and update the disclosure for the chosen venue. The disclosure inside the PDF is intentionally self-contained.
