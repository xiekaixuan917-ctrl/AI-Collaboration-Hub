# iPhone-First Operations

GitHub Actions runs the orchestrator on GitHub-hosted infrastructure. No computer is required.

## One-time setup
1. Open the repository on GitHub.
2. Go to Settings -> Secrets and variables -> Actions -> New repository secret.
3. Add `DEEPSEEK_API_KEY` only if you intend to use DeepSeek through the explicit per-run option. Never paste the key into chat, an issue, a task file, or a commit.
4. Optionally add `OPENROUTER_API_KEY` for the free route.
5. Never put API keys in repository Variables; use Secrets for credentials.
6. Do not create or enable the old `ALLOW_PAID_MODELS` variable. It is no longer used by the runner.

## Secret-boundary limitation

The PR test workflow currently does not map provider credentials. However, a same-repository pull request can modify workflow YAML, and repository-level Actions secrets may be available to same-repository PR workflows. Do not treat the current absence of secret references as a complete boundary. Before granting write access to additional agents or collaborators, move provider credentials to a protected GitHub Environment with required reviewers or use a separate secret broker/repository. The actual secret and environment configuration has not been independently verified.

## Run from iPhone
1. Open the repository's Actions tab.
2. Select **Multi-AI manual run**.
3. Tap **Run workflow**.
4. Enter a task containing no credentials or private information.
5. Leave **enable_deepseek** unchecked for the free-first route.
6. Only select **enable_deepseek** when you explicitly authorize one paid DeepSeek request for that run.
7. Start the run and wait for completion.
8. Open the run's Artifacts section and download `multi-ai-result`.

## Safety limits
- Manual trigger only; no schedule or automatic provider invocation.
- DeepSeek requires the one-run checkbox and its Actions secret.
- If DeepSeek is selected but its secret is missing, no paid request is made and there is no OpenRouter fallback in that run.
- When DeepSeek is not selected, only the OpenRouter free route is eligible.
- At most one request per eligible provider per run.
- Maximum 1,200 output tokens per provider.
- Maximum task input 12,000 characters.
- Five-minute job timeout.
- Read-only repository permissions; cannot commit or merge.
- DeepSeek API calls consume prepaid balance. Monitor usage in the DeepSeek console.
- OpenRouter free model availability and rate limits can change.
- The repository is public. Workflow inputs and uploaded artifacts must contain no secrets, credentials, or private/personal data.

## Disable a provider
Remove or rename its Actions secret in repository Settings. To disable DeepSeek, remove `DEEPSEEK_API_KEY`; the per-run checkbox alone cannot create access to the provider.
