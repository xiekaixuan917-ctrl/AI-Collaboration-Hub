# iPhone-First Operations

GitHub Actions runs the orchestrator on GitHub-hosted infrastructure. No computer is required.

## Required one-time setup (Owner)

Do not add provider credentials as ordinary repository-level Actions secrets.

Create two separate GitHub Environments under Settings -> Environments:

1. `openrouter-review` for `OPENROUTER_API_KEY`.
2. `deepseek-paid-review` for `DEEPSEEK_API_KEY`.

For each Environment:
- Configure required reviewers and restrict deployment branches to `main`.
- Verify the Environment exists and its protection rules are enabled.
- Store only the corresponding provider key as an Environment secret.
- Keep repository-level provider secrets absent.
- Set the Environment variable `AI_ENV_READY=verified` only after verifying the settings above.

Do not create a repository-level `AI_ENV_READY` variable. Repository-level variables can be inherited by workflows and could satisfy the runtime guard if an Environment is missing or misconfigured. GitHub automatically creates a missing Environment without protection rules; the readiness variable is a fail-closed tripwire, not proof of protection.

If an independent required reviewer is unavailable, do not configure the DeepSeek key or run the paid path. A checkbox alone is not a human approval. The current collaborator and Environment settings have not been independently verified.

## Run from iPhone

1. Open the repository's Actions tab.
2. Select **Multi-AI manual run**.
3. Confirm the selected branch is `main`.
4. Tap **Run workflow** and enter a task containing no credentials or private information.
5. Leave **enable_deepseek** unchecked for the OpenRouter route.
6. Only select **enable_deepseek** when you explicitly authorize one paid DeepSeek request for that run.
7. If GitHub requests Environment approval, an eligible independent reviewer must inspect and approve the deployment.
8. Inspect the corresponding seven-day artifact after the run.

## Safety limits

- Manual trigger only; no schedule or automatic provider invocation.
- Offline tests must pass before a provider job can start.
- OpenRouter and DeepSeek run in separate jobs with separate Environments and separate credentials.
- Each provider job runs only from trusted `main` and checks out the exact dispatch commit.
- DeepSeek requires the one-run checkbox and its own Environment secret.
- If DeepSeek is selected but its secret is missing, no paid request is made and there is no OpenRouter fallback.
- When DeepSeek is not selected, only the OpenRouter route is eligible.
- At most one provider request per run.
- Maximum 1,200 output tokens; maximum task input 12,000 characters.
- Five-minute job timeout.
- Read-only repository permissions; cannot commit or merge.
- DeepSeek API calls consume prepaid balance. Monitor usage in the DeepSeek console.
- OpenRouter free model availability and rate limits can change.
- The repository is public. Workflow-dispatch inputs and uploaded artifacts may be visible to repository users or appear in run metadata. Never put secrets, credentials, personal data, or private information in the task input.
- PR workflows can be modified by PR authors. They must never receive provider credentials.

## Disable a provider

Remove or rename its Environment secret in Settings -> Environments -> the corresponding Environment. To disable DeepSeek, remove `DEEPSEEK_API_KEY`; the per-run checkbox alone cannot create access to the provider.
