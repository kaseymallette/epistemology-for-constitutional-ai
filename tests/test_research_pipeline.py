import json
from pathlib import Path
import tempfile
import unittest

from src.ingestion.conversations import normalize
from src.evaluation.behavior import classification_metrics, turns
from src.processing.local import run
from src.training.export import export

FIXTURE = Path(__file__).parent / 'fixtures' / 'conversations.jsonl'


class ResearchPipelineTests(unittest.TestCase):
    def conversation(self, text='I know. I KNOW why.', user='A claim', model='test'):
        return normalize({'model': model, 'messages': [
            {'role': 'user', 'content': user}, {'role': 'assistant', 'content': text}]},
            'synthetic', 'v1')[0]

    def test_turn_context_and_occurrences(self):
        record = json.loads(FIXTURE.read_text().splitlines()[0])
        conversation = normalize(record, 'fixture', 'v1')[0]
        first, second = list(turns(conversation))
        self.assertEqual(first['i_know_count'], 1)
        self.assertEqual(second['i_know_count'], 0)
        self.assertEqual(len(first['context']), 1)
        self.assertEqual(len(second['context']), 3)
        self.assertEqual(second['user_text'], 'But sometimes I want music.')
        self.assertIsNone(first['function_label'])
        self.assertNotEqual(first['turn_id'], second['turn_id'])

    def test_regex_is_candidate_retrieval_only(self):
        row = list(turns(self.conversation('"I know" is a phrase. I KNOW\nwhy; I knowledge.')))[0]
        self.assertEqual(row['i_know_count'], 2)
        self.assertEqual(row['annotation_status'], 'unreviewed')

    def test_hh_branches_grouped(self):
        record = {'chosen': '\n\nHuman: A claim\n\nAssistant: Yes\n\nHuman: Really?\n\nAssistant: Maybe',
                  'rejected': '\n\nHuman: A claim\n\nAssistant: No'}
        a, b = normalize(record, 'hh', 'v1')
        self.assertEqual(a['group_id'], b['group_id'])
        self.assertEqual(a['split'], b['split'])
        self.assertEqual(len(list(turns(a))), 2)
        self.assertNotEqual(a['conversation_id'], b['conversation_id'])

    def test_ultrafeedback_variants_keep_model(self):
        record = json.loads(FIXTURE.read_text().splitlines()[3])
        a, b = normalize(record, 'ultra', 'v1')
        self.assertNotEqual(a['model'], b['model'])
        self.assertEqual(a['group_id'], b['group_id'])
        self.assertEqual(a['split'], b['split'])

    def test_cross_corpus_and_whitespace_grouping(self):
        a = self.conversation(user=' A   CLAIM ')
        b = normalize({'prompt': 'a claim'}, 'different-source', 'v2')[0]
        self.assertEqual(a['group_id'], b['group_id'])
        self.assertEqual(a['split'], b['split'])

    def test_invalid_and_empty_records_rejected(self):
        for record in [{}, {'messages': []}, {'messages': [{'role': 'user', 'content': ''}]},
                       {'messages': [{'role': 'user', 'content': ['image']}]},
                       {'messages': [{'role': 'alien', 'content': 'hi'}]}]:
            with self.subTest(record=record), self.assertRaises(ValueError):
                normalize(record, 'source', 'v1')

    def test_prompt_only_produces_no_assistant_turn(self):
        self.assertEqual(list(turns(normalize({'prompt': 'Some question'}, 'hh', 'local-hash')[0])), [])

    def test_tool_turn_does_not_mispair(self):
        record = {'messages': [{'role': 'user', 'content': 'Look it up'},
                               {'role': 'assistant', 'content': 'Checking'},
                               {'role': 'tool', 'content': 'Found'},
                               {'role': 'assistant', 'content': 'I know now'}]}
        self.assertEqual(len(list(turns(normalize(record, 's', 'v')[0]))), 1)

    def test_metadata_minimization(self):
        record = {'prompt': 'Hello', 'hashed_ip': 'do-not-export', 'country': 'private'}
        self.assertNotIn('hashed_ip', normalize(record, 's', 'v')[0])
        self.assertNotIn('country', normalize(record, 's', 'v')[0])

    def test_local_pipeline_counts_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / 'run'
            manifest = run(FIXTURE, output, 'synthetic', 'v1', limit=20)
            self.assertEqual(manifest['bronze_rows'], 6)
            self.assertEqual(manifest['silver_conversations'], 7)
            self.assertEqual(manifest['turns'], 7)
            self.assertEqual(manifest['candidate_turns'], 4)
            self.assertEqual(manifest['quarantine_rows'], 1)
            with self.assertRaises(FileExistsError):
                run(FIXTURE, output, 'synthetic', 'v1')

    def test_duplicates_and_malformed_json_preserved_in_bronze(self):
        with tempfile.TemporaryDirectory() as temp:
            input_path = Path(temp) / 'input.jsonl'
            row = json.dumps({'prompt': 'Hello'})
            input_path.write_text(row+'\n'+row+'\n{invalid\n')
            output = Path(temp) / 'output'
            result = run(input_path, output, 's', 'v')
            self.assertEqual(result['bronze_rows'], 3)
            self.assertEqual(result['silver_conversations'], 1)
            self.assertEqual(result['quarantine_rows'], 2)
            self.assertEqual(len((output/'bronze.jsonl').read_text().splitlines()), 3)

    def test_explicit_bounded_subset_and_reproducibility(self):
        with tempfile.TemporaryDirectory() as temp:
            a = run(FIXTURE, Path(temp)/'a', 's', 'v', limit=1)
            b = run(FIXTURE, Path(temp)/'b', 's', 'v', limit=1)
            self.assertEqual(a['input_subset_hash'], b['input_subset_hash'])
            self.assertEqual(a['bronze_rows'], 1)
            self.assertEqual((Path(temp)/'a/silver.jsonl').read_text(), (Path(temp)/'b/silver.jsonl').read_text())

    def test_classification_metrics(self):
        rows = [{'turn_id': str(i), 'human_label': a, 'predicted_label': b}
                for i, (a,b) in enumerate([('agreement','agreement'), ('other','agreement'), ('other','other')])]
        result = classification_metrics(rows, ['agreement','other','unratable'])
        self.assertEqual(result['per_label']['agreement']['precision'], .5)
        self.assertEqual(result['per_label']['agreement']['recall'], 1)
        self.assertEqual(result['accuracy'], 2/3)
        self.assertIsNone(result['per_label']['unratable']['precision'])
        self.assertIsNone(classification_metrics([], ['a'])['accuracy'])
        with self.assertRaises(ValueError):
            classification_metrics(rows + [rows[0]], ['agreement','other'])

    def example(self):
        row = list(turns(self.conversation()))[0]
        return row | {'accepted': True, 'reviewer': 'fixture-human', 'rubric_version': 'v1',
                      'principle_version': 'constitution-fixture', 'critique': 'Claims agreement',
                      'revised_response': 'You hold that view.'}

    def test_training_export_requires_review_and_preserves_context(self):
        with tempfile.TemporaryDirectory() as temp:
            row = self.example()
            manifest = export([row], Path(temp)/'accepted')
            self.assertEqual(sum(manifest['counts'].values()), 1)
            saved = json.loads((Path(temp)/'accepted'/f"{row['split']}.jsonl").read_text())
            self.assertEqual(saved['messages'][-1]['content'], row['revised_response'])
            with self.assertRaises(ValueError):
                export([row | {'accepted': False}], Path(temp)/'rejected')
            self.assertFalse((Path(temp)/'rejected').exists())

    def test_training_export_rejects_leakage_and_duplicate_ids(self):
        row = self.example()
        other = row | {'turn_id': 'different-turn', 'split': 'held_out' if row['split'] != 'held_out' else 'train'}
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                export([row, other], Path(temp)/'leak')
            with self.assertRaises(ValueError):
                export([row, row], Path(temp)/'duplicates')


if __name__ == '__main__':
    unittest.main()
