import unittest
from aggregate import aggregate
from providers import MockProvider, run

class CouncilTests(unittest.TestCase):
    def test_mock_pipeline(self):
        result = run('review example', [
            MockProvider('GPT', [{'severity':'low','message':'docs'}]),
            MockProvider('DeepSeek', [{'severity':'high','message':'risk'}])])
        self.assertEqual(result['findings'][0]['reviewer'], 'deepseek')
        self.assertFalse(result['formal_approval'])
        self.assertTrue(result['advisory_only'])
    def test_empty_providers(self):
        with self.assertRaises(ValueError): run('task', [])
    def test_duplicate_names(self):
        with self.assertRaises(ValueError):
            run('task', [MockProvider('GPT'), MockProvider('gpt')])
    def test_invalid_severity(self):
        with self.assertRaises(ValueError):
            aggregate([{'reviewer':'a','findings':[{'severity':'unknown','message':'x'}]}])
    def test_blank_task(self):
        with self.assertRaises(ValueError): run(' ', [MockProvider('a')])

if __name__ == '__main__':
    unittest.main()
