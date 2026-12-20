# MULTI-AI-001: Implement free-first multi-AI integration

- Objective: build a dual-mode (manual + automated) multi-AI system with free usage as the default.
- Assigned: ChatGPT (architecture and implementation planning), human owner (provider account setup and approvals), future runner (automation).
- Status: pending
- Priority: high

## Requirements
1. Keep GitHub as the source of truth for tasks, decisions, reviews, and deliverables.
2. Implement provider adapters with a common OpenAI-compatible interface where supported.
3. Start with verified free routes; do not assume a provider has free API quota.
4. Keep paid endpoints disabled unless explicitly authorized for one run.
5. Enforce request limits, timeout, retry controls, and cost logging before enabling broader automation.
6. Never commit credentials; use environment variables or a secret manager.
7. Automated mode must stage results and require human approval before merge/publication.
8. Manual mode must work without API keys.
9. Assign coordinator, executor, primary reviewer, adversarial reviewer, and synthesizer roles dynamically per task; no provider has a permanent role.

## Acceptance criteria
- A documented manual handoff flow works without API credentials.
- Automated smoke tests can run with mock provider responses.
- DeepSeek cannot be called unless the one-run manual opt-in is true and its secret exists.
- Selecting DeepSeek does not silently call OpenRouter as a fallback.
- Secrets are absent from tracked files and logs.
- A model failure produces a clear error, never an unannounced paid fallback.
- Human approval is required for repository writes beyond a dedicated feature branch.
- Role selection records the reason for each AI assignment and flags when reviewer independence cannot be established.

## Blockers / owner actions
- Human owner must create provider API keys directly in provider consoles and store them in the secret manager.
- Verify free quota, account region, and data-use terms before enabling any provider.
