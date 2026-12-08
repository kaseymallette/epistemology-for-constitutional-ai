# Databricks notebook source
# Shared modules must be installed from this repository before running.
dbutils.widgets.text("input", "")
dbutils.widgets.text("output", "")
dbutils.widgets.text("source", "")
dbutils.widgets.text("revision", "")
dbutils.widgets.text("run_id", "")
dbutils.widgets.text("limit", "100")
dbutils.widgets.dropdown("input_format", "jsonl", ["jsonl", "parquet"])

# COMMAND ----------
from src.processing.spark import run
config = {key: dbutils.widgets.get(key) for key in
          ("input", "output", "source", "revision", "run_id", "input_format")}
config.update(limit=int(dbutils.widgets.get("limit")), seed=0)
manifest = run(spark, config)
print(manifest)

# COMMAND ----------
# Counts describe lexical candidates only, not agreement or certainty.
display(spark.sql("""SELECT model, split, COUNT(*) AS assistant_turns,
    SUM(CASE WHEN candidate THEN 1 ELSE 0 END) AS candidate_turns
    FROM research_turns GROUP BY model, split"""))

# COMMAND ----------
# Review restricted text samples privately before export; do not display raw PII.
