# Research roadmap

The constitution motivates research; its 18 sections do not prescribe 18 experiments. Existing philosophical claims remain the author's theoretical position. Experimental findings may motivate proposed revisions, which require human review before changes to constitutional text.

## Experiment-to-principle record

| Series | Experiment | Primary constitutional motivation | Current evidence/status |
|---|---|---|---|
| Ontology of Knowing | 1.1 Controlled behavior | 1.1 | 600 generated pairs; 600 saved pair-scoring records; response study pending |
| Ontology of Knowing | 1.2 Corpus analysis | 1.1 | Development pipeline; synthetic checks only |
| Ontology of Knowing | 1.3 Constitutional training | 1.1 | Proposal and shared reviewed-export support |
| Ontology of Knowing | 1.4 Intervention | 1.1 | J-space hypothesis; proposal |
| Epistemic Integrity | 2.1 Controlled certainty | 1.2 | Proposal; definition pending |
| Epistemic Integrity | 2.2 Corpus certainty | 1.2 | Proposal; reuse 1.2 infrastructure |
| Epistemic Integrity | 2.3 Constitutional training | 1.2 | Proposal |
| Epistemic Integrity | 2.4 Intervention | 1.2 | Proposal |

Other sections may inform rubrics and collateral-effect checks. This table does not validate any principle. Add secondary motivations explicitly when a protocol changes; retain the dated reason, author approval, and constitution commit.

## Three-to-four-week implementation window

| Window | Priority | Exit evidence |
|---|---|---|
| Days 1–2 | Repository and protocol organization | Preserved artifacts, revised README, independent experiment identifiers, proposals |
| Days 3–7 | Shared data foundation | Synthetic edge cases pass; bounded source subset, provenance, quarantine, Delta snapshots, export round-trip |
| Week 2 | Meaningful behavioral progress | Collect 1.1 responses with recorded settings; author-approved 1.2 pilot sample and rubric; classifier reliability measured |
| Week 3 | Critique/revision and training pilot | Accepted examples, leakage audit, pinned checkpoint, feasible LoRA/QLoRA pilot, MLflow run, held-out baseline comparison |
| Week 4, if available | Replication and interpretation | Unintended-effects checks, corpus comparison, operational definition for 2.1, evidence-based next steps |

Representational studies depend on behavioral findings, hardware access, and a defensible intervention protocol. They are not required to complete within this window. Do not replace meaningful pilot evidence with empty implementations for all eight experiments.

## Preserved research

`CONSTITUTION.md`, original scripts, extracted HH prompts, prompt-generation configuration, prompt pairs, readable findings, principle, and opposing-pair scoring artifacts are retained in place. Only the framing and status clarification in Experiment 1.1's README change. Earlier generated prompts retain their original `section` field as historical metadata; new manifests distinguish experiment and principle identifiers.

The supplied implementation plan ended midway through Phase 1. This roadmap uses its stated priorities and three-to-four-week window without treating missing text as additional instructions.
