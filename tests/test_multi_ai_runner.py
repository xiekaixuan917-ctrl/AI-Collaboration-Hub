import unittest

from automation.multi_ai_runner import (
    configured_providers,
    contains_suspected_secret,
    redact_secrets,
)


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

    def test_json_secret_key_is_blocked(self):
        self.assertTrue(contains_suspected_secret('{"client_secret": "abcdefghijklmnop123456"}'))

    def test_common_tokens_and_database_password_are_blocked(self):
        samples = [
            "ghp_" + "a" * 25,
            "github_pat_" + "a" * 30,
            "AIza" + "A" * 35,
            "xoxb-1234567890-abcdef",
            "postgres://user:example-password@db.example.invalid:5432/app",
            "-----BEGIN RSA PRIVATE KEY-----\\npartial key material",
        ]
        for sample in samples:
            with self.subTest(sample=sample[:16]):
                self.assertTrue(contains_suspected_secret(sample))

    def test_secret_redaction(self):
        value = "token=abcdefghijklmnop123456"
        self.assertNotIn("abcdefghijklmnop123456", redact_secrets(value))

    def test_ordinary_text_is_not_blocked(self):
        self.assertFalse(contains_suspected_secret("Please review the task and explain risks."))


if __name__ == "__main__":
    unittest.main()
