# GitHub Actions trust-boundary checklist

Status: proposed, advisory only. Applies when designing or reviewing automated PR workflows; it does not change repository settings.

## Before enabling an automated review

- [ ] Prefer `pull_request` for offline checks; use read-only token permissions and do not expose provider credentials.
- [ ] Do not execute fork-controlled code in a privileged `pull_request_target` or `workflow_run` job. Treat PR diffs and downloaded artifacts as data, not executable instructions.
- [ ] If a privileged workflow is necessary, use a trusted default-branch workflow and separate untrusted inspection from privileged operations. Never run a fork's Makefile, tests, dependencies, or artifact in that privileged context.
- [ ] Check out the exact trusted commit for manual review tooling; disable persisted checkout credentials when not needed.
- [ ] Keep provider credentials behind independently verified protected Environments; same-repository PRs can modify workflow definitions. Fail closed when protection cannot be verified.
- [ ] Review GitHub's current Actions event policy before relying on `pull_request_target`; default policy behavior and repository overrides may differ.
- [ ] Pin third-party Actions to reviewed full commit SHAs and periodically review upstream updates.
- [ ] Record the inspected PR head SHA, workflow commit SHA, event, and whether tests ran. A successful CI check is not a formal review approval.

## Failure and rollback

If a privileged job unexpectedly consumes untrusted code, stop the run, do not transmit repository content externally, and escalate to a human administrator for incident handling. Do not assume automatic log masking prevents all secret exposure. Roll back this advisory document by reverting its isolated commit; no workflow or permission setting is changed by this proposal.

## References (consulted 2026-12-25)

- GitHub: https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target
- GitHub: https://docs.github.com/en/actions/reference/security/secure-use
- actions/checkout: https://github.com/actions/checkout/blob/main/README.md
