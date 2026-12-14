# iPhone-First Operations

The user does not need a computer. GitHub Actions runs the orchestrator on GitHub-hosted infrastructure.

## One-time setup
1. Open the repository on GitHub.
2. Go to Settings -> Secrets and variables -> Actions -> New repository secret.
3. Add DEEPSEEK_API_KEY with the API key created in the DeepSeek platform. Never paste the key into chat, an issue, a task file, or a commit.
4. Optionally add OPENROUTER_API_KEY for free model routing. Do not add a paid provider key unless paid usage is explicitly approved.
5. Use Actions Secrets, not repository Variables.

## Run from iPhone
1. Open the repository's Actions tab.
2. Select Multi-AI manual run.
3. Tap Run workflow.
4. Enter a task containing no credentials or private information.
5. Start the run and wait for completion.
6. Open the run's Artifacts section and download multi-ai-result.

## Safety limits
- Manual trigger only; no schedule or automatic trigger.
- One request per configured provider per run.
- Maximum 1,200 output tokens per provider.
- Maximum task input 12,000 characters.
- Five-minute job timeout.
- Read-only repository permissions; cannot commit or merge.
- DeepSeek API calls consume prepaid balance. Monitor usage in the DeepSeek console.
- OpenRouter uses openrouter/free; free model availability and rate limits can change.
- Gemini is not enabled until free-tier eligibility and model availability are verified.

## Disable a provider
Remove or rename its Actions secret in repository Settings. A missing secret causes that provider to be skipped.
