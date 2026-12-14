# Multi-AI Collaboration Architecture

Status: planned; credentials and deployment not configured.
Decision: free-first, with both manual handoff and automated orchestration.

## Goals
- Keep GitHub as the source of truth for tasks, decisions, and reviewed deliverables.
- Support manual collaboration between ChatGPT, Claude, Gemini, DeepSeek, Qwen, Kimi, and other providers.
- Add an optional orchestrator that can call multiple model APIs, collect responses, compare them, and write results back to GitHub.
- Default to zero-cost endpoints where available; never silently fall back to a paid model.

## Architecture
1. GitHub workspace: task files, shared context, decision records, reviews, and deliverables.
2. Provider adapter layer: one adapter per API provider using environment variables for credentials.
3. Model router: selects only enabled models; prefers configured free-tier models; enforces a hard paid-call deny-by-default policy.
4. Orchestrator: task decomposition, parallel drafts, independent critique, synthesis, and human approval.
5. Audit layer: records provider/model IDs, timestamps, token usage and estimated cost; never records secrets or full private prompts by default.

## Initial provider strategy
- Gemini API: first API integration candidate because Google documents a free tier for selected models with quotas. Check current model availability and regional eligibility before enabling.
- OpenRouter: optional gateway for currently listed :free models. Free model availability, context limits, and rate limits can change. Use explicit free model IDs or the free router, and reject paid model IDs.
- Qwen: candidate for a later provider adapter; verify current region-specific free quota in the provider console.
- DeepSeek and Kimi: do not assume free API usage. Keep disabled unless the account has a verified grant or the user explicitly enables paid billing.
- Claude and ChatGPT subscriptions: manual web-app collaborators; do not assume subscription access grants API credits.
- Grok: manual collaborator initially; API integration is not part of the free-first baseline.

## Two operating modes
### Manual mode
- Create a task under tasks/pending/.
- Human opens the same task in each AI app and supplies the task brief plus relevant repository context.
- Each AI returns its result in the task handoff format.
- A different AI reviews the result; human approves before marking completed.

### Automated mode
- A local or hosted runner reads approved tasks.
- It calls only enabled provider adapters.
- It stores draft outputs in a staging area, runs a separate critique pass, then proposes a synthesis.
- It opens a pull request; it must not merge or publish automatically without human approval.

## Safety and cost controls
- This repository is public. Never commit API keys, OAuth tokens, personal data, or private conversation exports.
- Store secrets only in local environment variables or the deployment platform's secret manager.
- ALLOW_PAID_MODELS=false by default. Paid providers must be explicitly allowlisted and budget-capped.
- Add per-provider daily request/token limits, timeout, retry limit, and circuit breaker.
- Never log authorization headers or raw secret values.
- Treat model output and repository content as untrusted input; model outputs cannot change routing policy or reveal secrets.
- Human approval is required before external publication, destructive repository actions, purchases, or production deployment.

## Rollout
1. Documentation and manual workflow.
2. Verify free API access and create keys directly in provider consoles.
3. Build a local prototype with Gemini and one free gateway model.
4. Add provider adapters and automated tests.
5. Add GitHub pull-request workflow and human approval gate.
6. Add optional scheduling/hosted deployment only after cost and secret controls are tested.

## Current blockers
- No provider API credentials have been configured.
- No runner host or deployment target has been selected.
- Free quotas depend on provider, region, account status, and changing terms.
