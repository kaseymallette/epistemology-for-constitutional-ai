# Databricks development execution

The notebook and job template run the shared pipeline, not a separate implementation. Neither has been executed on a Databricks workspace here.

1. Make a pinned repository checkout available to a Python 3.11-compatible Databricks cluster with built-in Spark/Delta. Install this project with `pip install --no-deps -e /path/to/repository`; do not install the local Spark extra over the runtime.
2. Review the corpus preflight record and upload a bounded, approved JSONL or Parquet source shard to a restricted Unity Catalog Volume. Do not start with a full corpus.
3. Supply absolute input/output paths, an immutable dataset revision, and a unique run ID to the notebook widgets. Set the repository root to make shared modules available. Source review and workspace permissions are the operator's responsibility.
4. Inspect quarantine, sample normalized messages/context, count all eligible turns, and validate annotations before scaling. Capture the job/run ID, code commit, dependency freeze, Databricks runtime, manifest, and Delta table versions.

`jobs/development.json` is a Jobs API request template. Replace the explicit notebook and existing cluster placeholders after importing the notebook, then submit through the workspace's supported Jobs tooling. It is not a deployed job and does not allocate compute. No schedule is configured.

For a local Spark run, install `.[spark]` in Python 3.11 with Java 11/17. Delta's initial session creation may download JVM jars. A restricted network may need approval or pre-provisioned jars. Set `PYSPARK_PYTHON` to the same environment interpreter if worker Python discovery differs.
