# MULTI-AI-001: Implement free-first multi-AI integration

- Objective: build a dual-mode (manual + automated) multi-AI system with free usage as the default.
- Assigned: ChatGPT (architecture and implementation planning), human owner (provider account setup and approvals), future runner (automation).
- Status: pending
- Priority: high

## Requirements
1. Keep GitHub as the source of truth for tasks, decisions, reviews, and deliverables.
2. Implement provider adapters with a common OpenAI-compatible interface where supported.
3. Start with Gemini API and an optional OpenRouter free-model route.
4. Keep DeepSeek, Kimi, and any paid endpoint disabled until explicitly approved.
5. Enforce paid-call deny-by-default, model allowlists, request limits, timeout, retry, and cost logging.
6. Never commit credentials; use environment variables or a secret manager.
7. Automated mode must create a pull request or staged artifact and require human approval before merge/publication.
8. Manual mode must work without API keys.

## Acceptance criteria
- A documented manual handoff flow works without API credentials.
- Automated smoke tests can run with mock provider responses.
- No paid endpoint can be called when ALLOW_PAID_MODELS=false.
- Secrets are absent from tracked files and logs.
- A model failure triggers a safe fallback or a clear error, never an unannounced paid fallback.
- Human approval is required for repository writes beyond a dedicated feature branch.

## Blockers / owner actions
- Human owner must create provider API keys directly in provider consoles and store them locally or in a secret manager.
- Choose local runner vs hosted runner after reviewing privacy, availability, and cost.
- Verify free quota, account region, and data-use terms before enabling any provider.
