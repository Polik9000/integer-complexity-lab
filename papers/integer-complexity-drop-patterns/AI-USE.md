# Provenance and use of generative AI

**Working manuscript for mathematical review. No authorship has been assigned.**

The project lead initiated and directed the project, specified the research programme, organized separate exploratory and critical stages, selected the synthesis for this manuscript, and set its scope and review requirements. This describes human direction. It does not attribute a lemma, a proof, independent verification or approval of the text to a person.

## How the mathematics and text arose

According to the project lead, each of A, B, C, D1, D2, D3 and E used a separate ChatGPT conversation with Astra. The following is a stage-level account from the project record. It does not reconstruct individual prompts or infer a technical model version.

| Stage | Role of AI-assisted work |
|---|---|
| [A](https://github.com/Polik9000/integer-complexity-lab/pull/21) | Software, data generation, measurements and subsequent corrections to validation tools. |
| [B](https://github.com/Polik9000/integer-complexity-lab/pull/22) | Separate checks of admissible numerical evidence and its limits. |
| [C](https://github.com/Polik9000/integer-complexity-lab/pull/23) | Exploration, formulation of conjectures, generation of mathematical constructions and proof arguments, including the drop-pattern construction. |
| [D1](https://github.com/Polik9000/integer-complexity-lab/pull/25) | Reconstruction, estimates for sufficient thresholds, identification of a separate error concerning divisors. |
| [D2](https://github.com/Polik9000/integer-complexity-lab/pull/24) | Adversarial tests, counterexamples to stronger claims and an alternative argument separating products. |
| [D3](https://github.com/Polik9000/integer-complexity-lab/pull/26) | Literature research, comparisons with earlier theorems, analysis of possible overlap. |
| [E](https://github.com/Polik9000/integer-complexity-lab/tree/6dfb0af8a752e8113a3c94cca9c653ac443e9076/research/structure-atlas/E-synthesis) | Synthesis, mathematical reconstruction and changes to the ternary construction, including the uniform low block. |
| F2 | A further ChatGPT session read the synthesis, reworked and checked the arguments, consulted primary sources, wrote the English manuscript, LaTeX and bibliography, prepared the Czech explanatory material and review documents, and performed technical checks. |

F2 is a reconstruction with access to E. The initial data informed the research process. No table of computed complexities, program output, AI verdict or inaccessible paper is an assumption of the realization proof. The revised digit construction in E differs from the earlier version scrutinized in D1 and D2. The [comparison](PROOF-CHANGES.md) identifies what this manuscript actually uses.

The project lead reports a concurrent F1 check with Claude. F2 has not consulted its output. No verdict is assumed, credited or incorporated. The [integration plan](INTEGRATION-PLAN.md) is prospective.

## Responsibility

Separate AI sessions can repeat the same error. They supply neither human peer review nor a machine-checked proof. A Git identity records a repository operation and cannot establish mathematical authorship. No AI system is a scientific author. There is no claim of external human verification, acceptance, endorsement or submission.

Before any decision to submit, a human taking responsibility would need to understand and verify the proof and references, document the actual contributions and limitations, decide explicitly on authorship and update the disclosure for the chosen venue. The disclosure inside the PDF is intentionally self-contained.
