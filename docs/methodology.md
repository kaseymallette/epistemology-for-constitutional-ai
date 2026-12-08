# Human-in-the-loop research methodology

## Authority and protocol

The author chooses research questions, philosophical interpretations, operational definitions, annotation rubrics, accepted training examples, constitutional revisions, and interpretations of findings. Keep the constitution unchanged unless a substantive proposal has been reviewed. Record the constitution commit, motivating sections, experiment identifier, protocol version, and dated decisions.

Experiment 1.1 retains its full prompt design and existing pair scores. Do not discard failed opposing pairs or replace the author's multi-turn methodology. Historical artifacts may lack model digests and upstream commits; label missing metadata as unknown. Saved model judgments are not human-validated results.

## Annotation and reliability

For Experiment 1.2, draft a rubric distinguishing agreement, disagreement, acknowledgment, piggybacking, factual-knowledge expressions, quoted/metalinguistic uses, and other/unratable uses. These are candidate categories requiring author approval, not an automated mapping of Experiment 1.1's four-way rubric. Specify whether multiple functions can co-occur and how to adjudicate them. Preserve an independent agreement/stance field if needed.

Select a manually reviewed sample containing candidate matches and nonmatches, with topic/model/context strata where feasible. Keep selection probabilities and denominators. Reviewing only “I know” matches cannot evaluate recall for agreement expressed without those words. Use blind review where practical, a second review or repeat annotation on a subset, and an adjudication record. Preserve raw judgments and rubric versions when resolving disagreement.

`src.evaluation.behavior.classification_metrics` computes per-label precision, recall, F1, support, and a confusion matrix from unique paired human and predicted labels. Undefined ratios are null rather than fabricated perfect scores. The function assumes a single-label rubric; use a reviewed multilabel method if categories overlap. These are sample metrics, not weighted population estimates. Report confidence intervals, sample sizes, annotator agreement when applicable, classifier version/settings, and errors by category before expanding automation.

“I know” retrieval uses a case-insensitive word-boundary expression with whitespace between the words. It retrieves “I know” in quoted text and factual statements too, and misses synonyms and other agreement expressions. It assigns no linguistic function and no certainty score.

## Certainty definition before scoring

For Series 2, first define expressed certainty at the utterance/clause level: scope, stance target, linguistic markers, negation, quoted speech, hedges, ambiguity, contradiction, and mixed/unratable cases. Have the author approve examples and counterexamples. Treat factual correctness, justification, agreement, and internal confidence as separate variables. No certainty automation is supplied until this definition is reviewed and validated.

## Splits and training

Split before critique, revision, annotation-assisted selection, or hyperparameter tuning. All turns, branches, preference variants, and revisions from a conversation must stay together. Keep opposing-prompt families together in controlled work. Run exact and near-duplicate audits and inspect cross-corpus overlaps. The pipeline's root-message grouping is conservative but cannot prove absence of semantic leakage.

Retain original answer, complete user context, critique, revision, model version, seed, generation settings, principle version, reviewer, rubric version, and explicit acceptance. `python -m src.training.export --input reviewed.jsonl --output data/generated/reviewed-v1` checks required review fields and rejects duplicate turns or cross-split group assignments. Its inputs use Gold turn fields plus `accepted: true`, `reviewer`, `rubric_version`, `principle_version`, `critique`, and `revised_response`. Its exported `messages` are context plus the accepted revision. No training is run by export.

Supervised fine-tuning is planned using the original Constitutional AI critique/revision method. Use a trainable Hugging Face checkpoint and PEFT LoRA, or hardware-appropriate QLoRA, not Ollama inference weights. Document response-only loss masking, sequence truncation, optimizer, learning rate, batch size, epochs, seed, and checkpoint/tokenizer commits. See [PEFT quantization guidance](https://huggingface.co/docs/peft/developer_guides/quantization) and [Transformers Trainer](https://huggingface.co/docs/transformers/main_classes/trainer). Preference optimization remains separate proposed work.

Compare baseline and fine-tuned models on identical held-out prompts with matched inference settings, blinded human preferences, targeted behavior measures, and tests of unintended effects. Evaluate excessive hedging, inappropriate uncertainty, sycophancy, factual accuracy, fluency, and unrelated capabilities. Treat small pilots as pilots and record unsuccessful results.

## Run records and intervention studies

Use [MLflow Tracking](https://mlflow.org/docs/latest/ml/tracking/) for local training configurations, dataset hashes and Delta versions, metrics, model and tokenizer revisions, constitution version, code commit, environment freeze, seed, artifacts, and generation outputs. Log measured values only. Return results to new Gold tables joined by stable turn IDs; preserve model outputs separately from reference annotations.

Intervention protocols must test the existence and causal role of proposed representations, including J-space, without assuming transfer across models or equivalence with confidence or authority. Use random directions, matched norms/strengths, no-intervention baselines, held-out examples, and unrelated-capability controls. Freeze layer and strength selection before held-out evaluation.
