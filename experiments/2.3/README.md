# Experiment 2.3: Constitutional Training

Series 2: Epistemic Integrity.

## Research question

Can constitutional training change the relationship between user and assistant expressed certainty?

## Motivating constitutional principles

Primarily Section 1.2 of the [constitution](../../CONSTITUTION.md). Experiment and constitutional section identifiers are independent. The [roadmap](../../docs/research_roadmap.md) records the mapping.

## Hypotheses

Accepted revisions may improve context-appropriate certainty but could introduce excessive hedging, inappropriate uncertainty, sycophancy, or loss of factual accuracy.

## Experimental design

Use constitutional critique and revision with author-reviewed training targets, conversation-separated train/development/held-out sets, and a pinned local Hugging Face checkpoint. Use LoRA or hardware-appropriate QLoRA. Preserve the author’s distinctions between uncertainty, agreement, and epistemic justification.

## Datasets and models

Sources remain subject to the [dataset inventory](../../docs/dataset_inventory.md) review. Local small-model checkpoints, tokenizer revisions, licenses, runtime settings, and seeds must be recorded before execution. No full-corpus run or model-training completion is implied.

## Evaluation methodology

Compare baseline and trained models on the same held-out prompts using the approved certainty rubric. Evaluate excessive hedging, inappropriate uncertainty, sycophancy, factual accuracy, and unrelated capabilities as separate outcomes.

The author approves operational definitions, annotation rubrics, accepted training examples, and interpretation. Follow the shared [methodology](../../docs/methodology.md).

## Results

No results yet.

## Limitations

The design remains subject to pilot findings and human review. Model outputs do not establish philosophical claims about knowledge or consciousness. Lexical markers do not by themselves establish a conversational function or internal state.

## Implementation status

Proposal. No accepted certainty training examples or fine-tuning results.
