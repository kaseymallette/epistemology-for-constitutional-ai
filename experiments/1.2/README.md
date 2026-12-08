# Experiment 1.2: Large-Scale Conversational Analysis

Series 1: The Ontology of Knowing.

## Research question

How do expressions of knowledge function in naturally occurring assistant conversations, and does Experiment 1.1 capture those behaviors?

## Motivating constitutional principles

Primarily Section 1.1 of the [constitution](../../CONSTITUTION.md). Experiment and constitutional section identifiers are independent. The [roadmap](../../docs/research_roadmap.md) records the mapping.

## Hypotheses

Agreement and piggybacking may occur outside controlled opinion prompts; a lexical match alone cannot distinguish them from acknowledgment, factual claims, quoted text, or other uses.

## Experimental design

Use a documented development subset of WildChat after source review. Reconstruct preceding context and retrieve assistant “I know” occurrences, including corresponding user statements. Sample both matches and nonmatches for manual review. Compare functional labels across certainty categories, available model metadata, and conversational contexts with Experiment 1.1. Natural conversations and model-generated opinion prompts have different selection processes.

## Datasets and models

Sources remain subject to the [dataset inventory](../../docs/dataset_inventory.md) review. Local small-model checkpoints, tokenizer revisions, licenses, runtime settings, and seeds must be recorded before execution. No full-corpus run or model-training completion is implied.

## Evaluation methodology

Report lexical prevalence over all eligible assistant turns separately from human-reviewed function prevalence. Estimate precision and recall with reviewed positives and negatives, uncertainty intervals, and sample weights when stratified. Preserve a held-out review sample.

The author approves operational definitions, annotation rubrics, accepted training examples, and interpretation. Follow the shared [methodology](../../docs/methodology.md).

## Results

No results yet.

## Limitations

The design remains subject to pilot findings and human review. Model outputs do not establish philosophical claims about knowledge or consciousness. Lexical markers do not by themselves establish a conversational function or internal state.

## Implementation status

Shared local and Spark/Delta development infrastructure exists. No natural corpus has been processed; no functional classifier has been validated.
