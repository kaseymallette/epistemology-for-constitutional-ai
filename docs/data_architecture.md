# Shared conversational data architecture

## Layers

| Layer | Contents | Reproducibility and access |
|---|---|---|
| Bronze | Original JSONL lines, or source Parquet rows serialized as JSON, raw hash, source ID and revision | Restrict access; preserve original Parquet separately because serialization does not retain physical types |
| Silver | Text/role messages, normalized conversation ID, content hash, source record ID, variant, language, model, group ID, split | Delta snapshot; deterministic deduplication; available metadata only |
| Gold | Paired user/assistant turns with preceding context, lexical candidates, aggregates; separately reviewed annotations and revisions | Delta snapshot plus JSONL/Parquet exports; annotation and training eligibility are distinct |

The same adapters handle WildChat-style conversation lists, canonical messages, UltraFeedback completions, HH chosen/rejected transcripts, red-team transcripts, and the existing prompt-only extracts. Unsupported schemas and empty initial user inputs go to quarantine with a reason. Prompt-only records yield no assistant turns. No demographic or network identifiers are copied into Silver or Gold. Original raw data remains sensitive in Bronze; this is minimization, not a claim of anonymization.

Full transcripts are required to reconstruct context. HH role separators can also occur as quoted text, so parsing requires a manual spot check on real data. Non-string multimodal content is rejected rather than flattened. System and tool turns remain in context; only immediately adjacent user/assistant messages form scored pairs. This excludes tool-mediated replies until a reviewed pairing rule exists.

## Execution

`python -m src.processing.local` is a bounded, dependency-free JSONL development path. It reads the first N lines, writes Bronze/Silver/Gold/quarantine files plus a manifest, and refuses an existing output directory. It is not a lakehouse replacement.

`python -m src.processing.spark --config configs/development.json` uses the same adapters in distributed Python UDFs and writes Delta tables for each layer. It selects the N lowest raw SHA256 hashes; selection is deterministic but not representative and still requires scanning the input. Start with a small exported source shard to bound I/O. Python UDFs are a correctness-first development choice; profile before full-corpus execution and prefer native Spark transformations where practical.

Each run has a unique `run_id` below the output root. Existing layers are never overwritten. A failed run can leave partial output; use a new run ID after inspecting it. The manifest captures config, Spark version, and exact Delta versions. Source `revision` must identify a pinned dataset commit or a content-addressed local snapshot, not `main`. A development run ID is not a dataset version. Retain the code commit, dependency freeze, Spark/Databricks runtime and job settings alongside the manifest. Do not VACUUM away versions needed by an experiment.

## Deduplication and splits

A content hash over normalized messages and model metadata identifies exact duplicate conversations. One deterministic representative is kept per run; source duplicates remain in Bronze. The first user message, case-folded with normalized whitespace, determines a conservative group ID across datasets and all branches/completions. A SHA256 seed/group bucket assigns 80/10/10 train/development/held-out partitions before turn extraction. Split counts may be uneven in a small subset.

This groups generic greetings aggressively. It does not detect paraphrases, shared later prefixes, benchmark contamination, or all related prompt families. Review family/topic groupings and freeze a global split registry before research training; do not independently resplit related runs. Experiment 1.1 opposing pairs must share an explicit pair/family group in any training dataset. Revision candidates inherit the source split.

## Queries and exports

The Spark pipeline exposes `research_turns` in-session and writes `gold_summary`. Use the notebook for Spark SQL. Keep all eligible assistant turns as the denominator for lexical occurrence rates; candidate-only samples cannot estimate recall or population prevalence of agreement.

```python
turns = spark.read.format("delta").option("versionAsOf", 0).load(run_root + "/gold_turns")
turns.select("turn_id", "group_id", "split", "source", "revision", "context", "assistant_text").write.mode("errorifexists").parquet(export_root)
# JSONL exports are Spark directories of part files, not single files.
turns.filter("split = 'held_out'").write.mode("errorifexists").json(evaluation_export_root)
```

The reviewed training exporter accepts JSONL revisions only after explicit acceptance and provenance checks. It writes separate train/development/held-out files and rejects group leakage. Train locally; record MLflow run ID, checkpoint/tokenizer revision, settings, dataset hash, constitution version, and result artifacts. Return model outputs and metrics to Gold using a new table/run, retaining turn IDs for joins. Never mix predictions with human reference labels.

## Technology references

The development extra pairs Spark 3.5.3 with Delta 3.3.0 according to the [Delta compatibility table](https://docs.delta.io/releases/). Use Python 3.11 and Java 11/17 for this environment; a Databricks runtime supplies its own supported Spark/Delta versions. Do not pip-install this Spark extra into Databricks.
