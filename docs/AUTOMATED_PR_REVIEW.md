# Automated PR Review

This workflow performs read-only AI-assisted reviews of open pull requests.

## Triggers
- Pull request opened, synchronized, or reopened.
- Scheduled every six hours; scans up to five open PRs whose head branches are in this repository.
- Manual workflow dispatch, optionally with a PR number.

## Provider behavior
- OpenRouter uses the openrouter/free route when OPENROUTER_API_KEY is configured.
- DeepSeek is disabled unless both DEEPSEEK_API_KEY exists and the Actions variable ALLOW_PAID_MODELS is explicitly set to true, 1, yes, or on.
- DeepSeek API calls consume prepaid balance. Leave the variable absent/false to prevent paid calls.
- If no provider is configured, the workflow creates a status artifact without making an AI request.

## Security boundaries
- Workflow permissions are read-only: contents: read, pull-requests: read.
- It checks out the trusted default branch, never the pull-request head, and executes only the trusted runner from that checkout.
- It reads PR diffs as untrusted text and does not execute changed code.
- It does not post comments, submit approvals, merge PRs, or write repository files.
- Only PRs from branches in this repository are reviewed; fork PRs are excluded.
- At most five PRs are inspected per run; each diff is capped at 12,000 characters.
- Results are uploaded as a seven-day Actions artifact. Public repository data and generated reports must not contain secrets or private information.

## iPhone operation
After this workflow is merged into the default branch, open the repository's Actions tab and select Automated PR review (read-only) to inspect run history and download the artifact. Manual dispatch is optional; the scheduled and PR triggers operate automatically.
