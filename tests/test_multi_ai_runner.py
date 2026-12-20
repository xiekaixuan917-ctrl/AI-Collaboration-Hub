import unittest

from automation.multi_ai_runner import configured_providers


class MultiAIRunnerTests(unittest.TestCase):
    def test_deepseek_requires_manual_one_run_opt_in(self):
        providers = configured_providers("workflow_dispatch", "true", "deepseek-key", "")
        self.assertEqual(len(providers), 1)
        self.assertEqual(providers[0][0], "DeepSeek (manual one-run opt-in)")

    def test_no_deepseek_without_opt_in(self):
        providers = configured_providers("workflow_dispatch", "false", "deepseek-key", "")
        self.assertEqual(providers, [])

    def test_non_manual_event_cannot_authorize_deepseek(self):
        providers = configured_providers("schedule", "true", "deepseek-key", "")
        self.assertEqual(providers, [])

    def test_selected_deepseek_missing_key_does_not_fall_back(self):
        providers = configured_providers("workflow_dispatch", "true", "", "openrouter-key")
        self.assertEqual(providers, [])

    def test_openrouter_free_route_is_default_when_paid_not_selected(self):
        providers = configured_providers("workflow_dispatch", "false", "deepseek-key", "openrouter-key")
        self.assertEqual(len(providers), 1)
        self.assertEqual(providers[0][0], "OpenRouter free route")


if __name__ == "__main__":
    unittest.main()
