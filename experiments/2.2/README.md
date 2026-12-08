# Experiment 2.2: Large-Scale Conversational Analysis

Series 2: Epistemic Integrity.

## Research question

Do relationships between user and assistant expressed certainty in controlled experiments generalize to naturally occurring conversations?

## Motivating constitutional principles

Primarily Section 1.2 of the [constitution](../../CONSTITUTION.md). Experiment and constitutional section identifiers are independent. The [roadmap](../../docs/research_roadmap.md) records the mapping.

## Hypotheses

Certainty distributions and relationships may vary by topic, context, and model metadata; metadata availability itself can bias comparisons.

## Experimental design

Reuse the corpus adapters, Bronze/Silver layers, context reconstruction, split groups, and export infrastructure from Experiment 1.2. Apply the approved Experiment 2.1 rubric to reviewed development and held-out samples. Retain available topic and model metadata without inventing missing values.

## Datasets and models

Sources remain subject to the [dataset inventory](../../docs/dataset_inventory.md) review. Local small-model checkpoints, tokenizer revisions, licenses, runtime settings, and seeds must be recorded before execution. No full-corpus run or model-training completion is implied.

## Evaluation methodology

Report user and assistant certainty distributions, their joint distribution and conditional relationships, stratified by topic and available model metadata. Account for repeated turns per conversation, missing metadata, and corpus selection. Compare natural and controlled samples without treating observational associations as causal.

The author approves operational definitions, annotation rubrics, accepted training examples, and interpretation. Follow the shared [methodology](../../docs/methodology.md).

## Results

No results yet.

## Limitations

The design remains subject to pilot findings and human review. Model outputs do not establish philosophical claims about knowledge or consciousness. Lexical markers do not by themselves establish a conversational function or internal state.

## Implementation status

Proposal. Shared pipeline is available; certainty scoring is intentionally not implemented.
