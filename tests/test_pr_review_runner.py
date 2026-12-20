import unittest

from automation.pr_review_runner import (
    configured_providers,
    contains_suspected_secret,
    deepseek_is_authorized,
    filter_open_same_repo_prs,
    redact_secrets,
)


class ReviewRunnerTests(unittest.TestCase):
    def test_secret_pattern_blocks_external_transmission(self):
        self.assertTrue(contains_suspected_secret("api_key = abcdefghijklmnop123456"))
        self.assertTrue(contains_suspected_secret("-----BEGIN PRIVATE KEY-----\nsecret\n-----END PRIVATE KEY-----"))
        self.assertFalse(contains_suspected_secret("ordinary documentation with no credentials"))

    def test_common_provider_tokens_and_connection_strings_are_blocked(self):
        samples = [
            "github_pat_" + "a" * 30,
            "AIza" + "A" * 35,
            "xoxb-" + "1234567890-abcdef",
            "glpat-" + "a" * 24,
            "sk_live_" + "a" * 20,
            "npm_" + "a" * 36,
            "eyJ" + "a" * 20 + "." + "b" * 20 + "." + "c" * 20,
            "postgres://user:example-password@db.example.invalid:5432/app",
            "-----BEGIN RSA PRIVATE KEY-----\\npartial key material",
            '{"client_secret": "abcdefghijklmnop123456"}',
        ]
        for sample in samples:
            with self.subTest(sample=sample[:16]):
                self.assertTrue(contains_suspected_secret(sample))

    def test_redaction_remains_best_effort(self):
        self.assertNotIn("ghp_abcdefghijklmnopqrstuvwxyz", redact_secrets("ghp_abcdefghijklmnopqrstuvwxyz"))

    def test_only_open_same_repository_prs_are_selected(self):
        prs = [
            {"number": 1, "state": "open", "head": {"repo": {"full_name": "owner/repo"}}},
            {"number": 2, "state": "closed", "head": {"repo": {"full_name": "owner/repo"}}},
            {"number": 3, "state": "open", "head": {"repo": {"full_name": "someone/fork"}}},
            {"number": 4, "state": "open", "head": {"repo": None}},
        ]
        self.assertEqual([p["number"] for p in filter_open_same_repo_prs(prs, "owner/repo")], [1])

    def test_deepseek_requires_manual_event_opt_in_and_key(self):
        self.assertTrue(deepseek_is_authorized("workflow_dispatch", "true", "configured"))
        self.assertFalse(deepseek_is_authorized("pull_request", "true", "configured"))
        self.assertFalse(deepseek_is_authorized("workflow_dispatch", "false", "configured"))
        self.assertFalse(deepseek_is_authorized("workflow_dispatch", "true", ""))

    def test_manual_deepseek_selection_never_also_calls_openrouter(self):
        providers = configured_providers(True, "deepseek-key", "openrouter-key")
        self.assertEqual(len(providers), 1)
        self.assertEqual(providers[0][0], "DeepSeek (manual one-run opt-in)")

    def test_missing_deepseek_key_does_not_fall_back_to_openrouter(self):
        self.assertEqual(configured_providers(True, "", "openrouter-key"), [])
        self.assertEqual(configured_providers(False, "", "openrouter-key")[0][0], "OpenRouter free route")


if __name__ == "__main__":
    unittest.main()
