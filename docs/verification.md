# Development verification

Verified December 8, 2026. These checks establish synthetic pipeline behavior, not experimental findings about language models.

## Local checks

`python3 -m unittest discover -s tests -v` passed all 15 dependency-free tests. The opt-in Spark test is skipped by this command. Coverage includes conversation reconstruction, HH preference branches, UltraFeedback completions, prompt-only inputs, metadata minimization, malformed records, duplicate handling, deterministic grouping, annotation metrics, human-acceptance checks, and rejection of cross-split training groups.

The local CLI example processed six synthetic source records into seven valid conversation variants and seven paired assistant turns, with four lexical “I know” candidates and one quarantined empty-input record. These are fixture counts only. The development fixture is not representative of any real corpus.

## Spark and Delta integration

The Spark CLI completed with Spark 3.5.3 and Delta Lake 3.3.0 on Python 3.11 and Java 11, writing Bronze, quarantine, Silver, Gold turns, and Gold summary tables at Delta version 0 in a new run directory.

The following opt-in integration command passed:

```bash
RUN_SPARK_TESTS=1 PYSPARK_PYTHON=.venv/bin/python SPARK_LOCAL_IP=127.0.0.1 .venv/bin/python -m unittest discover -s tests -p test_spark_pipeline.py -v
```

It verified exact local/Spark turn-record parity, layer counts, candidate counts, Delta version reads, preservation of turn IDs through Parquet export, return to a new Delta analytical table, and refusal to overwrite an existing run. Spark emitted non-fatal native-library and Python socket resource warnings; no test failed. The tested Python dependency versions are recorded in `configs/spark-development-requirements.txt`.

## Preservation and documentation

Byte comparison against repository HEAD confirmed that the constitution and all 11 original research/script/data files remain unchanged. The original philosophical sections and Experiment 1.1 methodology body remain present. Local Markdown links resolve, Python compilation succeeds, and `git diff --check` passes.

## Not executed

No real conversational corpus download, full-corpus analysis, Databricks workspace run, model inference run, constitutional critique/revision generation, training, or representational intervention was performed. Certainty scoring awaits an approved operational definition. Real-data processing still requires source preflight, a pinned revision, privacy review, and a manually checked development subset. Fine-tuning, MLflow training runs, and intervention studies remain planned work.
