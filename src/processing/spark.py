"""Shared distributed pipeline. Supply an existing Delta-enabled Spark session."""
import argparse
import json
from pathlib import Path
from src.ingestion.conversations import normalize
from src.ingestion.provenance import runtime_metadata
from src.evaluation.behavior import turns

CONVERSATION_SCHEMA = """array<struct<conversation_id:string,content_id:string,group_id:string,
source:string,revision:string,source_id:string,variant:string,model:string,language:string,
split:string,messages:array<struct<role:string,content:string>>>>"""
TURN_SCHEMA = """array<struct<conversation_id:string,content_id:string,group_id:string,
source:string,revision:string,source_id:string,variant:string,model:string,language:string,
split:string,turn_id:string,turn_index:int,user_text:string,assistant_text:string,
context:array<struct<role:string,content:string>>,i_know_count:int,candidate:boolean,
function_label:string,annotation_status:string>>"""


def run(spark, config):
    from pyspark.sql import functions as F, Window
    from pyspark.sql.types import StructType, StructField, StringType
    from delta.tables import DeltaTable
    for key in ("source", "revision", "input", "output", "run_id"):
        if not config.get(key):
            raise ValueError(f"Missing config: {key}")
    limit = config.get("limit", 100)
    if not isinstance(limit, int) or limit < 1:
        raise ValueError("Use a positive development limit; full corpus execution requires a separately reviewed run")
    if config.get("input_format", "jsonl") == "jsonl":
        raw = spark.read.text(config["input"]).select(F.col("value").alias("raw"))
    elif config["input_format"] == "parquet":
        data = spark.read.parquet(config["input"])
        raw = data.select(F.to_json(F.struct(*[F.col(c) for c in data.columns])).alias("raw"))
    else:
        raise ValueError("input_format must be jsonl or parquet")
    # Stable hash selection, rather than nondeterministic Spark limit(). Still scans input.
    bronze = (raw.withColumn("raw_hash", F.sha2("raw", 256)).orderBy("raw_hash").limit(limit)
              .withColumn("source", F.lit(config["source"]))
              .withColumn("revision", F.lit(config["revision"])))
    root = config["output"].rstrip("/") + "/" + config["run_id"]
    versions = {}
    def save(frame, name):
        path = root + "/" + name
        # Never overwrite an earlier run or an existing layer.
        frame.write.format("delta").mode("errorifexists").save(path)
        versions[name] = int(DeltaTable.forPath(spark, path).history(1).select("version").first()[0])
        return spark.read.format("delta").option("versionAsOf", versions[name]).load(path)
    bronze = save(bronze, "bronze")
    schema = StructType([StructField("conversations", StringType()), StructField("error", StringType())])
    source, revision, seed = config["source"], config["revision"], config.get("seed", 0)
    def adapt(raw):
        try:
            return json.dumps(normalize(json.loads(raw), source, revision, seed)), None
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            return None, type(error).__name__ + ": " + str(error)
    adapted = bronze.withColumn("parsed", F.udf(adapt, schema)("raw"))
    save(adapted.filter("parsed.error IS NOT NULL").select("raw_hash", "parsed.error"), "quarantine")
    exploded = adapted.select(F.explode(F.from_json("parsed.conversations", CONVERSATION_SCHEMA)).alias("c")).select("c.*")
    # Deterministic representative; all source rows remain in Bronze.
    window = Window.partitionBy("content_id").orderBy("source_id", "variant")
    silver = save(exploded.withColumn("rank", F.row_number().over(window)).filter("rank = 1").drop("rank"), "silver")
    turn_udf = F.udf(lambda c: json.dumps(list(turns(c.asDict(recursive=True)))), StringType())
    gold = silver.select(F.explode(F.from_json(turn_udf(F.struct(*silver.columns)), TURN_SCHEMA)).alias("t")).select("t.*")
    gold = save(gold, "gold_turns")
    gold.createOrReplaceTempView("research_turns")
    summary = spark.sql("""SELECT source, revision, model, split, COUNT(*) AS assistant_turns,
        SUM(CASE WHEN candidate THEN 1 ELSE 0 END) AS candidate_turns,
        SUM(i_know_count) AS i_know_occurrences FROM research_turns
        GROUP BY source, revision, model, split""")
    save(summary, "gold_summary")
    manifest = {"schema_version": 1, "config": config, "delta_versions": versions,
                **runtime_metadata(),
                "sampling": "lowest SHA256(raw) N rows; development subset, not representative",
                "spark_version": spark.version,
                "note": "Lexical retrieval only; no certainty or function classification"}
    spark.createDataFrame([(json.dumps(manifest, sort_keys=True),)], "manifest string").write.mode("errorifexists").json(root + "/manifest")
    return manifest


def main():
    from pyspark.sql import SparkSession
    from delta import configure_spark_with_delta_pip
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True)
    args = parser.parse_args()
    builder = (SparkSession.builder.master("local[2]").appName("epistemology-development")
               .config("spark.jars.ivy", str(Path("data/generated/ivy").resolve()))
               .config("spark.sql.shuffle.partitions", "2")
               .config("spark.databricks.delta.snapshotPartitions", "2")
               .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
               .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog"))
    spark = configure_spark_with_delta_pip(builder).getOrCreate()
    try:
        print(json.dumps(run(spark, json.load(open(args.config))), indent=2))
    finally:
        spark.stop()


if __name__ == "__main__":
    main()
