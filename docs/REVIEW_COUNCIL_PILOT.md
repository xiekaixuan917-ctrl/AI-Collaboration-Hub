# Review Council Pilot

Status: DESIGN ONLY — not installed, not enabled.

Goal: independent multi-AI review with evidence-based cross-examination.

## Boundaries
- No automatic triggers, API calls, secrets, permissions changes, or formal GitHub approval.
- No third-party code executed or copied in this pilot.
- Existing pull requests remain untouched.
- Reports are advisory only and cannot bypass branch protection.

## Proposed flow
1. Pin target PR head SHA.
2. Independent reviewers inspect the same original evidence without seeing each other's conclusions.
3. Record findings with evidence, severity, uncertainty and reviewer identity.
4. Cross-review findings for contradictions and missing evidence.
5. Produce advisory report; separate technical consensus from GitHub approval.

## Acceptance criteria
- No provider invocation without explicit authorization.
- No duplicate evidence counted as independent.
- Findings reproducible against the pinned commit.
- No secrets in public output.
- Rollback: delete this isolated branch; no main branch changes.

## Upstream candidate
https://github.com/deployhq/review-council

This document is a local design, not a claim of upstream integration. Upstream version, license, dependencies, permissions and costs must be independently verified before executable integration.
