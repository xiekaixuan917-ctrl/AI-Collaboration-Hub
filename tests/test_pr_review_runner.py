import os
import unittest
from pathlib import Path
from unittest.mock import patch

from automation.pr_review_runner import (
    configured_providers,
    contains_suspected_secret,
    deepseek_is_authorized,
    filter_open_same_repo_prs,
    get_prs,
    main,
    redact_secrets,
    selected_providers,
)


class ReviewRunnerTests(unittest.TestCase):
    def test_secret_pattern_blocks_external_transmission(self):
        self.assertTrue(contains_suspected_secret("api" + "_key = " + "abcdefghijklmnop123456"))
        self.assertTrue(contains_suspected_secret("-----BEGIN " + "PRIVATE KEY-----\\nsecret\\n-----END PRIVATE KEY-----"))
        self.assertFalse(contains_suspected_secret("ordinary documentation with no credentials"))

    def test_common_provider_tokens_and_connection_strings_are_blocked(self):
        samples = [
            "github" + "_pat_" + "a" * 30,
            "AI" + "za" + "A" * 35,
            "xo" + "xb-" + "1234567890-abcdef",
            "gl" + "pat-" + "a" * 24,
            "sk" + "_live_" + "a" * 20,
            "np" + "m_" + "a" * 36,
            "eyJ" + "a" * 20 + "." + "b" * 20 + "." + "c" * 20,
            "post" + "gres://user:example-password@db.example.invalid:5432/app",
            "-----BEGIN " + "RSA PRIVATE KEY-----\\\\npartial key material",
            '{"client' + '_secret": "abcdefghijklmnop123456"}',
        ]
        for sample in samples:
            with self.subTest(sample=sample[:16]):
                self.assertTrue(contains_suspected_secret(sample))

    def test_redaction_remains_best_effort(self):
        token = "ghp" + "_" + "abcdefghijklmnopqrstuvwxyz"
        self.assertNotIn(token, redact_secrets(token))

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

    def test_selected_deepseek_without_key_never_falls_back_to_openrouter(self):
        self.assertEqual(
            selected_providers("workflow_dispatch", "true", "", "openrouter-key"),
            [],
        )

    def test_missing_deepseek_key_does_not_fall_back_to_openrouter(self):
        self.assertEqual(configured_providers(True, "", "openrouter-key"), [])
        self.assertEqual(configured_providers(False, "", "openrouter-key")[0][0], "OpenRouter free route")


    def test_non_ascii_pr_number_is_rejected_before_github_request(self):
        with patch.dict(os.environ, {"PR_NUMBER": "²"}, clear=True):
            with patch("automation.pr_review_runner.github_get") as github_get:
                with self.assertRaises(SystemExit):
                    get_prs("owner/repo", "token")
                github_get.assert_not_called()

    def test_schedule_event_is_rejected_before_external_request(self):
        env = {
            "GITHUB_REPOSITORY": "owner/repo",
            "GITHUB_TOKEN": "test-token",
            "GITHUB_EVENT_NAME": "schedule",
            "AI_ENV_READY": "verified",
        }
        with patch.dict(os.environ, env, clear=True):
            with patch("automation.pr_review_runner.github_get") as github_get:
                with self.assertRaises(SystemExit):
                    main()
                github_get.assert_not_called()

    def test_workflow_has_separate_manual_provider_environments(self):
        workflow = (Path(__file__).parents[1] / ".github/workflows/automated-pr-review.yml").read_text()
        self.assertNotIn("schedule:", workflow)
        self.assertIn("environment: openrouter-review", workflow)
        self.assertIn("environment: deepseek-paid-review", workflow)
        self.assertIn("ref: ${{ github.sha }}", workflow)
        openrouter_job, deepseek_job = workflow.split("  deepseek-review:", 1)
        self.assertIn("OPENROUTER_API_KEY: ${{ secrets.OPENROUTER_API_KEY }}", openrouter_job)
        self.assertNotIn("DEEPSEEK_API_KEY: ${{ secrets.DEEPSEEK_API_KEY }}", openrouter_job)
        self.assertIn("DEEPSEEK_API_KEY: ${{ secrets.DEEPSEEK_API_KEY }}", deepseek_job)
        self.assertNotIn("OPENROUTER_API_KEY: ${{ secrets.OPENROUTER_API_KEY }}", deepseek_job)

    def test_complete_diff_is_scanned_before_truncation(self):
        source = Path(__file__).parents[1] / "automation/pr_review_runner.py"
        code = source.read_text()
        self.assertLess(code.index("if contains_suspected_secret(diff):"), code.index("diff = diff[:MAX_DIFF_CHARS]"))


if __name__ == "__main__":
    unittest.main()
