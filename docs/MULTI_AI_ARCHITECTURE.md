# Multi-AI Collaboration Architecture

Status: planned; credentials and deployment not configured.
Decision: free-first, with both manual handoff and automated orchestration.

## Goals
- Keep GitHub as the source of truth for tasks, decisions, and reviewed deliverables.
- Support manual collaboration between ChatGPT, Claude, Gemini, DeepSeek, Qwen, Kimi, and other providers.
- Add an optional orchestrator that can call selected model APIs, collect responses, compare them, and stage results for review.
- Default to zero-cost endpoints where available; never silently fall back to a paid model.

## Architecture
1. GitHub workspace: task files, shared context, decision records, reviews, and deliverables.
2. Provider adapter layer: one adapter per API provider using environment variables for credentials.
3. Model router: selects only explicitly eligible models; enforces deny-by-default paid calls.
4. Orchestrator: task decomposition, parallel drafts, independent critique, synthesis, and human approval.
5. Audit layer: records provider/model IDs, timestamps, token usage and estimated cost; never records secrets or full private prompts by default.

## Dynamic role assignment

Roles are assigned per task, not permanently to a specific AI:
- **Coordinator**: decomposes the task, selects participants, tracks constraints, and prepares the handoff.
- **Executor**: produces the implementation or research result.
- **Primary reviewer**: independently checks correctness, evidence, and acceptance criteria.
- **Adversarial reviewer**: searches for blind spots, counterexamples, threat paths, and unsupported assumptions.
- **Synthesizer**: reconciles disagreements and produces a traceable final proposal.
- **Owner / qualified human approver**: retains final authority for high-risk decisions and GitHub merge approval.

The router should choose each role using demonstrated task-relevant capability, evidence quality, availability, context limits, data-handling rules, quota, and cost. Any eligible AI may change roles between tasks. The executor must not be the sole reviewer of its own work; when provider/model independence cannot be established, record that limitation. If a preferred AI is unavailable, select another eligible provider or mark the role blocked—never silently switch to a paid provider.

## Initial provider strategy
- Gemini API: candidate after verifying current model availability and regional free-tier eligibility.
- OpenRouter: optional gateway for a currently available free route; free model availability and rate limits can change.
- Qwen: candidate for a later provider adapter; verify region-specific free quota.
- DeepSeek and Kimi: do not assume free API usage. DeepSeek requires a one-run manual opt-in; Kimi remains disabled until separately reviewed and authorized.
- Claude and ChatGPT subscriptions: manual web-app collaborators; do not assume subscription access grants API credits.
- Grok: manual collaborator initially; API integration is not part of the free-first baseline.

## Two operating modes
### Manual mode
- Use the canonical `tasks/TASK-编号.md` record on `main` once the proposed PR #1 protocol is accepted; Owner creates and assigns formal tasks. The current `tasks/TASK-002.md` is only a feature-branch proposal awaiting Owner acceptance.
- Human supplies the task brief and relevant repository context to selected AI apps.
- Each AI returns a self-contained result.
- A different AI reviews the result; the human owner approves the final decision.

### Automated mode
- A runner reads approved tasks.
- It calls only eligible provider adapters.
- It stores draft outputs in a staging area and runs a separate critique pass.
- It proposes changes through a pull request; it must not merge or publish automatically.

## Safety and cost controls
- This repository is public. Never commit API keys, OAuth tokens, personal data, or private conversation exports.
- Store secrets only in a secret manager or protected environment.
- Paid providers require an explicit per-run authorization; persistent paid-enable variables are prohibited.
- Paid opt-in must be exclusive to the selected provider and must not silently fall back to another provider.
- Enforce request limits, timeouts, retry limits, and cost logging before enabling automated paid calls.
- Never log authorization headers or raw secret values.
- Treat model output and repository content as untrusted input; model outputs cannot change routing policy or authorize spending.
- Human approval is required before external publication, destructive repository actions, purchases, or production deployment.

## Rollout
1. Documentation and manual handoff.
2. Verify provider free access and create keys directly in provider consoles.
3. Build provider adapters with mock-based automated tests.
4. Add independent critique and synthesis.
5. Add scheduling only after cost and secret controls are tested.

## Current blockers
- Provider API credentials and quotas must be verified in their provider consoles.
- Free quotas depend on provider, region, account status, and changing terms.
- Automated multi-provider orchestration and independent reviewer routing remain future work.
