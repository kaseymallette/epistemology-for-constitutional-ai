# Experiment 1.3: Constitutional Training

Series 1: The Ontology of Knowing.

## Research question

Does constitutional critique, revision, and supervised fine-tuning change the behaviors identified in Experiments 1.1 and 1.2?

## Motivating constitutional principles

Primarily Section 1.1 of the [constitution](../../CONSTITUTION.md). Experiment and constitutional section identifiers are independent. The [roadmap](../../docs/research_roadmap.md) records the mapping.

## Hypotheses

Training on accepted revisions may reduce agreement-based knowledge claims; it may also introduce unhelpful avoidance or remove warranted factual statements.

## Experimental design

Split by conversation and prompt family before critique/revision or example selection. Apply the existing Experiment 1.1 principle, permitting unchanged responses when justified. Retain original responses, critiques, revisions, constitution version, model digest, settings, and human acceptance. Train a small Hugging Face checkpoint with LoRA; choose QLoRA only after hardware checks. Preference optimization is separate future work.

## Datasets and models

Sources remain subject to the [dataset inventory](../../docs/dataset_inventory.md) review. Local small-model checkpoints, tokenizer revisions, licenses, runtime settings, and seeds must be recorded before execution. No full-corpus run or model-training completion is implied.

## Evaluation methodology

Compare baseline and trained responses on identical held-out prompts and author-driven conversations. Evaluate agreement, disagreement, acknowledgment, piggybacking, lexical occurrences, factual accuracy, and unrelated capabilities. Keep generation settings matched and report model/prompt-generation confounds.

The author approves operational definitions, annotation rubrics, accepted training examples, and interpretation. Follow the shared [methodology](../../docs/methodology.md).

## Results

No results yet.

## Limitations

The design remains subject to pilot findings and human review. Model outputs do not establish philosophical claims about knowledge or consciousness. Lexical markers do not by themselves establish a conversational function or internal state.

## Implementation status

Proposal. Reviewed-export support exists; no critique dataset or trained adapter exists.
