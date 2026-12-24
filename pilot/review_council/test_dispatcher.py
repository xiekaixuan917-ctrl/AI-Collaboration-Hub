import unittest
from dispatcher import dispatch, needs_recheck
from providers import MockProvider
from report import render

class DispatcherTests(unittest.TestCase):
    def test_high_risk_escalates(self):
        result = dispatch('task', [MockProvider('a', [{'severity':'high','message':'risk'}])])
        self.assertTrue(needs_recheck(result))
        self.assertIn('Formal approval: NO', render(result))
    def test_empty_findings_not_escalated_by_severity(self):
        self.assertFalse(needs_recheck(dispatch('task', [MockProvider('a')])))
    def test_external_flag_rejected(self):
        with self.assertRaises(ValueError):
            dispatch('task', [MockProvider('a')], allow_external=True)
    def test_provider_limit(self):
        with self.assertRaises(ValueError):
            dispatch('task', [MockProvider(str(i)) for i in range(4)])
    def test_empty_findings_report_warns(self):
        self.assertIn('not proof of safety', render(dispatch('task', [MockProvider('a')])))
