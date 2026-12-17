# Automated PR Review

This workflow performs read-only AI-assisted reviews of open pull requests.

## Triggers
- Pull request opened, synchronized, or reopened.
- Scheduled every six hours; scans up to five open PRs whose head branches are in this repository.
- Manual workflow dispatch, optionally targeting a PR number.

## Provider behavior
- OpenRouter uses the `openrouter/free` route when `OPENROUTER_API_KEY` is configured. It may run on pull-request and scheduled events.
- DeepSeek is disabled for pull-request and scheduled events.
- A paid DeepSeek call requires all of the following in one manual workflow dispatch:
  1. `DEEPSEEK_API_KEY` is configured as an Actions repository secret.
  2. A single numeric PR number is supplied in the `pr_number` input.
  3. The `enable_deepseek` checkbox is explicitly selected for that run.
- When DeepSeek is selected, that run calls DeepSeek only; it does not also call OpenRouter.
- If DeepSeek is selected but its secret is missing, the report says so and no paid request is made.
- The DeepSeek opt-in applies only to that one workflow run and one selected PR. It does not enable paid calls on future scheduled or pull-request runs.
- DeepSeek API calls consume prepaid balance. Review the selected PR and expected API cost before enabling the checkbox.

## Sensitive-content handling
- PR diffs are untrusted and must contain only information safe to share with the configured external model provider.
- Before any model request, the runner checks for several common credential/private-key patterns. If one is detected, it skips all external model calls for that PR.
- This detector is only a best-effort tripwire. It cannot identify every secret, private URL, personal datum, or business-sensitive value. Never place secrets or private information in a public PR; rotate any credential that may have been exposed.
- Output is additionally passed through best-effort redaction, which is not a guarantee of secrecy.
- Treat Actions artifacts as potentially accessible to repository users; do not rely on redaction to make sensitive content safe.

## Security boundaries
- Workflow permissions are read-only: `contents: read`, `pull-requests: read`.
- It checks out the trusted default branch, never the pull-request head, and executes only the trusted runner from that checkout.
- It reads PR diffs as untrusted text and does not execute changed code.
- It does not post comments, submit approvals, merge PRs, or write repository files.
- Only PRs from branches in this repository are reviewed; fork PRs are excluded.
- At most five PRs are inspected per run; each diff is capped at 12,000 characters.
- Results are uploaded as a seven-day Actions artifact.

## Offline tests
Run `python -m unittest discover -s tests -v` and `python -m py_compile automation/pr_review_runner.py tests/test_pr_review_runner.py`.

## iPhone operation
After this workflow is merged into the default branch, open the repository's Actions tab and select Automated PR review (read-only) to inspect run history and download the artifact.

For a paid one-PR DeepSeek review:
1. Open Actions -> Automated PR review (read-only) -> Run workflow.
2. Enter exactly one PR number.
3. Select `enable_deepseek` only when you authorize that one paid API call.
4. Start the workflow and inspect the resulting artifact.

Do not create an `ALLOW_PAID_MODELS` repository variable. The runner does not use a persistent paid-model switch.
