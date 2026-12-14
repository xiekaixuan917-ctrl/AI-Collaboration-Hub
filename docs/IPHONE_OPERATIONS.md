# iPhone-First Operations

The user does not need a computer. GitHub Actions runs the orchestrator on GitHub-hosted infrastructure.

## One-time setup
1. Open the repository on GitHub.
2. Go to Settings -> Secrets and variables -> Actions -> New repository secret.
3. Add DEEPSEEK_API_KEY with the API key created in the DeepSeek platform. Never paste the key into chat, an issue, a task file, or a commit.
4. DeepSeek is deny-by-default. To explicitly authorize paid calls, go to Settings -> Secrets and variables -> Actions -> Variables -> New repository variable; set the name to ALLOW_PAID_MODELS and value to true. Leave it absent or set it to false to prevent paid calls.
5. Optionally add OPENROUTER_API_KEY for free model routing. OpenRouter calls are routed to openrouter/free.
6. Never put API keys in repository Variables; use Secrets for credentials.

## Run from iPhone
1. Open the repository's Actions tab.
2. Select Multi-AI manual run.
3. Tap Run workflow.
4. Enter a task containing no credentials or private information.
5. Start the run and wait for completion.
6. Open the run's Artifacts section and download multi-ai-result.

## Safety limits
- Manual trigger only; no schedule or automatic trigger.
- DeepSeek runs only when both DEEPSEEK_API_KEY exists and ALLOW_PAID_MODELS is explicitly true.
- One request per enabled provider per run.
- Maximum 1,200 output tokens per provider.
- Maximum task input 12,000 characters.
- Five-minute job timeout.
- Read-only repository permissions; cannot commit or merge.
- DeepSeek API calls consume prepaid balance. Monitor usage in the DeepSeek console.
- OpenRouter free model availability and rate limits can change.
- Gemini is not enabled until free-tier eligibility and model availability are verified.
- The repository is public. Workflow inputs and uploaded artifacts must contain no secrets, credentials, or private/personal data.

## Disable a provider
Remove or rename its Actions secret in repository Settings. To disable DeepSeek paid usage immediately, remove ALLOW_PAID_MODELS or set it to false.
