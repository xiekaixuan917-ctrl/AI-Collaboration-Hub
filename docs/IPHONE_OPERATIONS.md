# iPhone-First Operations

GitHub Actions runs the orchestrator on GitHub-hosted infrastructure. No computer is required.

## Required one-time setup (Owner)

Do not add provider credentials as ordinary repository-level Actions secrets.

1. Open the repository on GitHub and go to Settings -> Environments.
2. Create an environment named `ai-provider-secrets`.
3. Configure required reviewers (at least one trusted human other than the workflow initiator where possible) and enable prevention of self-review if the setting is available.
4. Restrict deployment branches to the protected `main` branch.
5. Add `DEEPSEEK_API_KEY` and optionally `OPENROUTER_API_KEY` as **Environment secrets** inside `ai-provider-secrets`, not as repository secrets.
6. Do not create or enable the old `ALLOW_PAID_MODELS` variable; it is no longer used by the runner.

The workflow references this Environment and is restricted to dispatches from `main`. If the Environment is not configured, the provider workflow must remain unusable until the Owner verifies its protection. The current Environment settings and secret placement have not been independently verified.

## Run from iPhone

1. Open the repository's Actions tab.
2. Select **Multi-AI manual run**.
3. Confirm the selected branch is `main`.
4. Tap **Run workflow** and enter a task containing no credentials or private information.
5. Leave **enable_deepseek** unchecked for the free-first route.
6. Only select **enable_deepseek** when you explicitly authorize one paid DeepSeek request for that run.
7. If GitHub requests Environment approval, the authorized reviewer must inspect and approve the deployment.
8. Start/wait for the run and inspect its Artifacts section for `multi-ai-result`.

## Safety limits

- Manual trigger only; no schedule or automatic provider invocation.
- The secret-bearing job runs only when `github.ref` is `refs/heads/main` and uses the protected `ai-provider-secrets` Environment.
- DeepSeek requires the one-run checkbox and its Environment secret.
- If DeepSeek is selected but its secret is missing, no paid request is made and there is no OpenRouter fallback in that run.
- When DeepSeek is not selected, only the OpenRouter free route is eligible.
- At most one request per eligible provider per run.
- Maximum 1,200 output tokens per provider; maximum task input 12,000 characters.
- Five-minute job timeout.
- Read-only repository permissions; cannot commit or merge.
- DeepSeek API calls consume prepaid balance. Monitor usage in the DeepSeek console.
- OpenRouter free model availability and rate limits can change.
- The repository is public. Workflow inputs and uploaded artifacts must contain no secrets, credentials, or private/personal data.
- PR workflows can be modified by PR authors. Keep provider credentials in the protected Environment and do not approve untrusted Environment deployments.

## Disable a provider

Remove or rename its Environment secret in Settings -> Environments -> `ai-provider-secrets`. To disable DeepSeek, remove `DEEPSEEK_API_KEY`; the per-run checkbox alone cannot create access to the provider.
