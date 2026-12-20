# Automated PR Review

This automation has two deliberately separated workflows.

## 1. PR offline tests (no secrets)
- Runs on pull-request opened, synchronized, and reopened events.
- Checks out the PR code and runs syntax checks plus offline unit tests.
- Has read-only repository permissions and does not map any repository secrets or call external AI providers.
- Treats PR code as untrusted; this job must remain free of provider credentials and other secrets.

## 2. Automated PR review (read-only)
- Runs every six hours and can be started manually from the trusted default branch.
- Checks out only trusted `main`; it never executes PR code.
- Reads open same-repository PR diffs as untrusted text and reviews at most five PRs per run.
- Uses the OpenRouter free route when `OPENROUTER_API_KEY` is configured.
- DeepSeek is disabled unless a manual workflow dispatch explicitly selects the `enable_deepseek` checkbox and supplies one numeric PR number.
- A selected DeepSeek run calls DeepSeek only; it does not also call OpenRouter. The opt-in applies to that one run and one PR only.
- If the DeepSeek secret is missing, no paid request is made.
- The workflow does not comment, approve, merge, or modify repository files.
- Results are uploaded as a seven-day Actions artifact.

## Sensitive-content handling
- PR diffs are untrusted. The runner blocks external transmission when its best-effort detector finds a suspected credential/private-key pattern.
- Pattern matching is not complete DLP and cannot guarantee that secrets, private URLs, personal data, or business-sensitive values are detected.
- Do not place secrets or private information in public PRs. Rotate any credential that may have been exposed.
- Artifacts may be accessible to repository users; redaction is not a secrecy guarantee.

## Permissions and supply chain
- Both workflows use read-only GitHub permissions.
- Third-party Actions are pinned to full commit SHAs.
- The PR test workflow contains no provider credentials. The AI review workflow runs only on schedule or manual dispatch using trusted default-branch code.

## Important secret-boundary limitation

The current PR test workflow does not map provider credentials. However, a same-repository pull request can modify its own workflow YAML, and GitHub may make repository-level Actions secrets available to same-repository PR workflows. Therefore, the absence of secret references in the current file is not a complete security boundary.

Before granting write access to additional agents or collaborators, move provider credentials out of ordinary repository-level secrets into a protected GitHub Environment with required reviewers, or use a separate secret broker/repository. Verify the actual environment protection before treating this risk as closed. The current repository's collaborator and secret configuration has not been independently verified here.

## iPhone operation
After the PR is merged, open the repository's Actions tab:
- Use **PR offline tests (no secrets)** to inspect pull-request test results.
- Use **Automated PR review (read-only)** for scheduled/manual AI review and its artifact.

For a paid one-PR DeepSeek review:
1. Open Actions -> Automated PR review (read-only) -> Run workflow.
2. Enter exactly one PR number.
3. Select `enable_deepseek` only when authorizing that one paid API call.
4. Start the workflow and inspect the artifact.

Do not create an `ALLOW_PAID_MODELS` repository variable. The runner does not use a persistent paid-model switch.
