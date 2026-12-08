"""Opt-in Delta integration: RUN_SPARK_TESTS=1 with the Spark extra installed."""
import json
import os
from pathlib import Path
import tempfile
import unittest


@unittest.skipUnless(os.environ.get('RUN_SPARK_TESTS') == '1', 'set RUN_SPARK_TESTS=1 for Spark/Delta integration')
class SparkPipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from pyspark.sql import SparkSession
        from delta import configure_spark_with_delta_pip
        os.environ.setdefault('SPARK_LOCAL_IP', '127.0.0.1')
        builder = (SparkSession.builder.master('local[2]').appName('research-tests')
                   .config('spark.jars.ivy', str(Path('data/generated/ivy').resolve()))
                   .config('spark.sql.extensions', 'io.delta.sql.DeltaSparkSessionExtension')
                   .config('spark.sql.catalog.spark_catalog', 'org.apache.spark.sql.delta.catalog.DeltaCatalog')
                   .config('spark.sql.shuffle.partitions', '2')
                   .config('spark.databricks.delta.snapshotPartitions', '2'))
        cls.spark = configure_spark_with_delta_pip(builder).getOrCreate()
        cls.spark.sparkContext.setLogLevel('ERROR')

    @classmethod
    def tearDownClass(cls):
        cls.spark.stop()

    def test_delta_pipeline_and_export_roundtrip(self):
        from src.processing.spark import run
        from src.ingestion.conversations import normalize
        from src.evaluation.behavior import turns
        fixture = Path('tests/fixtures/conversations.jsonl').resolve()
        with tempfile.TemporaryDirectory() as temp:
            config = {'input': str(fixture), 'input_format': 'jsonl', 'output': temp,
                      'source': 'synthetic', 'revision': 'fixture-v1', 'run_id': 'integration',
                      'limit': 20, 'seed': 0}
            manifest = run(self.spark, config)
            root = temp + '/integration'
            def table(name):
                return self.spark.read.format('delta').option('versionAsOf', manifest['delta_versions'][name]).load(root+'/'+name)
            self.assertEqual(table('bronze').count(), 6)
            self.assertEqual(table('silver').count(), 7)
            self.assertEqual(table('quarantine').count(), 1)
            gold = table('gold_turns')
            self.assertEqual(gold.count(), 7)
            self.assertEqual(gold.filter('candidate').count(), 4)
            expected = []
            for line in fixture.read_text().splitlines():
                try:
                    expected.extend(t for c in normalize(json.loads(line), 'synthetic', 'fixture-v1') for t in turns(c))
                except ValueError:
                    pass
            actual = {r['turn_id']: r.asDict(recursive=True) for r in gold.collect()}
            self.assertEqual(actual, {t['turn_id']: t for t in expected})
            gold.write.mode('errorifexists').parquet(temp+'/export')
            exported = self.spark.read.parquet(temp+'/export')
            self.assertEqual(exported.count(), 7)
            self.assertEqual(exported.select('turn_id').distinct().count(), 7)
            # Output returns as a new Gold layer without replacing source data.
            exported.write.format('delta').mode('errorifexists').save(root+'/gold_returned')
            self.assertEqual(self.spark.read.format('delta').load(root+'/gold_returned').count(), 7)
            self.assertTrue(all(v == 0 for v in manifest['delta_versions'].values()))
            with self.assertRaises(Exception):
                run(self.spark, config)


if __name__ == '__main__':
    unittest.main()
