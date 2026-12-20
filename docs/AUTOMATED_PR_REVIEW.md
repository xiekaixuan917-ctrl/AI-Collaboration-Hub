# Automated PR Review

This feature contains two separate workflows with different trust levels.

## 1. PR offline tests (read-only)

- Runs on pull-request opened, synchronized, and reopened events.
- Checks out PR code only for offline syntax and unit tests.
- Uses read-only repository permissions.
- Must never map provider credentials, access protected Environments, or call external AI providers.
- Treats all PR code as untrusted.

## 2. Manual external AI review (read-only)

- Runs only through manual `workflow_dispatch` from trusted `main`; scheduled external model calls are disabled.
- Checks out the exact trusted dispatch commit (`github.sha`), not a later moving `main` head.
- Reads one explicitly selected PR as untrusted text; it never executes PR code.
- Offline tests must pass before either provider job can start.
- OpenRouter and DeepSeek use separate jobs and separate GitHub Environments.
- The OpenRouter job receives only `OPENROUTER_API_KEY`; the DeepSeek job receives only `DEEPSEEK_API_KEY`.
- Selecting DeepSeek is a one-run, one-PR paid authorization. It does not also call OpenRouter.
- The runner rejects non-ASCII PR numbers, rejects non-manual events, and fails closed unless `AI_ENV_READY=verified`.
- The workflow does not comment, approve, merge, or modify repository files.
- Results are uploaded as seven-day Actions artifacts.

## Sensitive-content handling

- The runner scans the complete PR diff before truncating model input. A suspected credential/private-key pattern blocks external transmission.
- Pattern matching is only a best-effort tripwire, not complete DLP or a secrecy boundary. Unknown keys, private URLs, personal data, and business-sensitive content may be missed.
- Never put secrets or private information in public PRs or workflow inputs. Workflow-dispatch inputs can be visible to people with repository access and may appear in run metadata.
- Artifacts may be accessible to repository users. Treat model output as potentially sensitive even after redaction.
- Rotate any credential that may have been exposed.

## Permissions and supply chain

- Both workflows use read-only GitHub permissions.
- Third-party Actions are pinned to full commit SHAs.
- The PR test workflow has no provider credentials.
- External AI review is manual-only and runs trusted default-branch code.

## Provider Environment requirements

The PR test workflow executes untrusted PR code and must never receive provider credentials.

The external review workflow uses two distinct Environments:

1. `openrouter-review` for the OpenRouter free-route key.
2. `deepseek-paid-review` for the DeepSeek paid key.

For each Environment, the Owner must:
- Configure required reviewers and restrict deployment branches to `main`.
- Verify the Environment actually exists and its protection rules are enabled.
- Store only the corresponding provider key in that Environment's secrets.
- Keep repository-level provider secrets absent.
- Set the Environment variable `AI_ENV_READY=verified` only after verifying the preceding controls.

Do not create a repository-level `AI_ENV_READY` variable. Repository-level variables can be inherited by workflows and could satisfy the runtime readiness check when an Environment is missing or misconfigured. GitHub automatically creates a missing Environment without protection rules; the readiness variable is a fail-closed tripwire, not proof that protection is configured.

If an independent required reviewer is unavailable, do not configure the DeepSeek key or run the paid path. A checkbox alone is not sufficient approval. The current repository collaborator arrangement has not been independently verified as having an eligible independent reviewer. Until all settings are verified, add no provider credentials and do not run either external-provider job. A separate secret broker/repository is an alternative.

## iPhone operation

After this PR is merged and the Owner has independently verified the matching Environment, open the repository's Actions tab and select **Automated PR review (manual, read-only)**.

- Enter exactly one PR number.
- Leave `enable_deepseek` unchecked for the OpenRouter path.
- Select `enable_deepseek` only when explicitly authorizing that one paid DeepSeek request.
- For DeepSeek, an independent required reviewer must approve the Environment deployment before the job can access its key.

Do not create an `ALLOW_PAID_MODELS` repository variable. The runner does not use a persistent paid-model switch.
